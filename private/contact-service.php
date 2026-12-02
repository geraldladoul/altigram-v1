<?php
declare(strict_types=1);

use PHPMailer\PHPMailer\PHPMailer;

function ready(array $config, string $private): void
{
    foreach (['smtp_host', 'smtp_username', 'smtp_password', 'from_email', 'to_email', 'rate_secret', 'smtp_tls'] as $name) {
        if (!isset($config[$name]) || !is_string($config[$name]) || $config[$name] === '') {
            throw new RuntimeException('Configuration incomplète');
        }
    }
    if (PHP_VERSION_ID < 80200 || !extension_loaded('openssl') ||
        !filter_var($config['from_email'], FILTER_VALIDATE_EMAIL) ||
        !filter_var($config['to_email'], FILTER_VALIDATE_EMAIL) ||
        strcasecmp($config['smtp_username'], $config['from_email']) !== 0 ||
        !filter_var($config['smtp_host'], FILTER_VALIDATE_DOMAIN, FILTER_FLAG_HOSTNAME) ||
        !is_int($config['smtp_port'] ?? null) || $config['smtp_port'] < 1 || $config['smtp_port'] > 65535 ||
        !in_array($config['smtp_tls'], ['smtps', 'starttls'], true) || strlen($config['rate_secret']) < 32) {
        throw new RuntimeException('Paramètres SMTP non valides');
    }
    foreach (['Exception', 'SMTP', 'PHPMailer'] as $class) {
        require_once $private . '/vendor/phpmailer/phpmailer/src/' . $class . '.php';
    }
    $state = $private . '/state';
    if (!is_dir($state) && !@mkdir($state, 0700) && !is_dir($state)) {
        throw new RuntimeException('État privé inaccessible');
    }
    if (!is_writable($state)) { throw new RuntimeException('État privé inaccessible'); }
}

function validated_fields(array $post): array
{
    $limits = ['intent'=>15, 'mission'=>100, 'origine'=>200, 'nom'=>100, 'email'=>254, 'commune'=>140,
        'message'=>4000, 'entreprise'=>160, 'telephone'=>40, 'echeance'=>100, 'frequence'=>100, 'livrable'=>220];
    $fields = []; $errors = [];
    foreach ($limits as $name => $limit) {
        $raw = $post[$name] ?? '';
        if (!is_string($raw) || !preg_match('//u', $raw) || strlen($raw) > 4 * $limit) {
            $errors[$name] = 'Vérifiez la saisie de ce champ.';
            $fields[$name] = '';
            continue;
        }
        $value = trim($raw);
        $length = preg_match_all('/./us', $value);
        $withoutBreaks = $name === 'message' ? str_replace(["\r","\n","\t"], '', $value) : $value;
        if ($length > $limit || preg_match('/\p{Cc}/u', $withoutBreaks)) {
            $errors[$name] = 'Vérifiez le contenu et la longueur de ce champ.';
        }
        $fields[$name] = $value;
    }
    if (!in_array($fields['intent'], ['devis','question'], true)) { $errors['intent'] = 'Choisissez une intention.'; }
    $missions = require __DIR__ . '/missions.php';
    if ($fields['mission'] !== '' && !array_key_exists($fields['mission'], $missions)) {
        $errors['mission'] = 'Choisissez une prestation proposée.';
    }
    $required = ['nom','email','message'];
    if ($fields['intent'] === 'devis') {
        $required[] = 'commune'; $required[] = 'mission';
    } else {
        foreach (['commune','entreprise','telephone','echeance','frequence','livrable'] as $name) {
            $fields[$name] = ''; unset($errors[$name]);
        }
    }
    foreach ($required as $name) {
        if ($fields[$name] === '') { $errors[$name] = 'Renseignez ce champ.'; }
    }
    if (!filter_var($fields['email'], FILTER_VALIDATE_EMAIL)) { $errors['email'] = 'Vérifiez votre adresse e-mail.'; }
    if (!preg_match('~^/(?:[a-z0-9-]+/)*(?:#[A-Za-z0-9_-]+)?$~D', $fields['origine'])) {
        $fields['origine'] = '/contact/';
    }
    return [$fields, $errors];
}

// Le verrou recouvre la lecture et l'écriture. Le remplacement atomique préserve le
// registre si le processus s'arrête pendant l'écriture du nouveau contenu.
function update_state(string $private, callable $update): string
{
    $state = $private . '/state';
    $lock = fopen($state . '/lock', 'c+');
    if (!$lock || !flock($lock, LOCK_EX)) { throw new RuntimeException('Registre indisponible'); }
    $next = null;
    try {
        $file = $state . '/requests.json';
        $items = is_file($file) ? json_decode(file_get_contents($file), true, 16, JSON_THROW_ON_ERROR) : [];
        $now = time();
        foreach ($items as $key => $record) {
            if ($record['until'] <= $now) { unset($items[$key]); }
        }
        $result = $update($items, $now);
        $next = tempnam($state, 'pending-');
        if (!$next || file_put_contents($next, json_encode($items, JSON_THROW_ON_ERROR)) === false || !rename($next, $file)) {
            throw new RuntimeException('Écriture du registre impossible');
        }
        return $result;
    } finally {
        if ($next && is_file($next)) { unlink($next); }
        flock($lock, LOCK_UN); fclose($lock);
    }
}

function deliver_message(array $config, array $fields): void
{
    $mail = new PHPMailer(true);
    $mail->isSMTP();
    $mail->SMTPAuth = true;
    $mail->Host = $config['smtp_host']; $mail->Port = $config['smtp_port'];
    $mail->SMTPSecure = $config['smtp_tls'] === 'smtps' ? PHPMailer::ENCRYPTION_SMTPS : PHPMailer::ENCRYPTION_STARTTLS;
    $mail->Username = $config['smtp_username']; $mail->Password = $config['smtp_password'];
    $mail->Timeout = 12; $mail->SMTPDebug = 0;
    $mail->CharSet = PHPMailer::CHARSET_UTF8;
    $mail->setFrom($config['from_email'], 'Altigram');
    $mail->addAddress($config['to_email']);
    $mail->addReplyTo($fields['email'], $fields['nom']);
    $missions = require __DIR__ . '/missions.php';
    $kind = $fields['intent'] === 'devis' ? 'Demande de devis' : 'Question';
    $mission = $missions[$fields['mission']] ?? 'Question générale';
    $mail->Subject = 'Altigram | ' . $kind . ' | ' . $mission;
    $lines = [$kind, 'Prestation : ' . $mission, 'Page d’origine : ' . $fields['origine']];
    $labels = ['nom'=>'Nom', 'email'=>'E-mail de réponse', 'commune'=>'Commune du projet', 'entreprise'=>'Entreprise',
        'telephone'=>'Téléphone', 'echeance'=>'Échéance', 'frequence'=>'Fréquence', 'livrable'=>'Livrable attendu'];
    foreach ($labels as $key => $label) {
        if ($fields[$key] !== '') { $lines[] = $label . ' : ' . $fields[$key]; }
    }
    $lines[] = ''; $lines[] = $fields['message'];
    $mail->isHTML(false); $mail->Body = implode("\n", $lines);
    if (!$mail->send()) { throw new RuntimeException('Transport non confirmé'); }
}

function handle_request(array $config, string $private): void
{
    if (($_SERVER['HTTP_X_ALTIGRAM_REQUEST'] ?? '') !== 'contact' ||
        ($_SERVER['HTTP_SEC_FETCH_SITE'] ?? 'same-origin') === 'cross-site') {
        reply(403, ['message' => 'Ouvrez la page de contact pour envoyer votre demande.']);
    }
    if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 65536) {
        reply(413, ['message' => 'Votre demande est trop longue. Raccourcissez le message.']);
    }
    if (strtolower(trim(explode(';', $_SERVER['CONTENT_TYPE'] ?? '')[0])) !== 'application/x-www-form-urlencoded') {
        reply(415, ['message' => 'Utilisez le formulaire de contact.']);
    }
    $ip = (string) ($_SERVER['REMOTE_ADDR'] ?? 'unknown');
    $networkKey = 'ip-' . hash_hmac('sha256', $ip, $config['rate_secret']);
    $attempt = update_state($private, static function (&$items, $now) use ($networkKey) {
        $record = $items[$networkKey] ?? ['until'=>$now + 3600, 'count'=>0];
        if ($record['count'] >= 12) { return 'limited'; }
        $record['count']++; $items[$networkKey] = $record; return 'ok';
    });
    if ($attempt === 'limited') {
        header('Retry-After: 3600');
        reply(429, ['message' => 'Plusieurs essais se sont succédé. Réessayez dans une heure.']);
    }
    if (($_POST['adresse_site'] ?? '') !== '') { reply(422, ['message' => 'La demande n’a pas pu être validée.']); }
    [$fields, $errors] = validated_fields($_POST);
    if ($errors) { reply(422, ['message' => 'Vérifiez les champs signalés.', 'errors' => $errors]); }
    $id = $_POST['request_id'] ?? '';
    if (!is_string($id) || !preg_match('/^[a-f0-9]{32}$/D', $id)) {
        reply(422, ['message' => 'Rechargez le formulaire pour commencer une nouvelle demande.']);
    }
    $key = 'req-' . hash_hmac('sha256', $id . json_encode($fields, JSON_THROW_ON_ERROR), $config['rate_secret']);
    $reserve = update_state($private, static function (&$items, $now) use ($key) {
        if (isset($items[$key])) { return $items[$key]['status']; }
        $items[$key] = ['status'=>'pending', 'until'=>$now + 300]; return 'reserved';
    });
    if ($reserve === 'accepted') { reply(200, ['sent'=>true]); }
    if ($reserve === 'pending') { reply(409, ['message'=>'Votre demande est en cours de traitement. Réessayez dans quelques instants pour obtenir sa confirmation.']); }
    try {
        deliver_message($config, $fields);
    } catch (Throwable $error) {
        update_state($private, static function (&$items, $now) use ($key) { unset($items[$key]); return ''; });
        reply(502, ['message'=>'Le relais de messagerie n’a pas confirmé votre demande. Vos informations restent dans le formulaire.']);
    }
    update_state($private, static function (&$items, $now) use ($key) {
        $items[$key] = ['status'=>'accepted','until'=>$now + 86400]; return '';
    });
    reply(200, ['sent'=>true]);
}
