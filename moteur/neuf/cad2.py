# -*- coding: utf-8 -*-
# L'en-tête et le pied des accueils en cartes, repris tels quels sur les pages intérieures : un seul menu par partie, partout le même.
import re,os
ICI=os.path.dirname(os.path.abspath(__file__));r=lambda f:open(ICI+'/'+f,encoding='utf-8').read()
GARDE=re.compile(r'\.(tete|fine|blanc|ouvert|loin|cache|barre|logo|ois|rub|rd|burger|bt|pan|tuiles|tu|quatre|ch|liste|deux|lg|mn|c|sur|tx|im|h3|va|ic|pied|src|bas3|saut|voile|nw)(?![\w-])|#(trouve|tiroir|cherche|tete)|:root$|(a|button|input|img|svg|ul|ol|b|h3|p|small|:focus-visible|\[hidden\])(?![\w-])')
RAC=re.compile(r'\.(tete|pied|bas3|saut|voile)(?![\w-])|#tete')
B=':is(.tete,.pied,.bas3)'
def css(regles):
  def f(x):
    o=''
    for q,c in regles(x):
      if q[:6]=='@media':
        y=f(c);o+=f'{q}{{{y}}}' if y else '';continue
      if q[0]=='@':o+=f'{q}{{{c}}}';continue
      S=[]
      for z in re.split(r',(?![^(]*\))',q):
        z=z.strip()
        if not GARDE.match(z):continue
        S.append(z if RAC.match(z) else B if z==':root' else '.tete'+z if re.match(r'\.(blanc|ouvert|loin)[ :]',z) else B+' '+z)
      if S:o+=f'{",".join(S)}{{{c}}}'
    return o
  v=f(r('vs/style.css'));b=f(re.sub(r'^:root|(?<=\{):root','.x',r('bu/style.css')))
  # Business ne garde que ce que Visiter n'a pas : ses menus en cartes
  b=''.join(f'{q}{{{c}}}' for q,c in regles(b) if '.mn' in q or '.voile' in q or '.deux' in q or '.liste b' in q or '.liste small' in q)
  def g(x):
    o=''
    for q,c in regles(x):
      if q[:6]=='@media':
        y=g(c);o+=f'{q}{{{y}}}' if y else '';continue
      if re.match(r'\.(carte|plan|pin|vers)(?![\w-])',q):o+='.carte2 '+re.sub(r',\s*','.carte2 ,',q)+f'{{{c}}}'
    return o
  return v+b+g(r('vs/style.css'))+'.carte2{--n:#28231d;--g:#665f55;--p:12px;--t5:15px}.carte2 .carte{background:#fff;border-radius:18px;padding:24px 26px;position:relative}.carte2 .plan{width:100%;max-width:820px;margin:10px auto;columns:auto}.carte2 .plan svg{width:100%!important;height:100%!important;max-width:none}.carte2 .pin{color:var(--n);text-decoration:none}.tete summary:after,.tete summary:before{display:none!important}.tete li,.pied li{margin:0;padding:0;border:0}.tete .com53 li{break-inside:avoid}.tete .liste b{color:var(--n)}@media(max-width:1100px){.tete #tiroir,.tete #cherche{height:calc(100dvh - 60px);max-height:none}}.sur .tete:not(.blanc):not(.ouvert):before{content:"";position:absolute;inset:0 0 -50px;z-index:-1;background:linear-gradient(#1a1510a6,#1a151000);pointer-events:none}.tete .sur{color:#fff}.tete .mn .sur{min-height:264px}.tete .mn .c:not(.sur):hover{background:#fffdf9}.pied{font-size:17px;line-height:1.45;background:none;color:var(--n)}.tete{font-size:17px;line-height:1.45}.tete .com53{columns:4;column-gap:28px}.tete .com53 a{display:flex;align-items:center;min-height:36px}.tete .com53 a:hover{text-decoration:underline;text-underline-offset:4px}@media(max-width:1100px){.tete .com53{columns:2}.tete .com53 a{min-height:44px;line-height:1.2}}.tete.blanc .barre>.bt{display:inline-flex}body.in:not(.sur){padding-top:112px}@media(max-width:1100px){body.in:not(.sur){padding-top:60px}}.in:not(.sur) .tete.blanc:not(.ouvert) .fine{display:flex}@media(max-width:1100px){.tete.blanc .barre>.bt{display:none!important}.in:not(.sur) .tete.blanc .fine{display:none!important}}.in main{padding-bottom:0}'
def morceaux(c):
  a=c.index('<header');b=c.index('</header>')+9;f=c.index('<footer');g=c.index('</footer>')+9;n=re.search(r'<nav class="bas3".*?</nav>',c,re.S)[0]
  return c[a:b],c[f:g],n
def langues(x,i,alt):
  L=('fr','en','zh');N=('FR','EN','中文')
  t=''.join(f'<a href="{alt[j]}" lang="{L[j]}"'+(' aria-current="true"' if j==i else f' hreflang="{L[j]}"')+f'>{N[j]}</a>' for j in range(3))
  return re.sub(r'<a href="[^"]*" lang="fr"[^>]*>FR</a><a [^>]*>EN</a><a [^>]*>中文</a>',t,x)
def habille(c,i,ch,home,alt):
  # c : le corps d'un accueil ; ch : l'adresse de la page ; home : l'adresse de l'accueil de sa partie
  t,p,n=morceaux(c);x=t+'@@@'+p+'@@@'+n
  x=x.replace('href="#haut"',f'href="{home}"');x=re.sub(r'href="#(\w)',lambda m:f'href="{home}#{m[1]}',x)
  x=re.sub(r'href="([^"#]*)(#\w+)" data-([gv])="?(\w)"?',r'href="\1?\3=\4\2"',x)
  x=x.replace('class="rd" aria-label','class="rd loupe" aria-label');x=langues(x,i,alt)
  x=re.sub(rf'(<a (?:class="[^"]*" )?href="{re.escape(ch)}")(?! aria-current)(?! lang)(?=[ >])',r'\1 aria-current="page"',x) if ch!=home else x
  t,p,n=x.split('@@@');return t+('<div class="voile"></div>' if 'voile' in c else ''),p+n
def onglet(x,a,b):
  # met la barre dorée sur la bonne partie
  def g(m):
    y=m[0].replace(' aria-current="page"','');return y.replace(f'href="{b}"',f'href="{b}" aria-current="page"')
  return re.sub(r'<div class="fine"><div>.*?</div>|<nav class="bas3".*?</nav>',g,x,flags=re.S)
def vivre(v,noms,slug):
  # Vivre ici garde son propre accueil ; ses pages intérieures prennent l'en-tête commun, avec ses rubriques
  t,p,n=morceaux(v);BAS=re.search(r'<button aria-expanded="false" aria-controls="m-faire">[^<]*(<svg.*?</svg>)',t)[1];DR='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M9.500 6L15.500 12L9.500 18"/></svg>'
  L=''.join(f'<li><a href="/fr/vivre-ici/communes/{slug(x)}/">{x}</a></li>' for x in noms)
  BN=(('sante/','Un médecin, une pharmacie','La nuit et le week-end compris'),('demarches/','Une aide pour mes papiers','Avec un conseiller, gratuitement'),('#besoins','Sans voiture','Train, minibus, bus du parc'),('#besoins','Poubelles et déchèterie','Horaires, collecte, plaque'),('#besoins','J’ai entre 11 et 25 ans','Une aide, un métier, un stage'),('#besoins','J’ai plus de 60 ans','Bien vivre chez soi'))
  BS=''.join(f'<a class="c" href="/fr/vivre-ici/{u}"><span class="h3">{a}</span><p>{b}</p></a>' for u,a,b in BN)
  t=re.sub(r'<nav class="rub".*?</nav>',f'<nav class="rub" aria-label="Vivre ici"><button aria-expanded="false" aria-controls="m-com">Ma commune {BAS}</button><a href="/fr/agenda/">Sortir</a><a href="/fr/vivre-ici/marches/">Les marchés</a><button aria-expanded="false" aria-controls="m-bes">Il me faut {BAS}</button></nav>',t,flags=re.S)
  t=re.sub(r'<div class="pan" id="m-ou".*?(?=<div class="pan" id="cherche")',f'<div class="pan" id="m-com" hidden><ul class="com53">{L}</ul></div><div class="pan" id="m-bes" hidden><div class="mn">{BS}</div></div>\n',t,flags=re.S)
  k=t.index('id="tiroir"');k=t.index('>',k)+1;lg=t.index('<div class="lg">',k)
  t=t[:k]+'<div class="liste">'+f'<details><summary>Ma commune {BAS}</summary><div><ul class="com53">{L}</ul></div></details>'+''.join(f'<a href="{u}">{x} {DR}</a>' for u,x in(('/fr/agenda/','Sortir'),('/fr/vivre-ici/marches/','Les marchés'),('/fr/vivre-ici/demarches/','Les papiers'),('/fr/vivre-ici/sante/','La santé'),('/fr/vivre-ici/salles/','Louer une salle'),('/fr/vivre-ici/#besoins','Il me faut')))+'</div>'+t[lg:]
  t=re.sub(r'<a class="bt".*?</a>','',t).replace('château, train, galette','mairie, marché, passeport')
  x=(t+'@@@'+p+'@@@'+n).replace('href="#haut" aria-current="page">Visiter','href="/fr/">Visiter').replace('href="/fr/vivre-ici/">Vivre ici','href="#haut" aria-current="page">Vivre ici')
  t,p,n=x.split('@@@');li=lambda *a:'<ul>'+''.join(f'<li><a href="{u}">{y}</a></li>' for u,y in a)+'</ul>'
  p=re.sub(r'(</p></div>).*?(?=<div class="src">)',lambda m:m[1]+'<div>'+li(('/fr/vivre-ici/','Ma commune'),('/fr/agenda/','L’agenda'),('/fr/vivre-ici/marches/','Les marchés'),('/fr/vivre-ici/demarches/','Les démarches'),('/fr/vivre-ici/sante/','La santé'),('/fr/vivre-ici/salles/','Louer une salle'),('/fr/vivre-ici/loisirs/','Piscine, cinéma, livres'),('/fr/plan-du-site/','Plan du site'))+'</div><div>'+li(('/fr/','Visiter'),('/fr/business/','Business'))+'</div>',p,count=1,flags=re.S)
  return t+p+n

def index(X,slug):
  # la recherche garde ses entrées ; leurs adresses suivent les nouveaux accueils
  D={'/fr/#reserver':'/fr/agenda/','/fr/#preparer:train':'/fr/#venir','/fr/#preparer:avion':'/fr/venir/','/fr/#preparer:route':'/fr/#venir','/fr/#preparer:papiers':'/fr/#questions','/fr/#preparer:meteo':'/fr/#venir','/fr/#agenda:s':'/fr/agenda/','/fr/#agenda:p':'/fr/agenda/','/fr/#agenda:0':'/fr/agenda/','/fr/#agenda:f':'/fr/agenda/','/fr/vivre-ici/#auj':'/fr/vivre-ici/marches/','/fr/vivre-ici/#noter':'/fr/vivre-ici/#savoir','/fr/vivre-ici/#direct':'/fr/vivre-ici/','/fr/business/#carte':'/fr/business/#entreprises','/fr/business/#ici':'/fr/entreprises/','/fr/vivre-ici/#besoins:1':'/fr/vivre-ici/sante/','/fr/vivre-ici/#besoins:2':'/fr/vivre-ici/demarches/','/fr/vivre-ici/#besoins:4':'/fr/vivre-ici/marches/'};O=[]
  for x in X:
    u=x[1]
    if u in D:u=D[u]
    elif '?c=' in u:u='/fr/vivre-ici/communes/'+slug(u.split('?c=')[1].split('#')[0])+'/'
    elif '?q=' in u:u=u.replace('#carte','#entreprises')
    elif u.startswith('/fr/#faire:'):u={'p':'/fr/voir/','e':'/fr/albarine/','m':'/fr/balades/'}.get(u[-1],'/fr/perouges/')
    elif u.startswith('/fr/vivre-ici/#semaine'):u='/fr/vivre-ici/marches/' if u.endswith(':m') else '/fr/vivre-ici/#sortir'
    elif u.startswith('/fr/vivre-ici/#besoins'):u='/fr/vivre-ici/#besoins'
    elif u.startswith('/fr/business/#trouver:'):u=f'/fr/business/?v={u[-1]}#trouver'
    elif u.startswith('/fr/business/#carte:'):u=f'/fr/business/?m={u.split(":")[1]}#entreprises'
    elif u.startswith('/fr/business/#ici:'):u='/fr/entreprises/'+u.split(':')[1]+'/'
    if [x[0],u] not in [[y[0],y[1]] for y in O]:O.append([x[0],u]+list(x[2:]))
  return O
