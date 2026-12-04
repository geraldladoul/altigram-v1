# Police et carte du parcours

## Inter

`assets/font/inter.woff2` est le fichier variable droit officiel InterVariable.woff2. Les graisses 100 à 900 sont incluses. Son utilisation et sa redistribution relèvent de la SIL Open Font License 1.1. Le texte de la licence et la mention de copyright sont dans `assets/font/OFL.txt`. Conserver cette licence lors de tout export.

- Projet et fichier amont : https://github.com/rsms/inter/blob/master/docs/font-files/InterVariable.woff2
- Blob Git reçu : `5a8d3e72ad7ffb62af3b146e1b1f54ab5813a212`
- SHA-256 du fichier local : `693b77d4f32ee9b8bfc995589b5fad5e99adf2832738661f5402f9978429a8e3`
- Licence amont : https://github.com/rsms/inter/blob/master/LICENSE.txt

## Carte du parcours

`assets/carte-internationale.svg` représente les continents et les pays repérés. Il dérive des données vectorielles Natural Earth à l’échelle 1:110 millions. Natural Earth diffuse ces données dans le domaine public et permet leur modification et leur redistribution commerciale. Le SVG et les repères sont locaux.

- Fond terrestre : https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson
- Contours des pays et points de libellé `LABEL_X` et `LABEL_Y` : https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_admin_0_countries.geojson
- Droits : https://www.naturalearthdata.com/about/terms-of-use/

Le fond suit une projection équirectangulaire de 900 × 365 unités. Les 14 pays sont mis en couleur et portent un repère relié à leur nom. Les positions des points issues des coordonnées de libellé de Natural Earth ont été contrôlées par inclusion dans les polygones du pays. Ces points situent le pays ; ils ne localisent pas une scène de tournage. La République démocratique du Congo (COD) est abrégée « RD Congo » sur la carte et nommée en toutes lettres dans la liste avec le libellé usuel « Congo-Kinshasa ». La Corée du Sud (KOR) est identifiée séparément de la Corée du Nord.

À partir de 1 024 pixels de largeur d’écran, la carte montre le monde entier. Sur une tablette ou un téléphone, trois cadrages cartographiques conservent les noms à une taille lisible. Le fond et les noms restent affichés sans JavaScript. Les centres des points, le placement des libellés, les noms et les codes se modifient dans `content/pays.json`. Les cadrages régionaux sont définis dans `src/worldmap.py`.

La touche Tab entre dans le groupe de pays. Les flèches changent la sélection. Un clic sur le nom ou le point cartographique sélectionne aussi ce pays. Son nom complet et sa région sont annoncés aux lecteurs d’écran.
