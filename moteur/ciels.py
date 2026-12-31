# Ciels qui tirent au turquoise : ramenés vers un bleu de ciel. Repart toujours de la photo committée avant correction, jamais de la photo déjà corrigée.
# python3 moteur/ciels.py            (BASE : le commit d'avant correction)
import io,glob,os,subprocess
import numpy as np
from PIL import Image,ImageFilter
BASE='69066362';NOMS=('colline','colline-c','allymes','allymes-c','cour','crans-etang','crans-etang-c')
def fait(f):
  im=Image.open(io.BytesIO(subprocess.run(['git','show',f'{BASE}:{f}'],capture_output=True,check=True).stdout)).convert('RGB')
  a=np.asarray(im.convert('HSV'),'float32').copy();h,s,v=a[...,0]*360/255,a[...,1]/255,a[...,2]/255
  p=np.clip((h-166)/10,0,1)*np.clip((206-h)/8,0,1)*np.clip((v-.45)/.15,0,1)*np.clip((s-.04)/.06,0,1)
  p[int(len(p)*.62):]=0                                   # le ciel seulement
  p=np.asarray(Image.fromarray((p*255).astype('uint8')).filter(ImageFilter.GaussianBlur(max(1,im.width/700))),'float32')/255
  a[...,0]=(h+(209-h)*p*.92*(h>150))*255/360;a[...,1]=s*(1-.12*p)*255
  Image.fromarray(np.clip(a,0,255).astype('uint8'),'HSV').convert('RGB').save(f,'WEBP',quality=80,method=5);return f
if __name__=='__main__':
  from concurrent.futures import ProcessPoolExecutor
  L=[f'medias/{n}-{w}.webp' for n in NOMS for w in(800,1280,1920) if os.path.exists(f'medias/{n}-{w}.webp')]
  with ProcessPoolExecutor(3) as e:print(len(list(e.map(fait,L))),'photos')
