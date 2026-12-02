"""Rebuild the original illustrative SVG plates. No external images or fonts."""
import math
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'diagrams'
W, H = 800, 440
DARK, INK, MILK = '#0f2a2e', '#142e33', '#e8ece7'
MINT, CYAN, GOLD = '#b7e5d6', '#00c2f2', '#f1d54d'


def xy(points):
    return ' '.join(f'{x:.2f},{y:.2f}' for x, y in points)


def poly(points, fill, stroke='none', width=1, **attrs):
    extra = ' '.join(f'{k}="{v}"' for k, v in attrs.items())
    return f'<polygon points="{xy(points)}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>'


def line(points, stroke, width=2, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<polyline points="{xy(points)}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"{d}/>'


def dot(x, y, r, color):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}"/>'


def box(x, y, w, h, fill, rad=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{fill}"/>'


def text(x, y, label, size=22, color=INK, anchor='start', weight='400'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="Inter,Arial,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(label)}</text>'


def panel(x, y, name, fill=DARK):
    width = max(76, len(name) * 11.8 + 24)
    return box(x, y - 26, width, 38, fill, 3) + text(x + 12, y, name, 21, '#fff')


def shade(rgb, value):
    return '#' + ''.join(f'{max(0,min(255,round(a + value))):02x}' for a in rgb)


def save(name, title, markup):
    OUT.mkdir(exist_ok=True, parents=True)
    (OUT / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"><title>{escape(title)}</title>{markup}</svg>\n', encoding='utf-8')


def ground(night=False):
    bg, grid = (DARK, '#284347') if night else ('#e1e4d8', '#c5cabb')
    art = box(0, 0, W, H, bg)
    for n in range(-500, 1400, 55):
        art += line([(n, 0), (n-590, H)], grid, 1)
        art += line([(n, 0), (n+780, H)], grid, 1)
    return art


def gravel(cx, cy, rx, ry, elev, outline=False, mesh=False):
    """Fixed irregular footprint and nested rings, shared between campaigns."""
    rings = []
    for k in range(7):
        r = 1 - k/6.4
        ring = []
        for j in range(28):
            a = math.tau*j/28
            bump = 1+.08*math.sin(3*a+.1)+.07*math.sin(5*a+.6)+.025*math.cos(10*a)
            x = cx + rx*r*bump*math.cos(a) + 10*(1-r)
            y = cy + ry*r*bump*math.sin(a) - elev*(1-r)**.8 + 3*r*math.sin(7*a+.8*k)
            ring.append((x, y))
        rings.append(ring)
    art = ''
    # Sort facets by the ground projection of their centroid, back to front.
    facets = []
    rnd = random.Random(127)
    for k in range(6):
        for j in range(28):
            i = (j+1)%28
            p, q, r, s = rings[k][j], rings[k][i], rings[k+1][i], rings[k+1][j]
            angle = math.tau*(j+.5)/28
            hue = 29*math.cos(angle+1.5) + 10*math.cos(3*angle+.3)
            for tri in [(p,q,r),(p,r,s)]:
                color = shade((168,162,137), hue + rnd.uniform(-10,10) + 2*k)
                facets.append((sum(pt[1] for pt in tri)/3+elev*k/6, poly(tri,color, '#546963' if mesh else color,.7)))
    art += ''.join(f for _,f in sorted(facets))
    art += poly(rings[-1], '#c3c0a8')
    if outline:
        art += line(rings[0]+rings[0][:1], '#0d736d', 5)
        for x,y in rings[0][::4]:
            art += dot(x,y,5.4,'#e8fff6')+dot(x,y,2.7,'#0d736d')
    return art


PROFILE = [(70,313),(114,304),(154,280),(190,267),(223,243),(264,224),(303,194),(349,171),(381,159),(414,139),(451,131),(477,139),(503,146),(528,167),(550,186),(579,200),(608,232),(637,247),(678,265),(710,275),(744,287)]
BASE = [(70,313),(210,307),(362,302),(526,296),(744,287)]


def section(volume):
    a=ground()
    a+=poly([(0,319)]+BASE+[(800,284),(800,440),(0,440)],'#b6b7a3')
    for n in range(12):
        pts=[(x,325+10*n-.043*x+3*math.sin(x/75+n*.8)) for x in range(-10,840,20)]
        a+=line(pts,'#9b9f8c',1)
    a+=poly(PROFILE+list(reversed(BASE)), '#327e73' if volume else '#c6c4ac')
    a+=line(PROFILE,INK,4)+line(BASE,'#fbfff4',3,'9 6')
    a+=panel(462,86,'Relief du stock')+line([(527,100),(506,117),(476,139)],INK)
    a+=panel(82,385,'Surface de référence')+line([(306,359),(339,331),(380,301)],INK)
    if volume:
        a+=text(407,260,'250 m³',39,'#fff','middle','600')
    return a


def make_stocks():
    for name, outline in [('pile',False),('contour',True)]:
        a=ground()+gravel(394,303,259,87,181,outline)
        if outline:
            a+=line([(581,328),(624,360),(681,360)],INK)+panel(512,398,'Pied du tas')
        save('stock-'+name, 'Tas de granulats' if not outline else 'Contour du pied de tas',a)
    save('stock-base','Coupe du tas et choix de la surface de référence',section(False))
    save('stock-volume','Volume compris entre la base et la surface du tas',section(True))
    a=ground()
    for cx,cy,r,e,tag in [(245,182,117,43,'Tas A · 250 m³'),(589,239,94,34,'Tas B · 180 m³'),(314,350,105,38,'Tas C · 210 m³')]:
        a+=gravel(cx,cy,r,.41*r,e,True)+panel(cx-94,cy+54,tag)
    save('stock-plan','Plan de stocks avec trois emprises et leurs volumes illustratifs',a)
    a=ground()+gravel(260,207,145,45,82,True)+gravel(562,296,145,45,57,True)
    a+=panel(109,86,'Passage A · 250 m³')+panel(461,394,'Passage B · 210 m³')
    a+=line([(339,228),(383,258),(428,271)],'#1d5e59',3,'7 7')+text(551,84,'−40 m³',44,INK,'middle','500')
    save('stock-comparaison','Écart illustré entre deux passages sur un même stock',a)
    save('stock-masse','Masse volumique externe appliquée au modèle',
         ground()+gravel(270,271,168,59,101,True)+panel(159,358,'Volume · 250 m³')+box(521,110,225,172,DARK,5)+text(541,156,'Donnée externe',22,MINT)+text(541,213,'1,6 t/m³',38,'#fff')+text(541,254,'Matériau en stock',20,MINT)+line([(424,218),(500,194)],'#227269',2,'6 7'))
    save('stock-tonnes','Un même volume et deux hypothèses de masse volumique',
         ground()+gravel(203,257,148,52,91,True)+panel(120,329,'250 m³')+box(393,72,365,286,DARK,5)+text(420,122,'Masse volumique',23,MINT)+text(420,175,'1,6 t/m³',28,'#fff')+text(731,175,'400 t',31,'#fff','end','600')+line([(420,210),(731,210)],'#50706c',1)+text(420,268,'1,8 t/m³',28,'#fff')+text(731,268,'450 t',31,'#fff','end','600')+text(420,321,'Tonnages estimés',20,MINT))


def project(x,y,z):
    return (397+.91*x-.77*y, 258+.28*x+.40*y-.82*z)


def face(pts, fill, stroke='#5d7169', width=1.3):
    return poly([project(*p) for p in pts],fill,stroke,width)


def roof_height(y):
    return 78 + (52-abs(y))*.51


def roof_model(mode):
    p=project
    faces=[([(-154,-58,0),(154,-58,0),(154,-58,75),(-154,-58,75)],'#8d9992'),([(-154,58,0),(154,58,0),(154,58,75),(-154,58,75)],'#819087'),([(154,-58,0),(154,58,0),(154,58,75),(154,0,105),(154,-58,75)],'#a5afa4'),([(-158,-62,73),(158,-62,73),(158,0,105),(-158,0,105)],'#d9dbcc'),([(-158,0,105),(158,0,105),(158,62,73),(-158,62,73)],'#bac3b4')]
    art=''
    if mode=='cloud':
        rnd=random.Random(78)
        samples=[]
        for _ in range(6900):
            x,y=rnd.uniform(-154,154),rnd.uniform(-58,58)
            side=rnd.randrange(5)
            if side<3: z=roof_height(y)
            elif side==3: y,z=58,rnd.uniform(1,74)
            else: x,z=154,rnd.uniform(1,76)
            sx,sy=p(x,y,z)
            color=shade((149,210,191) if z>77 else (64,140,151),rnd.uniform(-15,26))
            samples.append((sy,dot(sx,sy,rnd.choice([.7,1,1.3]),color)))
        return ''.join(f for _,f in sorted(samples))
    for f,c in faces:
        art+=face(f, '#264f51' if mode=='mesh' else c, '#527d78' if mode=='mesh' else '#526b63')
    for y in range(-57,60,10):
        pts=[p(x,y,roof_height(y)) for x in [-154,154]]
        art+=line(pts,'#7cafa2' if mode=='mesh' else '#a7b3a5',1)
    for x in range(-150,155,14):
        art+=line([p(x,y,roof_height(y)) for y in [-58,0,58]], '#a4d5c6' if mode=='mesh' else '#84998c',1)
        if mode=='mesh' and x<142:
            for y in range(-57,51,10):
                art+=line([p(x,y,roof_height(y)),p(x+14,y+10,roof_height(y+10))],'#5f8f89',.75)
    for x in [-134,-78,-22,34,90]:
        art+=face([(x,58,64),(x+34,58,64),(x+34,58,35),(x,58,35)],'#43646a')
    art+=face([(154,12,48),(154,45,48),(154,45,0),(154,12,0)],'#627b74')
    return art


def drone(x,y,scale=1):
    """Neutral aerial survey category, never an exact aircraft reference."""
    part=''
    for ax,ay in [(-46,-14),(42,-18),(-39,12),(48,11)]:
        part+=line([(0,0),(ax,ay)],'#293f40',6)
        part+=f'<ellipse cx="{ax}" cy="{ay-3}" rx="16" ry="3" fill="#435658"/>'
    part+=poly([(-18,-6),(0,-14),(18,-4),(14,10),(-13,10)],'#9da9a0',INK,2)+box(-1,8,13,11,INK,2)+dot(7,15,2,MINT)
    return f'<g transform="translate({x} {y}) scale({scale})">{part}</g>'


def top_roof():
    a=box(0,0,800,440,'#bec5b5')
    rnd=random.Random(47)
    for _ in range(340):
        x,y=rnd.uniform(0,800),rnd.uniform(0,440)
        a+=dot(x,y,rnd.uniform(.8,2.8),rnd.choice(['#acb8a8','#d0d5c6','#b0bcab']))
    a+=line([(-50,387),(150,320),(436,348),(861,325)],'#8e998a',45)
    a+=line([(-50,387),(150,320),(436,348),(861,325)],'#a3ada0',32)
    a+=box(148,68,470,205,'#828f85')+box(153,64,465,99,'#d3d5c6')+box(153,163,465,99,'#a4b1a3')
    for x in range(156,615,11):
        a+=line([(x,65),(x,262)],'#829587',.9)
    a+=line([(151,163),(619,163)],'#647b70',4)
    for x in (205,305,405,505):
        a+=box(x,108,28,21,'#8a9b91')+box(x,108,25,17,'#5b7679')
    a+=box(146,267,477,14,'#c7ccb9')
    return a


def mark(x,y):
    return f'<circle cx="{x}" cy="{y}" r="16" stroke="#fff" stroke-width="3" fill="none"/><circle cx="{x}" cy="{y}" r="21" stroke="#165952" stroke-width="2" fill="none"/>'+line([(x-27,y),(x-10,y)],'#173f3b',2)+line([(x+10,y),(x+27,y)],'#173f3b',2)


def make_photo():
    model=ground()+roof_model('texture')
    save('releve-ouvrage','Survol illustré d’un petit bâtiment avec un drone de cartographie',model+drone(355,60,1.22)+line([(351,89),(327,145)],'#58887a',2,'6 7'))
    top=top_roof()
    a=top
    for i,x in enumerate([77,162,247,332,417]):
        a+=f'<rect x="{x}" y="42" width="275" height="245" fill="#9ad7c4" fill-opacity=".09" stroke="#195b54" stroke-width="3" stroke-dasharray="8 5"/>'
    a+=panel(89,373,'Empreintes recouvrantes')
    save('releve-recouvrement','Empreintes des photographies successives sur le toit',a)
    a=box(0,0,800,440,'#c5cabc')
    for i,(x,move) in enumerate([(31,4),(417,-83)]):
        a+=f'<svg x="{x}" y="63" width="351" height="290" viewBox="{185+move} 10 297 244" preserveAspectRatio="xMidYMid slice">'+top+mark(319,115)+'</svg>'
        a+=panel(x+11,96,'Vue A' if not i else 'Vue B')
    a+=text(400,409,'Même lanterneau sur les deux vues',25,INK,'middle')
    save('releve-correspondance','Même lanterneau repéré dans deux photographies décalées',a)
    a=box(0,0,800,440,'#c5cabc')
    markers=[(220,116),(319,115),(420,115),(519,115),(340,163),(380,230)]
    for x,dx in [(25,12),(420,-35)]:
        view=top
        for mx,my in markers:
            view+=dot(mx,my,5.5,'#164e46')+dot(mx,my,2.4,'#e7fff3')
        a+=f'<svg x="{x}" y="64" width="353" height="282" viewBox="{122+dx} 34 435 348" preserveAspectRatio="xMidYMid meet">{view}</svg>'
    for mx,my in markers:
        px=25+(mx-134)*353/435; qx=420+(mx-87)*353/435; py=64+(my-34)*282/348
        a+=line([(px,py),(qx,py)],'#137664',1.8,'6 7')
    a+=text(400,409,'Correspondances entre photographies',25,INK,'middle')
    save('releve-liens','Plusieurs détails identiques reliés entre deux vues',a)
    a=top+panel(36,397,'Orthophoto de principe')+line([(603,385),(735,385)],INK,4)+line([(603,378),(603,391)],INK,3)+line([(735,378),(735,391)],INK,3)+text(670,370,'Échelle illustrative',16,INK,'middle')
    save('releve-ortho','Orthophoto illustrative du bâtiment dans son emprise',a)
    for key,mode,label in [('points','cloud','Nuage de points'),('maillage','mesh','Maillage du toit'),('modele','texture','Modèle texturé')]:
        base=ground(mode!='texture')+roof_model(mode)+panel(39,390,label)
        save('releve-'+key,label+' du même ouvrage',base)


def make_roof():
    top=top_roof()
    a=top+mark(480,217)+panel(505,325,'Zone de détail')+line([(502,227),(552,269),(552,297)],INK,2)
    save('toiture-situation','Vue de situation et zone retenue sur le versant',a)
    a=box(0,0,800,440,'#a08d7e')
    for row in range(-2,10):
        for col in range(-2,13):
            x,y=col*75+(row%2)*37-9*row,row*54
            color=shade((133,103,87),12*math.sin(col*9+row*6))
            a+=poly([(x,y),(x+70,y),(x+62,y+51),(x-9,y+49)],color,'#6d665c',2)
            a+=line([(x+3,y+1),(x+67,y+1)],'#b79c84',2)
    a+=line([(424,175),(407,202),(417,211),(398,239),(392,263)],'#383f38',6)+mark(407,217)+line([(429,221),(524,272),(582,272)],'#e9efe4',2)+panel(528,315,'Détail repéré')
    save('toiture-detail','Détail illustré d’un élément de couverture fissuré',a)
    a=box(0,0,800,440,'#e3e7dd')+poly([(90,112),(650,70),(706,283),(145,330)],'#b9c9b9',INK,3)
    a+=line([(119,221),(682,175)],'#5e7d70',3)+line([(214,105),(247,164),(119,221)],'#739182',2)+line([(619,74),(558,139),(682,175)],'#739182',2)
    a+=mark(502,238)+line([(526,242),(585,325),(650,325)],INK,2)+panel(534,365,'Photo T-03')
    save('toiture-plan','Plan de repérage reliant l’index photo à la zone inspectée',a)


def therm_view(is_solar, thermal):
    a=box(0,0,400,320,'#282850' if thermal else '#b6c1ac')
    if is_solar:
        for i in range(-1,5):
            for j in range(-1,5):
                x,y=12+i*118+j*12,32+j*75-i*11
                tile=[(x,y),(x+97,y-9),(x+111,y+49),(x+12,y+59)]
                hot=i==2 and j==2
                a+=poly(tile,'#ea9753' if thermal and hot else '#5c4f8e' if thermal else '#355661', '#a990af' if thermal else '#a1ada2',2)
                for k in range(1,4):
                    a+=line([(x+k*24,y-k*2.2),(x+12+k*24,y+59-k*2.2)],'#c0a1a1' if thermal else '#839b9e',.9)
                a+=line([(x+6,y+29),(x+102,y+19)],'#c0a1a1' if thermal else '#839b9e',1)
        pos=(305,171)
    else:
        a+=poly([(-23,32),(339,-2),(409,240),(46,298)],'#754d87' if thermal else '#829484',INK,2)
        for i in range(-1,17):
            a+=line([(i*24,-8),(i*24+85,292)],'#956a97' if thermal else '#acb7a7',2)
        a+=poly([(147,66),(219,60),(236,121),(163,128)],'#f5a454' if thermal else '#4c777a','#edd89b' if thermal else '#5e756e',4)
        pos=(204,102)
    return a+mark(*pos)


def make_thermo():
    for name,solar in [('toiture',False),('panneaux',True)]:
        a=box(0,0,800,440,MILK)
        for x,thermal in [(0,False),(404,True)]:
            a+=f'<svg x="{x}" y="26" width="396" height="320" viewBox="0 0 400 320">{therm_view(solar,thermal)}</svg>'
        a+=panel(19,72,'Visible')+panel(424,72,'Infrarouge')
        a+=text(23,387,'Écart apparent',21)
        cols=['#282850','#4a467b','#754d87','#a75f84','#d3776c','#ea9753','#efd484']
        for i,c in enumerate(cols): a+=box(226+i*56,368,56,19,c)
        a+=text(226,415,'Plus froid',18)+text(618,415,'Plus chaud',18,INK,'end')
        save('thermo-'+name,'Même cadrage visible et thermique avec un repère commun et échelle qualitative',a)


def chantier_top(stage):
    a=top_roof()
    # Use a distinct adjacent pad at both dates; same view and scale.
    a+=box(177,75,404,176,'#acaa92')+box(208,93,339,139,'#b9b69f')
    for i in range(5): a+=line([(225+i*69,102),(225+i*69,221)],'#809383',3)
    for j in range(3): a+=line([(211,110+j*50),(540,110+j*50)],'#809383',3)
    if stage: a+=box(206,92,139,145,'#d7dcce')+box(345,92,196,70,'#c6cdbc')+line([(210,161),(542,161)],'#8e9f91',2)
    return a


def make_site():
    a=box(0,0,800,440,'#d3d9cf')
    for x,s,lb in [(15,False,'Mars'),(409,True,'Avril')]:
        a+=f'<svg x="{x}" y="72" width="376" height="261" viewBox="60 15 660 370" preserveAspectRatio="xMidYMid slice">{chantier_top(s)}</svg>'+panel(x+12,114,lb)
    a+=text(401,393,'Même axe et même emprise',26,INK,'middle')
    save('chantier-dates','Même emprise d’un chantier à deux dates illustratives',a)
    a=chantier_top(True)+poly([(204,90),(546,90),(546,165),(346,165),(346,237),(204,237)],'none','#175f50',5)+panel(414,381,'Zone mise à jour')+line([(464,351),(434,268),(347,231)],'#175f50',3)
    save('chantier-ortho','Orthophoto d’avancement avec l’emprise mise à jour',a)
    a=box(0,0,800,440,'#d5e3dd')+poly([(0,242),(104,198),(199,221),(302,196),(434,218),(531,189),(679,215),(800,186),(800,440),(0,440)],'#84998a')
    a+=poly([(0,272),(196,249),(314,265),(553,239),(800,249),(800,440),(0,440)],'#b6b49a')
    for x,y,s in [(23,244,1),(182,236,.7),(331,248,1.4),(654,223,.85)]:
        a+=f'<g transform="translate({x} {y}) scale({s})">'+box(0,-48,105,53,'#bcc7b8')+poly([(-8,-47),(39,-72),(115,-52),(105,-47)],'#708b7d')+box(15,-28,20,19,'#526e6b')+box(49,-28,23,19,'#526e6b')+'</g>'
    a+=line([(622,229),(623,83),(544,92),(681,83)],INK,5)+line([(544,92),(622,63),(681,83)],INK,2)+line([(568,90),(568,136)],INK,2)
    a+=line([(0,361),(151,336),(310,325),(504,333),(657,353),(800,362)],'#647b70',3,'9 6')+panel(38,399,'Extrait du panorama 360°')
    save('chantier-panorama','Extrait illustré du panorama depuis le point de suivi',a)
    a=ground()+poly([(215,291),(445,256),(578,290),(344,337)],'#73877d')
    a+=poly([(244,223),(422,200),(499,220),(320,248)],'#c4cfc5',INK,3)+poly([(244,223),(320,248),(320,307),(244,282)],'#8f9e94',INK,3)+poly([(320,248),(499,220),(499,278),(320,307)],'#a4b4aa',INK,3)+drone(386,108,1.40)
    a+=line([(387,144),(388,193)],'#287769',3,'7 6')+panel(397,375,'Station en perspective')
    save('chantier-station','Configuration future sur étude : station et drone de catégorie illustrés',a)


def landscape(reveal=False):
    a=box(0,0,800,440,'url(#sky)')
    a+='<defs><linearGradient id="sky" x2="0" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#92b4b1"/><stop offset="1" stop-color="#efd6ae"/></linearGradient><linearGradient id="water" x2="0" y2="1"><stop stop-color="#9ebdb7"/><stop offset="1" stop-color="#417b7a"/></linearGradient></defs>'
    a+=poly([(0,166),(62,159),(112,153),(170,159),(239,134),(297,146),(369,131),(412,142),(451,134),(492,141),(547,118),(590,127),(643,113),(694,125),(748,107),(800,115),(800,220),(0,220)],'#94a99b')
    a+=poly([(0,184),(89,168),(158,178),(235,158),(307,170),(368,154),(454,167),(513,146),(584,151),(638,133),(705,141),(756,123),(800,127),(800,220),(0,220)],'#809f94')
    a+=poly([(0,183),(800,167),(800,440),(0,440)],'url(#water)')
    rnd=random.Random(921)
    for _ in range(250):
        x,y=rnd.uniform(0,800),rnd.uniform(183,440)
        a+=line([(x,y),(x+rnd.uniform(2,17),y)],rnd.choice(['#a1c1b6','#81aaa5','#87b1ae']),.9)
    coast=[(0,145),(45,153),(81,165),(140,159),(188,165),(210,178),(261,181),(277,194),(313,201),(363,199),(403,214),(428,221),(449,219),(464,234),(504,234),(533,250),(552,255),(563,272),(595,278),(609,285),(612,300),(633,308),(658,317),(691,337),(728,345),(756,370),(791,387),(800,392)]
    deep=[(x,y+int(9+51*x/800+8*math.sin(x/90))) for x,y in coast]
    a+=poly(coast+deep[::-1],'#c4bca3')
    for i,((x,y),(nx,ny)) in enumerate(zip(coast,coast[1:])):
        a+=poly([(x,y),(nx,ny),deep[i+1],deep[i]],shade((179,169,143),18*math.sin(i*3+.4)))
    a+=poly([(0,74),(57,104),(130,97),(193,125),(237,131),(302,148),(344,151),(411,172),(489,189),(538,219),(595,237),(682,262),(724,285),(800,312)]+coast[::-1],'#869475')
    a+=poly([(0,83),(70,119),(131,107),(198,132),(245,138),(307,153),(346,154),(414,175),(498,196),(546,222),(601,241),(699,268),(746,294),(800,317)]+[(x,y-6) for x,y in coast[::-1]],'#9ba381')
    a+=line(deep,'#c3d5c7',3)
    for _ in range(370):
        x=rnd.uniform(0,800)
        j=next((k for k,p in enumerate(coast[1:]) if p[0]>=x),len(coast)-2)
        x1,y1=coast[j]; x2,y2=coast[j+1]
        y=y1+(y2-y1)*(x-x1)/(x2-x1)
        yy=y-rnd.uniform(7,28)
        a+=line([(x,yy),(x+rnd.uniform(1,6),yy-.9)],rnd.choice(['#70856e','#a6ac8a']),1)
    if reveal:
        a+=poly([(0,22),(46,33),(113,76),(164,80),(193,105),(231,111),(247,142),(274,144),(301,198),(345,218),(367,270),(411,295),(429,354),(497,396),(511,440),(0,440)],'#3c5750')
        a+=poly([(0,16),(50,40),(111,64),(168,78),(198,102),(239,107),(252,138),(280,144),(315,194),(351,215),(369,263),(416,290),(431,340),(497,394),(510,415),(478,388),(415,364),(387,312),(349,282),(319,233),(282,213),(243,163),(206,152),(162,112),(99,94),(52,59),(0,49)],'#697b69')
    return a


def cyclist_scene():
    a=box(0,0,800,440,'#a8aa8a')
    rnd=random.Random(75)
    for i in range(-4,18):
        pts=[(x,28*i+16*math.cos(x/103+i*.32)+.043*x) for x in range(-20,840,16)]
        a+=line(pts,'#919d7c',2)
    for _ in range(450):
        x,y=rnd.uniform(0,800),rnd.uniform(0,440); s=rnd.uniform(1.2,4.6)
        a+=dot(x,y,s,rnd.choice(['#8b967d','#b2b293','#a2a888']))
    road=[(x,259+44*math.sin(x/116)-.17*x) for x in range(-12,825,8)]
    a+=line(road,'#838d77',43)+line(road,'#cfc4a5',35)+line(road,'#d7cbb0',21)
    for x,y in [(100,87),(134,101),(179,59),(470,319),(522,306),(548,276),(638,369),(726,94)]:
        for i in range(16):
            tx,ty=x+rnd.uniform(-36,36),y+rnd.uniform(-25,25); r=rnd.uniform(8,19)
            a+=dot(tx+5,ty+5,r,'#75826c')+dot(tx,ty,r,shade((101,128,100),rnd.uniform(-8,14)))
    x=447; y=259+44*math.sin(x/116)-.17*x
    a+=line([(x-12,y+5),(x+14,y-6)],INK,4)+dot(x-7,y+3,4,INK)+dot(x+10,y-4,4,INK)+line([(x-4,y),(x+4,y-4)],'#de7946',8)+dot(x+5,y-6,3,'#e1ddc2')
    return a


def make_film():
    save('cinema-paysage','Cadre de paysage, falaises et succession de caps, storyboard illustré',landscape())
    save('cinema-suivi','Cadre de suivi d’un cycliste sur un chemin, storyboard illustré',cyclist_scene())
    save('cinema-revelation','Premier plan rocheux découvrant les caps au large, storyboard au format scope',landscape(True)+box(0,0,800,51,'#101d1c')+box(0,389,800,51,'#101d1c'))


if __name__ == '__main__':
    make_stocks()
    make_photo()
    make_roof()
    make_thermo()
    make_site()
    make_film()
