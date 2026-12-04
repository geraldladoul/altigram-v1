<?php
declare(strict_types=1);
// Copier en config.php dans altigram-private, au même niveau que public_html.
// Relever les véritables valeurs sur l'offre souscrite, y compris le couple TLS / port.
return [
    'enabled' => false,
    'smtp_host' => '',
    'smtp_port' => 465,
    'smtp_tls' => 'smtps', // smtps pour TLS implicite, starttls pour la mise à niveau TLS.
    'smtp_username' => '', // Adresse complète de la boîte du domaine vérifiée.
    'smtp_password' => '',
    'from_email' => '', // Même boîte que smtp_username.
    'to_email' => 'contact@altigram.fr', // Destinataire réel des deux types de demandes.
    'rate_secret' => '', // Chaîne aléatoire privée de 32 octets minimum.
];
