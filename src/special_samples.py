"""Exemples de restitutions pour les trois prestations spécialisées."""
from html import escape
from diagrams import asset

PLATES = {
    'vefa': [
        ('vefa-plan-logement', 'Retrouver la vue depuis le séjour', 'Le plan du lot B204 repère le balcon et la direction du regard. Un identifiant commun relie le plan à la photographie livrée.'),
        ('vefa-repere-etage', 'Raccorder la photo au bon étage', 'En coupe, le plancher sert de référence pour placer la hauteur de l’œil convenue avec le promoteur. Le cadrage peut être repris pour un autre lot.'),
    ],
    'lidar': [
        ('lidar-relief-ombre', 'Lire un modèle de terrain', 'L’ombrage rend visibles les variations du sol. Le trait A–B indique où la coupe traverse la forme repérée.'),
        ('lidar-profil-coupe', 'Examiner une coupe du relief', 'Sur cette même ligne, deux reliefs se détachent. L’équipe scientifique choisit les vérifications à mener sur place.'),
    ],
    'multispectral': [
        ('multi-carte-contrastes', 'Distinguer des zones dans une parcelle', 'Sur cette carte, les couleurs décrivent des différences de réponse spectrale. Le stade de la culture et les conditions du passage accompagnent la restitution.'),
        ('multi-reperes-echantillons', 'Retrouver les points de prélèvement', 'Les trois repères illustrent un plan d’échantillonnage sur la même parcelle. L’analyse des échantillons renseigne ensuite la composition du sol.'),
    ],
}

def gallery_new(kind):
    cards = []
    for key, title, caption in PLATES[kind]:
        url = asset(key + '.svg')
        cards.append(f'''<figure class="ag-plate" id="exemple-{key}">
<a class="ag-plate-image" href="{url}" aria-label="Agrandir l’exemple — {escape(title)}"><img src="{url}" alt="{escape(title)}" width="800" height="440" loading="lazy" decoding="async"></a>
<figcaption><strong>{escape(title)}</strong><span>{escape(caption)}</span></figcaption></figure>''')
    return '<p class="ag-note">Exemples de restitution</p><div class="ag-plates">' + ''.join(cards) + '</div>'
