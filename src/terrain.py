"""Illustrations photographiques des relevés. Une carte montre directement le résultat."""
from html import escape
from pathlib import Path
import json

FIELD = {
    'stock': ('Relevé de volume', 'Le contour suit le pied du tas. Le maillage épouse le relief des granulats.', 'Tas de granulats dont le contour au sol et le maillage en surface sont tracés.'),
    'releve': ('Reconstitution en 3D', 'Du nuage de points au maillage, retrouvez la même façade et les mêmes ouvertures.', 'Ouvrage en briques au bord de l’eau, présenté en nuage de points, maillage et photographie.'),
    'toiture': ('Repérage de la casse', 'Le cadre situe la tuile cassée dans son rang et sur le versant.', 'Un rectangle fin situe une tuile cassée sur une couverture en terre cuite.'),
    'thermo': ('Lecture infrarouge', 'Les mêmes rangées de panneaux passent du visible à une représentation thermique.', 'Champ photovoltaïque avec transition du bleu des modules à des couleurs infrarouges.'),
    'toiture-thermique': ('Lecture infrarouge du bâtiment', 'Le toit et la façade sont observés sous le même angle. La couleur signale un écart apparent à examiner.', 'Vue visible et représentation thermique du même bâtiment autour d’un lanterneau.'),
    'environnement': ('Lecture multispectrale', 'Les couleurs révèlent des différences de réponse entre les rangs, à confronter aux observations et prélèvements au sol.', 'Parcelle cultivée dont une bande passe du visible à une représentation multispectrale en fausses couleurs.'),
}
DIM = json.loads((Path(__file__).resolve().parents[1] / 'content' / 'terrain-formats.json').read_text(encoding='utf-8'))

def _image(name, dims, alt, priority, sizes):
    (w,h),(sw,sh)=dims
    base='/assets/field/'+name
    loading='loading="eager" fetchpriority="high"' if priority else 'loading="lazy" decoding="async"'
    return f'<picture><source media="(max-width:620px)" srcset="{base}-sm.webp" width="{sw}" height="{sh}"><img src="{base}-lg.webp" srcset="{base}-sm.webp {sw}w, {base}-lg.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" {loading} alt="{escape(alt,quote=True)}"></picture>'

def scene(field, compact=False, priority=False):
    key='environnement' if field=='multispectral' else field
    title,caption,alt=FIELD[key]
    dims=DIM[key]
    w,h=dims[0]
    sizes='(max-width: 700px) 100vw, '+('36vw' if compact else '55vw')
    final=_image(key,dims,alt,priority,sizes)
    if compact:
        return f'<span class="terrain-mini" data-terrain-scene="{key}">{final}</span>'
    before=_image(key+'-visible',dims,'',False,sizes)
    return (f'<figure class="terrain-scene" data-terrain-scene="{key}" style="--terrain-width:{w};--terrain-height:{h}">'
            f'<div class="terrain-window"><div class="terrain-result">{final}</div><div class="terrain-before" aria-hidden="true">{before}</div></div>'
            '<figcaption class="terrain-caption">'
            f'<p><strong>{title}</strong> {caption}</p>'
            '<div class="terrain-controls" hidden><button type="button" class="terrain-play">Rejouer</button>'
            '<label><span>Progression du relevé</span><input type="range" min="0" max="100" step="1" value="100" aria-label="Progression du relevé"></label></div>'
            '</figcaption></figure>')
