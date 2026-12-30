# Les morceaux de page : images, mosaïque, film, carte du ciel, blocs photo + texte.
import math,html,os
from photos import LIBRES,CIEL,leg
OIS='<svg viewBox="4 34 214 122" fill="currentColor" aria-hidden="true"><path d="M30 38C80 36 118 58 134 93C150 82 168 80 184 84L216 91C176 92 152 104 132 124C102 153 56 161 6 147C52 147 88 134 112 111C100 79 72 53 30 38Z"/></svg>'
VU=set()
grand=lambda n,p:f',{p}-1920.webp 1920w' if os.path.exists(os.path.dirname(os.path.abspath(__file__))+f'/../medias/{n}-1920.webp') else ''
def img(n,z,tot=False,alt='',pos=''):
  assert n in LIBRES,n
  VU.add(n);p='/medias/'+n;st=f' style="object-position:{pos}"' if pos else ''
  return f'<img src="{p}-1280.webp" srcset="{p}-800.webp 800w,{p}-1280.webp 1280w{grand(n,p)}" sizes="{z}" alt="{html.escape(alt)}"{st}'+(' fetchpriority="high">' if tot else ' loading="lazy" decoding="async">')
def t(i,n,h,s,u,c='',g=(4,1),pos='',haut='',at='',nom=False):
  z=f'(max-width:900px) {"100vw" if "L" in c or "P" in c else "50vw"},{round(g[0]/12*100)}vw'
  return f'<a class="{c}" style="grid-column:span {g[0]};grid-row:span {g[1]}" href="{u}"{at}>{img(n,z,False,leg(n,i),pos)}<span>{f"<i>{haut}</i>" if haut else ""}<h2{" lang=fr" if nom and i else ""}>{h}</h2>'+(f'<small>{s}</small>' if s else '')+'</span></a>'
def fig(i,n,c='',g=(4,1),pos=''):
  return f'<figure class="{c}" style="grid-column:span {g[0]};grid-row:span {g[1]}">{img(n,"(max-width:900px) 100vw,60vw" if c else "(max-width:900px) 50vw,40vw",False,leg(n,i),pos)}<figcaption>{leg(n,i)}</figcaption></figure>'
def mos(x,h='min(46vw,560px)',c=''):return f'<section class="mos {c}" style="grid-auto-rows:{h}">{x}</section>'
def galerie(i,N):
  # 2 à 7 photos, toujours des rangées pleines : (colonnes, classe au téléphone)
  G={1:[(12,'P')],2:[(7,''),(5,'')],3:[(6,'P'),(3,''),(3,'')],4:[(5,''),(7,''),(7,''),(5,'')],5:[(7,'P'),(5,''),(4,''),(4,''),(4,'')],6:[(5,''),(7,''),(4,'P'),(4,''),(4,''),(12,'P')],7:[(7,'P'),(5,''),(4,''),(4,''),(4,''),(6,''),(6,'')]}[len(N)]
  return mos(''.join(fig(i,n,c,(g,1)) for n,(g,c) in zip(N,G)),'min(38vw,520px)')
def haut(i,ph,t_,p,fr=''):
  return f'<section class="film court">{img(ph,"max(100vw,120vh)",True,leg(ph,i))}<div><h1{fr}>{t_}</h1>'+(f'<p>{p}</p>' if p else '')+'</div></section>'
def film(nom,t_,p,loop=False,fich=None):
  # affiche d'abord, puis la bonne vidéo selon l'écran ; rien si l'appareil économise les données ou refuse le mouvement
  f=fich or nom;return f'''<section class="film"><picture><source media="(min-aspect-ratio:1/1)" srcset="/medias/film-{nom}-h.webp"><img src="/medias/film-{nom}-v.webp" alt="" fetchpriority="high"></picture><video muted playsinline{" loop" if loop else ""} hidden aria-hidden="true"></video><div><h1>{t_}</h1><p>{p}</p></div></section><script>{{const v=document.querySelector('.film video'),c=navigator.connection;if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&!(c&&c.saveData)){{v.src='/medias/{f}_'+(innerWidth>=innerHeight?'{"zo" if f=="perouges" else "bo"}':'{"zt" if f=="perouges" else "bt"}')+'.mp4';v.oncanplay=()=>{{v.hidden=false;v.play().catch(()=>v.hidden=true)}}}}}}</script>'''
def duo(i,n,h,p,inv=False,cl='',plus=''):
  return f'<section class="duo {"inv" if inv else ""} {cl}">'+(img(n,'(max-width:900px) 100vw,50vw',False,leg(n,i)) if n else '')+f'<div><h2>{h}</h2><p>{p}</p>{plus}</div></section>'
def bleu2(i,A):return '<section class="sec bleu deux">'+''.join(f'<div><h2>{h}</h2><p>{p}</p></div>' for h,p in A)+'</section>'
def pos(lat,lon,W,H,wm):
  c0,l0=45.905,5.27;R=6378137;my=lambda a:R*math.log(math.tan(math.pi/4+math.radians(a)/2));w=wm/math.cos(math.radians(c0))
  return 50+100*R*math.radians(lon-l0)/w,50-100*(my(lat)-my(c0))/(w*H/W)
PT=dict(ambronay=(46.0062,5.3612),perouges=(45.9036,5.1797),chazey=(45.892,5.253),allymes=(45.972,5.392),confluence=(45.7935,5.1735),bugey=(45.8900,5.3700),dombes=(45.997,5.06),albarine=(45.9341,5.4895))
def ciel(titre,noms,lien,i):
  s=''
  for k,n in noms.items():
    for c,(W,H,w) in dict(ch=(1920,1200,46000),cv=(1200,1500,25000)).items():
      x,y=pos(*PT[k],W,H,w)
      if 3<x<97 and 3<y<97:s+=f'<a class="pt {c}{" g" if c=="cv" and x>60 else ""}{" h" if c=="cv" and k=="chazey" else ""}" style="left:{x:.2f}%;top:{y:.2f}%" href="{lien(i,k)}" lang="fr">{n}</a>'
  VU.add('ciel-carte')
  return f'<section class="ciel"><h2>{titre}</h2><picture><source media="(max-width:900px)" srcset="/medias/ciel-cartet-1280.webp" width="1200" height="1500"><img src="/medias/ciel-carteo-1920.webp" srcset="/medias/ciel-carteo-1280.webp 1280w,/medias/ciel-carteo-1920.webp 1920w" sizes="100vw" width="1920" height="1200" alt="" loading="lazy"></picture>{s}</section>'
