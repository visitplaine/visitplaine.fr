# Étalonnage des photos du site, le même pour toutes. Toujours partir des photos d'avant (sauvegarde « medias avant étalonnage »), jamais des photos déjà travaillées :
# python3 moteur/etalonnage.py DOSSIER_DES_ORIGINAUX
# étalonnage commun : contraste doux, couleurs vivantes sans saturer ce qui l'est déjà, clairs dorés, ombres à peine froides, relief, grain argentique fin
import numpy as np
from PIL import Image,ImageFilter
def etal(im,f=1.,grain=1.):
  im=im.convert('RGB');W,H=im.size
  a=np.asarray(im,np.float32)/255
  l=a@np.array([.299,.587,.114],np.float32)
  # une photo déjà forte est moins poussée
  c=float(l.std());f=f*float(np.clip(1.25-(c-.17)*3.4,.6,1.15))
  # point noir et point blanc, bornés
  lo,hi=np.percentile(l,[.5,99.5]);lo=min(lo,.06)*f;hi=1-(1-max(hi,.88))*f;a=np.clip((a-lo)/(hi-lo),0,1)
  # relief : différence avec un flou large
  l=a@np.array([.299,.587,.114],np.float32);r=max(W,H)/45
  fl=np.asarray(Image.fromarray((l*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
  n=l+.15*f*(l-fl)*(1-abs(2*l-1)**2)
  # courbe en S légère
  n=np.clip(n,0,1);n=n+f*.30*(n*n*(3-2*n)-n)+f*.018*np.sin(np.pi*n)
  d=n-l;m=a.max(2);d=np.where(d>0,d*(1-np.clip(m,0,1)**4),d);a=a+d[...,None]
  # vibrance
  m=a.max(2);s=(m-a.min(2))/(m+1e-3);g=(a@np.array([.299,.587,.114],np.float32))[...,None];a=g+(a-g)*(1+f*.30*(1-np.clip(s,0,1)))[...,None]
  # jaunes protégés : ramenés vers la pierre dorée, jamais vers le citron
  j=np.clip((np.minimum(a[...,0],a[...,1])-a[...,2])*2.6,0,1)*np.clip(1-abs(a[...,0]-a[...,1])*3.2,0,1)*np.clip((a[...,0]-.45)*3,0,1);j=j[...,None]
  a=a+j*np.array([.006,-.040,.034])
  # verts calmés et tirés vers l'olive, comme sur un film
  v=np.clip((a[...,1]-np.maximum(a[...,0],a[...,2]))*5,0,1)[...,None];a=a+(a@np.array([.299,.587,.114],np.float32)[:,None]-a)*.24*v+v*np.array([.012,-.004,-.004])
  # noirs un peu relevés
  a=.018+a*.982
  # virage
  t=np.clip(n,0,1)[...,None];a=a+f*(t**2*np.array([.016,.006,-.016])+(1-t)**2*np.array([-.004,.0,.010])*(t**.5))
  # grain, plus présent dans les gris moyens
  if grain:
    R=np.random.default_rng(7);k=R.normal(0,1,(H,W)).astype(np.float32);k=k+.45*(np.roll(k,1,0)+np.roll(k,1,1))+.2*np.roll(k,(1,1),(0,1));k=k/k.std();a=a+(k*.019*grain*(.25+.75*np.sin(np.pi*np.clip(n,0,1)**.8))*(1-.55*np.clip((a[...,2]-a[...,0])*5,0,1)))[...,None]
  return Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8'))

# documents, cartes et images tirées des films : jamais touchés
SANS=('archives','plaque','film-','parc-clair','parc-nuit','ciel-carte')
def un(z):
  o,n=z;im=Image.open(f'{o}/{n}');f=.6 if n.replace('partage-','').startswith('ciel-') else 1
  e=etal(im,f,.8)
  if n.endswith('.jpg'):e.save('medias/'+n,'JPEG',quality=84,optimize=True,progressive=True)
  else:e.save('medias/'+n,'WEBP',quality=72,method=4)
  return n
if __name__=='__main__':
  import sys,os,subprocess
  from concurrent.futures import ProcessPoolExecutor
  o=sys.argv[1]
  L=[x[7:] for x in subprocess.run(['git','ls-files','medias'],capture_output=True,text=True).stdout.split('\n') if x.endswith(('.webp','.jpg'))]
  L=[n for n in L if ' ' not in n and not n.replace('partage-','').startswith(SANS)]
  with ProcessPoolExecutor(5) as X:R=list(X.map(un,[(o,n) for n in L],chunksize=4))
  print(len(R),'photos,',sum(os.path.getsize(f'{o}/{n}') for n in L)//1024,'Ko avant,',sum(os.path.getsize('medias/'+n) for n in L)//1024,'Ko après')
