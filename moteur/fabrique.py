# -*- coding: utf-8 -*-
# Fabrique tout le site : python3 moteur/fabrique.py            (aperçu : montre aussi les adresses pas encore retenues)
#                         python3 moteur/fabrique.py --public   (pour la mise en ligne : seulement les adresses retenues)
import os,re,sys,json,html,hashlib,datetime as D
from urllib.parse import quote
sys.dont_write_bytecode=True
if '--ancien' not in sys.argv:sys.argv+=['--cartes','--neuves']  # dessin en cartes par défaut ; --ancien : le site d'avant
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from textes import *
import lieux as VIEUX,trajet as TRAJ
from histoire import HT,HIST,recits,frise
import portes as PORTES,vivre as VIVRE,tournages as TOURN,depuis as DEP,affaires as AFF,sorties as SORT,parc as PARC
from blocs import *
sys.path.insert(0,ICI+'/neuf');import fab as NEUF,fab2 as NEUF2,lang as LANG,m44 as M44
from histoire import sources as SOURCES
import blocs,photos as PHOTOS
# pages en français seulement : clé, adresse, nom
FR=dict(vivre=('vivre-ici','Vivre ici'),marches=('vivre-ici/marches','Les marchés'),commune=('vivre-ici/ma-commune','Ma commune'),sante=('vivre-ici/sante','Santé'),demarches=('vivre-ici/demarches','Démarches'),business=('business','Business'),parc=('business/parc-industriel','Le parc'),actus=('business/actualites','Actualités'),installer=('business/s-installer','S’installer'),rencontres=('business/rencontres','Rencontres'))
for _k,(_u,_n) in FR.items():SLUG[_k]=(_u,)*3;NOM[_k]=(_n,)*3
NOM['agenda']=('Sorties',)+tuple(NOM['agenda'][1:])
SLUG['photos']=('photos-et-licences','photo-credits','photo-credits');NOM['photos']=('Photos et licences','Photo credits','图片与许可')
for _k,_f in PORTES.F.items():SLUG['e:'+_k]=('entreprises/'+_k,'business/'+_k,'business/'+_k);NOM['e:'+_k]=(_f['nom'],)*3
for _k,_s in(('lyon',('depuis-lyon','day-trip-from-lyon','day-trip-from-lyon')),('geneve',('depuis-geneve','day-trip-from-geneva','day-trip-from-geneva'))):SLUG[_k]=_s;NOM[_k]=DEP.T[_k]['nom']
SLUG['histoire']=('histoire','history','history');NOM['histoire']=HT['nom'];SLUG['m44']=('meximieux-1944',)*3;NOM['m44']=M44.NOM
NEUVES='--neuves' in sys.argv
if NEUVES:
  import semaine as SEM;SLUG['weekend']=('un-week-end','french-weekend','french-weekend');NOM['weekend']=SEM.WN;SLUG['phone']=('votre-telephone','your-phone','your-phone');NOM['phone']=SEM.PN
  import balades as BAL;SLUG['balades']=('balades','walks','walks');NOM['balades']=BAL.N
  import per2 as PER2,vi2 as VI2,vs2 as VS2,bu2 as BU2,cad2 as CAD2,utile as UT
  for _k,_n in(('dechets','Bacs et déchèteries'),('loisirs','Piscine, cinéma, livres'),('famille','Crèches et écoles'),('transports','Sans voiture'),('salles','Louer une salle'),('seminaires','Séminaires')):FR[_k]=('business/seminaires' if _k=='seminaires' else 'vivre-ici/'+_k,_n);SLUG[_k]=(FR[_k][0],)*3;NOM[_k]=(_n,)*3
  import fiches as FI
  for _k,_f in FI.F.items():FR['s:'+_k]=('business/seminaires/'+_k,_f['n']);SLUG['s:'+_k]=(FR['s:'+_k][0],)*3;NOM['s:'+_k]=(_f['n'],)*3
  for _n in VI2.NOMS:FR['c:'+VI2.slug(_n)]=('vivre-ici/communes/'+VI2.slug(_n),_n);SLUG['c:'+VI2.slug(_n)]=('vivre-ici/communes/'+VI2.slug(_n),)*3;NOM['c:'+VI2.slug(_n)]=(_n,)*3
ENTIER={}  # pages au dessin complet : elles apportent leur en-tête et leur pied
R=os.path.dirname(ICI);URL='https://visitplaine.fr';PUBLIC='--public' in sys.argv;OUVERT=True  # Google peut afficher le site depuis le 29/12/2026
CACHE={'mentions','confidentialite','plan','photos'}  # pages laissées hors de Google ; manger et dormir s'y ajoutent tant qu'elles n'ont aucune adresse
ADR=json.load(open(R+'/../Visit Plaine - sélection/adresses.json')) if os.path.exists(R+'/../Visit Plaine - sélection/adresses.json') else []
ADR=[a for a in ADR if a.get('accord_du_lieu')]  # jamais un lieu nommé en ligne sans son accord écrit
ADR=[a for a in ADR if a['statut']=='retenu' or not PUBLIC]
CACHE|={k for k,t_ in(('manger','table'),('dormir','nuit')) if not any(a['type']==t_ for a in ADR)}
police=lambda f,n,w,u:f"@font-face{{font-family:'{f}';font-weight:{w};font-display:swap;src:url(/fonts/{n}.woff2) format('woff2');unicode-range:{u}}}"
LAT='U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD';EXT='U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF'
POL=''.join(police(*a) for a in(('Commissioner','commissioner-latin-1',400,LAT),('Commissioner','commissioner-latin-ext-0',400,EXT),('Commissioner','commissioner-latin-3','500 700',LAT),('Commissioner','commissioner-latin-ext-2','500 700',EXT),('Philosopher','philosopher-latin-400',400,LAT),('Philosopher','philosopher-latin-ext-400',400,EXT),('Philosopher','philosopher-latin-700',700,LAT)))
EQ='\n'+open(R+'/moteur/neuf/equilibre.css',encoding='utf-8').read()
def regles(x):
  # découpe une feuille en (sélecteur, contenu)
  x=re.sub(r'/\*.*?\*/','',x,flags=re.S);o=[];k=0
  while True:
    a=x.find('{',k)
    if a<0:return o
    n=1;b=a+1
    while n:n+={'{':1,'}':-1}.get(x[b],0);b+=1
    o.append((x[k:a].strip(),x[a+1:b-1]));k=b
CADRE=re.compile(r'(\.tete|\.fine|\.mondes|\.lang|\.barre|\.blanc|\.ouvert|\.logo|\.ois|\.rub|\.loupe|\.burger|\.pan|\.dans|\.lg|\.mi|\.ch|#trouve|\.ti|\.pied|\.fr2|\.bas3|\.saut|#tete)(?![\w-])')
def cadre(x):
  # ne garde que l'en-tête et le pied, sans toucher au reste de la page
  o=''
  for q,c in regles(x):
    if q[:6]=='@media':
      y=cadre(c);o+=f'{q}{{{y}}}' if y else '';continue
    if q=='@keyframes vient':o+=f'{q}{{{c}}}';continue
    S_=[]
    for z in q.split(','):
      z=z.strip()
      if not CADRE.match(z):continue
      S_.append(z if re.match(r'(\.tete|\.pied|\.bas3|\.saut|#tete)',z) else '.pied '+z if z[:4]=='.fr2' else ':is(.tete,.pied) '+z if z[:4]=='.ois' else '.tete'+z if re.match(r'\.(blanc|ouvert) ',z) else '.tete '+z)
    if S_:o+=f'{",".join(S_)}{{{c}}}'
  return o
NCSS=open(ICI+'/neuf/style.css').read()
BASE_=""":root{--d:linear-gradient(#faf8f4,#f5f1e9);--o:#c9a769;--ob:#d8bb85;--v:#28231d;--v2:#14110d;--p:#f8f5ef}.tete :is(button,input,a),.pied a,.bas3 a{font:inherit;color:inherit;background:none;text-decoration:none}.tete :is(button,input){border:0;border-radius:0;padding:0;cursor:pointer;text-align:left}.tete ul,.pied ul{list-style:none;padding:0;margin:0}.tete svg,.pied svg{display:block}.tete input{height:auto;margin:0;display:block}.tete .mondes,.tete .rub{margin:0}.tete .loupe svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.8}.tete .bt{display:inline-block;min-height:0;margin:0;background:var(--v);color:#fff;font-weight:600;font-size:16px;padding:13px 22px;white-space:nowrap}.tete .bt:hover{background:var(--v2)}.tete summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;font:400 27px/1.2 var(--t);padding:16px 0}.tete summary::-webkit-details-marker{display:none}.tete summary:after{content:"";width:10px;height:10px;border:solid var(--v);border-width:0 2px 2px 0;transform:rotate(45deg);margin-right:6px}.tete [open]>summary:after{transform:rotate(225deg)}.pied h3{font:400 23px/1.1 var(--t);letter-spacing:0}.saut{position:absolute;left:-999px}"""
# pages intérieures : l'en-tête est posé sur la photo, ou blanc quand la page commence par du texte
DANS=""".dep,.bleu,.jour,.com,.duo.bl{background:var(--d);color:var(--n)}.bleu h2,.bleu .plus,.bleu .src,.duo.bl h2{color:var(--n)!important}.bleu .liste h3,.jour .plus,.com .plus{color:var(--n)}.dep .src,.jour .src,.dep a.l span{color:var(--g)}.dep a.l,.dep dl div,.jour li,.bleu .liste>*,.lieu dl div{border-color:#28231d24}.dep .bt,.bleu .bt{background:var(--v);color:#fff}.dep .bt:hover,.bleu .bt:hover{background:var(--v2)}.noms{background:var(--p);color:var(--n)}.noms h2,.noms span{color:var(--g)}.noms a,.noms div{border-color:#28231d24}.noms a:hover b{color:var(--n);text-decoration:underline;text-underline-offset:4px}.mur{background:var(--p);color:var(--n)}.mur p{border-color:#28231d24}.mur span{color:var(--g)}.pied .src,.pied .src p,.pied .src a{color:var(--n);opacity:1}.pied .src{max-width:none;margin:0;grid-column:1/-1;font-size:14.5px;border-top:1px solid #28231d24;padding-top:18px}.pied .src a{text-decoration:none}.pied .src a:hover{text-decoration:underline}main section.noms.s>div{display:flex!important;justify-content:space-between;align-items:baseline;gap:18px;background:none!important;border-radius:0!important;padding:16px 0!important;border-top:1px solid #ddd6ca!important;grid-column:1/-1!important;min-height:0!important;margin:0!important}section.noms.s{display:block!important}section.noms.s>h2{margin-bottom:14px}.noms h2 span{display:inline;font:inherit;color:inherit;margin:0}.pied .src p{margin:0;max-width:none}.pied .fr2 .v{fill:var(--n)}.pied .fr2 .nous{fill:var(--o);stroke:#fff;stroke-width:2.2}main:has(>:is(.bleu,.dep):last-of-type)+.pied{border-top:1px solid var(--l)}body.in{padding-top:105px}body.sur{padding-top:0}.in:not(.sur) .tete.blanc .fine{display:flex}.sur .film,.sur .court{height:min(100svh,860px)}.sur .court{height:min(84svh,760px)}.sur .film:before{content:"";position:absolute;inset:0 0 auto;height:240px;z-index:1;background:linear-gradient(rgba(26,21,16,.62),transparent)}main .logo{font:400 30px/1 var(--t)}.poste{top:0!important;height:100svh!important}html{scroll-padding-top:120px}@media(max-width:960px){body.in{padding-top:60px}body.sur{padding-top:0}.in:not(.sur) .tete.blanc .fine{display:none}}@media print{.tete,.pied,.bas3{display:none!important}body.in{padding:0}}"""
VIEUX_=re.compile(r'(header|nav|\.logo|\.mondes|\.men|footer|\.pied|\.bas|(\.viv|\.biz)( |$))(?![\w-])|\.viv |\.biz ')
def ancien(x):
  o=''
  for q,c in regles(x):
    if q[:6]=='@media':o+=f'{q}{{{ancien(c)}}}';continue
    if q[0]!='@':q=','.join(z for z in q.split(',') if not VIEUX_.match(z.strip()))
    if q:o+=f'{q}{{{c}}}'
  return o
OLD=ancien(open(ICI+'/style.css').read())
for a,b in(('#0b4f8a','#28231d'),('#0c2233','#28231d'),('#526473','#665f55'),('#d5e0e9','#e7e2d9'),('#093f6f','#14110d'),('#e4eef6','#f8f5ef'),('#cfe1f0','#e7e2d9'),('#d3e3f1','#e7e2d9'),('#b9c8d5','#cfc8bb'),('#8fc3ee','#d8bb85'),('#9fb4c5','#a39c90'),('#0a1b2b','#28231d'),('#8ea3b5','#a39c90'),('rgba(6,24,40','rgba(26,21,16'),('#061828','#28231d'),('#ffb648','#ffffff')):OLD=OLD.replace(a,b)
CSS=POL+(BASE_+cadre(NCSS)+OLD+DANS if not NEUVES else BASE_+OLD+DANS)
if '--cartes' in sys.argv:CSS+=open(ICI+'/cartes.css').read()
if NEUVES:CSS+=CAD2.css(regles)+EQ+'\n'+open(R+'/moteur/neuf/pages.css',encoding='utf-8').read()
open(R+'/style.css','w').write(CSS);os.makedirs(R+'/accueil',exist_ok=True)
JS={x:open(f'{ICI}/neuf/{x}.js').read() for x in 'cvib'};JS['v-en'],JS['v-zh']=(LANG.script(n,JS['v']) for n in(1,2))
open(R+'/accueil/style.css','w').write(POL+NCSS)
for x in JS:open(f'{R}/accueil/{x}.js','w').write(JS[x])
open(R+'/accueil/cadre.js','w').write('(()=>{const D={};'+JS['c']+'})()')
# Genève et Meximieux : la correspondance d'Ambérieu, calculée avec les trains relevés (5 min au moins, 75 au plus)
def geneve(T):
  m=lambda t:int(t[:2])*60+int(t[3:]);h=lambda n:f'{n//60:02d}:{n%60:02d}';T['gve-mex'],T['mex-gve']={},{}
  for d in T['lyo-mex']:
    g=lambda k:T[k].get(d,[]);A=[];R=[]
    va=sorted((x[0],h(m(z[0])-1)) for x in g('amb-lyo') for z in g('mex-lyo') if x[1]==z[1] and 5<m(z[0])-m(x[0])<15)
    re_=sorted((h(m(z[1])+1),x[1]) for x in g('lyo-amb') for z in g('lyo-mex') if x[0]==z[0] and 5<m(x[1])-m(z[1])<15)
    for a in g('gve-amb'):
      c=next((v for v in va if 5<=m(v[0])-m(a[1])<=75),None)
      if c:A.append([a[0],c[1],a[1],c[0]])
    for b in g('amb-gve'):
      c=[v for v in re_ if 5<=m(b[0])-m(v[1])<=75]
      if c and (not R or R[-1][0]!=c[-1][0]):R.append([c[-1][0],b[1],c[-1][1],b[0]])
    T['gve-mex'][d],T['mex-gve'][d]=A,R
  return T
open(R+'/accueil/trains.json','w').write(json.dumps(geneve(json.load(open(ICI+'/neuf/trains.json'))),separators=(',',':')))
VER=hashlib.md5((CSS+NCSS+''.join(JS.values())).encode()).hexdigest()[:8]
ACC=NEUF.tout()
if NEUVES:
  ENTIER.update(VI2.tout(json.loads(ACC[1]['data'].replace('<\\/','</'))));open(R+'/accueil/vivre.css','w').write(POL+VI2.css()+EQ);VER=hashlib.md5((VER+''.join(open(R+'/accueil/'+x).read() for x in('vivre.css','vivre-home.js','vivre-commune.js','vivre-data.js'))).encode()).hexdigest()[:8]
brut=lambda s:re.sub('<[^>]+>','',s)
def date(e,i):
  a,b=(D.date.fromisoformat(x) for x in e[2:4])
  m=[('janv.','févr.','mars','avril','mai','juin','juil.','août','sept.','oct.','nov.','déc.'),('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec')]
  f=(lambda d,q=True:('1er' if d.day==1 else str(d.day))+(' '+m[0][d.month-1] if q else ''),lambda d,q=True:f'{d.day}'+(' '+m[1][d.month-1] if q else ''),lambda d,q=True:f'{d.month}月{d.day}日')[i]
  if a==b:return f(a)
  s=(' au ','–','至')[i];return f(a,a.month!=b.month)+s+f(b)
def form(i):
  t=lambda k:M[k][i]
  return f'''<form novalidate><label>{t('f1')}<input name="a" autocomplete="organization"></label><label>{t('f2')}<input name="p" autocomplete="country-name"></label><label>{t('f3')}<input name="e" type="email" autocomplete="email"></label><button class="bt" type="submit">{t('f4')}</button><div role="status"></div></form><script>document.querySelector('form').onsubmit=e=>{{e.preventDefault();const f=[...e.target.querySelectorAll('input')],b=f.every(i=>i.value.trim()&&i.checkValidity());e.target.querySelector('[role=status]').textContent=b?{json.dumps(t('ok'),ensure_ascii=False)}:{json.dumps(t('ko'),ensure_ascii=False)};if(b)location.href='mailto:{W}?subject='+encodeURIComponent('Visit Plaine, '+f[0].value.trim())+'&body='+encodeURIComponent(f.map(i=>i.parentNode.firstChild.data+' : '+i.value.trim()).join('\\n')+'\\n\\n')}}</script>'''

# --- les trois mondes : menu fixe de chacun
MENU=dict(v=('voir','itineraires','venir','tournages','agences'),i=('vivre','agenda','commune','sante','demarches'),b=('parc','actus','entreprises','installer','rencontres'))
COURT=dict(vivre='Aujourd’hui',agenda='Sorties')
def monde(i,k):
  if i:return 'v'
  if NEUVES and k=='tournages':return 'b'
  if NEUVES and k=='agenda':return 'v'  # l'agenda est le même pour tous : il reste dans Visiter, comme en anglais et en chinois
  if k in('agenda','vivre','marches','commune','sante','demarches','dechets','loisirs','famille','transports','salles') or k[:2]=='c:':return 'i'
  if k in('business','seminaires','parc','actus','entreprises','installer','rencontres') or k[:2]in('e:','s:'):return 'b'
  return 'v'
_o=lambda t,x,u,n:f'<div class="ouv"><dt>{t}</dt><dd>{x} <a href="{u}" target="_blank" rel="noopener">{n}</a></dd></div>'
# horaires lus sur allymes.net et ambronay.org le 30 décembre 2026
OUV=dict(allymes=(_o('Ouvert','L’après-midi dès 13 h 30, pas tous les jours l’hiver. 7 €.','https://allymes.net/a-visiter/horaires/','Voir les jours'),_o('Open','Afternoons from 1:30 pm, not every day in winter. €7.','https://allymes.net/a-visiter/horaires/','See the days (in French)'),_o('开放时间','下午 13:30 起开放，冬季并非每天开放。7 欧元。','https://allymes.net/a-visiter/horaires/','查看开放日（法语）')),
 ambronay=(_o('Ouvert','De 9 h à 16 h l’hiver, de 9 h à 18 h l’été. Gratuit.','https://www.ambronay.org/','Vérifier'),_o('Open','9 am to 4 pm in winter, 9 am to 6 pm in summer. Free.','https://www.ambronay.org/','Check first (in French)'),_o('开放时间','冬季 9:00 至 16:00，夏季 9:00 至 18:00。免费。','https://www.ambronay.org/','行前确认（法语）')))
ouv=lambda i,k:OUV[k][i] if k in OUV and not NEUVES else ''
def lien(i,k):
  if NEUVES and k=='commune':return '/fr/vivre-ici/#commune'
  if k=='accueil' or (i and k in FR):return f'/{L[i]}/'
  return f'/{L[i]}/{SLUG[k][i] if k in SLUG else k}/'
# PREUVE : Bing et Pinterest reconnaissent le site grâce à elle, ne pas l'enlever
PAGES=[];TITRES=[];PREUVE='<meta name="msvalidate.01" content="A15E921E289B49BBC98E6411E5D3CC43"><meta name="p:domain_verify" content="7a4fe7381cba03ae293386217f0e5671">';RECH=json.load(open(ICI+'/recherche.json',encoding='utf-8'))
LG=((0,'fr','FR','Français'),(1,'en','EN','English'),(2,'zh','中文','中文'))
def menus(i):return LANG.menu(i,NEUF.MENU,vers(i))
def vers(i):
  # une adresse française vers la même page dans l'autre langue ; les pages des habitants mènent à l'agenda
  T={f'/fr/{(SLUG[q][0] if q in SLUG else q)}/':q for q in list(SLUG)+list(LIEUX)}
  def f(u):
    u,s,a=u.partition('#')
    r=f'/{L[i]}/' if u=='/fr/' else lien(i,'agenda') if u.startswith('/fr/vivre-ici/') else lien(i,T[u])
    return r+s+a
  return f
def accueil(i):
  a=ACC[0];f=vers(i);return dict(c=LANG.corps(i,a['c'],f),data=LANG.data(i,a['data'],f),js='v-'+L[i]+'.js')
def habille(i,k,mo,interieur):
  alt=[lien(j,'entreprises' if j and mo=='b' and k in FR else k) for j in range(3)]
  if NEUVES and interieur:
    if i:c=ENTIER[i,'accueil']['c'];w='film-shoots' if k=='tournages' else 'business' if k=='entreprises' or k[:2]=='e:' else '';x=CAD2.habille(c,i,lien(i,k),lien(i,'accueil'),alt);return tuple(CAD2.onglet(z,f'/{L[i]}/',f'/{L[i]}/{w}/') for z in x) if w else x
    c,h_={'v':(ENTIER[0,'accueil']['c'],'/fr/'),'b':(ENTIER['business']['c'],'/fr/business/'),'i':(CAD_I,'/fr/vivre-ici/')}[mo];return CAD2.habille(c,0,lien(0,k),h_,alt)
  if i==0:
    m=dict(v=0,i=1,b=2)[mo];a=ACC[m];T_=NEUF.tete(0,m,a['menu'],a['bt'],a['ex'],alt,NEUF.MON[m][1] if interieur else '');P_=NEUF.pied(0,m,NEUF.COLFR,NEUF.BASFR,interieur)
    if interieur:T_=T_.replace(f'class="bt" href="#',f'class="bt" href="{NEUF.MON[m][1]}#')
    return NEUF.net(T_),NEUF.net(P_)
  n=lambda q:LIEUX[q]['nom'] if q in LIEUX else NOM[q][i];Q=lambda *K_:[(n(q),lien(i,q)) for q in K_]
  M_=menus(i);ex=('','castle, train, Pérouges','火车，佩鲁日')[i]
  COL=((M_[0][0],Q('perouges','ambronay','allymes','albarine','confluence','chazey')),(M_[3][0],Q('venir','lyon','geneve','itineraires','agenda','histoire')),(('','Work with us','合作')[i],Q('agences','tournages','entreprises')))
  acc=f'/{L[i]}/';w=1 if k in('business','entreprises') or k[:2]=='e:' else 2 if k=='tournages' else 0
  bas=(('','Public domain photos, aerial views by IGN. Trains: SNCF open data.','图片属公有领域；俯瞰图：IGN；火车数据：SNCF。')[i],[(('','Write to us','联系我们')[i],'mailto:'+W)]+Q('mentions','confidentialite','photos','plan'))
  return NEUF.tete(i,w,M_,(('','Plan my visit','规划行程')[i],(acc if interieur else '')+'#venir'),ex,alt,acc if interieur else ''),NEUF.pied(i,w,COL,bas,interieur)
def bref(d,n=158):
  # Google coupe vers 160 signes : on s'arrête à la fin d'une phrase, jamais au milieu
  if len(d)<=n:return d
  P=re.split(r'(?<=[.?!])\s+',d);o=P[0]
  for p in P[1:]:
    if len(o)+1+len(p)>n:break
    o+=' '+p
  return o
DATES=json.load(open(ICI+'/dates.json')) if os.path.exists(ICI+'/dates.json') else {}
def dater(ch,x):
  # la date donnée à Google ne bouge que si le texte de la page a changé
  e=hashlib.md5(re.sub(r'\s+',' ',x).encode()).hexdigest()[:10]
  if DATES.get(ch,[''])[0]!=e:DATES[ch]=[e,D.date.today().isoformat()]
if NEUVES:UT.TD.VERS=vers;UT.TD.PROPRE=set(VI2.NOMS)|{'Pérouges','Montagnieu, Saint-Sorlin'};UT.B53=UT.base53(json.loads((lambda x:x[x.index('=')+1:].rstrip().rstrip(';'))(open(R+'/accueil/vivre-data.js').read())))
if NEUVES:
  ENTIER.update(VS2.tout([ACC[0]['c'],accueil(1)['c'],accueil(2)['c']],vers,json.load(open(R+'/accueil/trains.json'))));open(R+'/accueil/visiter.css','w').write(POL+VS2.css()+EQ)
  ENTIER.update(BU2.tout(ACC[2]['c'],json.loads(ACC[2]['data'].replace('<\\/','</')),json.load(open(R+'/accueil/trains.json'))));open(R+'/accueil/business.css','w').write(POL+BU2.css()+EQ)
  CAD_I=CAD2.vivre(ENTIER[0,'accueil']['c'],VI2.NOMS,VI2.slug)
  VER=hashlib.md5((VER+''.join(open(f'{R}/accueil/{x}').read() for x in('visiter.css','visiter.js','visiter-en.js','visiter-zh.js','visiter-trains.js','business.css','business.js','business-data.js'))).encode()).hexdigest()[:8]
ICO=('<circle cx="12" cy="12" r="9"/><path d="M15.6 8.4l-2.1 5.1-5.1 2.1 2.1-5.1z"/>','<path d="M4 11l8-7 8 7v8.5a.5.5 0 0 1-.5.5h-15a.5.5 0 0 1-.5-.5z"/><path d="M9.8 20v-6h4.4v6"/>','<path d="M5 20V5.5a.5.5 0 0 1 .5-.5h8a.5.5 0 0 1 .5.5V20M14 10h4.5a.5.5 0 0 1 .5.5V20M3 20h18M8 9h3M8 12.5h3M8 16h3"/>','<rect x="3" y="7" width="12.5" height="10.5" rx="1.5"/><path d="M15.5 11l5.5-3v8.5l-5.5-3"/>')
# mesure des visites : sans identifiant, ni bandeau ni script, et la page Confidentialité dit « pas de cookie »
MES=os.environ.get('MESURE') or json.load(open(ICI+'/neuf/ut/mesure.json'))['id']
if MES:
  assert re.fullmatch(r'G-[A-Z0-9]+',MES);MJS=open(ICI+'/neuf/ut/mesure.js',encoding='utf-8').read().replace('__ID__',MES);MCSS=open(ICI+'/neuf/ut/mesure.css',encoding='utf-8').read().replace('\n','');open(R+'/accueil/mesure.js','w').write(MJS);MVER=hashlib.md5(MJS.encode()).hexdigest()[:8]
# compteur sans cookie : sans code, ni script ni paragraphe dans Confidentialité
CPT=os.environ.get('COMPTE') or json.load(open(ICI+'/neuf/ut/compte.json'))['code']
if CPT:
  assert re.fullmatch(r'[a-z0-9-]+',CPT) and not MES;CJS=open(ICI+'/neuf/ut/compte.js',encoding='utf-8').read().replace('__CODE__',CPT);open(R+'/accueil/compte.js','w').write(CJS);CVER=hashlib.md5(CJS.encode()).hexdigest()[:8]
BARRE,CLAIR=(open(f'{ICI}/neuf/ut/{x}.css').read().replace('\n','') for x in('barre','photos-claires'))
# un seul pied de page pour tout le site (ut/pied.css) ; les réseaux, sous la phrase du pied de page, sur toutes les pages : de simples liens, rien n'est chargé chez eux
# vrais logos pleins, une seule couleur : c'est ce que font 31 des 32 grands sites à logos relevés le 01/01/2027. Le cadre (viewBox) équilibre leur poids à l'œil
RES=(('Instagram','https://www.instagram.com/visitplaine/','-1.5 -1.5 27 27','<g fill="none" stroke="currentColor" stroke-width="2.2"><rect x="1.1" y="1.1" width="21.8" height="21.8" rx="6.2"/><circle cx="12" cy="12" r="5.1"/></g><circle cx="18.4" cy="5.6" r="1.45"/>'),
 ('Facebook','https://www.facebook.com/profile.php?id=61598111497275','-1.5 -1.5 27 27','<path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>'),
 ('TikTok','https://www.tiktok.com/@visitplaine','-1.5 -1.5 27 27','<path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/>'),
 ('YouTube','https://www.youtube.com/@VisitPlaine','0 0 24 24','<path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/>'),
 ('LinkedIn','https://www.linkedin.com/company/visitplaine/','-2.2 -2.2 28.4 28.4','<path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>'))
RCSS=open(ICI+'/neuf/ut/pied.css',encoding='utf-8').read().replace('\n','')
def reseaux(i):return f'<div class="rs" role="group" aria-label="{("Nos réseaux","Follow us","关注我们")[i]}">'+''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}"><svg viewBox="{v}" aria-hidden="true">{d}</svg></a>' for n,u,v,d in RES)+'</div>'
def page(i,k,titre,desc,corps,photo='perouges',ld=None):
  l=L[i];n=lambda q:NOM[q][i];ch=lien(i,k);mo=monde(i,k);seul=k in FR
  neuf=ACC.get({'accueil':0,'vivre':1,'business':2}.get(k,9)) if i==0 else accueil(i) if k=='accueil' else None
  if neuf:titre,desc,corps=neuf.get('t') or titre,neuf.get('d') or desc,neuf['c']
  T_,P_=habille(i,k,mo,not neuf);TITRES.append((i,k,brut(titre).split(' | ')[0],ch,brut(desc)))
  ent=ENTIER.get((i,k)) or (ENTIER.get(k) if i==0 else None)
  if ent:titre,desc,corps,photo,ld=ent['t'],ent['d'],ent['c'],ent['ph'] if os.path.exists(f"{R}/medias/partage-{ent['ph']}.jpg") else photo,ent['ld'] or ld;TITRES[-1]=(i,k,titre,ch,desc)
  sur=corps.lstrip().startswith('<section class="film') or 'class="tetiere"' in corps
  SC_=f'<script>const D={neuf["data"]};</script><script src="/accueil/c.js?v={VER}"></script><script src="/accueil/{neuf["js"][:-3]}.js?v={VER}"></script>' if neuf else f'<script src="/accueil/cadre.js?v={VER}"></script>'
  J=[{'@context':'https://schema.org','@type':'WebSite','name':'Visit Plaine','url':URL+'/','inLanguage':list(L),'sameAs':[x[1] for x in RES]}]+(ld if isinstance(ld,list) else [ld] if ld else [])
  if k!='accueil':
    pere='voir' if k in LIEUX else 'seminaires' if k[:2]=='s:' else 'entreprises' if k[:2]=='e:' else 'vivre' if mo=='i' and k not in('vivre','agenda') else 'business' if mo=='b' and k!='business' else None
    F_=[('Visit Plaine',lien(i,'accueil'))]+([(n(pere),lien(i,pere))] if pere and not(i and pere in FR) else [])+[(NOM[k][i] if k in NOM else LIEUX[k]['nom'],ch)]
    J.append({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':p_+1,'name':brut(a_),'item':URL+b_} for p_,(a_,b_) in enumerate(F_)]})
  T=brut(titre)+('' if 'Visit Plaine' in titre or len(brut(titre))>50 else ' | Visit Plaine')
  # ce que Google affiche : les mots que les gens tapent (moteur/recherche.json) ; rien ne change sur la page
  if ch in RECH:T,desc=RECH.pop(ch)
  desc=bref(brut(desc))
  alt='' if seul else ''.join(f'<link rel="alternate" hreflang="{"zh-Hans" if a=="zh" else a}" href="{URL}{lien(j,k)}">' for j,a in enumerate(L))+f'<link rel="alternate" hreflang="x-default" href="{URL}{lien(1,k)}">'
  h=f"""<!doctype html><html lang="{'zh-Hans' if l=='zh' else l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">{'<meta name="robots" content="max-image-preview:large">' if OUVERT and PUBLIC and k not in CACHE else '<meta name="robots" content="noindex,follow">'}<title>{T}</title><meta name="description" content="{html.escape(brut(desc))}">{PREUVE if k=="accueil" else ""}<link rel="canonical" href="{URL}{ch}">{alt}<meta name="theme-color" content="#ffffff"><meta property="og:type" content="website"><meta property="og:site_name" content="Visit Plaine"><meta property="og:title" content="{html.escape(T)}"><meta property="og:description" content="{html.escape(brut(desc))}"><meta property="og:url" content="{URL}{ch}"><meta property="og:image" content="{URL}/medias/partage-{photo}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{('fr_FR','en_GB','zh_CN')[i]}"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/icone.svg"><link rel="preload" href="/fonts/philosopher-latin-400.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{'/accueil' if neuf else ''}/style.css?v={VER}"><script type="application/ld+json">{json.dumps(J,ensure_ascii=False)}</script></head><body class="{f'p{dict(v=0,i=1,b=2)[mo]}' if neuf else 'in sur' if sur else 'in'}"><a class="saut" href="#contenu">{NEUF.TX[i]['s']}</a>
{T_}
<main id="contenu">{corps}</main>
{P_}
{SC_}</body></html>"""
  if ent:h=h[:h.index('<link rel="stylesheet"')]+f'<link rel="stylesheet" href="/accueil/{ent.get("css","vivre")}.css?v={VER}"><script type="application/ld+json">{json.dumps(J,ensure_ascii=False)}</script></head><body{ent["at"]}>{corps}'+''.join(f'<script src="/accueil/{x}.js?v={VER}"></script>' for x in (ent.get('sc') or ('vivre-data','vivre-'+ent['js'])))+'</body></html>'
  # un titre ne finit jamais par un point
  h=re.sub(r'(?<!\d)[.。](\s*(?:</(?:span|a|b)>\s*)*</h[1-4]>)',r'\1',h)
  dater(ch,T+desc+re.sub(r'<[^>]+>',' ',corps)+(neuf['data'] if neuf else ''))
  h=''.join(x if n%2 else re.sub(r'(?<=\d) (h|min|km|€|salariés)\b|(?<=\d) €',lambda m_:'\u00a0'+m_.group(0)[1:],re.sub(r'(?<=\d) h (?=\d\d\b)','\u00a0h\u00a0',x)) for n,x in enumerate(re.split(r'(<script.*?</script>|<style.*?</style>)',h,flags=re.S)))
  if l=='fr':h=''.join(x if n%2 else re.sub(r'(?<=[\w»)’]) (?=[:;?!»](?:\s|$))','\u00a0',x).replace('« ','«\u00a0') for n,x in enumerate(re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)',h,flags=re.S)))
  # la barre du bas : trois icônes au trait, et le voile léger des photos (Visiter et Tournages seulement)
  h=re.sub(r'(<nav class="bas3"[^>]*>)(.*?)</nav>',lambda m_:m_[1]+''.join(re.sub(r'>([^<]+)<',lambda t_:f'><svg viewBox="0 0 24 24" aria-hidden="true">{ICO[j_ if j_!=1 or i==0 else 3]}</svg><span>{t_[1]}</span><',a_) for j_,a_ in enumerate(re.findall(r'<a .*?</a>',m_[2])))+'</nav>',h,flags=re.S)
  h,n_=re.subn(r'(<footer class="pied"><div><a class="logo".*?</p>)(?=</div>)',lambda m_:m_[1]+reseaux(i),h,flags=re.S);assert n_==1,(i,k,n_)
  h=h.replace('</head>','<style>'+BARRE+RCSS+(CLAIR if (mo=='v' or k=='tournages') and k not in('business','parc','entreprises','seminaires','installer','actus','rencontres') and k[:2]!='e:' else '')+'</style></head>',1)
  if MES:h=h.replace('</head>','<style>'+MCSS+'</style></head>',1).replace('</body></html>',f'<script src="/accueil/mesure.js?v={MVER}" defer></script></body></html>')
  if CPT and k=='confidentialite':h=h.replace('</head>','<style>.loi button[data-compte]{font:600 16px/1.3 Commissioner,system-ui,sans-serif;text-align:center;min-height:46px;padding:10px 20px;border:1px solid #28231d;border-radius:26px;background:#fff;color:#28231d;cursor:pointer}.loi button[data-compte]:hover{background:#f3eee6}.loi button[hidden]{display:none}</style></head>',1)
  if CPT:h=h.replace('</body></html>',f'<script src="/accueil/compte.js?v={CVER}" defer></script></body></html>')
  d=R+ch;os.makedirs(d,exist_ok=True);open(d+'index.html','w').write(h);PAGES.append((i,k))
K=list(LIEUX)
COM_=dict(perouges='Pérouges',ambronay='Ambronay',chazey='Chazey-sur-Ain',allymes='Ambérieu-en-Bugey',bugey='Lagnieu',albarine='Argis',confluence='Saint-Maurice-de-Gourdans',dombes='Villars-les-Dombes')
duree=lambda i:(lambda x:(f'{x} 分钟' if x<60 else f'{x//60} 小时 {x%60} 分钟') if i==2 else (f'{x} min' if x<60 else f'{x//60} h {x%60:02d}'))
ph=lambda k:LIEUX[k].get('petit',LIEUX[k]['ph'])
def adresses(i,x):
  A=[a for a in ADR if a['type']==x]
  if not A:return f'<p class="gd" style="font-size:26px;line-height:1.3;color:var(--b)">{M["bientot"][i]}</p>'
  return '<div class="liste">'+''.join(f'<a href="https://www.google.com/maps/search/?api=1&amp;query={quote(a["nom"]+" "+a["ville"])}" target="_blank" rel="noopener"><h3 lang="fr">{a["nom"]}</h3><span lang="fr">{a["ville"]}</span></a>' for a in A)+'</div>'
def lieu(i,k,c,g,p='',h='',n=None):return t(i,n or ph(k),LIEUX[k]['nom'],LIEUX[k]['sous'][i],lien(i,k),c,g,p,h,nom=True)
def parcours(i):
  o='';mi=(lambda x:f'Puis {x} min en voiture',lambda x:f'Then {x} min by car',lambda x:f'再驾车 {x} 分钟')[i]
  PHO={'perouges':('colline','porte'),'ambronay':('cloitre',),'albarine':('charabotte',)};vu={}
  for x,E in ITI['j'][i]:
    G={1:((12,'P'),),2:((7,'P'),(5,'P')),3:((6,'P'),(3,'P'),(3,'P'))}[len(E)];q=''
    for (k,m,s),(g,c) in zip(E,G):
      a=PHO.get(k,(ph(k),));n=vu.get(k,0);vu[k]=n+1;q+=t(i,a[min(n,len(a)-1)],LIEUX[k]['nom'],s,lien(i,k),c,(g,1),haut=mi(m) if m else '',nom=True)
    o+=f'<h2 class="tit p">{x}</h2>'+mos(q,'min(44vw,580px)')
  return o
SUITE=dict(perouges=('porte','venelle','place','colline','jardin','perouges-noel','toits'),ambronay=('abbatiale','archives','portail','escalier','archives2'),allymes=('allymes-vue','tour','cour','neige','puits'),albarine=('brume','eau','pont','rambert','fromagerie','vallee','abbaye'),confluence=('fresque','bois','choeur'),bugey=('villebois-plage','sault-rhone','serrieres-rhone'),chazey=('chazey-riviere','mollon-eau'),dombes=())
COURT=dict(perouges=('venelle','jardin','perouges-noel'),ambronay=('abbatiale','portail','escalier'),allymes=('allymes-vue','tour','neige'),albarine=('brume','pont','fromagerie')) if NEUVES else {}
DUO=dict(ambronay=('galerie','nef'),chazey=('chazey-etang','chazey-chateau'),allymes=('allymes-montee','allymes-mur'),bugey=('cerdon','vignes'),albarine=('charabotte','passerelle'),confluence=('fleurs','clocher'),dombes=('etangd','ciel-etangs'))
VOIX={k:(ph_,s,u) for k,_,ph_,s,u in SORT.AUD}
def fin(i,h,a):return f'<section class="fin"><h2>{h}</h2>{a}</section>'
boite=lambda u,x:f'<a class="bt" href="{u}">{x}</a>'
for i in range(3):
  m=lambda k:M[k][i];n=lambda q:NOM[q][i];q3=lambda *a:a[i]
  AT={x:M[x+'p'][i] if any(a['type']==x for a in ADR) else M['avenir'][i] for x in('table','nuit')}
  # Visiter
  DEPA=(('Lyon','32 min',DEP.eur(TRAJ.PX['lyo-mex']['valeur'],i),'lyon'),(q3('Genève','Geneva','日内瓦'),duree(i)(TRAJ.MN['gve-mex']),DEP.eur(TRAJ.PX['gve-mex']['valeur'],i),'geneve'))
  c=film('perouges',m('titre'),q3('Pérouges, cité médiévale. À 32 minutes de Lyon en train.','Pérouges, a medieval town in France. 32 minutes from Lyon by train.','佩鲁日，法国中世纪古城。从里昂乘火车 32 分钟。'))
  c+=mos(t(i,'porte','Pérouges',q3('On entre par la porte d’En-Bas.','Walk in through the lower gate.','从下城门走进去。'),lien(i,'perouges'),'L',(7,2),'50% 60%',nom=True)+t(i,'tarte',q3('La galette','The galette','糖饼'),q3('Du sucre et du beurre.','Sugar and butter.','糖与黄油。'),lien(i,'perouges'),'',(5,1))+t(i,'tilleul',q3('Le tilleul','The lime tree','椴树'),q3('Au milieu de la place.','In the middle of the square.','就在广场中央。'),lien(i,'perouges'),'',(5,1),'50% 62%')
   +t(i,'cloitre','Ambronay',q3('Le cloître de l’abbaye. L’entrée est libre.','The abbey cloister. Walk in, it is free.','修道院回廊，免费参观。'),lien(i,'ambronay'),'P',(12,1),nom=True)+lieu(i,'allymes','',(4,1))+t(i,'eau','L’Albarine',q3('Saint-Rambert-en-Bugey, en août.','Saint-Rambert-en-Bugey, in August.','八月的圣朗贝尔。'),lien(i,'albarine'),'',(4,1),nom=True)+t(i,'colline',q3('La colline','The hill','山丘'),q3('Pérouges, côté sud.','Pérouges from the south.','从南面看佩鲁日。'),lien(i,'perouges'),'P',(4,1)))
  c+=ciel(q3('Tout est là.','It’s all here.','尽在此处。'),dict(ambronay='Ambronay',perouges='Pérouges',chazey='Chazey-sur-Ain',allymes='Les Allymes',confluence=q3('La confluence','La confluence','La confluence'),bugey='Le Bugey'),lien,i)
  c+=f'<section class="dep"><h2>{q3("Vous partez d’où ?","Where are you coming from?","您从哪里出发？")}</h2>'+''.join(f'<a class="l" href="{lien(i,z)}"><b>{a}</b><i>{b}</i><span>{d}</span></a>' for a,b,d,z in DEPA)+f'<p class="src" style="margin-top:20px">{q3("En train, plein tarif adulte, relevé le 29 décembre 2026.","By train, full adult fare, checked on 29 December 2026.","火车成人全价，核对于 2026 年 12 月 29 日。")}</p></section>'
  c+=mos(t(i,'ruelle',q3('Votre film, ici','Your film, here','在这里拍摄'),TOURN.X['p'][i],lien(i,'tournages'),'L',(7,1))+t(i,'galerie',q3('Votre groupe','Your group','您的团队'),q3('Agences de voyage : on vous répond.','Travel agencies: we write back.','旅行社：我们会回复您。'),lien(i,'agences'),'P',(5,1)),'min(50vw,620px)')
  page(i,'accueil','Visit Plaine, '+q3('le guide de la Plaine de l’Ain','a guide to the Plaine de l’Ain, France','法国安省平原指南'),m('desc'),c,'perouges',ld={'@context':'https://schema.org','@type':'TouristDestination','name':'Plaine de l’Ain','description':m('dit'),'url':URL+lien(i,'accueil'),'includesAttraction':[{'@type':'TouristAttraction','name':LIEUX[q]['nom'],'url':URL+lien(i,q)} for q in K]})
  c=film('riviere',n('voir'),m('dit'),True).replace('class="film"','class="film court"',1)+mos(lieu(i,'perouges','P',(7,1),n='toits')+lieu(i,'ambronay','',(5,1))+lieu(i,'allymes','',(5,1),n='cour')+lieu(i,'albarine','P',(7,1),n='eau')+lieu(i,'chazey','P',(12,1))+lieu(i,'bugey','',(4,1),n='vignes')+lieu(i,'confluence','',(4,1),n='choeur')+lieu(i,'dombes','P',(4,1)))
  c+=mos(t(i,'portail',HT['t'][i],q3('Douze siècles, en onze récits.','Twelve centuries, in eleven stories.','十二个世纪，十一个故事。'),lien(i,'histoire'),'P',(6,1))+t(i,'fresque',SORT.X['aud'][i],SORT.X['audp'][i],lien(i,'agenda'),'P',(6,1)))+(VS2.carte([ACC[0]['c']],i,vers(i)) if NEUVES else '')+('' if NEUVES else ciel(ITI['fait'][i]+('' if i==2 else '.'),dict(ambronay='Ambronay',perouges='Pérouges',chazey='Chazey-sur-Ain',allymes='Les Allymes',confluence='La confluence',bugey='Le Bugey'),lien,i))
  if NEUVES:page(i,'voir',q3('Où aller dans la Plaine de l’Ain : onze lieux, avec l’utile','Where to go in the Plaine de l’Ain, near Lyon: eleven places','法国安省平原去哪里：十一处景点与实用信息'),q3('Pérouges, Ambronay, les Allymes, l’Albarine et sept autres lieux : horaires, prix, parking, toilettes, avec ou sans voiture.','Pérouges, Ambronay, Les Allymes, the Albarine and seven more places: opening times, prices, parking, toilets, with or without a car.','佩鲁日、Ambronay、Les Allymes、Albarine 河谷等十一处景点：开放时间、价格、停车、卫生间，自驾或不开车。'),UT.voir(i),'perouges')
  else:page(i,'voir',q3('Que voir dans la Plaine de l’Ain','What to see in the Plaine de l’Ain','法国安省平原景点'),m('dit'),c,'cloitre')
  page(i,'histoire',HT['titre'][i],HT['p'][i],frise(i,HT['t'][i],q3('Douze siècles, de l’abbaye d’Ambronay à la bataille de Meximieux.','Twelve centuries, from Ambronay abbey to the battle of Meximieux.','十二个世纪，从昂布罗奈修道院到梅克西米约之战。'),img,lien,LIEUX,leg),'abbatiale')
  page(i,'m44',M44.TITRE[i],M44.DESC[i],M44.page(i,SOURCES),'meximieux-ville')
  if NEUVES:page(i,'weekend',SEM.WT[i],SEM.WD[i],SEM.weekend(i,boite,lien(i,'venir')),'perouges-noel');page(i,'phone',SEM.PT[i],SEM.PD[i],SEM.phone(i),'pont');page(i,'balades',BAL.T[i],BAL.D[i],BAL.page(i,lien),'blyes-pont')
  if NEUVES:page(i,'itineraires',q3('Que faire en une journée à Pérouges et dans la Plaine de l’Ain','A day trip to Pérouges from Lyon: half a day, a day or a weekend','佩鲁日与法国安省平原：半日、一日与周末行程'),q3('Une demi-journée, une journée ou un week-end, en train ou en voiture : les heures, les adresses, le plan et le train du retour.','Half a day, a day or a weekend, by train or by car: the times, the addresses, the map and the train back.','半天、一天或周末，乘火车或自驾：时刻、地址、地图与回程火车。'),UT.itineraires(i),'colline')
  else:page(i,'itineraires',q3('Itinéraires d’un à trois jours dans la Plaine de l’Ain','One to three days in the Plaine de l’Ain, near Lyon','法国安省平原一至三日行程'),ITI['p'][i],haut(i,'abbaye' if NEUVES else 'route2',ITI['t'][i],q3('Des trajets courts. Suivez-les, ou coupez dedans.','Short drives. Follow them, or cut them down.','短途路线，可照走，也可删减。'))+parcours(i)+fin(i,TRAJ.X['t'][i],boite(lien(i,'venir'),n('venir'))),'route2')
  if NEUVES:page(i,'agenda',q3('Agenda de la Plaine de l’Ain : sorties, concerts, fêtes, brocantes','What’s on in the Plaine de l’Ain: concerts, festivals, markets','法国安省平原活动：音乐会、节庆与集市'),q3('Que faire aujourd’hui, ce week-end ou cet été dans la Plaine de l’Ain : plus de 150 dates, commune par commune, avec l’heure, le lieu et le prix.','What to do today, this weekend or this summer in the Plaine de l’Ain: over 150 dates, town by town, with the time, the place and the price.','今天、本周末或今年夏天在安省平原做什么：150 多个活动，附时间、地点与价格。'),UT.agenda(i),'galerie')
  else:page(i,'agenda',q3('Sorties dans la Plaine de l’Ain','What’s on in the Plaine de l’Ain','法国安省平原活动'),q3('Fêtes, expositions, visites et sorties dans la Plaine de l’Ain.','Events, exhibitions, visits and days out in the Plaine de l’Ain.','法国安省平原的节庆、展览与活动。'),(haut(i,'galerie',q3('Agenda','What’s on','近期活动'),q3('Fêtes, expositions, visites, commune par commune.','Events, exhibitions and visits, town by town.','节庆、展览与参观。')) if NEUVES else f'<h1 class="tit" style="padding-top:clamp(36px,4vw,60px)">{q3("Agenda","What’s on","近期活动")}</h1>')+SORT.tuiles(i,date)+SORT.ecoute(i)+f'<p class="src" style="padding:24px var(--m) 48px">{SORT.X["src"][i]}</p>','galerie',ld=SORT.schema(i,URL))
  for k,x,f_,a in(('manger','table','tarte','table'),('dormir','nuit','ruelle3','nuit')):
    page(i,k,(q3('Où manger dans la Plaine de l’Ain','Where to eat in the Plaine de l’Ain','法国安省平原美食'),q3('Où dormir dans la Plaine de l’Ain','Where to stay in the Plaine de l’Ain','法国安省平原住宿'))[k=='dormir'],AT[a],haut(i,f_,m(a),AT[a])+f'<section class="sec">{adresses(i,x)}<p style="margin-top:20px"><a class="plus" href="{lien(i,"selection")}">{m("comment")}</a></p></section>',f_)
  v=VENIR;page(i,'venir',q3('Venir dans la Plaine de l’Ain depuis Lyon et Genève','Getting to the Plaine de l’Ain from Lyon and Geneva','从里昂和日内瓦前往法国安省平原'),v['p'][i],haut(i,'toits' if NEUVES else 'route',v['t'][i],q3('À une demi-heure de Lyon, à une heure et demie de Genève.','Half an hour from Lyon, an hour and a half from Geneva.','距里昂半小时，距日内瓦一个半小时。'))+TRAJ.outil(i,LIEUX,img,duree,open(ICI+'/trajet.js').read())+f'<section class="sec pale deux"><div><h2>{v["route"][i][0]}</h2><p class="src">{v["route"][i][1]}</p></div><div><table><thead><tr><th>{v["h"][i]}</th><th>{v["x"][i]}</th><th>{v["y"][i]}</th></tr></thead><tbody>'+''.join(f'<tr><td><a href="{lien(i,q)}" lang="fr">{LIEUX[q]["nom"]}</a></td>'+''.join(f'<td>{duree(i)(x)}</td>' for x in LIEUX[q]['route'])+'</tr>' for q in K)+'</tbody></table></div></section>'+mos(t(i,'colline',n('lyon'),q3('Une journée en train.','A day out by train.','火车一日游。'),lien(i,'lyon'),'P',(6,1))+t(i,'archives2',n('geneve'),q3('En voiture, avec une étape.','By car, with a stop.','驾车，中途停留。'),lien(i,'geneve'),'P',(6,1)),'min(40vw,480px)')+(VS2.questions(i) if NEUVES else ''),'route')
  if NEUVES and i==0:page(0,'entreprises','Les entreprises de la Plaine de l’Ain, commune par commune','Qui fabrique, construit, transporte : les entreprises de dix salariés et plus de la Plaine de l’Ain, sur une carte.',UT.boites(),'ciel-lagnieu')
  elif NEUVES and i==1 and os.environ.get('BIZEN'):page(1,'entreprises',PORTES.E_['titre'][1],'Offices, workshops, warehouses and land between Lyon and Geneva, with prices and who to call. 16 places to bring a team.',__import__('bizen').page(),'ciel-parc')
  else:page(i,'entreprises',PORTES.E_['titre'][i],PORTES.E_['p'][i],PORTES.entreprises(i,lien),'ciel-parc')
  for q,f in PORTES.F.items():page(i,'e:'+q,('AIA d’Ambérieu-en-Bugey : avions militaires','AIA Ambérieu, France: military aircraft repair','AIA Ambérieu-en-Bugey：军用航空维修')[i] if q=='aia' else (f"{f['nom']} à {f['ville']} : {f['metier'][0][0].lower()+f['metier'][0][1:]}",f"{f['nom']}, {f['ville']}, France: {f['metier'][1][0].lower()+f['metier'][1][1:]}",f"{f['nom']}，{f['ville']}：{f['metier'][2]}")[i],f['phrase'][i]+('' if i==2 else ' ')+f['t'][1][i],PORTES.fiche(i,q,lien),PORTES.vue(q))
  page(i,'agences',q3('Agences de voyage : la Plaine de l’Ain','For travel agencies: the Plaine de l’Ain, France','旅行社合作：法国安省平原'),m('agP'),haut(i,'glycine',m('agT'),m('agP'))+f'<section class="duo">{img("jardin","(max-width:900px) 100vw,50vw",False,leg("jardin",i))}<div><h2>{m("f4")}</h2><p class="src"><a href="mailto:{W}">{W}</a></p><div style="margin-top:22px">{form(i)}</div></div></section>'+mos(lieu(i,'perouges','P',(6,1),n='place')+lieu(i,'ambronay','P',(6,1),n='cloitre2')+lieu(i,'albarine','',(4,1),n='pont')+lieu(i,'allymes','',(4,1))+t(i,'galette',m('table'),q3('La galette de Pérouges, faite ici depuis 1912.','The Pérouges galette, made here since 1912.','佩鲁日糖饼，自 1912 年起制作。'),lien(i,'perouges'),'P',(4,1)),'min(40vw,540px)'),'glycine')
  page(i,'tournages',TOURN.X['titre'][i],TOURN.X['desc'][i],(lambda x:x if not NEUVES else x[:x.index('<h2 class="tit">')]+UT.decors(i)+x[x.index('<section class="sec"><h2',x.index('<h2 class="tit">')):])(TOURN.tournages(i,lien,LIEUX,FILMS)),'cour' if NEUVES else 'ruelle')
  for q in('lyon','geneve'):
    t_,d_,_,_=DEP.textes(i,q,LIEUX,duree);page(i,q,t_,d_,DEP.depuis(i,q,LIEUX,duree,lien),'colline')
  s=SEL;page(i,'selection',q3('Comment on choisit nos adresses','How we choose our addresses','我们如何挑选推荐'),s['p'][i],haut(i,'fromagerie',s['t'][i],s['p'][i])+'<section class="sec"><div class="liste regles">'+''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in s['r'][i])+'</div></section>'+fin(i,s['e'][i],boite('mailto:'+W,m('f4'))),'fromagerie')
  mention=f'<a href="{lien(i,"photos")}">{q3("Voir chaque photo, son auteur et sa licence.","See every photo, its author and licence.","查看每张图片的作者与许可。")}</a>'
  for k,X in(('mentions',MENT),('confidentialite',tuple(m_+c_[1:] for m_,c_ in zip(CONFM,CONF)) if MES else tuple(m_+c_[1:] for m_,c_ in zip(CONFC,CONF)) if CPT else CONF)):
    page(i,k,n(k),X[i][0][1].split('</p>')[0],f'<section class="sec"><h1>{n(k)}</h1><div class="loi">'+''.join(f'<h2>{a}</h2><p>{b.replace(W,f"<a href=mailto:{W}>{W}</a>").replace("{PH}",mention)}</p>' for a,b in X[i])+'</div></section>')
  # Photos et licences : chaque image, son auteur, sa licence, sa page d'origine
  CC='https://creativecommons.org/publicdomain/zero/1.0/'+q3('deed.fr','deed.en','deed.zh-hans');LO='https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf'
  c=f'<section class="sec"><h1>{n("photos")}</h1><div class="loi"><p>{q3("Chaque photo ci-dessous a été placée par son auteur dans le domaine public (licence CC0) : on peut la copier, la modifier et la publier, sans demander et sans payer. On cite quand même l’auteur, par respect. Licences vérifiées le 29 décembre 2026 sur la page d’origine de chaque photo. Nous avons retouché la lumière, les couleurs et le grain.","Each photo below was placed in the public domain by its author (CC0): anyone may copy, change and publish it, without asking or paying. We name the author all the same, out of respect. Licences checked on 29 December 2026 on each photo’s original page. We adjusted light, colour and grain.","以下每张照片均由作者以 CC0 许可置于公有领域：可自由复制、修改与发布，无需征求同意或付费。出于尊重，我们仍注明作者。许可已于 2026 年 12 月 29 日在原始页面核实。我们调整了光线、色彩与颗粒。")} <a href="{CC}">{q3("Texte de la licence CC0","CC0 licence","CC0 许可")}</a></p><h2>{q3("Une photo vous pose problème ?","Is a photo a problem for you?","对某张照片有异议？")}</h2><p>{q3("Écrivez à","Write to","请致函")} <a href="mailto:{W}?subject=Photo">{W}</a>{q3(" en indiquant la photo. On la retire le temps de vérifier."," and tell us which one. We take it down while we check.","，并注明照片。核实期间我们会先将其撤下。")}</p></div><div class="cre">'
  for a,x in sorted(PHOTOS.P.items(),key=lambda z:leg(z[0],0)):c+=f'<div>{img(a,"(max-width:900px) 46vw,24vw",False,leg(a,i))}<h3>{leg(a,i)}</h3><p>{x["a"]}, <a href="{CC}">CC0</a><br><a href="https://commons.wikimedia.org/wiki/File:{quote(x["f"].replace(" ","_"))}" lang="fr">{html.escape(x["f"])}</a></p></div>'
  c+=f'</div></section><section class="sec"><h2>{q3("Nos photos","Our photos","我们的照片")}</h2><div class="loi" style="margin-top:14px"><p>{q3("Prises sur place par Visit Plaine, comme le film de la rivière. Lumière, couleurs et grain retouchés, rien d’ajouté ni d’effacé dans l’image. Droits réservés : écrivez-nous avant de les reprendre.","Taken here by Visit Plaine, like the river film. Light, colour and grain adjusted; nothing added to or removed from the scene. All rights reserved: please write to us before using them.","由 Visit Plaine 在当地拍摄，河流影片亦然。仅调整光线、色彩与颗粒，未增删画面内容。版权所有，转载前请先来信。")}</p></div><div class="cre">'
  for a in sorted(PHOTOS.NOUS,key=lambda z:leg(z,0)):c+=f'<div>{img(a,"(max-width:900px) 46vw,24vw",False,leg(a,i))}<h3>{leg(a,i)}</h3></div>'
  c+=f'</div></section><section class="sec pale"><h2>{q3("Vues du ciel et films","Aerial views and films","俯瞰图与影片")}</h2><div class="loi" style="margin-top:14px"><p>{q3("Images de l’IGN, BD ORTHO, sous Licence Ouverte 2.0, recadrées et éclaircies. Elles servent aussi aux films de la page d’accueil et de Business.","Images by IGN, France’s mapping agency (BD ORTHO), under Open Licence 2.0, cropped and brightened. The films on the home page are made from them.","图片来自法国国家地理院 IGN（BD ORTHO），开放许可 2.0，经裁剪与提亮。首页影片亦由此制作。")} <a href="{LO}">{q3("Texte de la Licence Ouverte","Open Licence","开放许可")}</a>, <a href="https://geoservices.ign.fr/bdortho">IGN</a></p></div></section>'
  page(i,'photos',n('photos'),q3('Chaque photo du site, son auteur et sa licence.','Every photo on the site, its author and licence.','本站每张图片的作者与许可。'),c)
  page(i,'plan',n('plan'),m('desc'),f'<section class="sec"><h1>{n("plan")}</h1><ul class="plan">'+''.join(f'<li><a href="{lien(i,q)}"{" lang=fr" if q in LIEUX else ""}>{LIEUX[q]["nom"] if q in LIEUX else n(q)}</a></li>' for q in ['accueil','voir']+K+['histoire','m44','itineraires','agenda']+([] if NEUVES else ['manger','dormir'])+['selection','venir','lyon','geneve','agences','tournages']+([q for q in FR if not(NEUVES and q=='commune')] if i==0 else [])+['entreprises']+['e:'+q for q in PORTES.F]+['photos','mentions','confidentialite'])+'</ul></section>')
  for k in K:
    d=LIEUX[k];A=DUO.get(k)
    ld=lambda de:{'@context':'https://schema.org','@type':'TouristAttraction','name':d['nom'],'description':brut(de),'url':URL+lien(i,k),'image':f'{URL}/medias/{d["ph"]}-1920.webp','geo':{'@type':'GeoCoordinates','latitude':PTS[k][1],'longitude':PTS[k][0]},'address':{'@type':'PostalAddress','addressLocality':COM_[k],'addressRegion':'Ain','addressCountry':'FR'}}
    if k=='perouges':
      p=VIEUX.PER[L[i]];c=haut(i,'perouges',q3('Pérouges','Pérouges','佩鲁日 Pérouges'),p['sous'],' lang="fr"' if i<2 else '')+duo(i,'tilleul',p['a'],p['ap'])+f'<section class="duo inv">{img("perouges-detour","(max-width:900px) 100vw,50vw",False,leg("perouges-detour",i))}<div><h2>{p["s"]}</h2><p>{p["sp"]}</p></div></section>'+duo(i,'galette',p['g'],p['gp'])+galerie(i,COURT.get(k,SUITE[k]))+f'<section class="noms s"><h2>{p["f"]}</h2>'+''.join(f'<div><b lang="fr">{a}</b><span>{b}</span></div>' for a,b in FILMS)+f'<p style="margin-top:24px;color:var(--g)"><a class="plus" style="color:var(--n)" href="{lien(i,"tournages")}">{n("tournages")}</a></p></section>';x_,de=p['titre'],p['desc']
    else:
      c=haut(i,d['ph'],'昂布罗奈 Ambronay' if (i,k)==(2,'ambronay') else d['nom'],d['phrase'][i],' lang="fr"' if (i,k)!=(2,'ambronay') else '')
      if A[0]:c+=duo(i,A[0],*d['a'][i])+duo(i,A[1],*d['b'][i],True)
      else:c+=bleu2(i,(d['a'][i],d['b'][i]))
      if SUITE[k]:c+=galerie(i,COURT.get(k,SUITE[k]))
      x_=d['nom']+', '+(d['sous'][i][0].lower()+d['sous'][i][1:] if i<2 else d['sous'][i]);de=d['phrase'][i]+('' if i==2 else ' ')+d['b' if k in('ambronay','bugey') else 'a'][i][1]
    if NEUVES and k=='perouges':
      page(i,k,x_,de,PER2.page(i,lien,recits(i,img,lien,LIEUX,k),SORT.B+VOIX[k][2],'https://www.google.com/maps/search/?api=1&amp;query='+quote(d['carte'])),'perouges',ld=ld(de));continue
    if NEUVES:c=c.replace('</section>','</section>'+UT.pratique(k,i),1)
    vx=dict(confluence='gourdans',bugey='sorlin').get(k,k)
    if vx in VOIX:c+=fin(i,q3('La visite audio','Audio tour','语音导览'),f'<p>{VOIX[vx][1][i]} {q3("L’écoute est gratuite.","The audio tour is free.","语音导览免费。")}</p>'+boite(SORT.B+VOIX[vx][2],q3('Écouter','Listen','收听')))
    c+=f'<section class="sec"><h2 style="margin-bottom:20px">{HT["t"][i]}</h2>{recits(i,img,lien,LIEUX,k)}</section>'
    c+=f'<section class="dep"><h2>{m("venirici")}</h2><dl>{ouv(i,k)}{TRAJ.court(i,k,duree,duree(i))}</dl><a class="bt" href="{lien(i,"venir")}?a={k}">{TRAJ.X["tous"][i]}</a> <a class="plus" style="color:var(--n);margin-left:20px" href="https://www.google.com/maps/search/?api=1&amp;query={quote(d["carte"])}" target="_blank" rel="noopener">{m("carte")}</a></section>'
    O=(K[K.index(k)+1:]+K[:K.index(k)])[:3];c+=mos(''.join(lieu(i,q,z,(4,1)) for q,z in zip(O,('P','',''))),'min(40vw,500px)')
    page(i,k,x_,de[:300],c,d['ph'],ld=ld(de))
# Vivre ici et Business : français seulement
z=lambda k,titre,desc,c,ph_:page(0,k,titre,desc,c,ph_)
z('vivre','Vivre dans la Plaine de l’Ain : marchés, déchèteries, sorties','Ce qui est ouvert aujourd’hui dans la Plaine de l’Ain : marchés, déchèteries, mairies, sorties et dates utiles.',VIVRE.accueil(lien,date),'pont')
for k in [x for x in ENTIER if isinstance(x,str) and x[:2]=='c:']:z(k,'','','',ENTIER[k]['ph'])
z('marches','Les marchés de la Plaine de l’Ain, jour par jour','Quel marché aujourd’hui, à quelle heure, sur quelle place : les marchés de la Plaine de l’Ain, du plus proche au plus loin.',UT.marches() if NEUVES else VIVRE.marches(lien),'rambert')
if NEUVES:
  z('dechets','Poubelles et déchèteries, Plaine de l’Ain : jours et horaires 2027','Le jour de collecte des 53 communes, les horaires des sept déchèteries, où jeter quoi et comment inscrire sa plaque.',UT.dechets(),'place')
  z('loisirs','Piscines, cinémas et bibliothèques de la Plaine de l’Ain','Ouvert ou fermé, prix et adresses : les piscines, les cinémas et les bibliothèques de la Plaine de l’Ain.',UT.loisirs(),'biblio')
  z('famille','Crèches, écoles, collèges et lycées de la Plaine de l’Ain','Les écoles des 53 communes, les crèches, et votre collège de secteur.',UT.famille(),'leyment-bois')
  z('transports','Trains, cars et minibus de la Plaine de l’Ain : les horaires','Les cars qui passent dans votre commune, les trains vers Lyon et le minibus Touquan, avec les prix.',UT.transports(),'argis')
  z('salles','Louer une salle dans la Plaine de l’Ain : prix et tailles','Onze salles à louer pour une fête, une association ou une réunion, de 20 à 1 200 personnes, avec les prix publiés.',UT.salles(),'meximieux-ville')
if not NEUVES:z('commune','Votre mairie : horaires et téléphone des 53 communes','Horaires, téléphone et vue du ciel de chacune des 53 communes de la Plaine de l’Ain.',VIVRE.communes(lien),'ciel-lagnieu')
z('sante','Se soigner dans la Plaine de l’Ain : pharmacies, garde, urgences','Les pharmacies les plus proches, les maisons de santé, les laboratoires et la garde du soir dans la Plaine de l’Ain.',UT.sante() if NEUVES else VIVRE.sante(lien),'passerelle')
z('demarches','Carte d’identité, passeport, carte grise : les démarches pas à pas','Les pièces à emporter, le prix, le délai et la mairie la plus proche, pour dix démarches dans la Plaine de l’Ain.',UT.demarches() if NEUVES else VIVRE.demarches(lien),'mairie')
z('business','Business dans la Plaine de l’Ain','Les entreprises, les projets et les gens qui font travailler la Plaine de l’Ain.',AFF.accueil(lien),'ciel-parc')
ENTIER.pop('parc',None) if NEUVES else None
z('parc','Parc industriel de la Plaine de l’Ain : la carte des entreprises','Le PIPA bâtiment par bâtiment : 244 établissements à Saint-Vulbas, Blyes et Sainte-Julie, leur métier, leur taille, leur adresse.',UT.parc() if NEUVES else PARC.page(lien),'ciel-parc')
z('actus','Actualités des entreprises de la Plaine de l’Ain','Safran, EDF, Transpolis, Ligne Roset : ce qui se prépare dans les entreprises de la Plaine de l’Ain.',AFF.actus(lien),'ciel-parc')
z('installer','S’installer dans la Plaine de l’Ain : locaux, terrains, prix, impôts','Bureaux, ateliers, entrepôts et terrains avec leur prix, les impôts des 53 communes, les aides et les étapes.',UT.installer() if NEUVES else AFF.installer(lien),'ciel-vulbas')
if NEUVES:z('seminaires','Séminaire près de Lyon : abbayes et châteaux de la Plaine de l’Ain','Deux abbayes, deux châteaux et une salle dans la cité de Pérouges pour réunir son équipe, avec les prix publiés.',UT.seminaires(),'cloitre')
if NEUVES:
  for _k,_f in FI.F.items():z('s:'+_k,_f['titre'],_f['desc'],FI.page(_k,UT),_f['ph'] or 'vignes')
z('rencontres','Rencontres entre entreprises de la Plaine de l’Ain','Rencontrer un voisin de zone, un fournisseur ou une école dans la Plaine de l’Ain.',AFF.rencontres(lien),'place')
# Aperçu de partage de visitplaine.fr : les Facebook, WhatsApp et autres ne suivent pas le script, ils lisent cette page. Repris de l'accueil français
APERCU=''.join(re.findall(r'<meta (?:name="description"|property="og:|name="twitter:)[^>]*>',open(R+'/fr/index.html').read().split('</head>')[0])).replace(f'{URL}/fr/"',f'{URL}/"')
# Racine : choisit la langue du visiteur ; adresses courtes /china, /france, /english
def saut(vers,js='',racine=False):return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Visit Plaine</title>{"" if OUVERT and PUBLIC else "<meta name=robots content=noindex>"}<link rel="canonical" href="{URL}{vers}"><link rel="icon" href="/icone.svg">{PREUVE+APERCU if racine else ""}{js}<noscript><meta http-equiv="refresh" content="0;url={vers}"></noscript></head><body style="font:18px/2 sans-serif;padding:40px"><a href="/en/">English</a><br><a href="/zh/">中文</a><br><a href="/fr/">Français</a></body></html>'
open(R+'/index.html','w').write(saut('/en/',"<script>const q=new URLSearchParams(location.search).get('lang'),n=(q||navigator.language||'en').slice(0,2).toLowerCase();location.replace('/'+(n=='fr'||n=='zh'?n:'en')+'/')</script>",True))
for a in L:open(f'{R}/{a}/perouges.html','w').write(saut(f'/{a}/perouges/',f"<script>location.replace('/{a}/perouges/')</script>"))
for a,b in(('china','zh'),('cn','zh'),('france','fr'),('english','en')):os.makedirs(f'{R}/{a}',exist_ok=True);open(f'{R}/{a}/index.html','w').write(saut(f'/{b}/',f"<script>location.replace('/{b}/')</script>"))
for a,b in(('en','living-here'),('zh','living-here')):os.makedirs(f'{R}/{a}/{b}',exist_ok=True);open(f'{R}/{a}/{b}/index.html','w').write(saut(f'/{a}/',f"<script>location.replace('/{a}/')</script>"))
if NEUVES:os.makedirs(R+'/fr/vivre-ici/ma-commune',exist_ok=True);open(R+'/fr/vivre-ici/ma-commune/index.html','w').write(saut('/fr/vivre-ici/',"<script>let c=new URLSearchParams(location.search).get('c');try{c=c||localStorage.commune}catch(e){}location.replace('/fr/vivre-ici/'+(c?'communes/'+c.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/[’' ]/g,'-')+'/':'#commune'))</script>"))
os.makedirs(R+'/business',exist_ok=True);open(R+'/business/index.html','w').write(saut('/fr/business/',"<script>location.replace((navigator.language||'fr').slice(0,2)=='fr'?'/fr/business/':'/en/business/')</script>"))
open(R+'/404.html','w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>404 | Visit Plaine</title><link rel="icon" href="/icone.svg"><link rel="stylesheet" href="/style.css?v={VER}"></head><body><main class="sec" style="min-height:100vh;display:grid;place-content:center;gap:26px;text-align:center"><a class="logo" href="/" style="margin:auto;color:var(--b)">Visit Plaine</a>'+''.join(f'<p lang="{a}">{M["nf"][j]} <a class="plus" href="/{a}/">{NOM["accueil"][j]}</a></p>' for j,a in enumerate(L))+'</main></body></html>')
if PUBLIC:json.dump(DATES,open(ICI+'/dates.json','w'),ensure_ascii=False,indent=0,sort_keys=True)
open(R+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'+''.join(f'<url><loc>{URL}{lien(i,k)}</loc><lastmod>{DATES[lien(i,k)][1]}</lastmod>'+''.join(f'<xhtml:link rel="alternate" hreflang="{"zh-Hans" if a=="zh" else a}" href="{URL}{lien(j,k)}"/>' for j,a in enumerate(L) if k not in FR)+'</url>' for i,k in PAGES if k not in CACHE)+'</urlset>')
open(R+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
for i,l in enumerate(L):
  X=[[NEUF.net(str(z)) for z in x] for x in NEUF.IX] if i==0 else []
  if NEUVES and i==0:X=CAD2.index(X,VI2.slug)
  if NEUVES:
    # les entrées de l'accueil Visiter, et celles de « Il me faut », servent à toutes les pages
    import ast
    j=open(f"{R}/accueil/visiter{('','-en','-zh')[i]}.js").read();a_=j.index('IX=[[')+3;Y=[[t_,(f'/{l}/'+u) if u[0]!='/' else u,w_,g_] for t_,u,g_,w_ in ast.literal_eval(j[a_:j.index(']]',a_)+2])];X=Y+X
  if NEUVES and i==0:
    X=[x for x in X if '/fr/business/?q=' not in x[1]];qu=__import__('urllib.parse').parse.quote
    X+=[[e[0],'/fr/business/parc-industriel/?q='+qu(e[0]),e[2]+' entreprise parc','Business'] for e in json.load(open(ICI+'/neuf/parc2.json'))['e']]+[[x['n'],'/fr/entreprises/?q='+qu(x['n']),x['m']+' entreprise '+x['c'],'Business'] for x in UT.PRO['boites']]+[[x['n'],'/fr/business/seminaires/'+(x.get('f','')+'/' if x.get('f') else '') if x.get('sel') else '/fr/vivre-ici/salles/','salle séminaire réunion '+x['c'],'Business' if x.get('sel') else 'Vivre ici'] for x in UT.PRO['salles']]
  X+=[[t_,u,d_,('Page','Page','页面')[i]] for j,k,t_,u,d_ in TITRES if j==i and k not in CACHE]
  if NEUVES:X=[[z.replace('/fr/vivre-ici/ma-commune/','/fr/vivre-ici/#commune') if isinstance(z,str) else z for z in x] for x in X]
  json.dump(X,open(f'{R}/accueil/recherche-{l}.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(PAGES),'pages','PUBLIC' if PUBLIC else 'APERÇU',len(ADR),'adresses')
