"""Accessible technical plates and step players for the static Altigram frontal."""
from html import escape
from urllib.parse import urlencode

SAMPLES = {
    'cubature': [
        ('stock-contour.svg','Délimitation du pied de tas','Le trait suit la limite au sol du matériau à inventorier.'),
        ('stock-base.svg','Surface de référence','La coupe situe la base retenue sous le stock.'),
        ('stock-plan.svg','Volume par tas','Chaque emprise est identifiée pour retrouver son volume dans le tableau de stocks.'),
        ('stock-comparaison.svg','Variation entre deux passages','Le même tas passe ici de 250 à 210 m³, soit une variation de −40 m³.'),
    ],
    'photo': [
        ('releve-recouvrement.svg','Photos recouvrantes','Plusieurs clichés couvrent le même toit et partagent des détails reconnaissables.'),
        ('releve-ortho.svg','Orthophoto','Une vue à l’échelle donne à votre équipe un fond de plan pour repérer les ouvrages.'),
        ('releve-points.svg','Nuage de points','Des points situés en trois dimensions décrivent le toit et les façades.'),
        ('releve-modele.svg','Modèle 3D texturé','Le maillage habillé des textures des photos restitue la forme du bâtiment.'),
    ],
    'inspection': [
        ('toiture-situation.svg','Vue de situation','La photo d’ensemble montre sur quel versant chercher le détail.'),
        ('toiture-detail.svg','Détail de couverture','Le cadrage rapproché isole la zone à examiner par le professionnel du bâtiment.'),
        ('toiture-plan.svg','Index sur plan','Le repère T-03 permet de relier le détail à son emplacement sur le toit.'),
    ],
    'thermo': [
        ('thermo-toiture.svg','Couverture et lanterneau','Le cercle repère le même point dans les deux vues. Les couleurs indiquent des écarts apparents illustratifs.'),
        ('thermo-panneaux.svg','Panneaux photovoltaïques','La paire visible et infrarouge localise un module à examiner. Échelle qualitative, sans température mesurée.'),
    ],
    'suivi': [
        ('chantier-dates.svg','Même axe à deux dates','Mars et avril sont deux passages illustratifs conservant l’emprise et l’orientation.'),
        ('chantier-ortho.svg','Plan d’avancement','La zone identifiée se retrouve sur le fond de plan commun à l’équipe.'),
        ('chantier-panorama.svg','Panorama du chantier','Cet extrait montre comment situer plusieurs ouvrages depuis un seul point de vue.'),
        ('chantier-station.svg','Station sur étude','Schéma de catégorie. DJI Dock 3 et Matrice 4D ou 4TD sont des configurations futures à qualifier.'),
    ],
    'cinema': [
        ('cinema-paysage.svg','Plan de paysage','Storyboard 16:9. La succession de caps donne au spectateur une lecture du littoral.'),
        ('cinema-suivi.svg','Suivi de sujet','Storyboard 16:9. Garder de l’espace devant le cycliste laisse sa trajectoire se déployer.'),
        ('cinema-revelation.svg','Révélation d’un lieu','Storyboard en scope. Le rocher en amorce découvre progressivement les caps au large.'),
    ],
}

STEPS = {
    'cubature': [
        ('stock-pile.svg','Le stock','Repérez le tas à inventorier sur le modèle du terrain. Le même stock sert à toutes les étapes.'),
        ('stock-contour.svg','Son contour','Suivez le pied du tas, là où le matériau rejoint le sol. Le contour fixe l’emprise à mesurer.'),
        ('stock-base.svg','La base','En coupe, le profil supérieur représente le relief. Le tracé discontinu représente la surface de référence retenue sous le tas.'),
        ('stock-volume.svg','Le volume','Seul l’espace compris entre ces deux surfaces est compté. Volume mesuré sur le modèle : 250 m³.'),
        ('stock-masse.svg','La densité','Ajoutez une donnée externe au relevé. Masse volumique apparente du matériau en stock, exemple : 1,6 t/m³.'),
        ('stock-tonnes.svg','Le tonnage','250 m³ × 1,6 t/m³ = 400 t estimées. À 1,8 t/m³, le même tas représente 450 t estimées.'),
    ],
    'photo': [
        ('releve-ouvrage.svg','L’ouvrage','Le bâtiment est photographié sous plusieurs angles. Le drone de cartographie est ici représenté par un schéma de catégorie.'),
        ('releve-recouvrement.svg','Les prises de vue','D’une photo à l’autre, les empreintes se recouvrent pour revoir les mêmes parties du toit.'),
        ('releve-correspondance.svg','Le point commun','Le même lanterneau est repéré sur deux photos prises à des positions différentes.'),
        ('releve-liens.svg','Les correspondances','Les correspondances se multiplient sur les parties communes de l’ouvrage. Elles servent à reconstituer la géométrie des prises de vue.'),
        ('releve-points.svg','Les points','Le traitement dans Agisoft Metashape reconstitue un nuage de points en trois dimensions.'),
        ('releve-maillage.svg','Le maillage','Les triangles du maillage décrivent les formes du bâtiment entre les points reconstruits.'),
        ('releve-modele.svg','Les restitutions','Les textures des photographies habillent le modèle. Choisissez une sortie selon l’usage de votre équipe.'),
    ],
}

HEROES = {
    'cubature': ('Du volume au tonnage','cubature-stock-drone','Demander un cubage pour mon site'),
    'photo': ('Des photos au modèle 3D','photogrammetrie-drone','Quel livrable pour mon projet ?'),
}


def asset(name):
    return '/assets/diagrams/' + escape(name)


def gallery(kind):
    cards = []
    for name,title,caption in SAMPLES[kind]:
        url = asset(name)
        cards.append(f'''<figure class="ag-plate" id="exemple-{escape(name[:-4])}">
<a class="ag-plate-image" href="{url}" aria-label="Agrandir l’illustration : {escape(title)}"><img src="{url}" loading="lazy" decoding="async" width="800" height="440" alt="{escape(title)} — exemple illustré"></a>
<figcaption><strong>{escape(title)}</strong><span>{escape(caption)}</span></figcaption></figure>''')
    return '<div class="ag-plates">' + ''.join(cards) + '</div>'


def density_box(uid):
    return f'''<div class="ag-density" id="tonnage">
<h3>Estimer le tonnage du stock</h3>
<p>Volume mesuré sur le modèle de démonstration <strong>250 m³</strong>.</p>
<div class="ag-density-controls" data-enhanced hidden>
<label for="{uid}-density">Masse volumique apparente en t/m³</label>
<div class="ag-density-line"><input id="{uid}-density" type="text" inputmode="decimal" value="1,6" autocomplete="off" maxlength="10" aria-describedby="{uid}-density-hint {uid}-error"><button type="button" data-density-preset="1,8">Essayer 1,8 t/m³</button></div>
<p class="ag-note" id="{uid}-density-hint">Pour cet exemple de granulats, saisissez une valeur de 0,1 à 4 t/m³.</p>
<p class="ag-error" id="{uid}-error" aria-live="polite"></p>
</div>
<output class="ag-formula" for="{uid}-density" aria-live="polite">250 m³ × 1,6 t/m³ = 400 t estimées</output>
<p class="ag-note">Le choix de la base affecte le volume. L’humidité et le tassement influent sur la masse volumique. Le tonnage obtenu est une estimation, à distinguer d’une pesée.</p>
</div>'''


def anim(kind, origin):
    title, slug, action = HEROES[kind]
    steps = STEPS[kind]
    uid = 'anim-' + kind
    length = 20 if kind == 'cubature' else 18
    tabs, cards = [], []
    for n, (name, label, caption) in enumerate(steps):
        tabs.append(f'<button type="button" data-at="{n}" aria-current="{"step" if n==0 else "false"}">{escape(label)}</button>')
        cards.append(f'''<li data-plate="{asset(name)}"><img loading="lazy" decoding="async" width="800" height="440" alt="" src="{asset(name)}"><div><strong>{escape(label)}</strong><p>{escape(caption)}</p></div></li>''')
    first = steps[0]
    intention = 'devis' if kind == 'cubature' else 'question'
    link = '/contact/?' + escape(urlencode({'intent':intention,'mission':slug,'origine':origin}))
    if kind == 'cubature':
        extra = density_box(uid)
    else:
        extra = '''<div class="ag-outputs"><h3>Choisir une restitution</h3><div class="ag-output-options" data-enhanced hidden><button type="button" data-output="ortho" aria-pressed="true">Orthophoto</button><button type="button" data-output="modele" aria-pressed="false">Modèle 3D</button></div><div class="ag-output-examples">'''
        for name, title_out, cap in [ ('ortho','Orthophoto','Repérez les ouvrages et mesurez des distances en plan sur une vue à l’échelle.'),('modele','Modèle 3D','Examinez les formes et leur agencement sous différents angles dans un logiciel 3D.')]:
            extra+=f'<figure data-output-panel="{name}"><img width="800" height="440" loading="lazy" src="{asset("releve-"+name+".svg")}" alt="{title_out} du bâtiment, exemple illustré"><figcaption><strong>{title_out}</strong> · {cap}</figcaption></figure>'
        extra+='</div></div>'
    return f'''<section class="ag-anim" id="{uid}" data-anim="{kind}" data-duration="{length}" aria-labelledby="{uid}-title">
<div class="ag-anim-head"><p class="ag-kicker">Exemple pédagogique · {length} s</p><h2 id="{uid}-title">{title}</h2></div>
<div class="ag-player"><figure class="ag-current"><img src="{asset(first[0])}" width="800" height="440" loading="lazy" decoding="async" alt="{escape(first[1])}"><figcaption aria-live="off"><strong>{escape(first[1])}</strong><span>{escape(first[2])}</span></figcaption></figure>
<div class="ag-transport" data-enhanced hidden><button type="button" data-play>Lire la séquence</button><button type="button" data-back aria-label="Étape précédente">Précédente</button><button type="button" data-next aria-label="Étape suivante">Suivante</button><span data-progress>1 / {len(steps)}</span></div>
<div class="ag-steps" data-enhanced hidden role="group" aria-label="Afficher une étape">{''.join(tabs)}</div></div>
{extra}
<details class="ag-transcript"><summary>Voir toutes les étapes en images</summary><ol>{''.join(cards)}</ol></details>
<a class="ag-convert" href="{link}">{action}</a>
</section>'''
