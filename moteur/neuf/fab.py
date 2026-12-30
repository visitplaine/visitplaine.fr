# -*- coding: utf-8 -*-
# Accueil Visiter, en-tête et pied de tout le site. Appelé par moteur/fabrique.py
import os,re,json,html,sys
import site;sys.path.append(site.getusersitepackages())
from PIL import Image
ICI=os.path.dirname(os.path.abspath(__file__));SITE=ICI+'/../../';M='/medias/'
B='/fr/';OT='https://www.plainedelain-tourisme.com/evenements/'
C=json.load(open(ICI+'/carte.json'))
D0=json.load(open(ICI+'/donnees.json'))
e=lambda s:html.escape(s,quote=True)
# les photos neuves (CC0) sont dans img/, les autres dans le site
dossier=lambda n:(SITE+'medias/',M)
def im(n,alt='',sz='100vw',l=True,c=''):
  s=[];
  for z in(800,1280,1920):
    f=f'{dossier(n)[0]}{n}-{z}.webp'
    if os.path.exists(f):w,h=Image.open(f).size;s.append((z,w,h))
  z,w,h=s[-1];m=dossier(n)[1]
  return f'<img src="{m}{n}-{s[0][0]}.webp" srcset="{", ".join(f"{m}{n}-{a}.webp {b}w" for a,b,_ in s)}" sizes="{sz}" width="{w}" height="{h}" alt="{e(alt)}"{" loading=lazy" if l else " fetchpriority=high"}{c}>'
OIS='<svg class="ois" viewBox="4 34 214 122" aria-hidden="true"><path d="M30 38C80 36 118 58 134 93C150 82 168 80 184 84L216 91C176 92 152 104 132 124C102 153 56 161 6 147C52 147 88 134 112 111C100 79 72 53 30 38Z"/></svg>'
LOUPE='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>'
COEUR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5C5 15.3 3 12 3 8.6 3 5.9 5 4 7.4 4 9.300 4 11 5 12 6.900 13 5 14.700 4 16.600 4 19 4 21 5.900 21 8.600 21 12 19 15.300 12 20.500Z"/></svg>'
FL='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12H19M13 6L19 12L13 18"/></svg>'
# ---- les lieux : photo, phrase, faits (fiches du site)
LI=[('perouges','Pérouges','perouges-lierre','Une cité du Moyen Âge restée debout. On y marche sur les galets, on repart avec une part de galette au sucre.','Accès libre'),
('ambronay','Ambronay','cloitre','Une abbaye fondée vers l’an 800, et son cloître gothique. En septembre, un festival de musique baroque la remplit.','Cloître gratuit'),
('allymes','Les Allymes','neige','Une forteresse du XIVe siècle au-dessus d’Ambérieu. Les dix dernières minutes se font à pied.','7 €, sur place'),
('albarine','L’Albarine','charabotte','Une rivière à remonter par la vallée, jusqu’à la cascade de la Charabotte et ses 115 mètres.','Accès libre'),
('confluence','La confluence','clocher','Là où l’Ain rejoint le Rhône, à Saint-Maurice-de-Gourdans. Deux sentiers, et une église peinte au village.','Accès libre'),
('chazey','Chazey-sur-Ain','chazey-chateau','Six hectares de parc autour d’un château, au bord de l’Ain. Le parc est ouvert, le château était en travaux en 2026.','Parc libre'),
('bugey','Le Bugey','vignes','Des vignes en coteau, des chemins, et le cerdon, un rosé à bulles.',''),
('dombes','La Dombes','etangd','Un millier d’étangs, juste à côté. À 35 minutes de Lyon en train, gare de Villars.','Accès libre')]
hm=lambda m:f'{m} min' if m<60 else f'{m//60} h {m%60:02d}'
L={k:dict(n=n,ph=ph,p=p,e=x,r=[hm(v) for v in D0['l'][k]['r']],xy=C['pts'][k],u=B+k+'/') for k,n,ph,p,x in LI}
vign=''.join(f'<button role="tab" data-k="{k}" id="v-{k}" aria-controls="fiche" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}>{im(l["ph"],"","140px")}<span>{l["n"]}</span></button>' for i,(k,l) in enumerate(L.items()))
plat=''.join(f'<path d="{d}"/>' for _,d,_ in C['com'])
# place du nom autour du point : g = à gauche
POS={'ambronay':'g','perouges':'g','albarine':'b','chazey':'b'}
pins=''.join(f'<button class="pin {POS.get(k,"d")}" data-k="{k}" style="left:{(l["xy"][0]*10-262)/6.96:.2f}%;top:{(l["xy"][1]*5.4167-92)/4.2:.2f}%"><i></i><span>{l["n"]}</span></button>' for k,l in L.items())
V=C['villes']
def france(c):
  t=lambda k,n,dx,dy,a='end':f'<circle class="v" cx="{V[k][0]}" cy="{V[k][1]}" r="1.6"/><text x="{V[k][0]+dx}" y="{V[k][1]+dy}" text-anchor="{a}">{n}</text>'
  return f'<svg class="{c}" viewBox="0 0 150 124" role="img" aria-label="La Plaine de l’Ain sur la carte de France, à l’est, entre Lyon et Genève"><path d="{C["france"]}"/>{t("paris","Paris",-4,3)}{t("lyon","Lyon",-4,4)}{t("geneve","Genève",7,-2,"start")}<circle class="nous" cx="{V["nous"][0]}" cy="{V["nous"][1]}" r="4.200"/></svg>'
vfr=lambda s,l:s.replace('Genève<',('Genève','Geneva','日内瓦')[l]+'<').replace('La Plaine de l’Ain sur la carte de France, à l’est, entre Lyon et Genève',('La Plaine de l’Ain sur la carte de France, à l’est, entre Lyon et Genève','The Plaine de l’Ain on a map of France, between Lyon and Geneva','安省平原在法国地图上的位置，里昂与日内瓦之间')[l])
# ---- le haut de page : cinq vues, une phrase chacune
HAUT=(('drone','Pérouges','Une cité médiévale à 32 minutes de Lyon en train.','perouges','50% 40%'),('cloitre','Ambronay','Un cloître gothique dans une abbaye de l’an 800.','ambronay','50% 60%'),('charabotte','L’Albarine','Une vallée à remonter jusqu’en haut de la cascade.','albarine','50% 60%'),('neige','Les Allymes','Une forteresse du XIVe siècle, l’hiver aussi.','allymes','50% 50%'),('choeur','Saint-Maurice','Une église peinte, là où l’Ain rejoint le Rhône.','confluence','50% 40%'))
vues=''.join(f'<div class="vue{" on" if i==0 else ""}" style="--o:{o}">{im(p,"","max(100vw,140vh)",i>0)}</div>' for i,(p,_,_,_,o) in enumerate(HAUT))
onglets=''.join(f'<button data-i="{i}" aria-pressed="{"true" if i==0 else "false"}"><i></i>{n}</button>' for i,(_,n,_,_,_) in enumerate(HAUT))
# ---- menu : rubriques, liens, deux images légendées
OF='https://visitplaine.fr/fr/'
MENU=(('Où aller','ou',[(l['n'],l['u']) for l in L.values()],(('ruelle','Pérouges, rue du Prince',L['perouges']['u']),('galerie','Ambronay, l’étage du cloître',L['ambronay']['u']))),
('Que faire','faire',[('Vieilles pierres','#faire:p'),('Au bord de l’eau','#faire:e'),('Marcher, pédaler','#faire:m'),('À goûter','#faire:g'),('Réserver une visite','#reserver'),('Itinéraires d’un à trois jours',B+'itineraires/'),('Douze siècles d’histoire',B+'histoire/')],(('tarte','La galette de Pérouges','#faire:g'),('albarine','L’Albarine à Saint-Rambert',L['albarine']['u']))),
('Agenda','agenda',[('Cette semaine','#agenda:s'),('En janvier et après','#agenda:p'),('Gratuit','#agenda:0'),('Avec les enfants','#agenda:f'),('Les marchés',B+'vivre-ici/marches/'),('Tout l’agenda',B+'agenda/')],(('archives','Escape game à l’abbaye',OT+'escape-game-a-labbaye-dambronay/'),('rambert','Le marché du vendredi, Saint-Rambert','#agenda:s'))),
('Préparer sa venue','preparer',[('En train','#preparer:train'),('En avion','#preparer:avion'),('En voiture','#preparer:route'),('Porte à porte, avec les prix',B+'venir/'),('Vos papiers','#preparer:papiers'),('La météo','#preparer:meteo'),('Questions fréquentes','#questions')],(('colline','Pérouges vue des champs','#preparer:route'),('route2','La route du Bugey','#preparer:route'))))
lien=lambda n,u,c='':f'<a href="{u.split(":")[0] if u[0]=="#" else u}"{" data-va="+u.split(":")[1] if u[0]=="#" and ":" in u else ""}{c}>{n}</a>'
def panneau(n,k,ls,ph):
  return f'<div class="pan" id="m-{k}" hidden><div class="dans"><div class="lg"><p>{n}</p><ul>{"".join("<li>"+lien(a,u)+"</li>" for a,u in ls)}</ul></div>{"".join(f"""<a class="mi" href="{u.split(":")[0] if u[0]=="#" else u}"{" data-va="+u.split(":")[1] if u[0]=="#" and ":" in u else ""}>{im(p,"","300px")}<span>{t}</span></a>""" for p,t,u in ph)}</div></div>'
MON=(('Visiter','/fr/'),('Vivre ici','/fr/vivre-ici/'),('Business','/fr/business/'))
MONS=(MON,(('Visit','/en/'),('Business','/en/business/'),('Film shoots','/en/film-shoots/')),(('旅游','/zh/'),('商务','/zh/business/'),('影视拍摄','/zh/film-shoots/')))
# ---- les mots de l'en-tête et du pied, en trois langues
TX=(dict(ch='Chercher',q='Que cherchez-vous ?',m='Menu',a='Visit Plaine, accueil',p='Les trois parties du site',i='La Plaine de l’Ain, en France, entre Lyon et Genève.',s='Aller au contenu'),
dict(ch='Search',q='What are you looking for?',m='Menu',a='Visit Plaine, home',p='The three parts of the site',i='The Plaine de l’Ain, in France, between Lyon and Geneva.',s='Skip to content'),
dict(ch='搜索',q='您在找什么？',m='菜单',a='Visit Plaine 首页',p='网站三大板块',i='法国安省平原，位于里昂与日内瓦之间。',s='跳到正文'))
mondes=lambda c,i=0,ici=True,l=0:f'<nav class="{c}" aria-label="{TX[l]["p"]}">'+''.join(f'<a href="{u}"{(" aria-current=page" if ici else " aria-current=true") if j==i else ""}>{n}</a>' for j,(n,u) in enumerate(MONS[l]))+'</nav>'
def langues(l,alt):
  return '<div class="lang">'+''.join(f'<a href="{u}" lang="{a}" hreflang="{a}"{" aria-current=true" if j==l else ""}>{n}</a>' for j,(a,n,u) in enumerate(zip(('fr','en','zh'),('FR','EN','中文'),alt)))+'</div>'
# l : langue ; i : Visiter, Vivre ici ou Business ; base : adresse de l'accueil quand on est sur une page intérieure
def tete(l,i,MENU,bt,ex,alt,base=''):
  t=TX[l];X=langues(l,alt)
  h=f"""<header class="tete" id="tete"><div class="fine">{mondes("mondes",i,not base,l)}{X}</div>
<div class="barre"><a class="logo" href="/{("fr","en","zh")[l]}/" aria-label="{t["a"]}">{OIS}<span>Visit Plaine</span></a>
<nav class="rub" aria-label="{t["m"]}">{"".join(f'<button aria-expanded="false" aria-controls="m-{k}">{n}</button>' for n,k,_,_ in MENU)}</nav>
<button class="loupe" aria-label="{t["ch"]}" aria-expanded="false" aria-controls="cherche">{LOUPE}</button><a class="bt" href="{bt[1]}">{bt[0]}</a><button class="burger" aria-label="{t["m"]}" aria-expanded="false" aria-controls="tiroir"><i></i><i></i></button></div>
{"".join(panneau(*m) for m in MENU)}
<div class="pan" id="cherche" hidden><div class="dans ch"><label for="mot">{t["q"]}</label><input id="mot" type="search" autocomplete="off" placeholder="{ex}"><ul id="trouve" aria-live="polite"></ul></div></div>
<div class="pan" id="tiroir" hidden><div class="dans ti">{"".join(f"<details><summary>{n}</summary><ul>"+"".join("<li>"+lien(a,u)+"</li>" for a,u in ls)+f"</ul></details>" for n,k,ls,_ in MENU)}{X}</div></div></header>"""
  if base:h=re.sub(r'href="#([\w-]+)"(?: data-va=([\w-]+))?',lambda m:f'href="{base}#{m.group(1)}{":"+m.group(2) if m.group(2) else ""}"',h)
  return h
opt=lambda Q:''.join(f'<option value="{a}"{" selected" if s else ""}>{b}</option>' for a,b,s in Q)
haut=f'''<section class="haut" id="haut"><div class="vues">{vues}</div>
<div class="mot"><p class="pays"><span class="dra" role="img" aria-label="Drapeau français"></span>France, entre Lyon et Genève</p><h1>La Plaine de l’Ain</h1><p class="ph" aria-live="off">{HAUT[0][2]}</p><a class="bt b2" id="dec" href="{L["perouges"]["u"]}">Découvrir Pérouges</a><p class="auj"><b>Aujourd’hui</b><span>Pérouges est ouverte</span><span id="at" hidden></span><span id="am" hidden></span></p></div>
{france("fr")}
<div class="ong"><div role="group" aria-label="Changer de vue">{onglets}</div><button class="pause" aria-label="Arrêter le défilement" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="p" d="M8 5V19M16 5V19"/><path class="l" d="M8 5L19 12L8 19Z"/></svg></button></div></section>
<section class="sejour" id="sejour"><form class="bloc" aria-label="Préparer ma visite"><label>Je pars de<select id="de">{opt((("lyo","Lyon",1),("gve","Genève",0)))}</select></label><label>En<select id="pa">{opt((("t","train",1),("v","voiture",0)))}</select></label><label>Le<input id="le" type="date"></label><label>Pour<select id="du">{opt(((0,"une demi-journée",0),(1,"une journée",1),(2,"deux jours",0),(3,"trois jours",0)))}</select></label><label>À<select id="nb">{opt([(n,f"{n} adulte"+("s" if n>1 else ""),n==2) for n in range(1,9)])}</select></label><button class="bt">Voir mon programme</button></form>
<div class="prog"><div class="etapes"><h2 id="pt"></h2><p class="cj" id="cj"></p><div class="jours" aria-live="polite"></div></div><aside class="billet" aria-live="polite"></aside></div></section>'''
ou=f'''<section class="sec" id="ou"><div class="tt"><h2>Où aller</h2><p>Huit lieux, entre une demi-heure et une heure de Lyon en voiture.</p></div><div class="vign" role="tablist" aria-label="Les lieux">{vign}</div>
<div class="ou2"><article class="fiche" id="fiche" role="tabpanel" aria-live="polite"></article><div class="carte"><svg viewBox="262 92 696 420" role="img" aria-label="Carte de la Plaine de l’Ain et de ses 53 communes">{plat}</svg>{pins}<p>Les 53 communes de la Plaine de l’Ain. Touchez un nom.</p></div></div></section>'''
# ---- agenda : photo quand on en a une vraie du lieu, sinon la date sur fond vert
EVP={'Escape game à l’abbaye':'archives','Pourquoi des châteaux forts ?':''}
EV=[dict(a=x[0],b=x[1],t=x[2],c=x[3],d=x[4],px=x[5],u=x[6],g=x[7],ph=EVP.get(x[2],''),o={'Escape game à l’abbaye':1,'Crèches des cinq continents':2,'Expo de Noël à la poterie':4}.get(x[2],5)) for x in D0['ev']]
EV+=[dict(a='2026-12-29',b='2027-12-31',t='La visite audio de Pérouges',c='Pérouges',d='Visite audio, quand vous voulez',px='Gratuit',u=OT+'visite-audio-guidee-perouges-entrez-dans-la-ronde/',g='f0',ph='tilleul',tj=1,o=3),
dict(a='',b='',t='Le marché du vendredi',c='Saint-Rambert-en-Bugey',d='De 15 h 30 à 18 h 30, place des Écoles',px='',u=B+'vivre-ici/marches/',g='0',ph='rambert',js=5),
dict(a='',b='',t='Le marché du samedi',c='Ambérieu-en-Bugey',d='De 7 h à 12 h 30, place du Champ-de-Mars',px='',u=B+'vivre-ici/marches/',g='0',ph='',js=6),
dict(a='2026-12-29',b='2027-12-31',t='La ferme de Bozzi',c='Ambronay',d='Le mercredi et deux week-ends par mois, sur réservation',px='7 €',u=OT+'visite-libre-et-ateliers-a-la-ferme-de-bozzi/',g='f',ph='')]
agenda='''<section class="sec" id="agenda"><div class="tt"><h2>En ce moment</h2><div class="fil" role="group" aria-label="Trier l’agenda"><button data-v="s" aria-pressed="true">Cette semaine</button><button data-v="p" aria-pressed="false">Plus tard</button><button data-v="d" aria-pressed="false">Pendant mon séjour</button><button data-v="0" aria-pressed="false">Gratuit</button><button data-v="f" aria-pressed="false">Avec les enfants</button></div><div class="fle"><button aria-label="Précédent">'''+FL+'''</button><button aria-label="Suivant">'''+FL+'''</button></div></div><div class="rail" tabindex="0" role="group" aria-label="Événements"></div></section>'''
# ---- que faire : quatre envies, quatre photos de tailles différentes
FA=(('p','Vieilles pierres',(('ruelle','Se perdre dans les rues de Pérouges','Accès libre',L['perouges']['u']),('cloitre2','S’asseoir dans le cloître d’Ambronay','Gratuit',L['ambronay']['u']),('cour','Monter à la forteresse des Allymes','7 €',L['allymes']['u']),('fresque','Voir l’église peinte de Saint-Maurice-de-Gourdans','De 7 h à 19 h',OT+'visite-audio-flash-saint-maurice-lhistoire-dune-eglise-merveilleuse/'))),
('e','Au bord de l’eau',(('albarine','Longer l’Albarine à Saint-Rambert','Accès libre',L['albarine']['u']),('ciel-conf','Voir l’Ain rejoindre le Rhône','Deux sentiers',L['confluence']['u']),('lagnieu-parc','Souffler au bord d’un étang','À Lagnieu',L['bugey']['u']),('brume','Voir la brume se lever à Tenay','Dans la vallée de l’Albarine',L['albarine']['u']))),
('m','Marcher, pédaler',(('passerelle','Suivre la vallée de l’Albarine à pied','Accès libre',L['albarine']['u']),('colline','Regarder Pérouges depuis les champs','Côté sud',L['perouges']['u']),('tour','Finir à pied jusqu’aux Allymes','10 min de sentier',L['allymes']['u']),('croix','Pédaler sur une ancienne voie ferrée','De Villebois à Lagnieu','https://www.af3v.org/-Fiche-VVV-.html?voie=476'))),
('g','À goûter',(('galette','La galette de Pérouges, au sucre et au beurre','À Pérouges',L['perouges']['u']),('rambert','Le marché du vendredi','Saint-Rambert, 15 h 30',B+'vivre-ici/marches/'),('tarte','Une part, à emporter dans la rue','À Pérouges',L['perouges']['u']),('cerdon','Le cerdon, rosé à bulles du Bugey','Avec modération',L['bugey']['u']))))
mos=lambda Q:''.join(f'<a class="c{i}" href="{u}">{im(p,t,"(max-width:760px) 90vw, 50vw")}<span class="enc"><b>{t}</b><small>{s}</small></span></a>' for i,(p,t,s,u) in enumerate(Q))
faire=f'''<section class="sec" id="faire"><div class="tt"><h2>Que faire</h2><div class="fil" role="tablist" aria-label="Vos envies">{"".join(f'<button role="tab" id="t-{k}" aria-controls="f-{k}" aria-selected="{"true" if i==0 else "false"}" data-v="{k}">{n}</button>' for i,(k,n,_) in enumerate(FA))}</div></div>{"".join(f'<div class="mos" id="f-{k}" role="tabpanel" aria-labelledby="t-{k}"{"" if i==0 else " hidden"}>{mos(Q)}</div>' for i,(k,_,Q) in enumerate(FA))}</section>'''
bande=f'''<section class="bande"><div class="dit"><p>On vient pour Pérouges.</p><p>On reste pour la rivière,</p><p>le cloître et la galette.</p></div><figure>{im("toits","Les toits de Pérouges vus du ciel")}</figure></section>'''
BIL=(('venelle','Pérouges avec un guide','Une heure sur les galets, d’avril à octobre.','Dès avril','Voir les dates','https://www.plainedelain-tourisme.com/boutique-en-ligne-billetterie/'),
('archives2','Escape game à l’abbaye d’Ambronay','De 4 à 8 joueurs, jusqu’au 18 mars.','92 à 136 €','Réserver',OT+'escape-game-a-labbaye-dambronay/'),
('puits','Le château des Allymes','Le billet se prend sur place.','7 €','Voir les horaires','https://allymes.net/'),
('porte','Six visites à écouter','Sur votre téléphone, quand vous voulez.','Gratuit','Écouter',OT+'visite-audio-guidee-perouges-entrez-dans-la-ronde/'))
reserver=f'''<section class="sec" id="reserver"><div class="tt"><h2>Réserver une visite</h2><p>Vous réservez directement chez l’organisateur.</p></div><div class="bil">{"".join(f'<a href="{u}" target="_blank" rel="noopener">{im(p,a,"(max-width:760px) 40vw, 25vw")}<h3>{a}</h3><p>{b}</p><div><b>{x}</b><span class="bt">{d}</span></div></a>' for p,a,b,x,d,u in BIL)}</div></section>'''
# ---- préparer : règles d'entrée = règlement (UE) 2018/1806, annexes I et II
UE='Allemagne,Autriche,Belgique,Bulgarie,Chypre,Croatie,Danemark,Espagne,Estonie,Finlande,Grèce,Hongrie,Irlande,Islande,Italie,Lettonie,Liechtenstein,Lituanie,Luxembourg,Malte,Norvège,Pays-Bas,Pologne,Portugal,Roumanie,Slovaquie,Slovénie,Suède,Suisse,Tchéquie'.split(',')
EX='Argentine,Australie,Brésil,Canada,Chili,Colombie,Corée du Sud,Émirats arabes unis,États-Unis,Hong Kong,Israël,Japon,Macao,Malaisie,Maurice,Mexique,Nouvelle-Zélande,Pérou,Royaume-Uni,Singapour,Taïwan,Uruguay'.split(',')
VI='Afrique du Sud,Algérie,Arabie saoudite,Bénin,Cameroun,Chine,Côte d’Ivoire,Égypte,Inde,Indonésie,Jordanie,Kenya,Liban,Madagascar,Mali,Maroc,Nigeria,Pakistan,Philippines,Qatar,Russie,Rwanda,Sénégal,Thaïlande,Togo,Tunisie,Turquie,Viêt Nam'.split(',')
import unicodedata
cle=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
PAY=sorted([(p,'u') for p in UE]+[(p,'x') for p in EX]+[(p,'v') for p in VI],key=lambda x:cle(x[0]))
PR=(('train','En train','colline','<h3>32 minutes depuis Lyon Part-Dieu</h3><p>On descend à Meximieux-Pérouges. La cité est à 20 minutes à pied de la gare. De Genève, on change à Ambérieu.</p><ul class="dep" id="dep"></ul><p><a class="bt" href="https://www.ter.sncf.com/auvergne-rhone-alpes/trajet-lyon-meximieux-perouges" target="_blank" rel="noopener">Acheter un billet de train</a></p>'),
('avion','En avion','','<h3>Deux aéroports, Lyon et Genève</h3><p>Lyon-Saint-Exupéry est tout proche. Genève est à environ une heure et demie de route.</p><div class="vol"><label>Je décolle de<input id="vde" value="Londres"></label><label>Vers<select id="va"><option value="Lyon">Lyon</option><option value="Geneva">Genève</option></select></label><label>Le<input id="vle" type="date"></label><a class="bt" id="vol" target="_blank" rel="noopener" href="#">Voir les vols</a></div>'),
('route','En voiture','','<h3>Les temps de route</h3><p>Calculés sans trafic.</p><table><thead><tr><th>Lieu</th><th>De Lyon</th><th>De Genève</th></tr></thead><tbody>'+''.join(f'<tr><td>{l["n"]}</td><td>{l["r"][0]}</td><td>{l["r"][1]}</td></tr>' for l in L.values())+'</tbody></table>'),
('papiers','Vos papiers','','<h3>Que faut-il pour entrer en France ?</h3><div class="pap"><label>J’ai un passeport de ce pays<select id="pays"><option value="">Choisir un pays</option><option value="f">France</option>'+''.join(f'<option value="{c}">{p}</option>' for p,c in PAY)+'<option value="a">Un autre pays</option></select></label><div id="regle" aria-live="polite"></div></div>'),
('meteo','La météo','','<h3>À Pérouges, les prochains jours</h3><div id="met"><p>Lecture de la météo.</p></div>'))
preparer=f'''<section class="sec" id="preparer"><div class="tt"><h2>Préparer sa venue</h2></div><div class="prep"><div class="lst" role="tablist" aria-label="Préparer sa venue" aria-orientation="vertical">{"".join(f'<button role="tab" id="o-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}" data-v="{k}">{n}</button>' for i,(k,n,_,_) in enumerate(PR))}</div><div class="cont">{"".join(f'<div role="tabpanel" id="p-{k}" aria-labelledby="o-{k}"{"" if i==0 else " hidden"}>{h}</div>' for i,(k,_,_,h) in enumerate(PR))}</div><figure>{im("colline","Pérouges vue des champs","30vw")}</figure></div></section>'''
FAQ=(('Où est la Plaine de l’Ain ?','Dans l’est de la France, en Auvergne-Rhône-Alpes, entre Lyon et Genève. Ce sont 53 communes, de la plaine aux premières montagnes du Bugey.'),
('Peut-on venir sans voiture ?','À Pérouges, oui : 32 minutes de train depuis Lyon, puis 20 minutes à pied. Pour aller d’un lieu à l’autre, la voiture est plus simple. Il existe aussi un minibus sur réservation, Touquan, à 2,50 € le trajet.'),
('Faut-il payer pour entrer à Pérouges ?','Non. On entre dans la cité librement, tous les jours.'),
('Combien de temps faut-il prévoir ?','Une demi-journée pour Pérouges. Deux jours pour ajouter Ambronay, les Allymes et la vallée de l’Albarine.'),
('Quelle est la meilleure saison ?','D’avril à octobre pour les visites avec un guide, à Pérouges. En septembre pour le festival de musique baroque d’Ambronay. L’hiver, les rues sont calmes.'),
('Que goûter absolument ?','La galette de Pérouges, une pâte levée étalée très fine, du beurre et du sucre, encore tiède. Et le cerdon, un rosé à bulles du Bugey.'))
faq=f'''<section class="sec" id="questions"><div class="tt"><h2>Questions fréquentes</h2></div><div class="faq">{"".join(f"<details{' open' if i==0 else ''}><summary>{q}</summary><p>{r}</p></details>" for i,(q,r) in enumerate(FAQ))}</div></section>'''
portes=f'''<section class="portes"><a href="vivre.html">{im("argis","Le village d’Argis","50vw")}<span class="enc"><b>Vivre ici</b><small>Votre commune, les marchés, les services</small></span></a><a href="business.html">{im("ciel-parc","Le parc industriel vu du ciel","50vw")}<span class="enc"><b>Business</b><small>S’installer, recruter, se rencontrer</small></span></a><a href="{B}tournages/">{im("place","La place du Tilleul, à Pérouges","50vw")}<span class="enc"><b>Tourner un film</b><small>Les décors, et ce qu’on peut y faire</small></span></a></section>'''
col=lambda h,Q:f'<div><h3>{h}</h3><ul>{"".join("<li>"+lien(a,u)+"</li>" for a,u in Q)}</ul></div>'
def pied(l,i,COL,bas,base=False):
  return f'<footer class="pied"><div class="g">{OIS}<p class="n">Visit Plaine</p><p>{TX[l]["i"]}</p>{vfr(france("fr2"),l)}</div>'+''.join(col(h,Q) for h,Q in COL)+f'<div class="src"><p>{bas[0]}</p><p>'+' '.join(f'<a href="{u}">{n}</a>' for n,u in bas[1])+'</p></div></footer>'+mondes('bas3',i,not base,l)
COLFR=(('Visiter',(('Où aller','/fr/#ou'),('Que faire','/fr/#faire'),('Agenda','/fr/agenda/'),('Itinéraires',B+'itineraires/'),('Histoire',B+'histoire/'),('Comment venir',B+'venir/'),('Depuis Lyon',B+'depuis-lyon/'),('Depuis Genève',B+'depuis-geneve/'))),
('Vivre ici',(('Ma commune','/fr/vivre-ici/'),('Les marchés',B+'vivre-ici/marches/'),('Les 53 mairies',B+'vivre-ici/ma-commune/'),('Santé',B+'vivre-ici/sante/'),('Démarches',B+'vivre-ici/demarches/'))),
('Business',(('S’installer',B+'business/s-installer/'),('La carte du parc',B+'business/parc-industriel/'),('Les entreprises',B+'entreprises/'),('Actualités',B+'business/actualites/'),('Rencontres',B+'business/rencontres/'),('Tournages',B+'tournages/'),('Agences de voyage',B+'agences/'))))
BASFR=('Photos : Visit Plaine et domaine public, vues du ciel IGN. Trains : SNCF, données ouvertes. Météo : MET Norway.',(('Nous écrire','mailto:contact@visitplaine.fr'),('Mentions légales',B+'mentions-legales/'),('Confidentialité',B+'confidentialite/'),('Photos et licences',B+'photos-et-licences/'),('Plan du site',B+'plan-du-site/')))
# ---- la recherche couvre les trois parties
IX=[[l['n'],l['u'],l['p'],'Visiter'] for l in L.values()]+[[x['t'],x['u'],x['c']+' '+x['d'],'Sortir'] for x in EV]+[[a,('visiter.html'+u if u[0]=='#' else u),'','Visiter'] for _,_,ls,_ in MENU[1:] for a,u in ls]+[[a,u,'','Visiter'] for _,_,Q in FA for _,a,_,u in Q]+[[a,u,b,'Réserver'] for _,a,b,_,_,u in BIL]+[[q,'visiter.html#questions',r,'Visiter'] for q,r in FAQ]
FERI=['2027-01-01','2027-03-29','2027-05-01','2027-05-06','2027-05-08','2027-05-17','2027-07-14','2027-08-15','2027-11-01','2027-11-11','2027-12-25']
# fabrique.py lit ici le corps, le script et le menu de chaque accueil
SORTIE={}
ADR=(('visiter.html','/fr/'),('vivre.html','/fr/vivre-ici/'),('business.html','/fr/business/'))
def net(x):
  for a,b in ADR:x=x.replace(a,b)
  return x
def page(fichier,titre,desc,i,menu,bt,ex,corps,data,js):
  d=net(json.dumps(dict(neuf=[],m=M,fer=FERI,tr=1,**data),ensure_ascii=False,separators=(',',':'))).replace('</','<\\/')
  SORTIE[i]=dict(t=titre,d=desc,menu=menu,bt=bt,ex=ex,c=net(corps),data=d,js=js)
def tout():
  import fab2;fab2.tout();return SORTIE
