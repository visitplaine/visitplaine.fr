# Fabrique tout le site : python3 moteur/fabrique.py            (aperçu : montre aussi les adresses pas encore retenues)
#                         python3 moteur/fabrique.py --public   (pour la mise en ligne : seulement les adresses retenues)
import os,re,sys,json,html,hashlib,datetime as D
from urllib.parse import quote
sys.dont_write_bytecode=True;ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from textes import *
import lieux as VIEUX,trajet as TRAJ
from histoire import HT,HIST,recits
import portes as PORTES,vivre as VIVRE,tournages as TOURN,depuis as DEP
SLUG['vivre']=('vivre-ici','living-here','living-here');NOM['vivre']=VIVRE.V['nom']
for _k,_f in PORTES.F.items():SLUG['e:'+_k]=('entreprises/'+_k,'business/'+_k,'business/'+_k);NOM['e:'+_k]=(_f['nom'],)*3
for _k,_s in(('lyon',('depuis-lyon','day-trip-from-lyon','day-trip-from-lyon')),('geneve',('depuis-geneve','day-trip-from-geneva','day-trip-from-geneva'))):SLUG[_k]=_s;NOM[_k]=DEP.T[_k]['nom']
SLUG['histoire']=('histoire','history','history');NOM['histoire']=HT['nom']
R=os.path.dirname(ICI);URL='https://visitplaine.fr';PUBLIC='--public' in sys.argv;OUVERT=True  # Google peut afficher le site depuis le 29/12/2026
CACHE={'mentions','confidentialite','plan'}  # pages laissées hors de Google ; manger et dormir s'y ajoutent tant qu'elles n'ont aucune adresse
ADR=json.load(open(R+'/../Visit Plaine - sélection/adresses.json')) if os.path.exists(R+'/../Visit Plaine - sélection/adresses.json') else []
ADR=[a for a in ADR if a['statut']=='retenu' or not PUBLIC]
CACHE|={k for k,t in(('manger','table'),('dormir','nuit')) if not any(a['type']==t for a in ADR)}
police=lambda f,n,w,u:f"@font-face{{font-family:'{f}';font-weight:{w};font-display:swap;src:url(/fonts/{n}.woff2) format('woff2');unicode-range:{u}}}"
LAT='U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD';EXT='U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF'
CSS=''.join(police(*a) for a in(('Commissioner','commissioner-latin-1',400,LAT),('Commissioner','commissioner-latin-ext-0',400,EXT),('Commissioner','commissioner-latin-3',500,LAT),('Commissioner','commissioner-latin-ext-2',500,EXT),('Philosopher','philosopher-latin-400',400,LAT),('Philosopher','philosopher-latin-ext-400',400,EXT)))+open(ICI+'/style.css').read()
open(R+'/style.css','w').write(CSS);VER=hashlib.md5(CSS.encode()).hexdigest()[:8]
ICO=dict(voir='<path d="M12 21s7-6.2 7-11.5A7 7 0 005 9.500C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.600" r="2.300"/>',vivre='<path d="M4 11l8-7 8 7v9H4zM10 20v-6h4v6"/>',entreprises='<path d="M3 20V10l6 4v-4l6 4V5h5v15zM8 17h1M13 17h1"/>',tournages='<path d="M3 7h12v10H3zM15 11l6-3v8l-6-3z"/>',agences='<path d="M3 8h18v11H3zM9 8V5h6v3M3 13h18"/>')
PORTES5=('voir','vivre','entreprises','tournages','agences')
VIS=('voir','itineraires','agenda','manger','dormir','venir','histoire')
VISITER=('Visiter','Visit','旅游')
DRAP='<svg class="fr" viewBox="0 0 30 20" aria-hidden="true"><path fill="#fff" d="M0 0h30v20H0z"/><path fill="#000091" d="M0 0h10v20H0z"/><path fill="#e1000f" d="M20 0h10v20H20z"/></svg>'
def lien(i,k):
  if k=='accueil':return f'/{L[i]}/'
  return f'/{L[i]}/{SLUG[k][i] if k in SLUG else k}/'
def img(n,z,tot=False,alt=''):
  if n not in LIBRES:return '<span class="vide"></span>'
  p='/medias/'+n;return f'<img src="{p}-1280.webp" srcset="{p}-800.webp 800w,{p}-1280.webp 1280w,{p}-1920.webp 1920w" sizes="{z}" alt="{alt}"'+(' fetchpriority="high">' if tot else ' loading="lazy">')
brut=lambda s:re.sub('<[^>]+>','',s)
def date(e,i):
  a,b=(D.date.fromisoformat(x) for x in e[2:4])
  m=[('janv.','févr.','mars','avril','mai','juin','juil.','août','sept.','oct.','nov.','déc.'),('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec')]
  f=(lambda d,q=True:('1er' if d.day==1 else str(d.day))+(' '+m[0][d.month-1] if q else ''),lambda d,q=True:f'{d.day}'+(' '+m[1][d.month-1] if q else ''),lambda d,q=True:f'{d.month}月{d.day}日')[i]
  if a==b:return f(a)
  s=(' au ','–','至')[i];return f(a,a.month!=b.month)+s+f(b)
VIR=(', ',', ','，')
ev=lambda i,n=99:'<div class="liste">'+''.join(f'<div data-fin="{e[3]}"><h3>{e[0][i]}</h3><span>{date(e,i)}{VIR[i]}<span lang="fr">{e[1]}</span></span></div>' for e in EV[:n])+f'<p hidden>{M["videagenda"][i]}</p></div><script>{{const a=new Date(Date.now()-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10),l=[...document.querySelectorAll("[data-fin]")];l.forEach(e=>{{if(e.dataset.fin<a)e.remove()}});if(!document.querySelector("[data-fin]")){{const d=document.querySelector(".dates");if(d)d.remove();else document.querySelector(".liste>[hidden]").hidden=false}}}}</script>'
def tuiles(i,noms,cl=''):
  return f'<div class="lieux {cl}">'+''.join(f'<a href="{lien(i,k)}">{img(LIEUX[k].get("petit",LIEUX[k]["ph"]),"(max-width:760px) 90vw,50vw" if "large" in cl else "(max-width:760px) 68vw,330px")}<h3 lang="fr">{LIEUX[k]["nom"]}</h3><p>{LIEUX[k]["sous"][i]}</p></a>' for k in noms)+'</div>'
def adresses(i,t,n=99):
  A=[a for a in ADR if a['type']==t][:n]
  if not A:return f'<p class="gd" style="font-size:24px;line-height:1.35">{M["bientot"][i]}</p>'
  return '<div class="liste">'+''.join(f'<a href="https://www.google.com/maps/search/?api=1&amp;query={quote(a["nom"]+" "+a["ville"])}" target="_blank" rel="noopener"><h3 lang="fr">{a["nom"]}</h3><span lang="fr">{a["ville"]}</span></a>' for a in A)+'</div>'
def form(i):
  t=lambda k:M[k][i]
  return f'''<form novalidate><label>{t('f1')}<input name="a" autocomplete="organization"></label><label>{t('f2')}<input name="p" autocomplete="country-name"></label><label>{t('f3')}<input name="e" type="email" autocomplete="email"></label><button class="bt" type="submit">{t('f4')}</button><div role="status"></div></form><script>document.querySelector('form').onsubmit=e=>{{e.preventDefault();const f=[...e.target.querySelectorAll('input')],b=f.every(i=>i.value.trim()&&i.checkValidity());e.target.querySelector('[role=status]').textContent=b?{json.dumps(t('ok'),ensure_ascii=False)}:{json.dumps(t('ko'),ensure_ascii=False)};if(b)location.href='mailto:{W}?subject='+encodeURIComponent('Visit Plaine, '+f[0].value.trim())+'&body='+encodeURIComponent(f.map(i=>i.parentNode.firstChild.data+' : '+i.value.trim()).join('\\n')+'\\n\\n')}}</script>'''
PAGES=[]
PORTE=(('voir',('Visiter','Visit','旅游'),('Pérouges, la rivière, les châteaux, les vignes','Pérouges, the river, castles and vineyards','佩鲁日、河流、城堡与葡萄园')),('vivre',VIVRE.V['nom'],('Le marché du jour, la déchèterie, votre mairie','Today’s market, recycling, your town hall','今日集市、垃圾回收、市政厅')),('entreprises',NOM['entreprises'],('Ce qui se fabrique ici, et par qui','What is made here, and by whom','这里制造什么，由谁制造')),('tournages',NOM['tournages'],('Ce qui est possible, et qui appeler','What is possible, and who to call','哪些可行，该联系谁')),('agences',NOM['agences'],('Un groupe à accueillir','Bringing a group','带团前来')))
def page(i,k,titre,desc,corps,photo='perouges',clair=False,ld=None,photos=()):
  l=L[i];n=lambda q:NOM[q][i];ch=lien(i,k);nv=lambda q:VISITER[i] if q=='voir' else n(q)
  porte='voir' if k in VIS or k in LIEUX or k in('selection','lyon','geneve') else 'entreprises' if k[:2]=='e:' else k
  cp=lambda q:' aria-current="page"' if q==k else ' aria-current="true"' if q==porte else ''
  sous=''
  if porte=='voir':sous='<nav class="sous" aria-label="'+VISITER[i]+'"><div>'+''.join(f'<a href="{lien(i,q)}"{" aria-current=page" if q==k else " aria-current=true" if q=="voir" and k in LIEUX else ""}>{n(q)}</a>' for q in VIS)+'</div></nav>'
  if k=='vivre':sous='<nav class="sous" aria-label="'+n('vivre')+'"><div>'+''.join(f'<a href="#{q}">{t}</a>' for q,t in VIVRE.sommaire(i))+'</div></nav>'
  if sous and not clair:corps=corps.replace('</section>','</section>'+sous,1)
  elif sous:corps=corps.replace('padding-top:150px','padding-top:58px',1);corps='<div class="air"></div>'+sous+corps
  cur=lambda q:' aria-current="page"' if q==k else ''
  photos=[c[0] for c in CREDITS if f'/medias/{c[0]}-' in corps]
  if photo not in LIBRES:photo='perouges'
  cr=' ; '.join(f'<a href="https://commons.wikimedia.org/wiki/File:{quote(FICHIER[c[0]].replace(" ","_"))}">{c[1]}</a>, {c[2]}, <a href="{LICENCE[c[3]]}">{c[3]}</a>' for c in CREDITS if c[0] in photos)
  li=lambda Q:'<ul>'+''.join(f'<li><a href="{lien(i,q)}"{cur(q)}{" lang=fr" if q in LIEUX else ""}>{LIEUX[q]["nom"] if q in LIEUX else n(q)}</a></li>' for q in Q)+'</ul>'
  J=[{'@context':'https://schema.org','@type':'WebSite','name':'Visit Plaine','url':URL+'/','inLanguage':list(L)}]+([ld] if ld else [])
  if k!='accueil':J.append({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Visit Plaine','item':URL+lien(i,'accueil')},{'@type':'ListItem','position':2,'name':brut(titre).split(' | ')[0],'item':URL+ch}]})
  T=brut(titre)+('' if 'Visit Plaine' in titre else ' | Visit Plaine')
  h=f'''<!doctype html><html lang="{'zh-Hans' if l=='zh' else l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">{'<meta name="robots" content="max-image-preview:large">' if OUVERT and PUBLIC and k not in CACHE else '<meta name="robots" content="noindex,follow">'}<title>{T}</title><meta name="description" content="{html.escape(brut(desc))}"><link rel="canonical" href="{URL}{ch}">{''.join(f'<link rel="alternate" hreflang="{"zh-Hans" if a=="zh" else a}" href="{URL}{lien(j,k)}">' for j,a in enumerate(L))}<link rel="alternate" hreflang="x-default" href="{URL}{lien(1,k)}"><meta name="theme-color" content="#0b4f8a"><meta property="og:type" content="website"><meta property="og:site_name" content="Visit Plaine"><meta property="og:title" content="{html.escape(T)}"><meta property="og:description" content="{html.escape(brut(desc))}"><meta property="og:url" content="{URL}{ch}"><meta property="og:image" content="{URL}/medias/partage-{photo}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{('fr_FR','en_GB','zh_CN')[i]}"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/icone.svg"><link rel="preload" href="/fonts/philosopher-latin-400.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/style.css?v={VER}"><script type="application/ld+json">{json.dumps(J,ensure_ascii=False)}</script></head><body>
<header{' class="blanc"' if clair else ''}><a class="logo" href="/{l}/" lang="en">Visit Plaine</a><nav>{''.join(f'<a href="{lien(i,q)}"{cp(q)}>{nv(q)}</a>' for q in PORTES5)}</nav><div class="lg">{''.join(f'<a href="{lien(j,k)}" lang="{a}" hreflang="{a}"{" aria-current=true" if j==i else ""}>{b}</a>' for j,a,b in((1,'en','EN'),(2,'zh','中文'),(0,'fr','FR')))}</div></header>
<main>{corps}</main>
<footer><div class="pied"><div><a class="logo" href="/{l}/" lang="en">Visit Plaine</a><p>{M['ind'][i]}</p><p><a href="mailto:{W}">{W}</a></p></div><div><h4>{M['c1'][i]}</h4>{li(('voir','itineraires','agenda','manger','dormir','venir'))}</div><div><h4>{M['c2'][i]}</h4>{li(('perouges','lyon','geneve','histoire','selection'))}</div><div><h4>{M['c3'][i]}</h4>{li(('vivre','entreprises','tournages','agences'))}</div></div><div class="fin"><span><a href="{lien(i,'mentions')}">{n('mentions')}</a><a href="{lien(i,'confidentialite')}">{n('confidentialite')}</a><a href="{lien(i,'plan')}">{n('plan')}</a></span>{f'<details><summary>{M["cred"][i]}</summary><p><span lang="fr">{cr}.</span> {M["modif"][i]}</p></details>' if cr else ''}</div></footer>
<div class="bas">{''.join(f'<a href="{lien(i,q)}"{cp(q)}><svg viewBox="0 0 24 24" aria-hidden="true">{ICO[q]}</svg><span>{nv(q)}</span></a>' for q in ICO)}</div>
{'' if clair else "<script>const H=document.querySelector('header'),h=()=>H.classList.toggle('blanc',scrollY>innerHeight*.5);addEventListener('scroll',h,{passive:true});h()</script>"}</body></html>'''
  d=R+ch;os.makedirs(d,exist_ok=True);open(d+'index.html','w').write(h);PAGES.append((i,k))
haut=lambda i,ph,t,p,fr='':f'<section class="haut{"" if ph in LIBRES else " nu"}">{img(ph,"max(100vw,120vh)",True)}<div><h1{fr}>{t}</h1><p>{p}</p></div></section>'
tete=lambda i,t,k,lab:f'<div class="tete"><h2>{t}</h2><a class="plus" href="{lien(i,k)}">{lab}</a></div>'
K=list(LIEUX)
duree=lambda i:(lambda x:(f'{x} 分钟' if x<60 else f'{x//60} 小时 {x%60} 分钟') if i==2 else (f'{x} min' if x<60 else f'{x//60} h {x%60:02d}'))
def carte(i):
  pc=lambda x,y:f'left:{(x-4.80)/.82*100:.2f}%;top:{(46.10-y)/.42*100:.2f}%'
  return '<div class="carte"><div>'+'<img src="/medias/carte.svg" alt="" loading="lazy">'+''.join(f'<span class="ville" style="{pc(x,y)}">{n[i]}</span>' for _,x,y,n in VILLES)+''.join(f'<a class="{c}" style="{pc(x,y)}" href="{lien(i,k)}" lang="fr"><span>{LIEUX[k]["nom"]}</span></a>' for k,(x,y,c) in PTS.items())+'</div></div><p class="src" style="margin-top:12px">© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>, IGN</p>'
def parcours(i):
  mi=(lambda x:f'{x} min en voiture',lambda x:f'{x} min by car',lambda x:f'驾车 {x} 分钟')[i]
  return ''.join(f'<section class="sec deux"><div><h2>{t}</h2></div><ol class="etapes">'+''.join((f'<li class="tr">{mi(m)}</li>' if m else '')+f'<li><a href="{lien(i,k)}">{img(LIEUX[k].get("petit",LIEUX[k]["ph"]),"(max-width:760px) 110px,190px")}<div><h3 lang="fr">{LIEUX[k]["nom"]}</h3><p>{x}</p></div></a></li>' for k,m,x in E)+'</ol></section>' for t,E in ITI['j'][i])
for i in range(3):
  m=lambda k:M[k][i];n=lambda q:NOM[q][i];src=f'<p class="src" style="margin-top:20px">{m("source")} <a href="https://www.plainedelain-tourisme.com/agenda-complet-du-territoire/" lang="fr">Plaine de l’Ain Tourisme</a></p>'
  pass
  AT={x:M[x+'p'][i] if any(a['type']==x for a in ADR) else M['avenir'][i] for x in('table','nuit')}
  page(i,'accueil','Visit Plaine, '+('le guide de la Plaine de l’Ain','a guide to the Plaine de l’Ain, France','法国安省平原指南')[i],m('desc'),f'''<section class="une">{img('perouges','max(100vw,150vh)',True)}<div class="tt"><h1>{m('titre')}</h1><p>{DRAP}<span>{m('pays')}</span></p></div><div class="quoi">{''.join(f'<a href="{lien(i,q)}">{n(q)}</a>' for q in('voir','itineraires','manger','dormir'))}</div><div class="ou">{m('ou')}</div></section>
<section class="sec dit"><p class="gd">{m('dit')}</p><p style="margin-top:22px"><a class="plus" href="{lien(i,'itineraires')}">{n('itineraires')}</a><a class="plus" href="{lien(i,'venir')}">{n('venir')}</a><a class="plus" href="{lien(i,'histoire')}">{n('histoire')}</a></p></section>
<section class="sec"><div class="liste portes">{''.join(f'<a href="{lien(i,q)}"><h3>{a[i]}</h3><span>{b[i]}</span></a>' for q,a,b in PORTE)}</div></section>
<section class="sec">{tete(i,n('voir'),'voir',m('tout'))}{tuiles(i,('allymes','albarine','ambronay','bugey'),'film')}</section>
<a class="plein" href="{lien(i,'perouges')}">{img('ruelle','max(100vw,140vh)')}<div><h2 lang="fr">Pérouges</h2><p>{brut(VIEUX.PER[L[i]]['sous'])}</p></div></a>
<section class="sec deux dates"><div><h2>{m('cepasse')}</h2><p><a class="plus" href="{lien(i,'agenda')}">{m('agendat')}</a></p></div><div>{ev(i,4)}{src}</div></section>
<section class="sec pale photo">{img('galette','(max-width:760px) 100vw,50vw')}<div><h2>{m('table')}</h2><p>{AT['table']}</p><p><a class="plus" href="{lien(i,'manger')}">{n('manger')}</a><a class="plus" href="{lien(i,'dormir')}">{n('dormir')}</a><a class="plus" href="{lien(i,'selection')}">{m('comment')}</a></p></div></section>
<section class="sec bleu deux"><div><h2>{m('afT')}</h2></div><div><p style="margin-top:0">{m('afP')}</p><p><a class="plus" href="{lien(i,'entreprises')}">{n('entreprises')}</a></p></div></section>
<section class="sec haute photo inv">{img('glycine','(max-width:760px) 100vw,50vw')}<div><h2>{m('agT')}</h2><p>{m('agP')}</p><p><a class="plus" href="{lien(i,'agences')}">{n('agences')}</a><a class="plus" href="{lien(i,'tournages')}">{n('tournages')}</a></p></div></section>''','riviere',ld={'@context':'https://schema.org','@type':'TouristDestination','name':'Plaine de l’Ain','description':m('dit'),'url':URL+lien(i,'accueil'),'includesAttraction':[{'@type':'TouristAttraction','name':LIEUX[q]['nom'],'url':URL+lien(i,q)} for q in K]},photos=('riviere','cloitre','chazey','vignes','allymes','perouges','galette','glycine'))
  page(i,'voir',('Que voir dans la Plaine de l’Ain','What to see in the Plaine de l’Ain','法国安省平原景点')[i],m('dit'),haut(i,'glycine',n('voir'),m('dit'))+f'<section class="sec">{tuiles(i,sorted(K,key=lambda q:LIEUX[q].get("petit",LIEUX[q]["ph"]) not in LIBRES),"large")}</section><section class="sec">{tete(i,ITI["fait"][i],"itineraires",n("itineraires"))}{carte(i)}</section>','vignes',photos=('vignes','ruelle','cloitre','chazey','allymes','argis','riviere','dombes'))
  page(i,'histoire',HT['titre'][i],HT['p'][i],haut(i,'perouges',HT['t'][i],HT['p'][i])+f'<section class="sec">{recits(i,img,lien,LIEUX)}</section>','perouges',photos=('perouges','ruelle','cloitre','dombes','allymes','chazey','vignes','riviere','argis'))
  page(i,'itineraires',('Itinéraires d’un à trois jours dans la Plaine de l’Ain','One to three days in the Plaine de l’Ain, near Lyon','法国安省平原一至三日行程')[i],ITI['p'][i],haut(i,'ruelle',ITI['t'][i],ITI['p'][i])+parcours(i)+f'<section class="sec"><h2 style="margin-bottom:26px">{ITI["fait"][i]}</h2>{carte(i)}</section>','riviere',photos=('riviere','ruelle','chazey','cloitre','allymes','argis','dombes','vignes'))
  page(i,'agenda',('Agenda de la Plaine de l’Ain','What’s on in the Plaine de l’Ain','法国安省平原活动')[i],('Fêtes, expositions et sorties dans la Plaine de l’Ain.','Events, exhibitions and days out in the Plaine de l’Ain.','法国安省平原的节庆、展览与活动。')[i],f'<section class="sec deux" style="padding-top:150px"><div><h1 style="color:var(--b)">{m("cepasse")}</h1></div><div>{ev(i)}{src}</div></section>',clair=True)
  for k,t,ph,a,b in(('manger','table','galette','table','table'),('dormir','nuit','glycine','nuit','nuit')):
    page(i,k,((('Où manger dans la Plaine de l’Ain','Where to eat in the Plaine de l’Ain','法国安省平原美食'),('Où dormir dans la Plaine de l’Ain','Where to stay in the Plaine de l’Ain','法国安省平原住宿'))[k=='dormir'])[i],AT[b],haut(i,ph,m(a),AT[b])+f'<section class="sec deux"><div><h2>{n(k)}</h2><p><a class="plus" href="{lien(i,"selection")}">{m("comment")}</a></p></div><div>{adresses(i,t)}</div></section>',ph,photos=(ph,))
  v=VENIR;page(i,'venir',('Venir dans la Plaine de l’Ain depuis Lyon et Genève','Getting to the Plaine de l’Ain from Lyon and Geneva','从里昂和日内瓦前往法国安省平原')[i],v['p'][i],haut(i,'argis',v['t'][i],v['p'][i])+TRAJ.outil(i,LIEUX,img,duree,open(ICI+'/trajet.js').read())+f'<section class="sec deux"><div><h2>{v["route"][i][0]}</h2><p class="src">{v["route"][i][1]}</p></div><div class="tab"><table><thead><tr><th>{v["h"][i]}</th><th>{v["x"][i]}</th><th>{v["y"][i]}</th></tr></thead><tbody>'+''.join(f'<tr><td><a href="{lien(i,q)}" lang="fr">{LIEUX[q]["nom"]}</a></td>'+''.join(f'<td>{duree(i)(x)}</td>' for x in LIEUX[q]['route'])+'</tr>' for q in K)+'</tbody></table></div></section>','argis',photos=('argis',))
  page(i,'entreprises',PORTES.E_['titre'][i],PORTES.E_['p'][i],PORTES.entreprises(i,haut,lien))
  for q,f in PORTES.F.items():page(i,'e:'+q,(f"{f['nom']} à {f['ville']} : {f['metier'][0][0].lower()+f['metier'][0][1:]}",f"{f['nom']}, {f['ville']}, France: {f['metier'][1][0].lower()+f['metier'][1][1:]}",f"{f['nom']}，{f['ville']}：{f['metier'][2]}")[i],f['phrase'][i]+('' if i==2 else ' ')+f['t'][1][i],PORTES.fiche(i,q,haut,lien))
  page(i,'vivre',VIVRE.V['titre'][i],VIVRE.V['p'][i],VIVRE.vivre(i,haut,lien))
  page(i,'agences',('Agences de voyage : la Plaine de l’Ain','For travel agencies: the Plaine de l’Ain, France','旅行社合作：法国安省平原')[i],m('agP'),haut(i,'glycine',m('agT'),m('agP'))+f'<section class="sec deux"><div><h2>{m("f4")}</h2><p class="src"><a href="mailto:{W}">{W}</a></p></div><div>{form(i)}</div></section><section class="sec">{tete(i,n("voir"),"voir",m("tout"))}{tuiles(i,("perouges","ambronay","chazey","confluence"),"film")}</section>','glycine',photos=('glycine','ruelle','cloitre','chazey','riviere'))
  page(i,'tournages',TOURN.X['titre'][i],TOURN.X['desc'][i],TOURN.tournages(i,haut,lien,img,tuiles,FILMS))
  for q in('lyon','geneve'):
    t_,d_,_,_=DEP.textes(i,q,LIEUX,duree);page(i,q,t_,d_,DEP.depuis(i,q,LIEUX,duree,haut,lien,img))
  s=SEL;page(i,'selection',('Comment on choisit nos adresses','How we choose our addresses','我们如何挑选推荐')[i],s['p'][i],f'<section class="sec" style="padding-top:150px"><h1 style="color:var(--b);max-width:13em">{s["t"][i]}</h1><p style="font-size:20px;margin-top:22px;max-width:34em">{s["p"][i]}</p></section><section class="sec"><div class="liste regles">'+''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in s['r'][i])+f'</div></section><section class="sec pale"><h2>{s["e"][i]}</h2><a class="bt" href="mailto:{W}">{m("f4")}</a></section>',clair=True)
  for k,X in(('mentions',MENT),('confidentialite',CONF)):
    page(i,k,n(k),X[i][0][1],f'<section class="sec" style="padding-top:150px"><h1 style="color:var(--b);font-size:clamp(34px,4vw,56px)">{n(k)}</h1><div class="loi">'+''.join(f'<h2>{a}</h2><p>{b.replace(W,f"<a href=mailto:{W}>{W}</a>")}</p>' for a,b in X[i])+'</div></section>',clair=True)
  page(i,'plan',n('plan'),m('desc'),f'<section class="sec" style="padding-top:150px"><h1 style="color:var(--b);font-size:clamp(34px,4vw,56px)">{n("plan")}</h1><ul class="plan">'+''.join(f'<li><a href="{lien(i,q)}"{" lang=fr" if q in LIEUX else ""}>{LIEUX[q]["nom"] if q in LIEUX else n(q)}</a></li>' for q in ['accueil','voir']+K+['histoire','itineraires','agenda','manger','dormir','selection','venir','lyon','geneve','agences','tournages','entreprises']+['e:'+q for q in PORTES.F]+['vivre','mentions','confidentialite'])+'</ul></section>',clair=True)
  for k in K:
    d=LIEUX[k];mins=duree(i)
    aussi=f'<section class="sec haute">{tete(i,m("aussi"),"voir",m("tout"))}{tuiles(i,[q for q in K[K.index(k)+1:]+K[:K.index(k)]][:4],"film")}</section>'
    prat=f'<section class="sec pale deux"><div><h2>{m("venirici")}</h2><p><a class="plus" href="https://www.google.com/maps/search/?api=1&amp;query={quote(d["carte"])}" target="_blank" rel="noopener">{m("carte")}</a></p></div><div><dl class="liste">'+TRAJ.court(i,k,duree,mins)+f'</dl><p style="margin-top:22px"><a class="bt" style="margin-top:0" href="{lien(i,"venir")}?a={k}">{TRAJ.X["tous"][i]}</a></p></div></section>'
    ld=lambda de:{'@context':'https://schema.org','@type':'TouristAttraction','name':d['nom'],'description':brut(de),'url':URL+lien(i,k),'image':f'{URL}/medias/{d["ph"] if d["ph"] in LIBRES else "perouges"}-1920.webp','touristType':'International','isAccessibleForFree':None}
    if k=='perouges':
      p=VIEUX.PER[L[i]];c=haut(i,'perouges','Pérouges',p['sous'],' lang="fr"')+f'''<section class="sec dit"><p class="gd">{p['dit']}</p></section><section class="sec photo">{img('ruelle','(max-width:760px) 100vw,50vw')}<div><h2>{p['a']}</h2><p>{p['ap']}</p></div></section><section class="sec deux"><div class="gros">82</div><div><h2>{p['s']}</h2><p>{p['sp']}</p></div></section><section class="sec photo inv">{img('galette','(max-width:760px) 100vw,50vw')}<div><h2>{p['g']}</h2><p>{p['gp']}</p></div></section><section class="sec bleu deux"><div><h2>{p['f']}</h2><p>{p['fp']}</p><p><a class="plus" href="{lien(i,'tournages')}">{n('tournages')}</a></p></div><div class="liste">{''.join(f'<div><h3 lang="fr">{a}</h3><span>{b}</span></div>' for a,b in FILMS)}</div></section>''';t,de=p['titre'],p['desc'];ph=('perouges','ruelle','galette')
    else:
      c=haut(i,d['ph'],d['nom'],d['phrase'][i],' lang="fr"')+'<section class="sec"><div class="recit">'+''.join(f'<div><h2>{x[i][0]}</h2><p>{x[i][1]}</p></div>' for x in(d['a'],d['b']))+'</div></section>';t=d['nom']+', '+(d['sous'][i][0].lower()+d['sous'][i][1:] if i==0 else d['sous'][i]);de=d['phrase'][i]+('' if i==2 else ' ')+d['b' if k in('ambronay','bugey') else 'a'][i][1];ph=(d['ph'],)
    J=ld(de);J.pop('isAccessibleForFree');hist=f'<section class="sec haute">{tete(i,HT["t"][i],"histoire",HT["tout"][i])}{recits(i,img,lien,LIEUX,k)}</section>';page(i,k,t,de[:300],c+hist+prat+aussi,d['ph'],ld=J,photos=tuple(ph)+tuple(LIEUX[q].get('petit',LIEUX[q]['ph']) for q in (K[K.index(k)+1:]+K[:K.index(k)])[:4]))
# Racine : choisit la langue du visiteur ; adresses courtes /china, /france, /english
def saut(vers,js='',racine=False):return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Visit Plaine</title>{"" if OUVERT and PUBLIC and racine else "<meta name=robots content=noindex>"}<link rel="canonical" href="{URL}{vers}"><link rel="icon" href="/icone.svg">{js}<noscript><meta http-equiv="refresh" content="0;url={vers}"></noscript></head><body style="font:18px/2 sans-serif;padding:40px"><a href="/en/">English</a><br><a href="/zh/">中文</a><br><a href="/fr/">Français</a></body></html>'
open(R+'/index.html','w').write(saut('/en/',"<script>const q=new URLSearchParams(location.search).get('lang'),n=(q||navigator.language||'en').slice(0,2).toLowerCase();location.replace('/'+(n=='fr'||n=='zh'?n:'en')+'/')</script>",True))
for a in L:open(f'{R}/{a}/perouges.html','w').write(saut(f'/{a}/perouges/',f"<script>location.replace('/{a}/perouges/')</script>"))
for a,b in(('china','zh'),('cn','zh'),('france','fr'),('english','en')):os.makedirs(f'{R}/{a}',exist_ok=True);open(f'{R}/{a}/index.html','w').write(saut(f'/{b}/',f"<script>location.replace('/{b}/')</script>"))
open(R+'/404.html','w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>404 | Visit Plaine</title><link rel="icon" href="/icone.svg"><link rel="stylesheet" href="/style.css?v={VER}"></head><body><main class="sec" style="min-height:100vh;display:grid;place-content:center;gap:26px;text-align:center"><a class="logo" href="/" style="margin:auto;color:var(--b)">Visit Plaine</a>'+''.join(f'<p lang="{a}">{M["nf"][j]} <a class="plus" href="/{a}/">{NOM["accueil"][j]}</a></p>' for j,a in enumerate(L))+'</main></body></html>')
open(R+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'+''.join(f'<url><loc>{URL}{lien(i,k)}</loc>'+''.join(f'<xhtml:link rel="alternate" hreflang="{"zh-Hans" if a=="zh" else a}" href="{URL}{lien(j,k)}"/>' for j,a in enumerate(L))+'</url>' for i,k in PAGES if k not in CACHE)+'</urlset>')
open(R+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
print(len(PAGES),'pages','PUBLIC' if PUBLIC else 'APERÇU',len(ADR),'adresses')
