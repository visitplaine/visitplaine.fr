# Prépare les photos et vidéos pour le web, sans toucher aux originaux.
# python3 moteur/images.py DOSSIER_SOURCE DOSSIER_SORTIE
# Photos : webp en 800, 1280, 1920 et 2560 px (jamais agrandies), qualité montée jusqu'à être fidèle à l'original.
# Vidéos : mp4 1080p sans son + image d'attente. Position GPS et infos de l'appareil retirées partout.
import sys,os,io,subprocess
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageOps,ImageCms,ImageChops,ImageStat
LARGEURS=(800,1280,1920,2560);PH=('.jpg','.jpeg','.png','.tif','.tiff','.webp');BRUT=('.heic','.heif');VI=('.mov','.mp4','.m4v')
def ecart(a,b):
  s=ImageStat.Stat(ImageChops.difference(a,b.convert('RGB')));return (sum(x*x for x in s.rms)/3)**.5
def ouvrir(p,tmp):
  if p.lower().endswith(BRUT):
    t=os.path.join(tmp,os.path.basename(p)+'.png');subprocess.run(['sips','-s','format','png',p,'--out',t],check=True,capture_output=True);im=Image.open(t);im.load();os.remove(t)
  else:im=Image.open(p)
  icc=im.info.get('icc_profile');im=ImageOps.exif_transpose(im).convert('RGB')
  if icc:
    try:im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(icc)),ImageCms.createProfile('sRGB'))
    except ImageCms.PyCMSError:pass
  return im
def photo(p,out):
  n=os.path.splitext(os.path.basename(p))[0];im=ouvrir(p,out);res=[]
  L=[w for w in LARGEURS if w<im.width*.9]+([im.width] if im.width<=LARGEURS[-1] else [])
  for w in L:
    r=im if w==im.width else im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    for q in(80,86,91,95):
      b=io.BytesIO();r.save(b,'WEBP',quality=q,method=4);e=ecart(r,Image.open(io.BytesIO(b.getvalue())))
      if e<=6:break
    open(f'{out}/{n}-{w}.webp','wb').write(b.getvalue());res.append((w,q,round(e,1),len(b.getvalue())//1024))
  return n,os.path.getsize(p)//1024,res
def video(p,out):
  n=os.path.splitext(os.path.basename(p))[0];o=f'{out}/{n}.mp4'
  subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-an','-map_metadata','-1','-vf',"scale='min(1920,iw)':-2",'-c:v','libx264','-crf','20','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',o],check=True)
  r=subprocess.run(['ffmpeg','-v','error','-i',o,'-frames:v','1','-f','image2pipe','-c:v','png','-'],check=True,capture_output=True)
  Image.open(io.BytesIO(r.stdout)).convert('RGB').save(f'{out}/{n}.webp',quality=86,method=6)
  return n,os.path.getsize(p)//1024,[('mp4',os.path.getsize(o)//1024)]
if __name__=='__main__':
  src,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
  F=sorted(os.path.join(d,f) for d,_,L in os.walk(src) for f in L if not f.startswith('.'))
  P=[f for f in F if f.lower().endswith(PH+BRUT)];V=[f for f in F if f.lower().endswith(VI)]
  with ProcessPoolExecutor(6) as x:
    for r in x.map(photo,P,[out]*len(P)):print(*r)
  for v in V:print(*video(v,out))
  A=[f for f in F if f not in P+V]
  if A:print('ignorés :',*A)
