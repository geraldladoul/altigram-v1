from ui import *
from diagrams import anim

def home(services,sectors,config):
    byfield={s['field']:s for s in services}
    features=[
      ('Mesurer','ruler','stock','Connaître le volume de vos stocks.','Cubature de stocks','releve','Relevé et modèle 3D'),
      ('Inspecter','target','toiture','Voir de près une zone difficile d’accès.','Inspection de toiture','thermo','Inspection thermique'),
      ('Suivre','layers','chantier','Comparer votre chantier d’un passage à l’autre.','Suivi de chantier',None,'Programmes multi-sites'),
      ('Montrer','aperture','cinema','Trouver le cadre qui raconte votre sujet.','Prise de vue aérienne',None,'Parcours de Gérald')]
    cards=''
    for verb,i,f,desc,first,other,second in features:
        a=mission_url(byfield[f]['id'])
        b=mission_url(byfield[other]['id']) if other else ('/programmes-multisites/' if f=='chantier' else '/experience-internationale/')
        cards+=f"""<article class="feature" id="besoin-{f}"><a class="feature-img" href="{a}" aria-label="{e(first)}">{picture(f,sizes='(max-width: 700px) 90vw, 25vw')}</a><div class="feature-text"><div class="verb">{icon(i)}<h3><a href="{a}">{verb}</a></h3></div><p>{e(desc)}</p><div class="feature-links">{link(a,first)}{link(b,second)}</div></div></article>"""
    choices=''.join(f'<option value="{e(s["id"])}">{e(s["short"])}</option>' for s in sectors)
    panels=''
    for idx,s in enumerate(sectors):
        a=next(x for x in services if x['id']==s['services'][0])
        missions=''.join(link(mission_url(x),next(k['short'] for k in services if k['id']==x),'quiet') for x in s['services'])
        panels+=f"""<div data-sector-panel="{e(s['id'])}" {'' if idx==0 else 'hidden'}><p class="sector-result">{e(s['delivery'])}</p><div class="rowlinks">{missions}</div><div class="actions">{button(contact_url('/',a['id']),'Décrire ma mission')}{link(sector_url(s),'Voir la fiche métier','quiet')}</div></div>"""
    return f"""
<section class="hero" id="ouverture"><div class="hero-img">{picture('hero',True,'100vw')}</div><div class="hero-shade"></div>
<div class="wrap hero-inner"><div class="hero-copy">{kicker(config['descriptor'])}<h1>Relevés, inspections<br>et prises de vue<br><span>par drone</span><span class="sr"> en Île-de-France</span></h1>
<p>Mesurez un stock, documentez une toiture, suivez un chantier ou préparez un tournage avec Gérald Ladoul, télépilote depuis 2015.</p>
<div class="actions">{button(contact_url('/'),'Décrire mon projet')}{link('#besoins','Trouver ma prestation','button on-photo')}</div></div></div>
<div class="hero-caption"><span class="frame-mark" aria-hidden="true"></span><span>Relevé de carrière<small>Illustration de principe</small></span></div></section>
<div class="territory"><div class="wrap"><span>{icon('pin')}Saint-Ouen-sur-Seine <i>·</i> Île-de-France</span><span>{icon('camera')}Prise de vue aérienne depuis 2015</span><span>{icon('repeat')}Missions ponctuelles ou récurrentes</span></div></div>
<section class="section wrap" id="besoins"><div class="section-head"><div>{kicker('Nos prestations')}<h2>Que souhaitez-vous faire&nbsp;?</h2></div>{link('/prestations/','Toutes les prestations','quiet')}</div>
<div class="features">{cards}</div></section>
<section class="sector-chooser" id="votre-secteur"><div class="wrap split"><div>{kicker('Votre secteur')}<h2>À chacun son terrain.</h2><p>Choisissez votre métier pour voir les fichiers que vous pouvez remettre à vos équipes.</p>{link('/secteurs/','Parcourir tous les secteurs','quiet')}</div><div class="chooser-box"><label for="sector-select">Votre métier</label><select id="sector-select">{choices}</select><div aria-live="polite">{panels}</div></div></div></section>
<section class="wrap section" id="comprendre-le-cubage">{kicker('Sur le terrain')}<h2>Du tas de granulats au tonnage.</h2><p class="section-intro">Suivez la mesure d’un stock, puis changez la masse volumique pour voir son effet sur l’estimation.</p>{anim('cubature','/')}</section>
<section class="recurring" id="missions-recurrentes"><div class="recurring-img">{picture('chantier')}</div><div class="recurring-text">{kicker('Programmes multi-sites')}<h2>Le même point de vue,<br>au fil des mois.</h2><p>Comparez les stocks ou l’avancement de plusieurs sites à partir de vues reprises selon le même protocole.</p>{link('/programmes-multisites/','Découvrir le suivi récurrent','quiet light')}</div></section>
<section class="wrap section author" id="gerald-ladoul"><div>{kicker('Le télépilote')}<h2>Gérald Ladoul</h2><p class="lead">Un regard de documentaire, du repérage au dernier plan.</p></div><div><p>Basé à Saint-Ouen-sur-Seine, Gérald réalise des prises de vue aériennes depuis 2015. Il se déplace en France selon le projet et étudie les tournages internationaux avec la production.</p>{link('/experience-internationale/','Découvrir son parcours','quiet')}</div></section>
"""
