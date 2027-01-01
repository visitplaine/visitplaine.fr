# -*- coding: utf-8 -*-
# Les pages utiles : un outil dans le premier écran, la réponse chez nous. Français d'abord.
import os,json,hashlib
from blocs import img,leg
import trad as TD
ICI=os.path.dirname(os.path.abspath(__file__));U=ICI+'/ut/';SITE=os.path.dirname(os.path.dirname(ICI));r=lambda f:open(U+f,encoding='utf-8').read()
def ecrit(nom,x):
  open(f'{SITE}/accueil/{nom}','w',encoding='utf-8').write(x);return f'/accueil/{nom}?v={hashlib.md5(x.encode()).hexdigest()[:8]}'
def feuille(*n):
  return f'<link rel="stylesheet" href="{ecrit("u-"+n[-1]+".css","".join(r(x+".css") for x in n))}">'
SUF=('','-en','-zh')
def tete(ph,h,p,pos='',i=0):return f'<section class="tetiere">{img(ph,"100vw",True,leg(ph,i),pos)}<div><h1>{h}</h1>'+(f'<p>{p}</p>' if p else '')+'</div></section>'
def parc():
  D=json.load(open(ICI+'/parc2.json'));js=ecrit('u-parc.js','const PARC='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n'+r('parc.js'))
  ch=''.join(f'<button data-m="{k}" aria-pressed="{"true" if k<0 else "false"}">{t}</button>' for k,t in((-1,'Tous'),(0,'Fabriquer'),(1,'Transporter'),(2,'Vendre en gros'),(4,'Construire'),(5,'Étudier'),(3,'Traiter les déchets'),(6,'Servir')))
  return feuille('base','parc')+f'''<div class="u pq">{tete("ciel-parc","Qui est où, dans le parc","")}<div class="outil carte_ ou"><label for="pq" class="vh">Chercher une entreprise ou un métier</label><input class="champ_" id="pq" type="search" autocomplete="off" placeholder="Une entreprise, un métier, une allée"></div>
<div class="bloc" style="padding-top:14px"><div class="ch" role="group" aria-label="Métier">{ch}</div></div>
<div class="bloc gr" style="padding-top:14px"><div class="plan_"><svg role="img" aria-label="Plan du parc industriel, bâtiment par bâtiment"></svg><div class="zo"><button class="plus_" aria-label="Agrandir">+</button><button class="moins" aria-label="Réduire">−</button></div></div><div class="fi" aria-live="polite" hidden></div><div class="carte_ li_"><p class="nb_"></p><div class="lignes li"></div><button class="b cl pl_"></button><div class="leg_"><span>Occupant connu</span><span>À cette adresse</span><span>Occupant à confirmer</span></div></div></div>
<p class="src">Entreprises : registre Sirene, 30 décembre 2026. Sans les loueurs de murs ni les sociétés de placement. Bâtiments : IGN et Référentiel national des bâtiments. Terrains : © contributeurs OpenStreetMap. L’effectif manque quand l’État ne le publie pas. Une erreur ? <a class="plus" href="mailto:contact@visitplaine.fr?subject=Carte%20du%20parc">Écrivez-nous</a>.</p><div class="bas_"></div></div><script src="{js}" defer></script>'''

# ---- l'agenda : dates relevées une par une, fiche chez nous, source en petit
import re,unicodedata
TYP=lambda s:re.sub(r"(\d) (?=(?:h|km|m|ans|min)\b|€)",'\\1\u00a0',re.sub(r' ([;:!?»])','\u00a0\\1',s.replace("'",'’').replace('« ','«\u00a0').replace(' - ',', '))) if isinstance(s,str) else s
SLUG=lambda s:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',s.lower().replace('œ','oe')).encode('ascii','ignore').decode()).strip('-')
PHO=((r'Abbaye d.Ambronay','abbatiale'),(r'Château des Allymes','allymes-vue'),(r'cité|École de Pérouges','perouges-detour'),(r'Clos Quinat','loyes-vue'),(r'Château de Loyes','loyes-vue'),(r'Parc du château','remens-parc'))
TXA=['''const TX={loc:'fr-FR',h:(a,b)=>a==0&&!b?'minuit':a+'\u00a0h'+(b?'\u00a0'+String(b).padStart(2,'0'):''),v:'En visite',ha:'J’habite ici',to:'Tout',tout:'Toutes les dates',auj:'Aujourd’hui',we:'Ce week-end',sem:'7 jours',genres:'Tous les genres',gratuit:'Gratuit',enfants:'Avec les enfants',partout:'Toute la Plaine',G:{Expo:'Exposition','Marché':'Brocante, marché'},voir:'Horaire à venir',a:'à',n:n=>n+(n>1?' sorties':' sortie'),jusqu:'Jusqu’au',fermer:'Fermer',quand:'Quand',ou:'Où',prix:'Prix',du:(a,b)=>'Du '+a+' au '+b,pasprix:'Pas encore annoncé.',aller:'Y aller',appeler:'Appeler',reserver:'Réserver',cal:'Dans mon calendrier',envoyer:'Envoyer',copie:'Copié',src:'Source :',avant:'À savoir',conf:'Date ou horaire à confirmer avant de venir.'};''',
'''const TX={loc:'en-GB',h:(a,b)=>a+':'+String(b||0).padStart(2,'0'),v:'Visiting',ha:'Living here',to:'All',tout:'Any date',auj:'Today',we:'This weekend',sem:'7 days',genres:'All types',gratuit:'Free',enfants:'With children',partout:'The whole area',G:{Expo:'Exhibition','Marché':'Market','Vie locale':'Local life',Concert:'Concert','Fête':'Festival',Enfants:'Children',Spectacle:'Show',Sport:'Sport','Cinéma':'Cinema',Visite:'Tour'},voir:'Time to come',a:'to',n:n=>n+(n>1?' events':' event'),jusqu:'Until',fermer:'Close',quand:'When',ou:'Where',prix:'Price',du:(a,b)=>'From '+a+' to '+b,pasprix:'Not announced yet.',aller:'Get there',appeler:'Call',reserver:'Book',cal:'Add to my calendar',envoyer:'Send',copie:'Copied',src:'Source:',avant:'Good to know',conf:'Check the date or time before you come.',vo:'In French'};''',
'''const TX={loc:'zh-CN',h:(a,b)=>a+':'+String(b||0).padStart(2,'0'),v:'来旅游',ha:'本地居民',to:'全部',tout:'所有日期',auj:'今天',we:'本周末',sem:'7 天内',genres:'全部类型',gratuit:'免费',enfants:'带孩子',partout:'整个平原',G:{Expo:'展览','Marché':'集市','Vie locale':'本地生活',Concert:'音乐会','Fête':'节庆',Enfants:'儿童',Spectacle:'演出',Sport:'体育','Cinéma':'电影',Visite:'参观'},voir:'时间待定',a:'至',n:n=>n+' 个活动',jusqu:'展期至',fermer:'关闭',quand:'时间',ou:'地点',prix:'价格',du:(a,b)=>a+'至'+b,pasprix:'尚未公布。',aller:'前往',appeler:'致电',reserver:'预订',cal:'加入日历',envoyer:'发送',copie:'已复制',src:'来源：',avant:'须知',conf:'出发前请确认日期或时间。',vo:'法语名称'};''']
def evs(i=0):
  d=json.load(open(U+'agenda.json',encoding='utf-8'));o=[];ids=set()
  for e in d:
    e={k:TYP(v) if k not in('source','reserver','debut','fin','h_debut','h_fin','releve') else v for k,v in e.items()}
    if e['lieu'] in('Village','Lieu non précisé'):e['lieu']=None
    if e['adresse'] and re.fullmatch(r'\d{5} .*',e['adresse']):e['adresse']=None
    if e['adresse']:e['adresse']=re.sub(r', \d{5} .*$','',e['adresse'])
    k=SLUG(e['titre'])
    if k in ids:k+='-'+SLUG(e['commune'])
    if k in ids:k+='-'+e['debut']
    ids.add(k);e['id']=k;x=e.pop('dates',None)
    if x:e['js']=x
    if e.pop('precision_carte','')=='commune' or not e.get('lat'):e.pop('lat',0);e.pop('lon',0)
    f=next((b for a,b in PHO if e['lieu'] and re.search(a,e['lieu'])),0)
    if f:e['photo']=f
    t=e.get('note') or ''
    if 'joueurs' in t:e['une_phrase']+=' '+t
    if 'ouverture des portes' in t:e['une_phrase']=(e['une_phrase'] or '')+' L’heure donnée est celle de l’ouverture des portes.'
    if re.search('ne donne pas l’année|à confirmer|à vérifier',t+(e.get('jours_heures') or '')):e['conf']=1
    if e.get('jours_heures'):e['jours_heures']=re.sub('.;.ensuite, à vérifier','',e['jours_heures'])
    e.pop('note',0);e['v']=1 if e.pop('touriste',0) else 0;
    if re.match('Vœux|Cérémonie des v',e['titre']):e['np']=1
    if e['debut']==e['fin'] and re.fullmatch(r'(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche) \S+ \S+',TD.N(e.get('jours_heures') or '')):e.pop('jours_heures')
    if i:
      e['vo']=e['titre']
      for z in('titre','une_phrase','prix'):e[z]=TD.t(e.get(z),i)
      z=TD.N(e.get('jours_heures') or '')
      if z in TD.M:e['jours_heures']=TD.M[z][i-1]
      elif z:
        assert e.get('h_debut') or not re.search(r'\d h',z),z
        assert re.match('(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche) \\d+|du ',z),z
        e.pop('jours_heures')
    o.append({a:b for a,b in e.items() if b not in(None,False,'',0)})
  return o
# ---- à faire cette semaine, et au cinéma : règle de choix dans ut/semaine.js, phrases dans ut/semaine.json, séances par cine.py
SXT=(dict(et=' et ',res=', réserver',a="n=>n>1?'Voir les '+n+' autres films':'Voir l’autre film'",nav=('Cette semaine','Cinéma','Toutes les dates'),s='À faire cette semaine',c='Au cinéma cette semaine',h='Meximieux.',t='Touchez une séance pour réserver.',p='Voir le programme',v='Voir les séances',d='Toutes les dates',dans='Dans cette page',src='Séances de L’Horloge relevées le {} sur cinehorloge.fr.'),
dict(et=' and ',res=', book',a="n=>n>1?'See the '+n+' other films':'See the other film'",nav=('This week','Cinema','All dates'),s='This week',c='At the cinema this week',h='Meximieux.',t='Tap a showing to book. Films are in French, except VOST: original language, French subtitles.',p='See the programme',v='See the showings',d='All dates',dans='On this page',src='L’Horloge showings checked on {} on cinehorloge.fr.'),
dict(et='和',res='，预订',a="n=>'查看另外 '+n+' 部影片'",nav=('本周','电影','所有日期'),s='本周推荐',c='本周影院',h='Meximieux。',t='点击场次即可预订。影片为法语；标有 VOST 的为原声，配法语字幕。',p='查看排片',v='查看场次',d='所有日期',dans='本页内容',src='L’Horloge 场次于 {} 核对自 cinehorloge.fr。'))
def semaine(i):
  x=SXT[i];C=json.loads(r('cinema.json'));a,m,j=map(int,C['releve'].split('-'))
  q=(f"{'1er' if j==1 else j} {'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()[m-1]} {a}",f"{j} {'January February March April May June July August September October November December'.split()[m-1]} {a}",f'{a} 年 {m} 月 {j} 日')[i]
  S={k:{a:(b[i] if isinstance(b,list) else b) for a,b in v.items()} for k,v in json.loads(r('semaine.json')).items()};J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
  js=f"const SEMAINE={J(S)},CINE={J(C['seances'])},SX={{rel:{J(C['releve'])},et:{J(x['et'])},res:{J(x['res'])},autres:{x['a']}}};\n"+r('semaine.js')
  b=f'''<nav class="aller_" aria-label="{x['dans']}"><a href="#semaine">{x['nav'][0]}</a><a href="#cinema">{x['nav'][1]}</a><a href="#dates">{x['nav'][2]}</a></nav>
<section class="bloc sec s_sem" id="semaine"><h2>{x['s']}</h2><div class="belles"></div></section>
<section class="bloc sec" id="cinema"><h2>{x['c']}</h2><div class="salles"><div class="carte_"><h3>L’Horloge</h3><p>{x['h']} <span class="cin_">{x['t']}</span></p><div class="films"></div><button class="b cl tous"></button><a class="b cl prog" hidden href="https://www.cinehorloge.fr/cinema/cette-semaine/" target="_blank" rel="noopener">{x['p']}</a></div><div class="carte_"><h3>Ciné Festival</h3><p>Ambérieu-en-Bugey, 3 avenue de Verdun{'。' if i==2 else '.'}</p><a class="b cl" href="https://www.cinefestival.fr/seances/" target="_blank" rel="noopener">{x['v']}</a></div></div></section>
<section class="bloc sec" id="dates"><h2 style="margin-bottom:16px">{x['d']}</h2></section>'''
  return js,b,x['src'].format(q)
def agenda(i=0):
  SJ,SB,SS=semaine(i)
  E=evs(i);js=ecrit('u-agenda'+SUF[i]+'.js','const AGENDA='+json.dumps(E,ensure_ascii=False,separators=(',',':'))+';\n'+TXA[i]+SJ+(TD.js(r('agenda.js'),i)[0] if i else r('agenda.js')))
  Q_=lambda x:x[0].upper()+x[1:]
  F=json.load(open(U+'agenda-avenir.json',encoding='utf-8'))
  av=''.join(f'<div><b>{TYP(x["titre"])}</b><i>{x["mois_habituel"].capitalize()}</i><span>{TYP(x["commune"])}. {TYP(x["une_phrase"])}</span></div>' if not i else f'<div><b>{TD.t(TYP(x["titre"]),i)}</b><i>{TD.t(TYP(x["mois_habituel"].capitalize()),i)}</i><span>{TYP(x["commune"])}. {TD.t(TYP(x["une_phrase"]),i)}</span></div>' for x in F)
  ld=[{'@context':'https://schema.org','@type':'Event','name':e['titre'],'startDate':(e['js'][0] if e.get('js') else e['debut'])+('T'+e['h_debut']+':00' if e.get('h_debut') else ''),'endDate':e['fin'],'location':{'@type':'Place','name':e.get('lieu') or e['commune'],'address':{'@type':'PostalAddress','streetAddress':e.get('adresse',''),'addressLocality':e['commune'],'addressCountry':'FR'}},'description':e.get('une_phrase',e['titre']),'eventAttendanceMode':'https://schema.org/OfflineEventAttendanceMode','eventStatus':'https://schema.org/EventScheduled'} for e in E if e['genre']!='Vie locale'][:60]
  h=f'''<div class="u agp">{tete("perouges-detour","Quoi faire, et quand","La plupart des sorties sont en français." if i else "",i=i)}<!--SEM--><div class="outil carte_"><div class="qui"></div><div class="ch quand" role="group" aria-label="Quand"></div><div class="fls"><div class="fl"><label class="vh" for="agc">Commune</label><select id="agc"></select></div><div class="fl"><label class="vh" for="agg">Genre</label><select id="agg"></select></div></div></div>
<div class="bloc q2" style="padding-top:12px"><p class="nb_" role="status"></p><div class="li"></div><div class="zero" hidden><h3>Rien d’annoncé avec ces choix</h3><p>Essayez une autre date ou toute la Plaine.</p></div><button class="b bl plus_j">La suite</button></div>
<section class="bloc"><h2>Les grands moments</h2><div class="gm_"><button data-aller="2027-06" data-c="Saint-Maurice-de-Rémens">{img("remens-parc","(max-width:900px) 100vw,40vw",False,"Le parc du château, Saint-Maurice-de-Rémens")}<div><small>Du 22 au 29 juin</small><h3>Le Printemps de Pérouges</h3><p>Huit soirs dans le parc du château : Rod Stewart, Vianney, Feu! Chatterton, Kool &amp; The Gang.</p></div></button><button data-aller="2027-01" data-g="Fête">{img("vignes","(max-width:900px) 100vw,30vw",False,"Les vignes du Bugey")}<div><small>Les 16, 17, 23 et 24 janvier</small><h3>La Saint-Vincent</h3><p>Les vignerons font la fête à Vaux, Douvres, Lagnieu et Saint-Sorlin.</p></div></button><a href="/fr/ambronay/">{img("abbatiale","(max-width:900px) 100vw,30vw",False,"L’abbatiale d’Ambronay")}<div><small>En septembre, dates à venir</small><h3>Le Festival d’Ambronay</h3><p>La musique ancienne dans l’abbaye, trois week-ends de suite.</p></div></a></div></section>
<section class="bloc enc"><h2>En ce moment, et pour longtemps</h2><div class="lon"></div></section>
<section class="bloc"><h2>Les dates qu’on attend</h2><div class="carte_ lignes">{av}</div></section>
<section class="bloc"><div class="carte_"><h3>Vous organisez quelque chose ?</h3><p style="margin:8px 0 0">Envoyez la date, le lieu et le prix. C’est gratuit.</p><div class="bs"><a class="b" href="mailto:contact@visitplaine.fr?subject=Une%20date%20pour%20l%E2%80%99agenda&body=Quoi%20%3A%0AQuand%20%3A%0AO%C3%B9%20%3A%0APrix%20%3A%0A">Envoyer une date</a><a class="b cl" href="/fr/vivre-ici/marches/">Les marchés de la semaine</a></div></div></section>
<p class="src">Dates relevées le 30 décembre 2026 sur les sites des communes, des salles et des associations. Une date peut changer : la source est sur chaque fiche.</p><div class="bas_"></div><dialog aria-label="La sortie"></dialog></div>'''
  if i:h=TD.html(h.replace('<a class="b cl" href="/fr/vivre-ici/marches/">Les marchés de la semaine</a>','').replace(av,'<!--AV-->'),i).replace('<!--AV-->',av);h=re.sub(r"mailto:contact@visitplaine.fr\?subject=Une%20date[^\"]*","mailto:contact@visitplaine.fr?subject="+("","A%20date","%E6%B4%BB%E5%8A%A8")[i],h)
  h=h.replace('<!--SEM-->',SB).replace('</p><div class="bas_">',' '+SS+'</p><div class="bas_">')
  return feuille('base','agenda')+h+f'''<script src="{js}" defer></script><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False,separators=(",",":"))}</script>'''

# ---- Vivre ici : les pages qui répondent sur place
VV=json.load(open(U+'vivre.json',encoding='utf-8'));PLAT=json.load(open(U+'plat.json',encoding='utf-8'))
def base53(D):
  PLAT['com']=[[a.replace("'",'’'),b] for a,b in PLAT['com']]
  for n,c in D['com'].items():
    for x in c['ec']:
      if re.match('Coll|Lyc',x[0]):continue
      VV['enfance'].append(dict(n=TYP(x[0]),c=n,g='ecole',i=[['Classes',TYP(str(x[1]))+'.']]))
  return ecrit('u-53.js','const P53='+json.dumps(dict(plat=PLAT,fer=D['fer'],com={n:c['p']+[c['tel'],c['ad'].split(',')[0]] for n,c in D['com'].items()}),ensure_ascii=False,separators=(',',':'))+';')
B53=''
def lx(L,i):
  # un lieu dans l'autre langue ; les adresses restent en français
  return L if not i else [{**x,**{k:TD.t(x[k],i,k!='a') for k in('n','s','a','lg') if x.get(k)},**({'u':TD.lien(x['u'],i)} if x.get('u') else {}),'i':[[TD.t(a,i),TD.t(b,i)] for a,b in x.get('i',[])]} for x in L]
def fixe(L):
  # la même liste, écrite dans la page : lisible sans script, et par les moteurs de recherche. lieux.js la remplace.
  J=('lundi','mardi','mercredi','jeudi','vendredi','samedi','dimanche');e=lambda x:str(x).replace('&','&amp;').replace('<','&lt;');hh=lambda x:f'{int(x)} h'+(f' {round(x%1*60):02d}' if x%1 else '');o=''
  for x in L:
    H=[(J[k],' et '.join(f'{hh(a)} à {hh(b)}' for a,b in v)) for k,v in enumerate(x.get('h') or []) if v]
    p=[x.get('s'),x.get('px'),x.get('a'),', '.join(f'{a} {b}' for a,b in H)]+[f'{a} : {b}'.rstrip('.') for a,b in x.get('i',[]) if not(x.get('s') and b.rstrip('.')==x['s'])]+[x.get('t')]
    o+=f'<li><b>{e(x["n"])}</b>, {e(x["c"])}. '+' '.join(e(q).rstrip('.')+'.' for q in p if q)+'</li>'
  return '<ul class="fixl_">'+o+'</ul><noscript><style>.fixl_{max-height:none!important}</style></noscript>'
def fixe_dem():
  e=lambda x:str(x).replace('&','&amp;').replace('<','&lt;');li=lambda t,L:f'<p>{t} : {e(" ; ".join(y.rstrip(".") for y in L))}.</p>' if L else ''
  return '<div class="fixl_">'+''.join(f'<h2>{e(x["n"])}</h2>{li("Les étapes",x.get("e"))}{li("Les pièces",x.get("p"))}' for x in VV['dem'])+'</div>'
FIXE=dict(marches='marches',dechets='dech',demarches='fs',sante='sante',loisirs='loisirs',famille='enfance',installer='offres',boites='boites',salles='salles')
def util(nom,cles,corps,css=('base','lieux'),sup='',extra='',i=0):
  js=ecrit(f'u-{nom}{SUF[i]}.js','(()=>{'+js_(r('commun.js')+r('lieux.js'),i)+'const V='+json.dumps({k:lx(VV[k],i) if i else VV[k] for k in cles},ensure_ascii=False,separators=(',',':'))+';\n'+extra+js_(r(f'p-{nom}.js'),i)+'})();')
  corps=TD.html(corps,i)
  if nom in FIXE and not i:
    assert corps.count(LX)==1,nom;corps=corps.replace(LX,LX[:-6]+fixe(VV[FIXE[nom]])+'</div>')
    if nom=='demarches':z='aria-live="polite"></div>\n<section class="fs_"';assert corps.count(z)==1;corps=corps.replace(z,'aria-live="polite">'+fixe_dem()+'</div>\n<section class="fs_"')
  return feuille(*css,'p-'+nom)+corps+f'<script src="{B53}" defer></script>{sup}<script src="{js}" defer></script>'
OUTIL='<div class="outil carte_"></div>';LX='<div class="bloc lx_"></div>'
SRC=lambda x:f'<p class="src">{x} Une erreur ? <a class="plus" href="mailto:contact@visitplaine.fr?subject=Une%20erreur">Écrivez-nous</a>.</p><div class="bas_"></div>'
def marches():
  return util('marches',['marches'],f'''<div class="u mc_">{tete("lagnieu-parc","Le marché, aujourd’hui ou demain","")}{OUTIL}{LX}
<section class="bloc"><h2>Toute la semaine</h2><div class="carte_ sm_"></div></section>
<section class="bloc"><div class="carte_"><h3>Vous vendez sur un marché ?</h3><p style="margin:8px 0 0">Dites-nous ce que vous vendez, où et quand. C’est gratuit.</p><div class="bs"><a class="b" href="mailto:contact@visitplaine.fr?subject=Je%20vends%20sur%20un%20march%C3%A9">Nous écrire</a><a class="b cl" href="/fr/agenda/?g=March%C3%A9">Brocantes et fêtes</a></div></div></section>
{SRC("Mairies et office de tourisme, relevé du 30 décembre 2026.")}</div>''')
def dechets():
  I=''.join(f'<li><span>{x}</span></li>' for x in('Préparez un justificatif de domicile de moins d’un an et la carte grise de chaque véhicule.','Inscrivez-vous en ligne. L’accès s’ouvre en deux jours ouvrés. Quatre véhicules par foyer.','Pas d’internet ? Le formulaire papier est en mairie. Comptez quatre à sept jours ouvrés.','Venez : la caméra lit la plaque à l’entrée et compte le passage.','Un véhicule de location ? Prévenez 48 heures avant : decheterie@cc-plainedelain.fr.'))
  return util('dechets',['dech','cal'],f'''<div class="u dc_">{tete("villieu-etang","Quel bac sortir, et quand","")}<div class="outil carte_"><div class="deux_"><div class="fl ou_"><label class="vh" for="dcc">Votre commune</label></div><button class="b cl pos_">Me localiser</button></div><p class="dit" role="status"></p><div class="co_" aria-live="polite"></div></div>
<section class="bloc" id="jeter"><h2>Je veux jeter</h2><div class="carte_"><label class="vh" for="jq">Que voulez-vous jeter ?</label><input class="champ_" id="jq" type="search" autocomplete="off" placeholder="Canapé, peinture, pneu"><div class="lignes je_" aria-live="polite" style="margin-top:8px"></div><button class="b cl jt_" style="width:100%">Toute la liste</button></div></section>
<section class="dl_" id="decheteries"><div class="bloc"><h2 style="margin-bottom:0">Les déchèteries</h2></div><div class="outil" hidden></div>{LX}</section>
<section class="bloc d2" id="plaque"><div class="carte_"><h2>Inscrire sa plaque</h2><ol class="et_">{I}</ol><div class="bs"><a class="b" href="https://cc-plainedelain.fr/les-services/gerer-vos-dechets/lacces-aux-decheteries/" target="_blank" rel="noopener">M’inscrire en ligne</a><a class="b cl" href="tel:0474464604">Appeler 04 74 46 46 04</a></div></div>
<div style="display:grid;gap:14px"><div class="carte_"><h3>Ce que ça coûte</h3><dl class="f_"><div><dt>Habitants</dt><dd>25 passages gratuits par an. Ensuite 14 € en voiture, 28 ou 35 € en camionnette.</dd></div><div><dt>Artisans</dt><dd>11 € en voiture, 18 ou 21 € en camionnette. Dès le 26e passage : 14, 28 ou 35 €.</dd></div><div><dt>Le bac</dt><dd>7,98 € la levée pour un bac de 140 litres, 10,27 € pour 240 litres. C’est compté dans la taxe foncière.</dd></div></dl></div>
<div class="carte_"><h3>Un bac cassé, volé, trop petit</h3><p style="margin:8px 0 0">L’appel est gratuit. Pensez-y aussi quand vous déménagez.</p><div class="bs"><a class="b cl" href="tel:0800353025">Appeler 0 800 35 30 25</a></div></div></div></section>
{SRC("Communauté de communes de la Plaine de l’Ain : calendriers 2027, tarifs 2026, relevé du 30 décembre 2026. Pas de collecte les jours fériés, sauf le lundi de Pentecôte.")}</div>''')
def demarches():
  return util('demarches',['dem','eq','fs'],f'''<div class="u de_">{tete("mairie","Quel papier vous faut-il ?","")}<div class="bloc" style="margin-top:-38px;position:relative;z-index:2;padding-top:0"><div class="gr_" role="group" aria-label="La démarche"></div></div><div class="bloc dm_ d2" style="padding-top:16px;scroll-margin-top:60px" aria-live="polite"></div>
<section class="fs_" id="france-services"><div class="bloc"><h2 style="margin-bottom:0">Quelqu’un pour vous aider</h2></div><div class="outil" hidden></div>{LX}</section>{SRC("service-public.gouv.fr et les mairies, relevé du 30 décembre 2026.")}</div>''')
def sante():
  U4=''.join(f'<a href="tel:{a}"><b>{a}</b><span>{b}</span></a>' for a,b in(('15','SAMU'),('18','Pompiers'),('112','Europe'),('114','Par SMS')))
  return util('sante',['sante'],f'''<div class="u st_">{tete("passerelle","Qui peut me soigner ?","")}{OUTIL}<div class="bloc" style="padding-top:14px"><div class="ur_">{U4}</div></div>{LX}
<section class="bloc"><h2>Ce soir, ce week-end</h2><div class="d3"><div class="carte_"><h3>Un médecin</h3><p style="margin:8px 0 0">Appelez le 15. On vous conseille, ou on vous envoie à la maison médicale de garde d’Ambérieu, 256 rue Alexandre-Bérard.</p><div class="bs"><a class="b" href="tel:15">Appeler le 15</a></div></div><div class="carte_"><h3>Une pharmacie de garde</h3><p style="margin:8px 0 0">Elle change chaque jour. Gratuit sur internet, 0,35 € la minute au téléphone.</p><div class="bs"><a class="b cl" href="https://www.3237.fr/" target="_blank" rel="noopener">Voir la garde</a><a class="b cl" href="tel:3237">Appeler le 3237</a></div></div><div class="carte_"><h3>Les urgences</h3><p style="margin:8px 0 0">Hôpital privé d’Ambérieu, En Pragnat Nord. Jour et nuit.</p><div class="bs"><a class="b cl" href="tel:0474389595">Appeler</a><a class="b cl" href="https://www.google.com/maps/dir/?api=1&amp;destination=45.980417,5.35062" target="_blank" rel="noopener">Y aller</a></div></div></div></section>
{SRC("Fichier national FINESS du 12 mai 2026, OpenStreetMap (© ses contributeurs) et mairies. Relevé du 30 décembre 2026.")}</div>''')
def loisirs():
  return util('loisirs',['loisirs'],f'''<div class="u lo_">{tete("biblio","Nager, lire, voir un film","")}{OUTIL}{LX}<section class="bloc"><div class="carte_"><h3>Et ce week-end ?</h3><p style="margin:8px 0 0">Concerts, brocantes, fêtes de village.</p><div class="bs"><a class="b" href="/fr/agenda/?q=we">Voir l’agenda</a><a class="b cl" href="/fr/balades/">Les balades</a></div></div></section>{SRC("Sites des communes, des piscines et du cinéma, OpenStreetMap (© ses contributeurs). Relevé du 30 décembre 2026.")}</div>''')
def famille():
  return util('famille',['enfance','secteur'],f'''<div class="u fa_">{tete("leyment-bois","De la crèche au lycée","")}{OUTIL}{LX}<section class="bloc d2"><div class="carte_"><h3>Le collège de mon secteur</h3><div class="fl cs0" style="margin:14px 0"></div><p class="gros cs_" role="status"></p></div><div class="carte_"><h3>Inscrire un enfant à l’école</h3><p style="margin:8px 0 0">Le dossier se dépose à la mairie avant la fin du mois de juin. Les pièces, les étapes et le numéro de votre mairie sont prêts.</p><div class="bs"><a class="b" href="/fr/vivre-ici/demarches/#inscription-a-l-ecole">Voir les étapes</a><a class="b cl" href="/fr/vivre-ici/demarches/#cantine-et-periscolaire">La cantine</a></div></div></section>{SRC("Éducation nationale et mairies, relevé du 30 décembre 2026. La liste des crèches n’est pas complète.")}</div>''')
def transports():
  return util('transports',['cars'],f'''<div class="u tp_">{tete("blyes-pont","Partir sans voiture","")}<div class="outil carte_"><div class="deux_"><div class="fl ou_"><label class="vh" for="trc">Votre commune</label></div><button class="b cl pos_">Me localiser</button></div><p class="dit" role="status"></p></div>
<div class="bloc" style="padding-top:14px"><div class="ch jt_" role="group" aria-label="Jour"></div><div class="d2 cr_" style="padding-top:14px" aria-live="polite"></div></div>
<section class="bloc d2"><div class="carte_"><h2>Les trains</h2><div class="ch tg_" style="margin:0 -18px 12px;padding:0 18px" role="group" aria-label="Trajet"></div><div class="tn_" aria-live="polite"></div></div>
<div class="carte_"><h2>Le minibus Touquan</h2><p>Il vous prend à un arrêt et vous dépose à un autre, si vous réservez.</p><dl class="f_"><div><dt>Quand</dt><dd>Du lundi au vendredi, 9 h à 18 h, sauf fériés.</dd></div><div><dt>Prix</dt><dd>2,50 € le trajet, 20 € les dix. Gratuit avant 3 ans.</dd></div><div><dt>Réserver</dt><dd>De quinze jours avant à la veille midi. Le vendredi midi pour le lundi.</dd></div><div><dt>Où</dt><dd>Dans votre secteur. Gares, soins et France Travail : depuis toutes les communes.</dd></div></dl><div class="bs"><a class="b" href="tel:0480007000">Réserver 04 8000 7000</a></div></div></section>
<section class="bloc"><h2>Partager une voiture</h2><div class="d2"><div class="carte_"><h3>Sans réserver</h3><p style="margin:8px 0 0">Covoit’ici, douze arrêts vers le parc industriel et la centrale, du lundi au vendredi. 0,50 € pour le passager, 2 € pour le conducteur.</p></div><div class="carte_"><h3>Se garer gratuitement</h3><p style="margin:8px 0 0">Aux sorties d’autoroute de Pérouges et de Château-Gaillard, à la gare de Meximieux, au rond-point de Lagnieu.</p></div></div></section>
{SRC("Cars Région, horaires du 10 décembre 2026 au 31 août 2027. SNCF, données ouvertes. Communauté de communes. Relevé du 30 décembre 2026.")}</div>''',sup='<script src="/accueil/vivre-data.js" defer></script>')

# ---- Visiter : une journée calculée, des lieux où aller, l'utile sur chaque lieu
VI_=json.load(open(U+'visiter.json',encoding='utf-8'));VV['lieux']=VI_['lieux'];VV['faire']=VI_['faire']
RESTE=set()
def js_(x,i):
  if not i:return x
  a,b=TD.js(x,i);RESTE.update((i,z) for z in b);return a
def moteur_journee(i=0):
  return ecrit('u-journees'+SUF[i]+'.js','(()=>{'+js_(r('commun.js')+r('lieux.js'),i)+'const PM='+r('plan-perouges.json')+';\n'+js_(r('journees.js'),i)+"document.querySelectorAll('.jn_').forEach(x=>journees(x,{court:x.matches('.nu_')}))})();")
def bloc_journee(i=0):
  # pour l'accueil : la même question, la même réponse
  return feuille('base','lieux','journees')+'<div class="u jn_ nu_"><div class="outil carte_ jo_"></div><div class="bloc jz_" aria-live="polite"></div></div>',f'<script src="{B53}" defer></script><script src="{moteur_journee(i)}" defer></script>'
QU=(('Faut-il de l’argent liquide ?','Un peu, 20 à 30 €. La carte passe presque partout, mais il n’y a pas de distributeur dans la cité de Pérouges.'),
('Y a-t-il des taxis à la gare ?','Réservez la veille. Beaucoup refusent la course jusqu’à Pérouges, trop courte.'),
('Où laisser ses bagages ?','À Lyon ou à l’hôtel. Ni la gare de Meximieux ni l’office de Pérouges ne les gardent.'),
('Et le dimanche ?','Pérouges et Ambronay sont ouverts. Les caves sont fermées et le minibus ne roule pas. Réservez le déjeuner.'),
('Le téléphone passe-t-il ?','Très bien à Pérouges, Meximieux et Ambronay. Moins bien aux Allymes et à Chaley : chargez le plan avant.'),
('Et s’il pleut ?','Gardez l’abbaye d’Ambronay, l’église peinte et, dès avril, le musée de Pérouges. Les galets glissent.'),
('Qui appeler en cas d’urgence ?','Le 112, partout en Europe. Les urgences d’Ambérieu sont ouvertes jour et nuit.'))
def itineraires(i=0):
  Q=''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in QU)
  h=f'''<div class="u jn_">{tete("aubepin","Que faire de votre journée ?","",i=i)}<div class="outil carte_ jo_"></div><div class="bloc jz_" style="padding-top:14px" aria-live="polite"></div>
<section class="bloc"><h2>Avant de partir</h2><div class="carte_ qu_">{Q}</div></section>
<p class="src">Trains : SNCF, données ouvertes. Marche et route : calcul de l’IGN. Prix et horaires relevés le 30 décembre 2026. Une erreur ? <a class="plus" href="mailto:contact@visitplaine.fr?subject=Une%20erreur">Écrivez-nous</a>.</p><div class="bas_"></div></div>'''
  return feuille('base','lieux','journees')+TD.html(h,i)+f'''<script src="{B53}" defer></script><script src="/accueil/visiter-trains.js" defer></script><script src="{moteur_journee(i)}" defer></script>'''
def voir(i=0):
  return util('voir',['lieux','faire'],f'''<div class="u vo_">{tete("perouges","Où aller","",i=i)}<div class="outil carte_"><div class="ch vg_" role="group" aria-label="Pour quoi"></div></div><div class="bloc lx_"></div>
<section class="bloc"><div class="carte_"><h3>Pas envie de choisir ?</h3><p style="margin:8px 0 0">Dites combien de temps vous avez. On vous donne les heures, les adresses et le plan.</p><div class="bs"><a class="b" href="/fr/itineraires/">Composer ma journée</a><a class="b cl" href="/fr/agenda/">Voir l’agenda</a></div></div></section>
<section class="fa2_" id="a-faire"><div class="bloc"><h2 style="margin-bottom:0">À faire</h2></div><div class="outil" hidden></div><div class="bloc lx_"></div></section>{SRC("Office de tourisme, sites des lieux, OpenStreetMap (© ses contributeurs). Relevé du 30 décembre 2026.")}</div>''',i=i)
def pratique(k,i=0):
  L=[x for x in VI_['lieux'] if x.get('u')==f'/fr/{k}/']
  if not L:return ''
  o=''
  for x in lx(L,i):
    y=f'https://www.google.com/maps/dir/?api=1&amp;destination={x["la"]},{x["lo"]}'
    o+=f'<div class="carte_"><h2>{x["n"] if len(L)>1 else TD.t("L’utile",i)}</h2><dl class="f_ f2_"><div><dt>{TD.t("Adresse",i)}</dt><dd>{x["a"][0].upper()+x["a"][1:]}, {x["c"]}</dd></div>'+''.join(f'<div><dt>{a}</dt><dd>{b if i else TYP(b)}</dd></div>' for a,b in x['i'])+f'</dl><div class="bs"><a class="b" href="{y}" target="_blank" rel="noopener">{TD.t("Y aller",i)}</a>'+(f'<a class="b cl" href="tel:{("+33"+x["t"][1:] if i else x["t"]).replace(" ","")}">{TD.t("Appeler ",i)}{x["t"]}</a>' if x.get('t') else '')+f'<a class="b cl" href="{TD.lien("/fr/itineraires/",i)}">{TD.t("Composer ma journée",i)}</a></div></div>'
  return feuille('base','lieux')+f'<section class="u pra_"><div class="bloc">{o}</div></section>'

# ---- Business : offres, entreprises hors du parc, salles
PRO=json.load(open(U+'pro.json',encoding='utf-8'));VV.update(offres=PRO['offres'],tfb=PRO['communes'],salles=[x for x in PRO['salles'] if not x.get('sel')],boites=PRO['boites'])
TE=lambda t:f'<a class="b cl" href="tel:{re.sub(chr(92)+"s","",t)}">{t}</a>'
def installer():
  E=(('Dites ce qu’il vous faut','Surface, atelier ou bureau, puissance électrique, salariés, camions par jour. La communauté de communes ou le parc vous répond.'),
  ('Visitez, comparez','Le prix, le plan local d’urbanisme de la mairie et les risques de la commune.'),
  ('Bouclez l’argent','Demandez les aides avant de signer un devis. Après, c’est trop tard pour la plupart.'),
  ('Déposez le permis en mairie','Trois mois de réponse, quatre en secteur protégé. Puis deux mois où un voisin peut contester.'),
  ('Déclarez une activité à risque, si besoin','Stockage, chimie, peinture : déclaration en préfecture. Ouverture possible quinze jours après la preuve de dépôt.'),
  ('Construisez, recrutez, ouvrez','Sur un terrain de la communauté de communes : commencer sous 8 mois, finir sous 24.'))
  A=(('Prêt pour créer ou reprendre','Jusqu’à 30 000 €','À 0 %, sur cinq ans au plus, sans caution. Initiative Plaine de l’Ain Côtière. Montant à confirmer.','04 74 40 30 40'),
  ('Prêt pour grandir','Jusqu’à 40 000 €','Entreprise de moins de cinq ans qui crée un emploi. Même association.','04 74 40 30 40'),
  ('Machines ou murs, PME','7 500 à 75 000 €','15 % des dépenses, jusqu’à 25 % avec les bonus. Le dernier appel a fermé le 1er octobre 2026 : demandez la date du prochain.','04 74 61 96 40'),
  ('Études et innovation','Jusqu’à 15 000 €','Et un stage payé à moitié, jusqu’à 5 000 €.','04 74 61 96 40'),
  ('Boutique ou métier d’art en centre-ville','Jusqu’à 15 000 €','5 000 € de la communauté de communes et 10 000 € de la Région. Moins de dix salariés, moins de 150 m².','04 74 61 96 40'),
  ('Microcrédit','Jusqu’à 12 000 €','Quand la banque dit non. Adie.','09 69 32 81 10'))
  K=(('Le parc industriel','Terrain, bureau ou atelier à Saint-Vulbas','04 74 61 53 78'),('La communauté de communes','Terrain ou local dans les autres communes, aides','04 74 61 96 40'),('La Pampa','Entreprise de moins de trois ans','04 74 40 30 30'),('CCI de l’Ain','Commerce, industrie, services','04 74 32 13 00'),('Chambre de métiers','Artisans','09 86 86 30 06'),('Impôts des entreprises','CFE et TVA, à Ambérieu','0806 807 807'),('Réseau Entreprendre','Projet d’au moins cinq emplois','04 74 21 88 07'))
  R=(('2027-02-06','6 février','Portes ouvertes, Lycée de la Plaine de l’Ain','Ambérieu-en-Bugey, 8 h 30 à midi'),('2027-02-10','10 février','Forum d’orientation','Espace 1500, Ambérieu, 13 h à 17 h'),('2027-03-13','13 mars','Portes ouvertes, lycée Alexandre-Bérard','Ambérieu-en-Bugey, 9 h à 16 h'),('2027-03-17','17 mars','Forum de l’emploi et de l’alternance','Centre international de rencontres, Saint-Vulbas, 13 h à 17 h'),('2027-03-30','30 mars','Soirée métiers : maintenance, logistique','Parc industriel, 18 h 30'),('2027-04-01','1er avril','Soirée métiers : menuiserie, logistique','Parc industriel, 18 h 30'),('2027-04-06','6 avril','Soirée métiers : nucléaire','Parc industriel, 18 h 30'))
  li=lambda L:''.join(f'<li><div><b>{a}</b><br><span class="gs_">{b}</span></div></li>' for a,b in L)
  return util('installer',['offres','tfb'],f'''<div class="u in_">{tete("leyment-champ","Trouver sa place","")}<div class="outil carte_"><div class="ch ga_" role="group" aria-label="Que cherchez-vous ?"></div></div><div class="bloc lx_"></div>
<section class="bloc" id="impots"><h2>Les impôts, commune par commune</h2><div class="d2"><div class="carte_"><div class="fl ti_"><label class="vh" for="tfc">La commune</label></div><div class="tr_" aria-live="polite"></div></div><div class="carte_"><h3>La taxe des entreprises, à côté</h3><p class="pti" style="margin:6px 0 12px">Taux de CFE 2026. Chez nous, le même dans les 53 communes.</p><div class="br_"></div><p class="pti" style="margin-top:14px">Rien à payer l’année de la création. La moitié de la base l’année suivante.</p></div></div></section>
<section class="bloc" id="aides"><h2>Un coup de pouce</h2><div class="d3">{"".join(f'<div class="carte_ ai_"><small>{a}</small><p class="gros">{b}</p><p>{c}</p><div class="bs">{TE(t)}</div></div>' for a,b,c,t in A)}</div></section>
<section class="bloc d2" id="etapes"><div class="carte_"><h2>De l’idée à l’ouverture</h2><ol class="et_">{li(E)}</ol></div><div class="carte_"><h2>Qui appeler</h2><div class="lignes">{"".join(f'<a href="tel:{"".join(t.split())}"><b>{a}</b><i class="te_">{t}</i><span>{b}</span></a>' for a,b,t in K)}</div></div></section>
<section class="bloc" id="recruter"><h2>Recruter</h2><div class="d2"><div class="carte_"><h3>Rencontrer des candidats</h3><div class="lignes" style="margin-top:8px">{"".join(f'<div data-j="{j}"><b>{b}</b><i>{a}</i><span>{c}</span></div>' for j,a,b,c in R)}</div><div class="bs"><a class="b" href="tel:3949">France Travail, 3949</a><a class="b cl" href="tel:0474346122">Mission locale, 04 74 34 61 22</a></div></div>
<div class="carte_"><h3>Qui habite et travaille ici</h3><dl class="f_ ch_"><div><dt>41 694</dt><dd>personnes en âge de travailler, en poste ou en recherche</dd></div><div><dt>2 596 €</dt><dd>net par mois en moyenne, à temps plein. 2 124 € pour un ouvrier, 4 318 € pour un cadre.</dd></div><div><dt>8 sur 10</dt><dd>vont au travail en voiture</dd></div><div><dt>33 684</dt><dd>emplois dans les 53 communes, 3 360 de plus qu’en 2017</dd></div></dl><h3 style="margin-top:18px">Les faire venir</h3><p style="margin:8px 0 0">Deux lignes de bus vers le parc, depuis les gares d’Ambérieu et de Meximieux. Du lundi au samedi, sur réservation la veille avant midi. Abonnement : 40 € par mois.</p><div class="bs"><a class="b cl" href="/fr/vivre-ici/transports/">Trains et cars</a><a class="b cl" href="/fr/vivre-ici/">Où habiter</a></div></div></div></section>
{SRC("Annonces du parc industriel et de la communauté de communes, INSEE 2023 et 2024, direction générale des finances publiques, relevés le 30 décembre 2026. Une offre peut être partie depuis : appelez. Zones : © contributeurs OpenStreetMap et IGN.")}</div>''')
def boites():
  P=(('ligne-roset','Ligne Roset','Canapés et meubles, à Briord'),('verallia','Verallia','Pots en verre, à Lagnieu'),('transpolis','Transpolis','Une ville pour essayer des voitures, à Saint-Maurice-de-Rémens'),('edf-bugey','EDF','La centrale du Bugey, à Saint-Vulbas'),('biomerieux','bioMérieux','Diagnostics médicaux, au parc'),('boehringer-ingelheim','Boehringer Ingelheim','Santé animale, au parc'),('k-line','K•LINE','Fenêtres en aluminium, au parc'),('opmobility','OPmobility','Pièces automobiles, au parc'),('safran','Safran','Une usine de freins d’avion prévue mi-2030'),('aia','AIA','Avions militaires, à Ambérieu'))
  return util('boites',['boites'],f'''<div class="u bo2_">{tete("ciel-lagnieu","Qui travaille où","")}<div class="outil carte_"><div class="deux_"><div><label class="vh" for="bq">Un nom, un métier, une commune</label><input class="champ_" id="bq" type="search" autocomplete="off" placeholder="Un nom, un métier, une commune"></div></div></div>
<div class="bloc lx_"></div>
<section class="bloc"><div class="carte_ d2" style="align-items:center"><div><h3>Et dans le parc industriel ?</h3><p style="margin:8px 0 0">244 établissements de plus, bâtiment par bâtiment.</p></div><div class="bs" style="margin:0"><a class="b" href="/fr/business/parc-industriel/">Ouvrir la carte du parc</a></div></div></section>
<section class="bloc"><h2>Dix portraits</h2><div class="carte_"><div class="lignes l2_">{"".join(f'<a href="/fr/entreprises/{u}/"><b>{a}</b><i></i><span>{b}</span></a>' for u,a,b in P)}</div></div></section>
<section class="bloc"><div class="carte_"><h3>Votre entreprise n’y est pas ?</h3><p style="margin:8px 0 0">Dites-nous son nom, son métier et son adresse. C’est gratuit.</p><div class="bs"><a class="b" href="mailto:contact@visitplaine.fr?subject=Mon%20entreprise">Nous écrire</a></div></div></section>
{SRC("Registre Sirene, 30 décembre 2026 : entreprises de dix salariés et plus, hors commerces de détail et services publics. L’effectif est celui déclaré en 2024.")}</div>''')
def seminaires():
  # cinq lieux choisis : une grande photo quand elle montre le lieu, jamais la photo de la ville à la place
  L=(('Château de Joyeux','chateau-joyeux','Un monument historique, avec de la place dehors.',(('Réunir','25 à table, 50 debout, 400 dehors'),('Prix','Sur devis')),'',''),
  ('Château de Saint-Sorlin','chateau-saint-sorlin','Un grand gîte dans le parc du château, ouvert le week-end et pendant les vacances.',(('Réunir','50 personnes, ou des salles de 25'),('Dormir','20 chambres, 77 lits'),('Prix','1 990 à 2 150 € la nuit, le gîte entier')),'Appeler 04 74 35 08 68','tel:0474350868'),
  ('Abbaye de Saint-Rambert','abbaye-saint-rambert','Une maison d’accueil, dans la vallée de l’Albarine.',(('Réunir','Groupes de 10 à 60 personnes'),('Dormir','28 chambres, de 30 à 50 € la nuit'),('Prix','Salle de 72 à 147 € la journée')),'Appeler 04 74 36 31 99','tel:0474363199'),
  ('Salle de la cité, à Pérouges','cite-de-perouges','Dans les murs du village médiéval.',(('Réunir','100 personnes'),('Prix','350 € la journée, 40 € de chauffage')),'Appeler la mairie, 04 74 61 01 58','tel:0474610158'),
  # ajoutés le 31/12/2026, avec les chiffres qu'ils publient eux-mêmes
  ('Bô Hôtels, à Ambronay','bo-hotels-ambronay','Un hôtel récent, avec piscine de mai à mi-octobre.',(('Réunir','60 personnes en conférence, 28 en classe'),('Dormir','69 chambres, dès 89 €'),('Prix','Grande salle à 300 € la journée')),'Appeler 04 28 87 05 10','tel:0428870510'),
  ('Golf de la Sorelle','golf-de-la-sorelle','Une demeure du 15e siècle au milieu d’un golf, juste à côté de la Plaine de l’Ain.',(('Réunir','19 personnes, plus en privatisant'),('Dormir','14 chambres, dès 109 €'),('Prix','Salle sur devis')),'Appeler 04 74 35 47 27','tel:0474354727'))
  dl=lambda X:'<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in X)+'</dl>'
  a=lambda t,u:f'<a class="plus" href="{u}"'+(' target="_blank" rel="noopener"' if u[0]=='h' else '')+f'>{t}</a>'
  h=f'''<div class="u smr">{tete("vignes","Réunir son équipe","Abbayes, châteaux, cité médiévale, golf.")}
<section class="smg">{img("cloitre","(max-width:999px) 100vw,56vw",False,"Le cloître de l’abbaye d’Ambronay")}<div><h2><a href="/fr/business/seminaires/abbaye-ambronay/">Abbaye d’Ambronay</a></h2><p>On travaille dans l’abbaye, on marche dans le cloître, on dort sur place.</p>{dl((("Réunir","6 à 136 personnes, neuf salles"),("Dormir","13 chambres, 25 personnes"),("Prix","Dès 300 € HT la journée")))}<p class="sml">{a("Appeler 04 74 38 91 94","tel:0474389194")}{a("Voir la fiche","/fr/business/seminaires/abbaye-ambronay/")}</p></div></section>
<section class="smq">'''+''.join(f'<article><h2><a href="/fr/business/seminaires/{k}/">{n}</a></h2><p>{p}</p>{dl(X)}<p class="sml">{a("Voir la fiche","/fr/business/seminaires/"+k+"/")}{a(t,u) if t else ""}</p></article>' for n,k,p,X,t,u in L)+f'''</section>
<section class="smg sme">{img("mollon-eau","(max-width:999px) 100vw,56vw",False,"L’eau claire de l’Ain, à Mollon")}<div><h2>Entre deux réunions</h2><ul><li><a href="/fr/perouges/"><b>1 heure</b><span>Pérouges avec un guide, dès 7 € par personne</span></a></li><li><a href="/fr/ambronay/"><b>2 heures</b><span>Une énigme à résoudre dans l’abbaye, dès 92 € par équipe</span></a></li><li><a href="/fr/voir/#a-faire"><b>Demi-journée</b><span>L’Ain en canoë, de mai à début octobre</span></a></li></ul></div></section>
<section class="smf"><h2>Tout faire organiser</h2><p>Le service séminaires de l’office de tourisme trouve la salle, les chambres et l’activité.</p><a class="b" href="tel:0967127084">Appeler 09 67 12 70 84</a><p class="smn">Une salle plus grande, ou plus simple ? <a class="plus" href="/fr/vivre-ici/salles/">Louer une salle</a></p></section>
{SRC("Nous n’avons pas encore essayé ces lieux. Les chiffres sont ceux publiés par les lieux et l’office de tourisme, relevés les 30 et 31 décembre 2026.")}</div>'''
  return feuille('base','p-seminaires')+h
def salles():
  return util('salles',['salles'],f'''<div class="u sa_">{tete("meximieux-ville","Louer une salle","")}<div class="outil carte_"><div class="ch ga_" role="group" aria-label="Combien serez-vous ?"></div></div>{LX}
<section class="bloc"><div class="carte_"><h3>Avant de réserver</h3><p style="margin:8px 0 0">Le prix peut changer pour un habitant ou une association. Demandez-le à la mairie, avec la date et l’heure de fin.</p></div></section>
{SRC("Sites des lieux et des mairies, relevé du 30 décembre 2026.")}</div>''')

def decors(i=0):
  D=(('place','Une cité médiévale','Pérouges','La mairie, et chaque propriétaire','/fr/perouges/'),('cloitre','Une abbaye','Ambronay','L’abbaye, 04 74 38 74 00','/fr/ambronay/'),('allymes-mur','Une forteresse','Ambérieu-en-Bugey, aux Allymes','L’association du château, 04 74 38 06 07','/fr/allymes/'),('ciel-parc','Des usines, de grandes allées','Saint-Vulbas','Le parc, 04 74 61 53 78, et l’entreprise','/fr/business/parc-industriel/'),('ciel-remens','Une fausse ville, des pistes','Saint-Maurice-de-Rémens','Transpolis, 04 74 34 00 22','/fr/entreprises/transpolis/'),('vignes','Des vignes en coteau','Montagnieu, Saint-Sorlin','Le vigneron','/fr/bugey/'))
  c=''.join(f'<a class="carte_ de0" href="{u}">{img(p,"(max-width:900px) 100vw,33vw",False,leg(p,i))}<h3>{a}</h3><p>{b}</p><small>Demander à : {q}</small></a>' for p,a,b,q,u in D)
  h=f'''<div class="u"><section class="bloc" style="padding-top:clamp(40px,5vw,72px)"><h2>Six décors</h2><div class="d3">{c}</div></section><section class="bloc d2"><div class="carte_"><h3>Un studio à l’heure</h3><p style="margin:8px 0 0">Le mini-studio de La Pampa, à Saint-Vulbas. 30 € HT l’heure, 100 € de caution.</p><div class="bs"><a class="b" href="tel:0474403030">Appeler 04 74 40 30 30</a></div></div><div class="carte_"><h3>Un seul appel pour commencer</h3><p style="margin:8px 0 0">L’accueil des tournages de la région. Gratuit : décors, techniciens, autorisations.</p><div class="bs"><a class="b" href="tel:0472980798">Appeler 04 72 98 07 98</a></div></div></section><p class="src">Relevé du 30 décembre 2026. Aucun de ces lieux n’a encore donné son accord : c’est la première question à leur poser.</p><div class="bas_"></div></div>'''
  if i:h=h.replace('/fr/business/parc-industriel/','/fr/entreprises/')
  return feuille('base','lieux','p-decors')+TD.html(h,i)
