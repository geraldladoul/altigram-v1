# Photographies des prestations et des secteurs

Les fichiers WebP conservent le même cadrage pour la vue visible et la vue interprétée. Sur la fiche, le curseur « Progression du relevé » superpose les deux. Sur les cartes plus petites, une seule image montre directement le résultat.

| Clé dans les sources | Origine de la composition | Lecture proposée |
|---|---|---|
| stock | Vue synthétique d’un tas de granulats créée pour Altigram | Pied de tas et surface triangulée calqués sur le relief. |
| releve | « photogrammetrie.jpeg », fourni par Gérald Ladoul | Même ouvrage en lumière visible, maillage et nuage de points. |
| toiture | « tuile cassée.jpeg », fourni par Gérald Ladoul | Un rectangle menthe situe le défaut. La photographie de référence a été nettoyée des inscriptions incrustées. |
| thermo | « champs panneau photovoltaique.jpeg », fourni par Gérald Ladoul | Une partie des rangées photovoltaïques passe du visible aux couleurs thermiques. |
| toiture-thermique | « thermique immeuble.jpeg », fourni par Gérald Ladoul | Le lanterneau, le toit et une partie de la façade apparaissent en couleurs thermiques. |
| environnement | « multispectral.jpeg », fourni par Gérald Ladoul | Les variations de réponse de la culture apparaissent à l’intérieur de la parcelle. |

Les vues optiques ont été reconstituées à partir des illustrations pour maintenir le raccord pendant le balayage. Les couleurs, les points et les surfaces sont des supports d’explication du livrable. Les données mesurées pour un projet proviendront des acquisitions et des contrôles convenus pour celui-ci. Les visuels transmis par Gérald sont intégrés pour l’usage Altigram demandé.

## Retoucher une illustration

Le dossier `assets/field/` contient le résultat `{clé}-lg.webp` et la vue initiale `{clé}-visible-lg.webp`, avec leurs équivalents `-sm.webp` de 640 pixels de large. Garder la même géométrie pour les deux états. Le fichier `content/terrain-formats.json` contient les dimensions réservées par le HTML. Les légendes et textes alternatifs des scènes animées figurent dans `src/terrain.py`.

Les deux annotations vectorielles sont `assets/diagrams/stock-surface-terrain.svg` et `assets/diagrams/toiture-repere-terrain.svg`. Pour déplacer ou recolorer un tracé, éditer le SVG, le superposer à la vue visible de la même taille et exporter les deux images finales. L’image de base de la tuile possède une définition native de 1535 × 1024 pixels. Celle du tas est de 1536 × 1024 pixels.
