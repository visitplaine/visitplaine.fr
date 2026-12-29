# Vues du ciel : IGN, BD ORTHO, Licence Ouverte 2.0 (mention « IGN » obligatoire). Étalonnage plus lumineux.
# python3 moteur/ciel.py : refait les images dans medias/ciel-*.webp
import math,os,io,subprocess,concurrent.futures as C
from PIL import Image,ImageEnhance
M=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'medias')
# latitude, longitude, largeur au sol en mètres, pixels
V=dict(parc=(45.8415,5.2790,1500,1920,1150),chazey=(45.892,5.2465,2300,1920,1150),conf=(45.8035,5.1890,2600,1920,1150),etangs=(45.985,5.05,3600,1920,1150),amberieu=(45.9565,5.3515,900,1280,1280),lagnieu=(45.9030,5.3480,620,1280,1280),meximieux=(45.9055,5.1950,800,1280,1280),sorlin=(45.8870,5.3680,700,1280,1280),lhuis=(45.7480,5.5330,600,1280,1280),briord=(45.783,5.459,1100,1920,1150),remens=(45.957,5.282,1100,1920,1150),vulbas=(45.835,5.2935,1100,1920,1150),carteo=(45.905,5.27,46000,1920,1200),cartet=(45.905,5.27,25000,1200,1500))
def ton(im):
  im=im.point([min(255,int(255*((i/255)**.80)*1.04)) for i in range(256)]*3);return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.32)).enhance(1.10)
def vue(k):
  la,lo,wm,W,H=V[k];c=math.cos(math.radians(la));R=6378137;x=R*math.radians(lo);y=R*math.log(math.tan(math.pi/4+math.radians(la)/2));w=wm/c/2;h=w*H/W
  r=subprocess.run(['curl','-sf','-m','40',f'https://data.geopf.fr/wms-r/wms?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=HR.ORTHOIMAGERY.ORTHOPHOTOS&STYLES=&CRS=EPSG:3857&FORMAT=image/jpeg&WIDTH={W}&HEIGHT={H}&BBOX={x-w},{y-h},{x+w},{y+h}'],capture_output=True).stdout
  im=ton(Image.open(io.BytesIO(r)).convert('RGB'))
  for z in(800,1280,1920):
    if z<=W or z==1920:(im if z>=W else im.resize((z,round(H*z/W)),Image.LANCZOS)).save(f'{M}/ciel-{k}-{z}.webp',quality=76,method=5)
  return k
if __name__=='__main__':
  with C.ThreadPoolExecutor(4) as e:print(*e.map(vue,V))
