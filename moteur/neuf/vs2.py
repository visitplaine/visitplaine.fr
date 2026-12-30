# -*- coding: utf-8 -*-
# Visiter, dessin en cartes, en trois langues.
# vs/page.html et vs/app.js sont écrits en français ; vs/html.txt (fr|en|zh) et vs/js.txt (blocs) donnent les deux autres langues. Un texte oublié arrête la fabrication.
import re,json,os
from fab import im,OIS,dossier
ICI=os.path.dirname(os.path.abspath(__file__));SITE=os.path.dirname(os.path.dirname(ICI));r=lambda f:open(ICI+'/vs/'+f,encoding='utf-8').read()
ic=lambda p:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{p}"/></svg>'
BAS=ic('M6 9.500L12 15.500L18 9.500');DR=ic('M9.500 6L15.500 12L9.500 18')
LOUPE='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.500 15.500L20.500 20.500"/></svg>'
L=[('perouges','Pérouges','glycine','Une cité du Moyen Âge, debout sur sa colline.','pg','Rues en accès libre','50% 60%'),
('ambronay','Ambronay','cloitre','Une abbaye et son cloître gothique.','p','','50% 60%'),
('allymes','Les Allymes','allymes','Une forteresse du XIV<sup>e</sup> siècle.','pm','','62% 40%'),
('albarine','L’Albarine','eau','Une rivière au pied des montagnes.','em','Accès libre','70% 60%'),
('confluence','La confluence','fresque','Une église peinte, là où l’Ain rejoint le Rhône.','epm','Église ouverte de 7 h à 19 h','50% 60%'),
('bugey','Le Bugey','vignes','Des vignes, et le cerdon, un rosé à bulles.','gm','À Saint-Sorlin-en-Bugey','40% 70%')]
COT=dict(perouges='g',ambronay='g',allymes='d',albarine='g',confluence='d',bugey='d')
IMGS=('porte','tilleul','galette','plaque-noms','toits','tarte','nef','tour','passerelle','charabotte')
E=[('p','Vieilles pierres','portail'),('e','Au bord de l’eau','pont'),('m','Marcher, pédaler','venelle'),('g','À goûter','galette')]
JO=[('A','Pérouges','Une demi-journée, en train ou en voiture','place','40% 60%'),('B','Meximieux 1944 et Pérouges','Une journée, en train','colline','50% 30%'),('C','L’abbaye et le château','Une journée, en voiture','archives','60% 40%')]
ob=lambda k,o,sz,alt='':im(k,alt,sz,True,f' style="object-position:{o}"')
def corps(H,i,pays):
  def lieu(k,n,p,x,g,s,o):return f'<a class="c sur l-{k}" data-k="{k}" data-g="{g}" href="/fr/{k}/"><div class="im">{ob(p,o,"(max-width:700px) 50vw, 33vw")}</div><div class="tx"><h3 lang="fr">{n}</h3><p>{x}</p><div class="fa"><b data-r="{k}"></b><span id="s-{k}">{s}</span></div></div></a>'
  sv=re.search(r'<svg viewBox="262 92 696 420"[\s\S]*?</svg>',H).group()
  pos={k:(a,b) for k,a,b in re.findall(r'class="pin \w" data-k="(\w+)" style="left:([\d.]+)%;top:([\d.]+)%"',H)}
  pins=''.join(f'<a class="pin {COT[k]}" data-k="{k}" data-g="{g}" href="/fr/{k}/" style="left:{pos[k][0]}%;top:{pos[k][1]}%" lang="fr"><i></i>{n}</a>' for k,n,p,x,g,s,o in L)
  carte=f'<div class="c carte"><div class="vers"><span></span><span><b>Genève</b>, à l’est</span></div><div class="plan">{sv}{pins}</div><div class="vers"><span><b>Lyon</b>, à l’ouest</span><span>Les 53 communes</span></div></div>'
  c=[lieu(*l) for l in L]
  FR=re.search(r'<svg class="fr"[\s\S]*?</svg>',H).group();pth=re.search(r'<path[^>]*/>',FR).group()
  FRANCE=f'<svg viewBox="2 0 146 124" role="img" aria-label="La Plaine de l’Ain sur la carte de France, à l’est, entre Lyon et Genève">{pth}<circle class="v" cx="64" cy="29.300" r="1.300"/><text x="60.500" y="31.200" text-anchor="end">Paris</text><circle class="v" cx="84.500" cy="66.500" r="1.300"/><text x="81.500" y="68.600" text-anchor="end">Lyon</text><circle class="v" cx="95.300" cy="61.200" r="1.300"/><text x="98.500" y="60">Genève</text><circle class="nous" cx="89.500" cy="64.300" r="2.900"/><path class="ln" d="M91.300 67.200L97 75.500"/><text x="97.500" y="80.500">Pérouges</text></svg>'
  V=dict(TUILES=''.join(f'<a class="tu" href="/fr/{k}/"><div class="im">{ob(p,o,"200px")}</div><span lang="fr">{n}</span></a>' for k,n,p,x,g,s,o in L),
    ENVIES=''.join(f'<a class="tu" href="#ou" data-g="{g}"><div class="im">{im(p,"","240px")}</div><span>{n}</span></a>' for g,n,p in E),ENVIESL=''.join(f'<a href="#ou" data-g="{g}">{n}</a>' for g,n,p in E),
    LIEUX=c[0]+carte+''.join(c[1:]),JOURS=''.join(f'<button class="c sur" type="button" data-j="{j}"><span class="im">{ob(p,o,"(max-width:700px) 100vw, 33vw")}</span><span class="tx"><span class="h3">{n}</span><small>{x}</small></span></button>' for j,n,x,p,o in JO),PAYS=pays,FRANCE=FRANCE,BAS=BAS,DR=DR,LOUPE=LOUPE,OIS=OIS,S='/fr/')
  h=r('page.html');h=h[h.index('<body>')+6:h.index('<script>')]
  h=re.sub(r'\{\{I:(\w+)\|([^}]*)\}\}',lambda m:im(m[1],m[2],'max(100vw,140vh)' if m[1]=='ruelle' else '(max-width:900px) 100vw,50vw',m[1]!='ruelle'),h)
  for k,v in V.items():h=h.replace('{{'+k+'}}',v)
  assert '{{' not in h;return h
def carte(H,i,f):
  # la carte claire de l'accueil, seule, pour la page Voir
  h=corps(H[0],0,'');a=h.index('<div class="c carte">');b=h.index('<a class="c sur l-ambronay"',a);h=h[a:b]
  if i:h=re.sub(r'href="(/fr/[^"]*)"',lambda m:f'href="{f(m[1])}"',traduit(h+'<select id="pays"></select>',i).split('<select')[0])
  return '<section class="sec carte2">'+h+'</section>'
LIGNES=[x.split('|') for x in r('html.txt').strip().split('\n')] if os.path.exists(ICI+'/vs/html.txt') else []
def traduit(h,i):
  M={x[0]:x[i] for x in LIGNES};oubli=[];h=h.replace('Une forteresse du XIV<sup>e</sup> siècle.','Une forteresse du quatorzième siècle.')
  def t(s):
    k=re.sub(r'\s+',' ',s.strip())
    if not k or k=='@@PAYS@@' or not re.search('[A-Za-zÀ-ÿ]',k):return s
    if k not in M:oubli.append(k);return s
    return s.replace(s.strip(),M[k])
  pays=h[h.find('<select id="pays">'):h.find('</select>',h.find('<select id="pays">'))];h=h.replace(pays,'@@PAYS@@')
  h=re.sub(r'(aria-label|placeholder|alt)="([^"]+)"',lambda m:f'{m[1]}="{t(m[2])}"',h)
  h=re.sub(r'>([^<>]+)<',lambda m:'>'+t(m[1])+'<',h)
  assert not oubli,('à traduire',i,oubli)
  h=re.sub(r'>(\d+),(\d\d)[ \u00a0]€<',(lambda m:f'>€{m[1]}.{m[2]}<') if i==1 else (lambda m:f'>{m[1]}.{m[2]} 欧元<'),h)
  if i==2:h=h.replace('</span>.</p>','</span>。</p>')
  return h.replace('@@PAYS@@',pays.replace('Choisir',('','Choose','请选择')[i]))
def script(i):
  s=r('app.js')
  if i==0:return s
  for b in r('js.txt').split('\n===\n'):
    x=b.strip('\n').split('\n---\n');assert len(x)==3,b
    assert x[0] in s,('introuvable',x[0]);s=s.replace(x[0],x[i])
  reste=[m for m in re.findall(r"'[^'\n]*'|`[^`]*`",re.sub(r'(?m)^//.*|\s//.*$','',s)) if re.search('[éèêàçîôûÉÀ]|(?<![\\w.#-])(le|la|les|des|une|jour|pour|avec|votre)(?![\\w-])',re.sub('<[^>]+>','',m)) and not re.search(r'Pérouges|Ambérieu|Ambronay|Rhône|[?]de=|^.le.$',m)]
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
D=('Pérouges à 32 minutes de Lyon en train, un cloître, un château, une rivière. Votre journée avec les vrais horaires de train, les prix et la météo.','Pérouges, 32 minutes from Lyon by train, a cloister, a castle and a river. Your day planned with real train times, prices and the weather.','从里昂乘火车 32 分钟到佩鲁日，还有回廊、城堡与河流。按真实火车时刻、票价和天气安排您的行程。')
LANGUES=(('fr','FR','fr'),('en','EN','en'),('zh','中文','zh'))
def langues(i):
  return ''.join(f'<a href="{"#haut" if j==i else "/"+l+"/"}" lang="{l}"'+(' aria-current="true"' if j==i else f' hreflang="{l}"')+f'>{n}</a>' for j,(l,n,_) in enumerate(LANGUES))
def tout(H,vers,trajets):
  # H : la page actuelle dans les trois langues (pour la carte et les passeports) ; vers(i) traduit une adresse française
  O={};A=SITE+'/accueil/';IMG={k:dossier(k)[1]+k+'-800.webp' for k in IMGS}
  for k in IMG:assert os.path.exists(SITE+'/medias/'+os.path.basename(IMG[k])),k
  open(A+'visiter-trains.js','w').write('const TR='+trains(trajets)+';')
  for i,l in enumerate(('fr','en','zh')):
    P=H[i][H[i].index('id="pays"'):];P=''.join(re.findall(r'<option value="\w">[^<]+</option>',P[:P.index('</select>')]))
    h=corps(H[0],i,P)
    h=re.sub(r'<a href="#haut" lang="fr" aria-current="true">FR</a><a [^>]*>EN</a><a [^>]*>中文</a>','@@LG@@',h);assert h.count('@@LG@@')==2
    if i:
      h=h.replace('href="/fr/business/"','href="/fr/entreprises/"').replace('href="/fr/vivre-ici/"','href="/fr/tournages/"').replace('>Vivre ici<','>Tournages<')
      f=vers(i);h=re.sub(r'href="(/fr/[^"]*)"',lambda m:f'href="{f(m[1])}"',traduit(h.replace('@@LG@@','<!--LG-->'),i)).replace('<!--LG-->','@@LG@@')
    h=h.replace('@@LG@@',langues(i));n='visiter'+('' if i==0 else '-'+l)
    open(A+n+'.js','w').write(f"const IMG={json.dumps(IMG,separators=(',',':'))},S='/{l}/';\n"+script(i))
    O[i,'accueil']=dict(t=T[i],d=D[i],c=h,at='',ph='ruelle',ld=None,css='visiter',sc=('visiter-trains',n))
  return O
def css():return r('style.css')
