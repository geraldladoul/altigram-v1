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

Le fond suit une projection équirectangulaire de 900 × 365 unités. Les positions correspondent aux pays et ne désignent pas les lieux de tournage. La correspondance avec les libellés de Natural Earth a été contrôlée pour les douze points. `content/pays.json` conserve l’ordre et les libellés fournis par Gérald. Les deux entrées sans code national restent dans la liste, avec une sélection sans marqueur. Préciser le pays concerné par « Corée » et « Congo » avant de les reporter sur la carte.

Accès au clavier : la touche Tab entre dans le groupe de pays, les flèches changent le pays sélectionné. Les commandes de la carte et de la liste sont liées aux mêmes boutons radio natifs, avec annonce du résultat. La carte et la liste restent lisibles sans JavaScript.
