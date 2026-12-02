# Altigram V1 · Recette du 2 décembre 2026

## Parcours vérifiés

Dans le navigateur intégré sur le Mac, sur l’export HTML servi localement, les trois trajets ont atteint puis validé le formulaire de démonstration à 390 px de largeur.

| Parcours | Résultat observé |
|---|---|
| Mesurer, cubature, tonnage, devis | 250 m³ × 1,6 = 400 t. Le bouton 1,8 affiche 450 t. Champ vide, zéro, négatif et texte retirent le tonnage. Le formulaire conserve « Cubature de stocks ». |
| Votre métier, assurances, fiche sinistre, inspection, détail, question | Détail de couverture ouvert seul puis retour à la fiche. Le renseignement conserve « Inspection de toiture et façade ». Nom, e-mail et question suffisent. |
| Montrer, prestation cinéma, parcours de Gérald, devis tournage | Le devis conserve « Prise de vue cinéma et documentaire ». La carte conserve Corée et Congo dans la liste. |

Le devis vierge a placé le focus sur la commune avec un message de correction. La saisie corrigée a abouti à la confirmation de démonstration. La photogrammétrie a été testée en lecture, pause, reprise, avance manuelle et sélection du modèle 3D. Le menu mobile s’ouvre avec Entrée et se ferme avec Échap en rendant le focus au bouton. Les animations démarrent sur action, proposent une transcription illustrée et des commandes d’étape. La feuille de style neutralise les transitions et le défilement doux lorsque le mouvement réduit est demandé.

## Affichage et export

- Les 19 routes ont été chargées dans le moteur du navigateur à 360, 390, 768 et 1440 px, après chargement de la police. Sur les 76 combinaisons, aucune largeur de document n’a dépassé celle de la fenêtre. La composition de l’accueil a également été relue visuellement à 390 et 1440 px.
- L’export comporte 19 fichiers index.html, les images locales, Inter, les scripts, les CSS, le sitemap et le fichier robots. Le contrôle automatique des liens et ancres, des images, du H1, des titres, des descriptions uniques et de l’orthographe de la marque passe sur les pages générées. L’indexation de l’aperçu est désactivée.
- Mesure ponctuelle de l’accueil servi en boucle locale, navigateur intégré, sans bridage réseau ou CPU, cache non purgé. L’observateur du navigateur a indiqué **LCP 76 ms** et **CLS 0**. Cette mesure sert de point de comparaison local. Les cibles en production sont LCP ≤ 2,5 s, CLS ≤ 0,1, INP ≤ 200 ms. L’INP au 75e percentile et les performances Hostinger attendent des visites réelles.
- Les exemples de livrables et les vues de mission sont pédagogiques. Les cadrages cinéma et les illustrations de détail sont distincts des images de mission où apparaît le drone. Le tableau des médias est dans `inventaire-medias.csv`.
- Une fois sur l’hébergement configuré, la recette restante porte sur l’envoi PHP/SMTP, l’acceptation par le transport, l’arrivée en boîte et le Reply-To. Aucun envoi réel à un prospect ou au propriétaire n’a été réalisé dans l’aperçu.

## Données à fournir pour l’ouverture publique

1. Domaine Altigram retenu, offre d’hébergement PHP/HTML du site cible, origine HTTPS et boîte destinataire. Saisir les identifiants SMTP directement dans la configuration privée.
2. Identité juridique, immatriculation, adresse et contact professionnels, publication, coordonnées de l’hébergeur, contact données personnelles, fondements et durées retenus pour les demandes. Compléter les gabarits en fonction du statut.
3. Plans aériens de Gérald et autorisations de diffusion pour remplacer les exemples. À défaut, les illustrations de principe peuvent rester en place avec leurs légendes.
4. Préciser le pays désigné par « Corée » et « Congo » avant pointage. Valider chaque diplôme STS, autorisation, référence de tournage, réalisation de client et capacité spécialisée que vous voudrez annoncer comme acquise.
5. Le nom public demandé **ALTIGRAM** comporte huit lettres. Les copies vectorielles conservent cette orthographe littérale. Les fichiers d’origine de la charte restent intacts dans le dossier du projet. Les appareils sont des configurations de référence, mobilisables notamment en location. Les illustrations ne constituent pas des photos produit certifiées.

[Références DJI Matrice 4](https://enterprise.dji.com/matrice-4-series) · [Dock 3](https://enterprise.dji.com/dock-3) · [Mavic 3 Pro](https://www.dji.com/mavic-3-pro)

## Vérification PHP hors ligne

Le moteur PHP 8.3.37 compilé en WebAssembly a analysé les 11 fichiers PHP du paquet. Les essais ont validé le devis complet et la question sans commune, et rejeté une commune vide pour un devis, une adresse mal formée et un message de 4 001 caractères. PHPMailer a assemblé le message MIME avec l’adresse de réponse attendue. Ces essais se sont déroulés localement, sans ouverture d’une connexion SMTP.
