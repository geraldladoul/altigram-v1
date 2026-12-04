# Altigram · Guide de la V2

## Ouvrir et présenter le site

Ouvrir l’aperçu Sites avec le compte propriétaire, sur ordinateur ou sur téléphone. Pour une présentation à un prospect, utiliser l’appareil connecté ou le partage d’écran. Le site reste privé et demande aux moteurs de ne pas l’indexer.

L’accueil permet d’aller directement aux prestations de mesure, d’inspection, de suivi et de tournage. Pour une démonstration rapide, choisir **Mesurer**, essayer **1,8 t/m³**, puis ouvrir **Demander un cubage pour mon site**. Pour une production, choisir **Montrer**, ouvrir le parcours de Gérald puis **Demander un devis tournage**. En démonstration, la validation confirme le parcours dans la page. Pour un expert après sinistre, ouvrir **Inspection de toiture**, agrandir le détail puis choisir **Poser une question**.

## Retoucher et reconstruire

Décompresser l’archive source. Ouvrir Terminal dans le dossier contenant `build.py`. Python 3.9 ou supérieur suffit pour construire les pages. Inter et les images sont locales. Le frontal fonctionne sans installation de paquets JavaScript.

```sh
python3 build.py
python3 verify.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Ouvrir http://127.0.0.1:8080/ et arrêter le serveur avec Ctrl+C. Le serveur local sert le frontal en démonstration. Sur le Mac du projet, en l’absence de Python système utilisable, le binaire Python déjà livré avec l’application peut également exécuter ces commandes.

| Retouche | Fichier à modifier |
|---|---|
| Texte, tâches, livrables, FAQ et titre SEO d’une prestation | `content/services.json`, entrée identifiée par son `id` |
| Fiche métier ou secteur ancré | `content/sectors.json`. Copier la structure d’une entrée comparable, attribuer un identifiant unique et désigner des prestations existantes. Le sélecteur d’accueil se remplit automatiquement. |
| Photo de la mission toiture | `assets/field/toiture-lg.webp` et `toiture-sm.webp`. Ces deux fichiers montrent le résultat final. Les fichiers `toiture-visible-{lg,sm}.webp` doivent correspondre au même cadrage pour animer la transition. Pour changer uniquement le grand plan de la page, ajouter une paire et une entrée dans `content/images.json`, puis changer l’appel de la figure principale dans `src/pages.py` pour cette prestation. |
| Légendes et dimensions des photos | `content/images.json`. Mettre à jour `docs/inventaire-medias.csv`. |
| Couleurs, identité et navigation | `assets/tokens.css`, `assets/brand/`, `assets/site.css`, `src/ui.py` |
| Accueil, pages et carte | `src/home.py`, `src/pages.py`, `src/worldmap.py`, `content/pays.json` |
| Étape d’animatique | `src/diagrams.py` pour les légendes, `assets/diagrams/` pour les planches, `assets/anim.js` pour les commandes. `src/generate_diagrams.py` contient la géométrie originelle. |
| Formulaire et réception | `src/contact.py`, `assets/contact.js`, `hostinger/contact.php`, `private/`. Les options et la liste serveur sont générées depuis les prestations. |
| Adresse du site, coordonnées, mentions et politique de conservation | `content/site.json`. Les valeurs publiques sont utilisées lors de la construction. |
| Correspondance URL, intention, titre SEO, H1 et conversion | `docs/seo.csv`, régénéré à la construction. |

Les fichiers `hero-{lg,sm}.webp` et `chantier-{lg,sm}.webp` sont les deux photographies validées pour l’accueil. Les autres pages utilisent notamment `chantier-site-{lg,sm}.webp`. Pour changer la bande démo, modifier l’identifiant du film dans `src/reel.py`, son affiche locale et ses métadonnées vidéo dans `build.py`. Les couches de lecture technique se règlent dans `src/terrain.py` et `assets/terrain.css`. Le ciblage commercial du référencement est détaillé dans `docs/referencement.md`.

Garder les identifiants de bloc lors d’une retouche. Conserver l’archive de départ, enregistrer les changements sous une nouvelle version, reconstruire et comparer le même parcours en aperçu privé avant de remplacer les fichiers d’hébergement. Le dépôt Sites conserve la version publiée pour reprendre le travail ensemble.

## Préparer le domaine Altigram dans hPanel

La V2 livrée est en mode aperçu. L’offre Hostinger et le domaine final restent à confirmer. Vérifier dans le tableau de bord du **site Altigram** la présence d’un hébergement PHP/HTML personnalisé, du gestionnaire de fichiers, de PHP 8.2 ou ultérieur avec OpenSSL et des paramètres SMTP d’une boîte du domaine. Consulter les paramètres de l’offre pour le couple serveur/port et le mode TLS. Le site ne nécessite aucun processus Node sur Hostinger.

Avant tout dépôt, sauvegarder le contenu en place et vérifier le nom du domaine affiché dans hPanel. Dans le gestionnaire de fichiers du site cible, rejoindre le parent de son `public_html`. L’archive Hostinger contient deux répertoires frères.

- Copier le **contenu** de `public_html/` dans la racine web du domaine Altigram. On doit y trouver directement `index.html`, `contact.php`, `assets/` et `prestations/`.
- Placer `altigram-private/` **à côté** de cette racine, hors de l’espace accessible par URL. Le point d’entrée PHP cherche précisément ce répertoire frère.
- Garder le guide, les archives ZIP, la configuration et les sauvegardes hors de `public_html`. Pour une préproduction Hostinger privée, activer la protection d’accès du dossier sur l’hébergeur avant dépôt. La directive noindex ne contrôle pas les accès.

## Configurer et tester la réception

1. Dans `altigram-private/`, copier `config.example.php` en `config.php`. Renseigner l’hôte, le port, le mode `smtps` ou `starttls`, le nom de la boîte, son mot de passe, le destinataire prévu `contact@altigram.fr` et un secret aléatoire privé d’au moins 32 caractères. Utiliser la boîte authentifiée comme expéditeur. La commande locale `openssl rand -hex 32` peut générer le secret. Laisser ces valeurs sur le serveur.
2. Donner au processus PHP le droit d’écrire dans `altigram-private/state/`. Activer `enabled` après validation des paramètres et de la notice de confidentialité. PHPMailer 7.3.0 et sa licence sont déjà inclus. Le serveur contrôle les champs, la longueur, le piège antispam et le nombre d’essais. La réponse du prospect va dans le champ Reply-To.
3. Depuis la préproduction protégée, vérifier que le formulaire affiche l’envoi direct. Soumettre une demande de devis de test puis une question. Vérifier d’abord la confirmation par le relais, puis **la réception effective** dans la boîte destinataire et les courriers indésirables. Contrôler objet, mission, origine, contenu et adresse de réponse. Noter date et résultat dans le bilan. L’aperçu Sites ne peut valider cette dernière étape.

## Ouvrir l’indexation après décision

Renseigner l’origine HTTPS du domaine choisi dans `production_origin`, les coordonnées vérifiées et les mentions applicables. Faire relire la notice de confidentialité et les mentions de l’éditeur pour le statut réellement retenu. Construire ensuite les archives de production.

```sh
python3 package.py --production --out ../Altigram-production
```

Sans `--production`, `python3 package.py` livre les mêmes fichiers publics que l’aperçu, avec les métadonnées privées. Après accord pour l’ouverture, contrôler directement les pages et le formulaire sur le bon domaine. Vérifier les URL absolues des canonicals et d’Open Graph, la directive robots et le sitemap. Dans Search Console, valider la propriété du domaine, soumettre `/sitemap.xml` et inspecter l’accueil et une prestation. Les mesures réelles de performance se suivent après la constitution de données de visiteurs.

Pour revenir à la version précédente, remettre la sauvegarde du **seul domaine Altigram**, avec la version compatible du dossier privé. Préserver séparément la configuration valide et les données de limitation de fréquence. Refaire le test de réception.

[Gestionnaire de fichiers Hostinger](https://www.hostinger.com/support/4548688-basic-actions-in-the-file-manager-in-hostinger/) · [PHPMailer](https://github.com/PHPMailer/PHPMailer) · [Inspection d’URL Search Console](https://support.google.com/webmasters/answer/9012289)
