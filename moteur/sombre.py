# Photos du premier écran : même lumière que les publications. Les tons moyens descendent, une seule zone reste éclairée, le bas devient calme sous le texte.
# python3 moteur/sombre.py [nom ...]   xxx-c-1920.webp (ou xxx-1920.webp) -> xxx-s-{800,1280,1920}.webp
import os,sys
import numpy as np
from PIL import Image,ImageFilter
M=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'medias')
# nom : (fichier de départ, exposition, zone éclairée cx cy rx ry, lumière ailleurs, saturation)
P={'ruelle-s':('ruelle-c',-.55,(.50,.30,.34,.46),.30,.92),
'perouges-noel-s':('perouges-noel-c',-.75,(.46,.50,.50,.26),.34,.90),
'mollon-eau-s':('mollon-eau-c',-.55,(.62,.34,.70,.30),.30,.92),
'meximieux-ville-s':('meximieux-ville',-.75,(.50,.44,.62,.26),.36,.88)}
def fl(a,r):return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)),'float32')/255
def fait(n):
  f,ev,(cx,cy,rx,ry),amb,sat=P[n];im=Image.open(f'{M}/{f}-1920.webp').convert('RGB');W,H=im.size
  a=(np.asarray(im,'float32')/255)**2.2*2**ev;yy,xx=np.mgrid[0:H,0:W]
  m=np.exp(-(((xx/W-cx)/rx)**2+((yy/H-cy)/ry)**2))[...,None].astype('float32');a*=amb+(1-amb)*m
  lu=lambda a:(a@np.array([.2126,.7152,.0722],'float32'))[...,None]
  L=lu(a);a=L+(a-L)*sat;hi=np.clip(L-.36,0,None)*np.clip(a/(L+1e-4),0,2);a=a+fl(hi,W/45)*np.array([.5,.3,.16],'float32')
  a=np.clip(a,0,None);a=a*(1+a/6)/(1+a*.6);a=np.clip(a,0,1)**(1/2.2);a=a*.5+a*a*(3-2*a)*.5
  L=lu(a);a=a+(1-L)**2*np.array([-.008,.002,.014],'float32')+L**1.5*np.array([.03,.008,-.03],'float32');a=.016+a*.975
  o=Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8'))
  for w in(800,1280,1920):(o if w==W else o.resize((w,round(H*w/W)),Image.LANCZOS)).save(f'{M}/{n}-{w}.webp',quality=80,method=5)
  return n,round(float(lu(np.asarray(im,'float32')/255).mean()),2),round(float(L.mean()),2)
if __name__=='__main__':
  from concurrent.futures import ProcessPoolExecutor
  with ProcessPoolExecutor(3) as e:
    for r in e.map(fait,sys.argv[1:] or P):print(*r)
