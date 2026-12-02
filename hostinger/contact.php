<?php
declare(strict_types=1);
// Placer ce seul point d'entrée au niveau de public_html/index.html.
ini_set('display_errors', '0');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
$private = dirname(__DIR__) . '/altigram-private';
$method = $_SERVER['REQUEST_METHOD'] ?? '';
function reply(int $status, array $response = []): void
{
    http_response_code($status);
    if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'HEAD') {
        echo json_encode($response, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    }
    exit;
}
try {
    $config = is_file($private . '/config.php') ? require $private . '/config.php' : [];
    if (!is_array($config)) {
        throw new RuntimeException('Configuration invalide');
    }
    if (!($config['enabled'] ?? false)) {
        header('X-Altigram-Contact: demo');
        reply($method === 'HEAD' ? 200 : 503, ['message' => 'Mode démonstration. La messagerie est désactivée.']);
    }
    require_once $private . '/contact-service.php';
    ready($config, $private);
    header('X-Altigram-Contact: smtp');
    if ($method === 'HEAD') { reply(200); }
    if ($method !== 'POST') {
        header('Allow: HEAD, POST');
        reply(405, ['message' => 'Utilisez le formulaire de contact.']);
    }
    handle_request($config, $private);
} catch (Throwable $exception) {
    header('X-Altigram-Contact: unavailable');
    reply(503, ['message' => 'La messagerie est temporairement indisponible. Votre saisie est conservée.']);
}
