<?php
declare(strict_types=1);
// Référentiel issu des mêmes données éditoriales que le formulaire.
return json_decode(file_get_contents(__DIR__ . '/missions.json'), true, 16, JSON_THROW_ON_ERROR);
