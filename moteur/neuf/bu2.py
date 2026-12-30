# -*- coding: utf-8 -*-
# Business, dessin en cartes, en français.
import re,json,os
from fab import dossier
ICI=os.path.dirname(os.path.abspath(__file__));SITE=os.path.dirname(os.path.dirname(ICI));r=lambda f:open(ICI+'/bu/'+f,encoding='utf-8').read()
def im(n,w,q=0,box=None):
  for z in(800,1280,1920):
    if z>=w*.85 and os.path.exists(f'{SITE}/medias/{n}-{z}.webp'):return f'/medias/{n}-{z}.webp'
  return f'/medias/{n}-1920.webp'
def tout(page,D,t):
  D={k:D[k] for k in('fer','e','f','t')}
  i=page.index('<svg class="fr"'); FR=re.search(r'<path d="([^"]+)"',page[i:]).group(1); FR=re.sub(r'(\d+\.\d)0\b',r'\1',FR)
  def fr(cls='fr'): return f'<svg class="{cls}" viewBox="0 0 150 124" role="img" aria-label="La Plaine de l’Ain sur la carte de France, à l’est, entre Lyon et Genève"><path d="{FR}"/><circle class="v" cx="64" cy="29.3" r="1.6"/><text x="60" y="32.3" text-anchor="end">Paris</text><circle class="v" cx="84.5" cy="66.5" r="1.4"/><text x="80.8" y="69.8" text-anchor="end">Lyon</text><circle class="v" cx="95.3" cy="61.2" r="1.6"/><text x="99" y="59.2">Genève</text><circle class="nous" cx="89.3" cy="64.4" r="3.2"/></svg>'
  mn=lambda x:int(x[:2])*60+int(x[3:]);TR={}
  for k,l,m in(('lyo','lyo-mex',30),('gve','gve-amb',0)):
    p=[];j={}
    for d,L in t[l].items():
      L=[x for x in L if mn(x[1])-mn(x[0])>=m]
      if L not in p:p.append(L)
      j[d]=p.index(L)
    TR[k]={'p':p,'j':j}
  ic=lambda d,c='':f'<svg class="ic {c}" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
  FL=ic('M5 12H19M13 6L19 12L13 18'); EX=ic('M7 17L17 7M8.5 7H17V15.5','ex'); BA=ic('M6 9.5L12 15.5L18 9.5'); CX=ic('M7 7L17 17M17 7L7 17')
  TE=ic('M5 4.5H9L10.5 9L8.3 10.6A12 12 0 0 0 13.4 15.7L15 13.500L19.500 15V19A1.500 1.500 0 0 1 18 20.500A14.500 14.500 0 0 1 3.500 6A1.500 1.500 0 0 1 5 4.500Z')
  OI='<svg class="ois" viewBox="4 34 214 122" aria-hidden="true"><path d="M30 38C80 36 118 58 134 93C150 82 168 80 184 84L216 91C176 92 152 104 132 124C102 153 56 161 6 147C52 147 88 134 112 111C100 79 72 53 30 38Z"/></svg>'
  V=''; X=' target="_blank" rel="noopener"'
  def rep(h,sm,ti,tx,dom,tel=False):
      e='' if tel or h.startswith('/') else X
      return f'<a class="c" href="{h}"{e}><small>{sm}</small><h3>{ti}</h3><p>{tx}</p><span class="va">{dom} {EX if e else (TE if tel else FL)}</span></a>'
  def sur(h,img,ti,tx,sm='',pos='50% 50%',alt='',h3='h3',cr=''): return f'<a class="c sur" href="{h}"><div class="im"><img loading="lazy" decoding="async" src="{img}" alt="{alt}" style="object-position:{pos}"></div>{cr}<div class="tx">{"<small>"+sm+"</small>" if sm else ""}<{h3}>{ti}</{h3}><p>{tx}</p></div></a>'
  def v(h,img,ti,tx,pos='50% 50%'): return f'<a class="v" href="{h}"><div class="im"><img loading="lazy" decoding="async" src="{img}" alt="" style="object-position:{pos}"></div><h3>{ti}</h3><p>{tx}</p></a>'
  def li(h,ti,tx,dom=''):
    e=X if h.startswith('http') else '';return f'<a href="{h}"{e}><h3>{ti}</h3><p>{tx}</p><span>{dom}</span></a>'
  def mc(h,ti,tx,v='',mail=False):
      e=X if h.startswith('http') and not h.startswith('/') else ''; return f'<a class="c" href="{h}"{e}{" data-v="+v if v else ""}><span class="h3">{ti}</span><p>{tx}</p>{"<span class=va>"+re.sub(r"https?://(www.)?","",h).split("/")[0]+" "+EX+"</span>" if e else ""}</a>'
  P_='https://www.plainedelain.fr/'; C_='https://cc-plainedelain.fr/'; M_='https://www.myplainedelain.fr/'
  MAIL='mailto:contact@visitplaine.fr?subject=Mon%20entreprise%20dans%20la%20Plaine%20de%20l%E2%80%99Ain'
  men=lambda i,c,p:f'<div class="pan" id="{i}" hidden><div class="mn">{c[0]}{c[1]}{p}{c[2]}{c[3]}</div></div>'
  M1=men('m-1',[mc('#trouver','Un local, un terrain','Un bureau de 16 m², un terrain de 20 hectares','l'),mc('#trouver','Une équipe','Publier une offre, rencontrer des candidats','h'),mc('#trouver','Un réseau','Le Club du parc, et ailleurs dans la Plaine','r'),mc('#trouver','Un prêt, un conseil','Qui aide à créer ou à reprendre','c')],sur(V+'/fr/business/s-installer/',im('route',900,76),'S’installer ici','Les contacts, les communes, les trains',pos='40% 40%',h3='span class="h3"').replace('</span class="h3">','</span>'))
  M2=men('m-2',[mc('#entreprises','La carte du parc','138 établissements'),mc(V+'/fr/entreprises/','Dix entreprises','De Ligne Roset à Transpolis'),mc('#actu','En ce moment','Les projets et les rendez-vous'),mc(MAIL,'Ajouter la vôtre','Écrivez-nous, c’est gratuit')],sur(V+'/fr/entreprises/ligne-roset/',im('ciel-briord',900,76),'Ligne Roset','Canapés et meubles, à Briord',pos='30% 50%',h3='span class="h3"').replace('</span class="h3">','</span>'))
  M3=men('m-3',[mc('#venir','Les trains du matin','Selon l’heure où l’on commence'),mc(C_+'les-services/se-deplacer/lignes-pipa/','Le bus du parc','Sur réservation, 2,20 €'),mc(V+'/fr/vivre-ici/','Choisir où habiter','53 communes'),mc(M_+'employment-offer/','Trouver un emploi','La plateforme du parc')],sur(V+'/fr/vivre-ici/',im('vignes',900,76),'Saint-Sorlin-en-Bugey','Une des 53 communes',pos='50% 60%',h3='span class="h3"').replace('</span class="h3">','</span>'))
  cat=[(k,D['f'][k],sum(e[1]==k for e in D['e'])) for k in range(len(D['f']))]; cat.sort(key=lambda x:-x[2])
  FIL='<button data-v="" aria-pressed="true">Tous</button>'+''.join(f'<button data-v="{k}" aria-pressed="false">{n} <small>{c}</small></button>' for k,n,c in cat)
  OU='<dl class="dist"><dt>Lyon</dt><dd>35 min</dd><dt>Genève</dt><dd>1 h 30</dd></dl><p class="pt">Depuis le parc, <span class="nw">selon son site</span></p>'
  colline=im('colline',1000,80); cour=im('cour',1200,78); galette=im('galette',1000,80); vulbas=im('ciel-vulbas',1300,78)
  B=f'''<a class="saut" href="#contenu">Aller au contenu</a>
  <header class="tete" id="tete">
  <div class="fine"><div><a href="{V}/fr/">Visiter</a><a href="{V}/fr/vivre-ici/">Vivre ici</a><a href="#haut" aria-current="page">Business</a></div><div><a href="#haut" lang="fr" aria-current="true">FR</a><a href="{V}/en/business/" lang="en" hreflang="en">EN</a><a href="{V}/zh/business/" lang="zh" hreflang="zh">中文</a></div></div>
  <div class="barre"><a class="logo" href="#haut" aria-label="Visit Plaine, haut de la page">{OI}Visit Plaine</a>
  <nav class="rub" aria-label="Business"><button aria-expanded="false" aria-controls="m-1">S’installer {BA}</button><button aria-expanded="false" aria-controls="m-2">Les entreprises {BA}</button><button aria-expanded="false" aria-controls="m-3">Venir travailler {BA}</button><a href="{V}/fr/tournages/">Tourner un film</a></nav>
  <button class="rd" aria-label="Chercher" aria-expanded="false" aria-controls="cherche"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L20.500 20.500"/></svg></button><a class="bt" href="#trouver" data-v="l">Je cherche un local</a><button class="rd burger" aria-label="Menu" aria-expanded="false" aria-controls="tiroir"><i></i><i></i></button></div>
  {M1}{M2}{M3}
  <div class="pan" id="cherche" hidden><div class="ch"><label for="mot">Que cherchez-vous ?</label><input id="mot" type="search" autocomplete="off" placeholder="Barilla, terrain, bus"><ul id="trouve" aria-live="polite"></ul></div></div>
  <div class="pan" id="tiroir" hidden><div class="liste"><a href="#trouver"><span><b>S’installer</b><small>Un local, une équipe, un prêt</small></span>{FL}</a><a href="#entreprises"><span><b>Les entreprises</b><small>La carte du parc, les portraits</small></span>{FL}</a><a href="#venir"><span><b>Venir travailler</b><small>Les trains du matin, le bus</small></span>{FL}</a><a href="#actu"><span><b>En ce moment</b><small>Les projets, les rendez-vous</small></span>{FL}</a></div>
  <div class="deux">{sur(V+'/fr/tournages/',cour,'Tourner un film','',pos='55% 40%',h3='span class="h3"').replace('</span class="h3">','</span>').replace('<p></p>','')}{sur(V+'/fr/itineraires/',galette,'Recevoir des invités','',h3='span class="h3"').replace('</span class="h3">','</span>').replace('<p></p>','')}</div>
  <div class="lg"><a href="#haut" lang="fr" aria-current="true">FR</a><a href="{V}/en/business/" lang="en" hreflang="en">EN</a><a href="{V}/zh/business/" lang="zh" hreflang="zh">中文</a></div></div>
  </header><div class="voile"></div>
  <main id="contenu">
  <section class="haut" id="haut"><div class="im"><img fetchpriority="high" src="{im('ciel-parc',1920,74)}" alt="Le parc industriel de la Plaine de l’Ain, à Saint-Vulbas, vu du ciel"></div>
  <div class="mot"><p class="pays"><span class="dra" role="img" aria-label="Drapeau français"></span>France, entre Lyon et Genève</p><h1>Travailler dans la Plaine de l’Ain</h1><p>À Saint-Vulbas, le parc industriel : 188 entreprises, 8 001 salariés.</p></div>
  <div class="ou">{fr()}{OU}</div></section>
  <section class="s" id="trouver"><div class="tt"><h2>S’installer</h2></div><div class="lig">{li(P_+'creer-son-entreprise/','Un bureau, un atelier','La Pampa, la pépinière du parc. De 16 à 140 m²','plainedelain.fr')}{li(P_+'implantation/','Un terrain au parc','De 2 000 m² à 20 hectares','plainedelain.fr')}{li(C_+'entreprendre/simplanter-creer/offre-fonciere-et-immobiliere/','Un terrain dans les autres communes','L’offre de la communauté de communes','cc-plainedelain.fr')}{li(M_+'employment-offer/','Recruter','La plateforme d’emploi du parc','myplainedelain.fr')}{li('tel:0474403040','Un prêt sans intérêt','Initiative Plaine de l’Ain Côtière, pour créer ou reprendre','04 74 40 30 40')}{li(P_+'club-des-entreprises/','Le Club des entreprises','120 entreprises du parc en font partie','plainedelain.fr')}</div><p class="tel">Par téléphone : <a class="lk" href="tel:0474615378">le parc, 04 74 61 53 78</a><a class="lk" href="tel:0474619640">les autres communes, 04 74 61 96 40</a></p></section>
  <section class="s" id="entreprises"><div class="tt"><h2>Les entreprises du parc</h2></div>
  <div class="pq"><div class="li"><label for="q">Chercher un nom ou un métier</label><div class="rq"><input id="q" type="search" autocomplete="off" placeholder="Barilla, verre, transport"><button class="vide" aria-label="Effacer" hidden>{CX}</button></div><p class="nb" role="status"></p><p class="rien" hidden>Elle est peut-être ailleurs dans la Plaine. <a class="lk" href="{V}/fr/entreprises/">Voir les dix portraits</a></p><ul id="res"></ul><button class="bt plus" hidden></button></div>
  <div class="te"><svg viewBox="120 300 1560 2140" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Le parc industriel vu du ciel, un point par établissement"><image href="/medias/parc-clair-1800.webp" width="1800" height="2695"/></svg><div class="nom" hidden></div></div></div>
  <div class="so"><p class="pt">Les 138 établissements qui emploient au moins une personne, d’après le registre Sirene du 29 décembre 2026. Effectif total : <a href="https://www.lejournaldesentreprises.com/breve/le-pipa-repasse-le-cap-des-8-000-emplois-2142510"{X}>Le Journal des Entreprises</a>. Vue du ciel : IGN.</p><a class="lk" href="{MAIL}">Ajouter la vôtre</a></div>
  <div class="tt shors"><h3>Ailleurs dans la Plaine</h3><a class="lk" href="{V}/fr/entreprises/">Les dix portraits</a></div><div class="hors">'''+''.join(f'<a href="{V}/fr/entreprises/{u}/"><h3>{a}</h3><p>{b}</p></a>' for u,a,b in (('ligne-roset','Ligne Roset','Canapés, à Briord'),('verallia','Verallia','Pots en verre, à Lagnieu'),('transpolis','Transpolis','Essais de voitures, à Saint-Maurice-de-Rémens'),('edf-bugey','EDF','Centrale du Bugey, à Saint-Vulbas')))+f'''</div></section>
  <section class="s" id="actu"><div class="tt"><h2>En ce moment</h2><a class="lk" href="{V}/fr/business/actualites/">Toute l’actualité</a></div><div class="mom">{v(V+'/fr/entreprises/safran/',vulbas,'Safran prévoit une usine de freins d’avion','70 emplois à l’ouverture, prévue mi-2030. Photo : Saint-Vulbas et le Rhône, IGN.','70% 50%')}<div class="evs"><a class="ev" href="{M_}post/show/news/orientation-metiers-alternance-2027-7-rendez-vous-vous-attendent-sur-la-plaine-de-l-ain"{X}><h3>Forum de l’emploi, lycées ouverts, soirées en entreprise</h3><p>Sept dates, du 6 février au 6 avril</p></a><a class="ev" href="https://www.lejournaldesentreprises.com/breve/le-pipa-repasse-le-cap-des-8-000-emplois-2142510"{X}><h3>Le parc repasse les 8 000 emplois</h3><p>Mai 2026</p></a></div></div></section>
  <section class="s" id="venir"><div class="tt"><h2>Venir travailler</h2></div><div class="ven"><div class="bl"><p class="ch2"><label><span>Je pars de</span><select id="d2"><option value="lyo">Lyon</option><option value="gve">Genève</option></select></label><label><span>Je commence à</span><select id="h2">'''+''.join(f'<option value="{h:02d}:00"{" selected" if h==9 else ""}>{h} h</option>' for h in (7,8,9,10,14))+f'''</select></label></p><ol class="tr" aria-live="polite"></ol><p class="pt"><span id="jour"></span> En voiture, depuis le parc : Lyon à 35 min, Genève à 1 h 30.</p><p class="tel"><a class="lk" href="tel:0480007000">Réserver le bus, 04 8000 7000</a></p></div><div class="bl fr2">{fr()}</div></div></section>
  <section class="s" id="aussi"><div class="po">{v(V+'/fr/vivre-ici/',colline,'Habiter ici','Les 53 communes, leurs marchés, leurs services','50% 40%')}{v(V+'/fr/tournages/',cour,'Tourner un film','Les décors, les règles, qui appeler','55% 45%')}{v(V+'/fr/itineraires/',galette,'Recevoir des invités','Des journées déjà préparées')}</div></section>
  </main>
  <footer class="pied"><div><a class="logo" href="#haut">{OI}Visit Plaine</a><p>La Plaine de l’Ain, en France, entre Lyon et Genève. Un guide indépendant.</p></div>
  <div><ul><li><a href="{V}/fr/business/s-installer/">S’installer</a></li><li><a href="{V}/fr/business/parc-industriel/">La carte du parc</a></li><li><a href="{V}/fr/entreprises/">Les entreprises</a></li><li><a href="{V}/fr/business/actualites/">Actualités</a></li><li><a href="{V}/fr/tournages/">Tournages</a></li></ul></div>
  <div><ul><li><a href="{V}/fr/">Visiter</a></li><li><a href="{V}/fr/vivre-ici/">Vivre ici</a></li></ul></div>
  <div class="src"><span>Photos : Visit Plaine et domaine public. Vues du ciel : IGN. <b class="nw" style="font-weight:400">Trains : SNCF.</b></span><a href="mailto:contact@visitplaine.fr">Nous écrire</a><a href="{V}/fr/mentions-legales/">Mentions légales</a><a href="{V}/fr/confidentialite/">Confidentialité</a><a href="{V}/fr/photos-et-licences/">Photos et licences</a></div></footer>
  <nav class="bas3" aria-label="Les trois parties"><a href="{V}/fr/">Visiter</a><a href="{V}/fr/vivre-ici/">Vivre ici</a><a href="#haut" aria-current="page">Business</a></nav>'''
  N='\u00a0'
  def ins(m):
      x=m.group(1); x=re.sub(r'(?<=\d) (?=\d{2,3}\b|h\b|min\b|m²|€|hectares|emplois|ans\b|minutes|communes|établissements|entreprises|salariés|postes|février|avril)',N,x); return '>'+re.sub(r' (?=[?:!;](?:\s|$))',N,x)+'<'
  B=re.sub(r'>([^<>]+)<',ins,B)

  A=SITE+'/accueil/';open(A+'business-data.js','w').write('const D='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+',TR='+json.dumps(TR,separators=(',',':'))+';')
  open(A+'business.js','w').write(r('app.js').replace('https://visitplaine.fr/fr/','/fr/').replace('Les horaires de ce croquis vont','Les horaires connus vont'))
  # la page du parc : la même carte, tous les noms, et de quoi venir
  import cad2
  P=re.sub(r'<section class="(?:cher|s)" id="(?:trouver|actu|aussi)".*?</section>','',B,flags=re.S)
  a=P.index('<header');b=P.index('</header>')+9;f0=P.index('<footer');tt,pp=cad2.habille(B,0,'/fr/business/parc-industriel/','/fr/business/',('/fr/business/parc-industriel/','/en/business/','/zh/business/'))
  M=P[b:f0];M=M.replace('<h1>Travailler dans la Plaine de l’Ain</h1>','<h1>Le parc industriel de la Plaine de l’Ain</h1>').replace('<h1>Travailler dans la Plaine de l’Ain</h1>','<h1>Le parc industriel de la Plaine de l’Ain</h1>');assert 'Le parc industriel de la Plaine de l’Ain</h1>' in M
  M=re.sub(r'<p>À Saint-Vulbas, le parc industriel.*?</p>','<p>On l’appelle le PIPA. 188 entreprises et 8\u00a0001 salariés, à Saint-Vulbas et à Blyes.</p>',M,count=1)
  FI={'K•LINE':'k-line','OPmobility':'opmobility','bioMérieux':'biomerieux','Boehringer Ingelheim':'boehringer-ingelheim'};e_=lambda x:x.replace('&','&amp;')
  N_=''.join(f'<details class="c"><summary><span class="h3">{D["f"][k]}</span><small>{c} établissements</small></summary><p>'+', '.join((f'<a class="lk2" href="/fr/entreprises/{FI[x[0]]}/">{e_(x[0])}</a>' if x[0] in FI else e_(x[0])) for x in sorted((x for x in D['e'] if x[1]==k),key=lambda x:x[0].lower()))+'.</p></details>' for k,n,c in cat)
  M=M.replace('<section class="s" id="venir">',f'<section class="s" id="noms"><div class="tt"><h2>Tous les noms, par métier</h2></div><div class="noms2">{N_}</div><p class="pt">L’année et le métier sont ceux du registre : un déménagement ou un changement de société remet l’année à zéro. Page indépendante, sans lien avec le gestionnaire du parc.</p><p class="tel">Un terrain, un bâtiment ? <a class="lk" href="tel:0474615378">{TE}Au parc, 04\u00a074\u00a061\u00a053\u00a078</a><a class="lk" href="/fr/business/?v=l#trouver">Toutes les pistes</a></p></section><section class="s" id="venir">')
  C='<a class="saut" href="#contenu">Aller au contenu</a>'+tt+re.sub(r'^\s*<div class="voile"></div>','',M)+pp
  return {'parc':dict(t='Parc industriel de la Plaine de l’Ain (PIPA) : les entreprises',d='Le PIPA, à Saint-Vulbas et Blyes : 188 entreprises, 8\u00a0001 salariés. La carte des 138 établissements, leur métier, leur date d’arrivée, et comment y venir.',c=C,at=' class="parc"',ph='ciel-parc',ld=None,css='business',sc=('business-data','business')),
    'business':dict(t='Travailler et s’installer dans la Plaine de l’Ain',d='Un local, un terrain, une équipe, un réseau : qui appeler dans la Plaine de l’Ain. La carte des entreprises du parc industriel et les trains du matin.',c=B,at='',ph='ciel-parc',ld=None,css='business',sc=('business-data','business'))}
def css():return r('style.css')+'.bas3 [aria-current]:before{inset:0 0 auto!important;width:auto!important;border-radius:0!important}.noms2{display:grid;grid-template-columns:1fr 1fr;gap:var(--e);align-items:start;margin-bottom:18px}.noms2 .c{padding:0 24px}.noms2 summary{display:flex;justify-content:space-between;align-items:center;gap:16px;min-height:72px;cursor:pointer;list-style:none}.noms2 summary::-webkit-details-marker{display:none}.noms2 summary:after{content:"";width:9px;height:9px;border:solid var(--g);border-width:0 2px 2px 0;transform:rotate(45deg) translate(-2px,-2px);margin-right:4px}.noms2 [open] summary:after{transform:rotate(225deg)}.noms2 .h3{white-space:nowrap}.noms2 small{white-space:nowrap;margin-left:auto;font-size:var(--t5);color:var(--g)}.noms2 p{padding:0 0 22px;line-height:1.7}.lk2{text-decoration:underline;text-underline-offset:4px}.parc .haut h1{max-width:11em}@media(max-width:700px){.noms2{grid-template-columns:1fr}.noms2 .c{padding:0 18px}}.deuxp{grid-template-columns:7fr 5fr}@media(max-width:1100px){.deuxp{grid-template-columns:1fr 1fr}}@media(max-width:700px){.deuxp{grid-template-columns:1fr}}'
