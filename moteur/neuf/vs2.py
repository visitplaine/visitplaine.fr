# -*- coding: utf-8 -*-
# Visiter, dessin en cartes, en trois langues.
# vs/page.html et vs/app.js sont écrits en français ; vs/html.txt (fr|en|zh) et vs/js.txt (blocs) donnent les deux autres langues. Un texte oublié arrête la fabrication.
import re,json,os,sys
from fab import im,OIS,dossier
import utile as UT,bd as BD
ICI=os.path.dirname(os.path.abspath(__file__));SITE=os.path.dirname(os.path.dirname(ICI));r=lambda f:open(ICI+'/vs/'+f,encoding='utf-8').read()
ic=lambda p:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{p}"/></svg>'
BAS=ic('M6 9.500L12 15.500L18 9.500');DR=ic('M9.500 6L15.500 12L9.500 18')
LOUPE='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.500 15.500L20.500 20.500"/></svg>'
L=[('perouges','Pérouges','perouges-lierre','37 min','50% 60%'),('ambronay','Ambronay','cloitre','47 min','50% 60%'),('allymes','Les Allymes','allymes','58 min','62% 40%'),('albarine','L’Albarine','eau','1 h 03','70% 60%'),('confluence','La confluence','fresque','33 min','50% 60%'),('bugey','Le Bugey','vignes','45 min','40% 70%')]
COT=dict(perouges='g',ambronay='g',allymes='d',albarine='g',confluence='d',bugey='d')
E=[('voir','Vieilles pierres','portail'),('albarine','Au bord de l’eau','pont'),('balades','Marcher, pédaler','leyment-bois'),('perouges','À goûter','galette')]
ob=lambda k,o,sz,alt='':im(k,alt,sz,True,f' style="object-position:{o}"')
# les trois images du premier écran : photo, titre, lien, adresse, cadrage
SC=(('ruelle-s','Un village du Moyen Âge, à 32\u00a0minutes de Lyon','Voir Pérouges','perouges','50% 60%'),('perouges-noel-s','Pérouges, un jour de décembre','Rester un week-end','un-week-end','50% 82%'),('mollon-eau-s','La rivière d’Ain, à Mollon','Choisir une balade','balades','50% 50%'))
LX=(('c:meximieux','Meximieux','La gare, le marché du mercredi','meximieux-ville','50% 62%'),('allymes','Les Allymes','Une forteresse au-dessus de la plaine','allymes-c','66% 50%'),('albarine','L’Albarine','De l’eau verte, un sentier facile','eau-c','62% 50%'),('c:amberieu-en-bugey','Ambérieu','La plus grande ville, deux marchés','amberieu-cascade','50% 60%'),('ambronay','Ambronay','Un cloître gothique, entrée libre','cloitre-c','60% 50%'),('chazey','Chazey','Un château dans son parc','chazey-chateau-c','50% 60%'),('c:lagnieu','Lagnieu','Des étangs et des chemins','lagnieu-parc','60% 60%'),('bugey','Le Bugey','Des vignes, et le cerdon, un rosé à bulles','vignes-c','50% 50%'),('confluence','La confluence','Une église peinte, là où l’Ain rejoint le Rhône','fresque-c','50% 50%'))
CAD={'colline-c':('','100vw'),'galette':('50% 40%','(max-width:900px) 92vw,50vw'),'perouges-detour-c':('50% 70%','100vw'),'plaque-merci':('50% 50%','(max-width:900px) 100vw,45vw')}
def depuis():
  sys.path.insert(0,ICI+'/vs');import petite_carte as DP
  return DP.svg(UT.PLAT)[0]
def plan_(H):
  sv=re.search(r'<svg viewBox="262 92 696 420"[\s\S]*?</svg>',H).group()
  pos={k:(a,b) for k,a,b in re.findall(r'class="pin \w" data-k="(\w+)" style="left:([\d.]+)%;top:([\d.]+)%"',H)}
  return f'<div class="plan">{sv}'+''.join(f'<a class="pin {COT[k]}" data-k="{k}" href="/fr/{k}/" style="left:{pos[k][0]}%;top:{pos[k][1]}%" lang="fr"><i></i>{n}</a>' for k,n,p,x,o in L)+'</div>'
# les communes : leur page est en français dans les trois langues ; @C@ n'est donc pas traduit
CM=lambda k:'@C@'+k[2:]+'/' if k[:2]=='c:' else f'/fr/{k}/'
VIL=(('Meximieux','d'),('Ambérieu-en-Bugey','g'),('Lagnieu','d'))
def communes():
  import vi2
  return [(vi2.ap(n),vi2.slug(vi2.ap(n)),d) for n,d,*_ in json.load(open(ICI+'/carte.json'))['com']]
def plan53(H):
  h=plan_(H);D={d:(n,s) for n,s,d in communes()}
  def p(m):
    n,s=D[m[1]];return f'<a href="@C@{s}/" data-n="{n}" tabindex="-1"><title>{n}</title>{m[0]}</a>'
  h,k=re.subn(r'<path d="([^"]*)"/>',p,h);assert k==53,k
  P=''
  for n,c in VIL:
    s,d=next((s,d) for a,s,d in communes() if a==n);X=[tuple(map(float,z)) for z in re.findall(r'(-?[\d.]+) (-?[\d.]+)',d)]
    x=(min(a for a,_ in X)+max(a for a,_ in X))/2;y=(min(b for _,b in X)+max(b for _,b in X))/2
    P+=f'<a class="pin v {c}" href="@C@{s}/" style="left:{(x-262)/6.96:.2f}%;top:{(y-92)/4.2:.2f}%" lang="fr"><i></i>{n.split("-en-")[0]}</a>'
  return h[:-6]+P+'</div>'
def corps(H,i):
  V=dict(TUILES=''.join(f'<a class="tu" href="/fr/{k}/"><div class="im">{ob(p,o,"200px")}</div><span lang="fr">{n}</span></a>' for k,n,p,x,o in L),
    ENVIES=''.join(f'<a class="tu" href="/fr/{u}/"><div class="im">{im(p,"","240px")}</div><span>{n}</span></a>' for u,n,p in E),
    LIEUX=''.join(f'<a href="{CM(k)}"{" hreflang=fr" if k[:2]=="c:" else ""}><span>{ob(p,o,"(max-width:700px) 120vw,(max-width:1000px) 70vw,50vw")}</span><b lang="fr">{n}</b><small>{t}</small></a>' for k,n,t,p,o in LX),
    SC=''.join(im(n,'','(max-width:700px) 130vw,max(100vw,140vh)',k>0,f' style="object-position:{o}"') for k,(n,t,l,u,o) in enumerate(SC)),
    TX=''.join(f'<a href="/fr/{u}/"{"" if k else " class=on"}><em class="fr_"><i></i>La Plaine de l’Ain, en France</em><{"p" if k else "h1"}>{t}</{"p" if k else "h1"}><span>{l}</span></a>' for k,(n,t,l,u,o) in enumerate(SC)),DEPUIS=depuis(),
    CARTE='<div class="crt"><div><p>53 communes, entre Lyon et Genève</p><p class="pt">Touchez une commune pour ouvrir sa page.</p><label class="cmu"><select id="cmn" aria-label="Choisir une commune"><option value="">Toutes les communes</option>'+''.join(f'<option value="@C@{s}/" lang="fr">{n}</option>' for n,s,d in communes())+'</select></label><a class="fl lcm" id="lcm" hreflang="fr" href="#autour" hidden>Ouvrir sa page</a></div>'+plan53(H)+'</div>',BAS=BAS,DR=DR,LOUPE=LOUPE,OIS=OIS,S='/fr/',AN=str(__import__('datetime').date.today().year))
  h=r('page.html');h=h[h.index('<body>')+6:h.index('<script>')]
  h=re.sub(r'\{\{I:([\w-]+)\|([^}]*)\}\}',lambda m:im(m[1],m[2],CAD[m[1]][1],True,f' style="object-position:{CAD[m[1]][0]}"' if CAD[m[1]][0] else ''),h)
  for k,v in V.items():h=h.replace('{{'+k+'}}',v)
  assert '{{' not in h;return h
def carte(H,i,f):
  # la carte claire, seule, pour la page Voir
  h=f'<div class="c carte"><div class="vers"><span></span><span><b>Genève</b>, à l’est</span></div>{plan_(H[0])}<div class="vers"><span><b>Lyon</b>, à l’ouest</span><span>Les 53 communes</span></div></div>'
  if i:h=re.sub(r'href="(/fr/[^"]*)"',lambda m:f'href="{f(m[1])}"',traduit(h,i))
  return '<section class="sec carte2">'+h+'</section>'
FAQ=(('Peut-on venir sans voiture ?','À Pérouges, oui : 32 minutes de train depuis Lyon, puis 20 minutes à pied. Pour les autres lieux, la voiture est plus simple.'),('Faut-il payer pour entrer à Pérouges ?','Non. On entre dans la cité librement, tous les jours.'),('Combien de temps faut-il prévoir ?','Une demi-journée pour Pérouges. Deux jours pour ajouter Ambronay, les Allymes et la vallée de l’Albarine.'),('Quels papiers pour entrer en France ?','Union européenne et Suisse : une carte d’identité ou un passeport valide. Autres pays : la règle dépend du vôtre, elle est sur <a class="plus" href="https://france-visas.gouv.fr/" target="_blank" rel="noopener">France-Visas</a>.'))
def questions(i):
  # les questions, sur la page Venir
  h=UT.feuille('base','lieux','journees')+'<div class="u" id="questions" style="padding-top:clamp(56px,6vw,96px);scroll-margin-top:60px"><section class="bloc"><h2>Questions</h2><div class="carte_ qu_">'+''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in FAQ)+'</div></section></div>'
  return traduit(h,i) if i else h
LIGNES=[x.split('|') for x in r('html.txt').strip().split('\n')] if os.path.exists(ICI+'/vs/html.txt') else []
def traduit(h,i):
  M={x[0]:x[i] for x in LIGNES};oubli=[];NOMS_={n for n,_,_ in communes()}-set(M)
  def t(s):
    k=re.sub(r'\s+',' ',s.strip())
    if not k or not re.search('[A-Za-zÀ-ÿ]',k):return s
    if k in NOMS_ or k[:2]=='© ':return s
    if k not in M:oubli.append(k);return s
    return s.replace(s.strip(),M[k])
  h=re.sub(r'(aria-label|placeholder|alt)="([^"]+)"',lambda m:f'{m[1]}="{t(m[2])}"',h)
  h=re.sub(r'>([^<>]+)<',lambda m:'>'+t(m[1])+'<',h)
  assert not oubli,('à traduire',i,oubli)
  h=re.sub(r'>(\d+),(\d\d)[ \u00a0]€<',(lambda m:f'>€{m[1]}.{m[2]}<') if i==1 else (lambda m:f'>{m[1]}.{m[2]} 欧元<'),h)
  if i==2:h=h.replace('</span>.</p>','</span>。</p>')
  return h
def script(i):
  s=r('app.js')
  if i==0:return s
  for b in r('js.txt').split('\n===\n'):
    x=b.strip('\n').split('\n---\n');assert len(x)==3,b
    assert x[0] in s,('introuvable',x[0]);s=s.replace(x[0],x[i])
  reste=[m for m in re.findall(r"'[^'\n]*'|`[^`]*`",re.sub(r'(?m)^//.*|\s//.*$','',s)) if re.search('[éèêàçîôûÉÀ]|(?<![\\w.#-])(le|la|les|des|une|jour|pour|avec|votre)(?![\\w-])',re.sub('<[^>]+>','',m)) and not re.search(r'Pérouges|Ambérieu|Ambronay|Rhône|[?]de=|^.(le|jour).$',m)]
  assert not reste,('français restant',i,reste)
  return s
def trains(T):
  P=[];I={};D={};f=lambda k,d:[x for x in T[k].get(d,[]) if 'gve' in k or (lambda m:m(x[1])-m(x[0])>=30)(lambda t:int(t[:2])*60+int(t[3:]))]
  for d in sorted(T['lyo-mex']):
    p=json.dumps(dict(a=f('lyo-mex',d),r=f('mex-lyo',d),ga=f('gve-mex',d),gr=f('mex-gve',d)),separators=(',',':'))
    if p not in I:I[p]=len(P);P.append(p)
    D[d]=I[p]
  return '{"p":['+','.join(P)+'],"d":'+json.dumps(D,separators=(',',':'))+'}'

T=('Visit Plaine, Pérouges et la Plaine de l’Ain, près de Lyon','Visit Plaine: Pérouges and the Plaine de l’Ain, near Lyon','Visit Plaine：佩鲁日与法国安省平原，里昂近郊')
D=('Pérouges à 32 minutes de Lyon en train, l’abbaye d’Ambronay, le château des Allymes, une rivière et des vignes. Où aller, comment venir, quand.','Pérouges, 32 minutes from Lyon by train, Ambronay abbey, Les Allymes castle, a river and vineyards. Where to go, how to get here, and when.','从里昂乘火车 32 分钟到佩鲁日，还有昂布罗奈修道院、Allymes 城堡、河流与葡萄园。去哪里、怎么去、何时去。')
LANGUES=(('fr','FR','fr'),('en','EN','en'),('zh','中文','zh'))
def langues(i):
  return ''.join(f'<a href="{"#haut" if j==i else "/"+l+"/"}" lang="{l}"'+(' aria-current="true"' if j==i else f' hreflang="{l}"')+f'>{n}</a>' for j,(l,n,_) in enumerate(LANGUES))
def marcher(i,vers):
  # quatre balades sur sept, de la plus courte à la plus longue ; la liste complète est sur la page Balades
  import balades as BL
  u=vers(i)('/fr/balades/') if i else '/fr/balades/';V=dict(BL.ORDRE)
  t=(('Où marcher','À pied depuis la gare, au bord d’un étang, dans un bois.','Voir les sept balades'),('Where to walk','From the station, by a pond, through a wood.','See all seven walks'),('去哪散步','从火车站出发，沿着池塘，穿过树林。','查看全部七条路线'))[i]
  l=''.join(f'<a href="{u}#{k}"><b>{BL.B[V[k]][3][i].replace("，",",").split(",")[0]}</b><span>{BL.B[V[k]][2][i]}</span></a>' for k in('m44','aubepin','coulisses','fetan'))
  return f'<section class="o man mar" id="marcher"><div class="ph">{im("villieu-etang",BL.ALT["villieu-etang"][i],"(max-width:900px) 92vw,50vw",True)}</div><div><h2>{t[0]}</h2><p>{t[1]}</p><div class="mli">{l}</div><a class="li" href="{u}">{t[2]}</a></div></section>'
def tout(H,vers,trajets):
  # H : la page actuelle dans les trois langues (pour la carte et les passeports) ; vers(i) traduit une adresse française
  O={};A=SITE+'/accueil/'
  open(A+'visiter-trains.js','w').write('const TR='+trains(trajets)+';')
  for i,l in enumerate(('fr','en','zh')):
    h=corps(H[0],i)
    h=re.sub(r'<a href="#haut" lang="fr" aria-current="true">FR</a><a [^>]*>EN</a><a [^>]*>中文</a>','@@LG@@',h);assert h.count('@@LG@@')==2
    if i:
      h=h.replace('href="/fr/business/"','href="/fr/entreprises/"').replace('href="/fr/vivre-ici/"','href="/fr/tournages/"').replace('>Vivre ici<','>Tournages<')
      f=vers(i);h=re.sub(r'(href|data-[lg])="(/fr/[^"]*)"',lambda m:f'{m[1]}="{f(m[2])}"',traduit(h.replace('@@LG@@','<!--LG-->'),i)).replace('<!--LG-->','@@LG@@')
    h=h.replace('@C@','/fr/vivre-ici/communes/').replace('@@LG@@',langues(i)).replace('<!--BAL-->',marcher(i,vers)).replace('<!--AG-->',BD.bloc('visiter',i)).replace('">What to see</a><a','">See</a><a').replace('">Where to eat</a><a','">Eat</a><a').replace('">Where to sleep</a><a','">Sleep</a><a');n='visiter'+('' if i==0 else '-'+l)
    open(A+n+'.js','w').write(f"const S='/{l}/';\n"+script(i))
    O[i,'accueil']=dict(t=T[i],d=D[i],c=h,at='',ph='ruelle',ld=None,css='visiter',sc=('visiter-trains',n))
  return O
def css():return r('style.css')
