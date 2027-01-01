# -*- coding: utf-8 -*-
# Vivre ici, dessin en cartes : l'accueil et une page par commune. Les textes utiles sont aussi écrits dans la page, pour Google et pour un téléphone sans script.
# Une analyse d'eau notée S (sans objet) veut dire « non mesuré ce jour-là », pas « mauvais ».
import sys,json,re,os,unicodedata,html,math
import bd as BD
ICI=os.path.dirname(os.path.abspath(__file__));SITE=os.path.dirname(os.path.dirname(ICI))+'/'
import vivre as V
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));import photos as PHOTOS
r=lambda f:open(f,encoding='utf-8').read();ap=lambda s:s.replace("'",'’');e_=lambda s:html.escape(str(s),quote=False)
def slug(s):
  s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower();return re.sub(r"[’' ]",'-',s)
NOMS=[ap(m[0]) for m in V.mairies()]
def donnees(D):
  INF={ap(c['nom']):c for c in json.load(open(SITE+'moteur/communes_infos.json'))};RES={ap(k):v for k,v in json.load(open(SITE+'moteur/reseau.json'))['com'].items()}
  VER={ap(m['nom']):m for m in json.load(open(SITE+'moteur/mairies_verifiees.json'))};CARTE=json.load(open(ICI+'/carte.json'));TR=json.load(open(ICI+'/trains.json'))
  D=json.loads(ap(json.dumps(D,ensure_ascii=False)))
  JS='lundi mardi mercredi jeudi vendredi samedi dimanche'.split()
  def ancien(L):
    H=[[] for _ in range(7)];notes=[]
    for x in L:
      a,b=x.split(' : ',1);t=a.lower();I=[k for k,j in enumerate(JS) if j in t]
      if re.search(' à | au ',t) and len(I)==2:I=list(range(I[0],I[1]+1))
      n=re.findall(r'\((.*?)\)',b);b=re.sub(r'\(.*?\)','',b)
      R=[[int(p)+int(q or 0)/60,int(u)+int(v or 0)/60] for p,q,u,v in re.findall(r'(\d+) h(?: (\d\d))? à (\d+) h(?: (\d\d))?',b)]
      for k in I:H[k]+=R
      notes+=[a+' : '+z[0].lower()+z[1:] for z in n]
    return H,' '.join(notes)
  hm=lambda t:int(t[:2])+int(t[3:])/60
  COND={'Ambutrix':{6:'pair'},'Bettant':{6:'dernier'},'Charnoz-sur-Ain':{6:'impair'},'Château-Gaillard':{6:'1er'},'Douvres':{6:'1er'},'Le Montellier':{3:'impair',6:'pair'},'Rignieux-le-Franc':{6:'1er'},'Saint-Denis-en-Bugey':{6:'1er'},'Saint-Éloi':{3:'impair'},'Serrières-de-Briord':{6:'impair'},'Tenay':{6:'2e'},'Villieu-Loyes-Mollon':{6:'1er et 3e'}}
  dd=lambda *L:{x:[] for x in L}
  EXC={'Ambérieu-en-Bugey':{'2026-12-31':[[8,12]]},'Bettant':dd('2026-12-31'),'Briord':dd('2026-12-30','2026-12-31','2027-01-02'),'Douvres':dict(dd('2026-12-30','2026-12-31','2027-01-02'),**{'2027-01-09':[[9,12]]}),'Lagnieu':{'2026-12-31':[[8.5,12],[13.5,16.5]],'2027-01-02':[]},'Leyment':dd('2027-01-02'),'Meximieux':{'2026-12-31':[[7,13]],'2027-01-02':[]},'Serrières-de-Briord':dd('2026-12-31','2027-01-02'),'Torcieu':dd('2026-12-30','2026-12-31','2027-01-02','2027-01-04')}
  for k in ('Briord','Douvres','Lagnieu','Leyment','Meximieux','Serrières-de-Briord','Torcieu'):EXC[k]['2027-01-01']=[]
  NOTE={'Meximieux':'Le samedi est réservé aux habitants de Meximieux.','Blyes':'Samedi : permanence des élus.','Chaley':'Mercredi : sur rendez-vous.','Le Montellier':'Samedi : permanence des élus.','Villieu-Loyes-Mollon':'Samedi : sans l’urbanisme.','Tenay':'Samedi à confirmer : appelez avant.','Lhuis':'Le site de la mairie donne deux versions : appelez avant.','Saint-Vulbas':'Page de la mairie datée de 2018 : appelez avant.','Loyettes':'31 décembre : fermeture avancée possible, appelez avant.'}
  PH=dict(D['ph']);PH.update({'Lhuis':['ciel-lhuis','Vue du ciel, IGN'],'Briord':['ciel-briord','Vue du ciel, IGN']});PH.update({n:[k,PHOTOS.NOUS[k][0]] for n,k in {'Meximieux': 'meximieux-ville', 'Chazey-sur-Ain': 'chazey-chateau', 'Saint-Maurice-de-Rémens': 'remens-parc', 'Villieu-Loyes-Mollon': 'mollon-eau', 'Sault-Brénaz': 'sault-rhone', 'Blyes': 'blyes-pont', 'Leyment': 'leyment-champ', 'Villebois': 'villebois-plage', 'Serrières-de-Briord': 'serrieres-rhone', 'Rignieux-le-Franc': 'rignieux-pont', 'Saint-Jean-de-Niost': 'niost-riviere'}.items()})
  def ecoles(c):
    L=[]
    for x in c['ecoles']:
      n=x['nom_etablissement']
      if n.startswith('Section') or not x['telephone']:continue
      n=ap(n).replace('Ecole','École').replace(' primaire privée',' privée').replace('St ','Saint ').replace('élementaire','élémentaire');t=re.sub(r'(\d\d)(?=\d)',r'\1 ',x['telephone'].replace(' ',''));a=ap(x['adresse_1'] or '');L.append([n,t,a[:1].upper()+a[1:]])
    return L
  com={}
  for m in D['mai']:
    n=m[0];c=INF[n];v=VER[n];H,no=ancien(m[4]);ok=v['statut'] in('identique','différent')
    if ok:H=[[[hm(a),hm(b)] for a,b in v['horaires'][j]] for j in JS];no=''
    e=c['eau'];d=dict(p=D['ce'][n],pop=c['pop'],cp=c['cp'][0],ad=m[1],tel=m[2],site=(m[3] or '').replace('https://chateaugaillard01.fr/fr/','https://www.chateaugaillard01.fr/'),h=H,v=[v['date_lecture'],v['url']] if ok and n!='Saint-Vulbas' else None,note=NOTE.get(n,no),res=RES[n],ec=ecoles(c))
    if e:d['eau']=dict(d=e['date_prelevement'][:10],ok=e['conformite_limites_bact_prelevement'] in('C','S',None) and e['conformite_limites_pc_prelevement'] in('C','S',None),r=ap(e['nom_uge']).title(),nit=c['nitrates'] and re.sub(r'(,\d)0$',r'\1',c['nitrates']['resultat_alphanumerique']),dur=c['durete'] and round(c['durete']['resultat_numerique']))
    if n in COND:d['cond']=COND[n]
    if n in EXC:d['exc']=EXC[n]
    if n in PH:d['ph']=PH[n]
    com[n]=d
  # corrections relevees par l'etude : creches le matin aussi, Saint-Jean-de-Niost 19 h en hiver
  # les mêmes sorties que l'agenda, les mêmes marchés que la page des marchés
  import utile as UT
  ev=[];hs=lambda t:str(int(t[:2]))+' h'+('' if t[3:5]=='00' else ' '+t[3:5])
  for e in UT.evs():
    px=e.get('prix','');px='' if len(px)>28 else px
    q=', '.join(x for x in((hs(e['h_debut'])+(' à '+hs(e['h_fin']) if e.get('h_fin') else '')) if e.get('h_debut') else '',e.get('lieu','')) if x) or 'Horaire à venir'
    for x in(e.get('js') or [None]):ev.append([x or e['debut'],x or e['fin'],e['titre'],e['commune'],q,px,'/fr/agenda/#'+e['id'],'',e.get('photo','')])
  ev.sort(key=lambda e:e[0])
  mar=[[j+1,m['c'],m.get('a',''),'dès 8 h' if m.get('h_','').startswith('Dès') else 'le matin' if m.get('h_') else '',None if m.get('h_') else m['h'][j][0][0],None if m.get('h_') else m['h'][j][0][1]] for m in UT.VV['marches'] if not m.get('r') and not m.get('pause') for j in range(7) if m['h'][j]]
  hh_=lambda x:f'{int(x)} h'+(f' {round(x%1*60):02d}' if x%1 else '')
  for m in mar:
    if not m[3]:m[3]=hh_(m[4])+' à '+hh_(m[5])
  inf=[[a,b,c,'*' if 'éch' in a[:6] else ('Lagnieu' if 'Lagnieu' in d else 'Ambérieu-en-Bugey'),u] for a,b,c,d,u in D['inf']];inf=[x for x in inf if x[3]!='Lagnieu']+[['Pas de marché le 1er janvier','La place de la Liberté sera calme ce vendredi.','2027-01-01','Lagnieu','https://lagnieu.fr/']]
  inf[-1][1]='Le marché du vendredi reprend le 8 janvier.'
  VOIR={'Meximieux':[['Pérouges, sur la colline d’en face','La cité médiévale se rejoint à pied depuis la gare.','colline','/fr/perouges/'],['Meximieux 1944','La ville se souvient des soldats américains et français tombés ici. Le parcours se fait à pied.','plaque-merci','/fr/meximieux-1944/'],['Le tour de l’Aubépin','Un petit lac, un sentier tout autour : 1,2 km, une vingtaine de minutes.','aubepin','/fr/balades/'],['La montée au château','Par la vieille ville et l’église, jusqu’au parc. En haut : Pérouges, la plaine et, par temps clair, les Alpes.','meximieux-arc',''],['Le Longevent','Un ruisseau, de l’herbe et de grands arbres.','meximieux-ruisseau',''],['Un matin de givre','Une promenade sous les arbres, sans quitter la ville.','meximieux-givre','']],
  'Villieu-Loyes-Mollon':[['La plage de Mollon','Au bord de l’Ain, à l’ombre.','mollon-arbre',''],['La vue, depuis Loyes','La plaine en bas, le Bugey au fond.','loyes-vue',''],['L’église de Loyes','Au coucher du soleil.','loyes-eglise',''],['Le bois, au-dessus de Mollon','Au printemps, l’ail des ours fleurit.','mollon-ail',''],['L’étang de Fétan','Au-dessus de Villieu.','villieu-etang',''],['Le clocher de Mollon','Un dôme, et des tuiles en écailles.','mollon-clocher','']],
  'Ambérieu-en-Bugey':[['Le château des Allymes','Une forteresse du XIVe siècle, au-dessus de la ville.','allymes-mur','/fr/allymes/'],['La cascade','Tout près du Lac Bleu.','amberieu-cascade',''],['Le Lac Bleu','Sous les arbres, un matin d’hiver.','amberieu-lac','']],
  'Chazey-sur-Ain':[['Le château et son parc','Le parc est ouvert, on s’y promène librement.','chazey-vue','/fr/chazey/'],['L’étang de Chazey','Sur la route du château.','chazey-etang',''],['Au bord de l’Ain','La rivière, en novembre.','chazey-riviere','']],
  'Blyes':[['Le Ru du Gua','Une balade de 5 km, du prieuré au lac.','blyes-bois','/fr/balades/']],'Leyment':[['Le sentier de l’écureuil','Une boucle de 3,2 km, dans le bois.','leyment-bois','/fr/balades/']],
  'Lagnieu':[['Le chemin de Posafol','Il file dans la forêt.','lagnieu-automne','']],'Saint-Vulbas':[['Le parc des Lavandières','Un ruisseau sous les arbres.','vulbas-ruisseau','']]}
  IMG={'neige':'50% 60%','mairie':'50% 40%','argis':'50% 60%','rambert':'50% 45%','hotel':'45% 45%','clocher':'50% 60%','biblio':'50% 45%','place':'50% 60%','vignes':'50% 60%','brume':'50% 60%','archives':'55% 45%','colline':'50% 25%','plaque-merci':'50% 55%','fromagerie':'50% 60%','ciel-lhuis':'50% 50%','ciel-briord':'50% 50%','jardin':'50% 50%'}
  IMG.update({k:'50% 55%' for k in PHOTOS.NOUS});IMG.update({'loyes-eglise':'50% 40%','mollon-clocher':'50% 45%','meximieux-ville':'50% 70%','chazey-chateau':'50% 75%','lagnieu-parc':'50% 45%','rignieux-pont':'50% 80%','leyment-champ':'50% 75%','serrieres-rhone':'50% 40%','mollon-eau':'50% 45%'})
  im={k:[f'/medias/{k}-1280.webp',p] for k,p in IMG.items()}
  assert set(com)=={ap(x[0]) for x in CARTE['com']}
  return dict(com=com,mar=mar,ev=ev,pou=UT.VV['cal'],inf=inf,fer=D['fer'],sans=D['sans'],dec=D['dec'],fs=V.FS,tr={k:TR[k] for k in('mex-lyo','lyo-mex','amb-lyo','lyo-amb')},carte=[[ap(n),d] for n,d,*_ in CARTE['com']],voir=VOIR,im=im)
OIS='<svg class="ois" viewBox="4 34 214 122" aria-hidden="true"><path d="M30 38C80 36 118 58 134 93C150 82 168 80 184 84L216 91C176 92 152 104 132 124C102 153 56 161 6 147C52 147 88 134 112 111C100 79 72 53 30 38Z"/></svg>'
TETE=f'''<a class="saut" href="#contenu">Aller au contenu</a><header class="tete" id="tete"><div class="fine"><nav aria-label="Les trois parties du site"><a href="/fr/">Visiter</a><a href="/fr/vivre-ici/" aria-current="page">Vivre ici</a><a href="/fr/business/">Business</a></nav><div><a href="/fr/vivre-ici/" lang="fr" aria-current="true">FR</a><a href="/en/" lang="en">EN</a><a href="/zh/" lang="zh">中文</a></div></div>
<div class="barre"><a class="logo" href="/fr/vivre-ici/" aria-label="Visit Plaine, Vivre ici">{OIS}<span>Visit Plaine</span></a><nav class="rub" aria-label="Menu"><button data-v="com" aria-controls="menu" aria-expanded="false">Ma commune</button><button data-v="sor" aria-controls="menu" aria-expanded="false">Sortir</button><button data-v="mar" aria-controls="menu" aria-expanded="false">Les marchés</button><button data-v="bes" aria-controls="menu" aria-expanded="false">Il me faut</button></nav><div class="droite"><button class="ic loupe" aria-label="Chercher"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg></button><button class="ic burger" aria-label="Menu" aria-controls="menu" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="a" d="M3 8.5H21"/><path class="b" d="M3 15.5H21"/></svg></button></div></div></header><div class="menu" id="menu" hidden></div>'''
PIED=f'''<footer class="pied"><div><a class="logo" href="/fr/vivre-ici/">{OIS}<span>Visit Plaine</span></a><p>La Plaine de l’Ain, commune par commune. Site indépendant.</p></div><div><ul><li><a href="/fr/vivre-ici/">Vivre ici</a></li><li><a href="/fr/vivre-ici/marches/">Les marchés</a></li><li><a href="/fr/agenda/">L’agenda</a></li><li><a href="/fr/vivre-ici/demarches/">Les démarches</a></li><li><a href="/fr/vivre-ici/salles/">Louer une salle</a></li><li><a href="/fr/vivre-ici/loisirs/">Piscine, cinéma, livres</a></li></ul></div><div><ul><li><a href="/fr/">Visiter</a></li><li><a href="/fr/business/">Business</a></li><li><a href="/fr/plan-du-site/">Plan du site</a></li></ul></div><div class="src"><span>© Visit Plaine {__import__("datetime").date.today().year}</span><a href="mailto:contact@visitplaine.fr">Nous écrire</a><a href="/fr/mentions-legales/">Mentions légales</a><a href="/fr/confidentialite/">Confidentialité</a><a href="/fr/photos-et-licences/">Photos et licences</a></div></footer>
<nav class="bas3" aria-label="Les trois parties"><a href="/fr/">Visiter</a><a href="/fr/vivre-ici/" aria-current="page">Vivre ici</a><a href="/fr/business/">Business</a></nav><dialog id="feuille" aria-labelledby="ft"></dialog>'''
MAIL='mailto:contact@visitplaine.fr?subject=Une%20date%2C%20une%20erreur&body=Commune%20%3A%0AQuoi%20%3A%0AO%C3%B9%20%3A%0AQuand%20%3A%0APrix%20%3A%0ALien%20%3A%0A'
DIRE=f'<section class="sec"><div class="c g dire"><div><h2>Signaler une erreur</h2><p>Une date à ajouter ou un horaire à corriger : écrivez-nous.</p></div><a class="bt" id="mail" href="{MAIL}">Nous écrire</a></div></section>'
def photo_(n,sz,st='',vite=False):return f'<img src="/medias/{n}-1280.webp" srcset="/medias/{n}-800.webp 800w,/medias/{n}-1280.webp 1280w,/medias/{n}-1920.webp 1920w" sizes="{sz}" alt="" style="{st}"'+(' fetchpriority="high">' if vite else ' loading="lazy" decoding="async">')
JE=[('Un médecin, une pharmacie','sante/'),('Le jour des poubelles','dechets/'),('Un papier officiel','demarches/'),('Un marché','marches/'),('Une école, une crèche','famille/'),('Un train, un car','transports/')]
HOME='<style>'+r(ICI+'/vi/accueil.css')+'</style>'+f'''<main id="contenu" class="w"><section class="w-h" id="jour"><div class="w-im v">{photo_('meximieux-ville-s','(max-width:700px) 130vw,100vw','--p:50% 70%',True)}</div><div class="w-t"><p id="date"></p><h1 id="nom">Où habitez-vous ?</h1><p id="ciel" aria-live="polite" hidden></p>
<div id="choix"><div class="w-q"><label class="vh" for="qc">Votre commune ou votre code postal</label><input id="qc" type="text" autocomplete="off" enterkeyhint="search" placeholder="Commune ou code postal"><button id="pos">Me localiser</button></div><ul id="prop"></ul><p id="posm" role="status"></p></div><button id="autre" hidden>Changer de commune</button></div>
<nav class="w-v" aria-label="Dans cette page"><a href="#sortir">Sortir</a><a href="#bouger">Bouger</a><a href="#choisir">Emménager</a><a href="#besoins">Je cherche</a></nav></section>
<div class="w-s"><section class="w-o w-j" id="commune" hidden><h2 id="tj"></h2><dl id="rep"></dl><a class="w-l" id="lp"></a></section>
<p class="w-a" id="savoir"></p>
<!--AG-->
<section class="w-p" id="bouger">{photo_('crans-etang','100vw')}<div><h2>Et sinon, on fait quoi ?</h2><div class="w-b" role="group" aria-label="Loisirs"><button>Marcher</button><button>Nager</button><button>Un film</button><button>Lire</button></div><b id="lb"></b><p id="lq" aria-live="polite"></p><a class="w-l" id="lg"></a></div></section>
<section class="w-c" id="choisir"><div><h2>Vous ne savez pas où vous installer ?</h2><p class="w-n">Dites ce qui compte. La carte répond.</p><div class="w-b" role="group" aria-label="Ce qui compte"><button>Un train</button><button>Un marché</button><button>Une école</button><button>Le calme</button></div><p id="cq" aria-live="polite"></p><div id="cd" aria-live="polite"></div></div><div class="w-m" id="cm"></div><details class="w-az" id="autour"><summary>Les 53 communes, de A à Z</summary><ul>@@53@@</ul></details></section>
<section class="w-o w-e" id="besoins"><h2>Je cherche</h2><ul>{''.join(f'<li><a href="/fr/vivre-ici/{u}">{t}</a></li>' for t,u in JE)}</ul></section>
<p class="w-u"><span>Urgence</span><a href="tel:15"><b>15</b> SAMU</a><a href="tel:18"><b>18</b> Pompiers</a><a href="tel:17"><b>17</b> Police</a><a href="tel:112"><b>112</b> Europe</a></p>
<a class="w-f" href="mailto:contact@visitplaine.fr?subject=Une%20date%2C%20une%20erreur"><span>Une fête à annoncer, une erreur à corriger ?</span><b>Écrivez-nous</b></a></div></main>'''
COM=f'''<main id="contenu" class="co"><section class="haut"><div class="plan" aria-hidden="true"></div><div class="mot"><a class="retour" href="/fr/vivre-ici/#autour">Les 53 communes</a><h1 id="nom">Meximieux</h1><p><span id="pop"></span> <span class="ciel" id="ciel" aria-live="polite"></span></p><button class="bt cl" id="garde">En faire ma commune</button></div><p class="leg"></p></section><div class="auj-b"><section class="bento" id="bento" aria-label="Au quotidien"></section></div>
<section class="sec" id="sortir"><div class="tt"><h2>Sortir, ici et tout près</h2></div><div class="liste" id="so"></div></section><section class="sec" id="voir"><div class="tt"><h2 id="tv">À voir</h2></div><div class="voir"></div></section>
<section class="sec" id="autour"><div class="tt"><h2>Les communes voisines</h2></div><div class="vois" id="vo"></div></section>{DIRE}</main>'''

JR='lundi mardi mercredi jeudi vendredi samedi dimanche'.split()
hh=lambda x:f'{int(x)} h'+(f' {round(x%1*60):02d}' if x%1 else '')
pg=lambda x:hh(x[0])+' à '+hh(x[1])
de=lambda n:'du '+n[3:] if n[:3]=='Le ' else ('d’' if n[0] in 'AEIOUYÉÈÂÎ' else 'de ')+n
a_=lambda n:'au '+n[3:] if n[:3]=='Le ' else 'à '+n
km=lambda a,b:max(1,round(math.hypot((b[1]-a[1])*math.radians(1)*math.cos(math.radians((a[0]+b[0])/2)),(b[0]-a[0])*math.radians(1))*6371))
LIB=dict(pair='semaines paires',impair='semaines impaires',dernier='le dernier du mois',**{'1er':'le 1er du mois','2e':'le 2e du mois','1er et 3e':'le 1er et le 3e du mois'})
NIV=dict(TBC='très bon',BC='bon',CL='limité');NIV['-']='aucun'
MOI='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
dj=lambda s:(lambda a,m,d:f'{"1er" if d==1 else d} {MOI[m-1]} {a}')(*map(int,s.split('-')))
def commune(n,D):
  c=D['com'][n];g=lambda *x,k='':f'<article class="c g {k}">'+''.join(x)+'</article>';l=lambda x:f'<h2 class="l">{x}</h2>'
  T=''.join(f'<tr><th scope="row">{JR[i].capitalize()}</th><td>{", ".join(pg(z) for z in H) if H else "Fermée"}'+(f'<small>{LIB[c["cond"][i+1]].capitalize()}</small>' if H and i+1 in c.get('cond',{}) else '')+'</td></tr>' for i,H in enumerate(c['h']) if i<6 or H)
  B=g(l('La mairie'),f'<strong class="v">{e_(c["tel"])}</strong><p>{e_(c["ad"])}</p>',f'<table>{T}</table>' if any(c['h']) else '',f'<p>{e_(c["note"])}</p>' if c['note'] else '',k='mairie')
  M=[m for m in D['mar'] if m[1]==n];pr=min(D['mar'],key=lambda m:km(c['p'],D['com'][m[1]]['p']))
  B+=g(l('Le marché'),*([f'<strong class="v">{" et ".join(JR[m[0]-1].capitalize() for m in M)}</strong>']+[f'<p>{e_(m[3][:1].upper()+m[3][1:])}{", "+e_(m[2]) if m[2] else ""}.</p>' for m in M] if M else [f'<strong class="v">Pas de marché ici</strong><p>Le plus proche : {pr[1]}, le {JR[pr[0]-1]}, {pr[3]}.</p>']),k='mar')
  dn=min(D['dec'],key=lambda x:km(c['p'],D['com'][x[0]]['p']))
  B+=g(l('La déchèterie'),f'<strong class="v">{dn[0]}</strong>',*[f'<p>{JR[i].capitalize()} : {", ".join(pg(z) for z in H)}.</p>' for i,H in enumerate(dn[1]) if H],k='dec')
  if c.get('eau'):B+=g(l('L’eau du robinet'),f'<strong class="v">{"Conforme" if c["eau"]["ok"] else "À vérifier"}</strong><p>Contrôle du {dj(c["eau"]["d"])}.</p>',k='d2')
  B+=g(l('Le téléphone'),'<p>'+', '.join(f'{o} : {NIV[c["res"][k]]}' for k,o in(('OF','Orange'),('SFR0','SFR'),('BOUY','Bouygues'),('FREE','Free')))+'.</p>',k='d2')
  if c['ec']:B+=g(l('Les écoles'),*[f'<p>{e_(x[0])}, {x[1]}</p>' for x in c['ec']],k='d2')
  V6=sorted((km(c['p'],D['com'][x]['p']),x) for x in D['com'] if x!=n)[:6]
  pop=format(c['pop'],',').replace(',',' ')
  x=COM.replace('id="nom">Meximieux<',f'id="nom">{n}<').replace('<span id="pop"></span>',f'<span id="pop">{pop} habitants, {c["cp"]}.</span>')
  x=x.replace('id="bento" aria-label="Au quotidien"></section>',f'id="bento" aria-label="Au quotidien">{B}</section>').replace('id="vo"></div>','id="vo">'+''.join(f'<a class="c" href="/fr/vivre-ici/communes/{slug(y)}/"><b>{y}</b><span>À {k} km</span></a>' for k,y in V6)+'</div>')
  if c.get('ph'):
    p,t=c['ph'];x=x.replace('<section class="haut"><div class="plan"',f'<section class="haut"><img src="/medias/{p}-1280.webp" srcset="/medias/{p}-800.webp 800w, /medias/{p}-1280.webp 1280w, /medias/{p}-1920.webp 1920w" sizes="100vw" alt="{e_(t)}" style="--p:{D["im"][p][1]}" fetchpriority="high"><div class="plan"')
  else:
    sv='<svg viewBox="262 92 696 420" role="img" aria-label="'+n+' sur la carte des 53 communes">'+''.join(f'<path d="{d}"/>' for q,d in D['carte'] if q!=n)+''.join(f'<path class="on" d="{d}"/>' for q,d in D['carte'] if q==n)+'</svg>'
    x=x.replace('<section class="haut"><div class="plan" aria-hidden="true"></div>',f'<section class="haut sans"><div class="plan" aria-hidden="true">{sv}</div>')
  mr=(' Marché '+' et '.join('le '+JR[m[0]-1] for m in M)+'.') if M else ''
  return dict(t=f'{n} : mairie, horaires, marché, déchèterie',d=f'{n} ({c["cp"]}). Mairie : {c["ad"].split(",")[0]}, {c["tel"]}.{mr} Horaires, déchèterie, trains, eau, écoles et sorties.',c=TETE+x+PIED,js='commune',at=f' data-c="{n}"'+('' if c.get('ph') else ' class="clair"'),ph=(c.get('ph') or ['rambert'])[0],ld={'@context':'https://schema.org','@type':'CityHall','name':'Mairie '+de(n),'telephone':'+33 '+c['tel'][1:],'address':{'@type':'PostalAddress','streetAddress':c['ad'].split(',')[0],'postalCode':c['cp'],'addressLocality':n,'addressCountry':'FR'}})
def tout(D0):
  D=donnees(D0);L53=''.join(f'<li><a href="/fr/vivre-ici/communes/{slug(n)}/">{n}</a></li>' for n in D['com'])
  P={'vivre':dict(t='Vivre dans la Plaine de l’Ain : mairies, marchés, sorties',d='Votre mairie, le marché, la déchèterie, les trains et les sorties, commune par commune : les 53 communes de la Plaine de l’Ain.',c=TETE+HOME.replace('<!--AG-->',BD.bloc('vivre',0,'sortir')).replace('@@53@@',L53)+PIED,js='home',at='',ph='meximieux-ville',ld=None)}
  for n in D['com']:P['c:'+slug(n)]=commune(n,D)
  import utile as UT
  LO=json.dumps([{k:x[k] for k in('g','h') if x.get(k)} for x in UT.VV['loisirs']],separators=(',',':'))
  A=SITE+'accueil/';J='const D='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';'
  open(A+'vivre-data.js','w').write(J);b=r(ICI+'/vi/base.js')
  for k in('home','commune'):open(A+f'vivre-{k}.js','w').write(b+'\n{'+r(ICI+f'/vi/{k}.js').replace('@@LO@@',LO)+'}')
  return P
def css():return r(ICI+'/vi/base.css')+r(ICI+'/vi/home.css')+'@media(max-width:699px){.co .haut.sans{height:424px}.co .haut.sans .plan{height:158px}}.toutes{margin-top:var(--e)}.tete.blanc{background:var(--fond)}.pied{background:none!important;border-top:1px solid var(--l)}.toutes summary::-webkit-details-marker{display:none}.toutes summary:after{content:"";flex:none;width:9px;height:9px;margin-right:4px;border:solid var(--g);border-width:0 2px 2px 0;transform:rotate(45deg)}.toutes [open]>summary:after,.toutes[open]>summary:after{transform:rotate(225deg)}.toutes summary{list-style:none;display:flex;justify-content:space-between;align-items:center;cursor:pointer;font-weight:600;min-height:28px}.toutes ul{columns:2;column-gap:20px;margin-top:12px}.toutes a{display:flex;align-items:center;min-height:44px;line-height:1.2}.toutes a:hover{text-decoration:underline;text-underline-offset:4px}@media(min-width:700px){.toutes ul{columns:4}.toutes a{min-height:36px}}.bento strong.v{display:block;font-weight:400}.faut{display:block!important}.six{display:grid;grid-template-columns:1fr;gap:0;background:#fff;border-radius:var(--r);padding:4px 18px}.six .c{min-height:58px;padding:12px 0!important;border-radius:0;background:none;justify-content:center;text-align:left}.six .c+.c{border-top:1px solid var(--l)}@media(min-width:700px){.six{grid-template-columns:1fr 1fr;column-gap:40px;padding:8px 30px}.six .c:nth-child(2){border-top:0}.six .c{min-height:70px}}.q4:empty{display:none}.auj:has(.q4:empty){padding-bottom:0}'
