# Les cartes dessinées de la page Balades, depuis OpenStreetMap (licence ODbL, citée en bas de page).
# python3 moteur/plans.py [dossier des données]  ->  medias/balade-*.svg et moteur/neuf/plans.json
# Un trait seulement quand le parcours est établi : Meximieux 1944, la rue des Rondes et la boucle de la Coulée Verte. Jamais de trait inventé.
import json,math,heapq,os,sys,urllib.request,urllib.parse
O=sys.argv[1].rstrip('/')+'/' if len(sys.argv)>1 else '/tmp/'
W,H=600,520
def dist(a,b):return math.hypot((a[0]-b[0])*111200,(a[1]-b[1])*111200*math.cos(math.radians(45.9)))
def lng(G):return sum(dist(a,b) for a,b in zip(G,G[1:]))
def anneaux(x):
  if x['type']=='way':return [[(g['lat'],g['lon']) for g in x.get('geometry',[]) if g]]
  S=[[(g['lat'],g['lon']) for g in m['geometry'] if g] for m in x.get('members',[]) if m.get('role') in('outer','','inner') and m.get('geometry')];R=[]
  while S:
    r=S.pop(0)
    while r[0]!=r[-1]:
      for i,s in enumerate(S):
        if s[0]==r[-1]:r+=S.pop(i)[1:];break
        if s[-1]==r[-1]:r+=S.pop(i)[::-1][1:];break
      else:break
    R.append(r)
  return R
Z=dict(mex2='45.9000,5.1740,45.9120,5.2020',blyes2='45.8340,5.2250,45.8580,5.2600',leyment2='45.9080,5.2900,45.9300,5.3230',mex4='45.8990,5.1780,45.9240,5.2160',fetan4='45.9000,5.1840,45.9320,5.2370')
def charge(f):
  if not os.path.exists(O+f+'.json'):
    b=Z[f];q=f'[out:json][timeout:40];(way["building"]({b});way["highway"]({b});way["waterway"]({b});nwr["natural"~"water|wood|scrub"]({b});nwr["landuse"="forest"]({b});way["railway"="rail"]({b}););out geom;'
    json.dump(json.load(urllib.request.urlopen(urllib.request.Request('https://overpass-api.de/api/interpreter',urllib.parse.urlencode({'data':q}).encode(),{'User-Agent':'map-sketch/1.0'}),timeout=60)),open(O+f+'.json','w'))
  return json.load(open(O+f+'.json'))['elements']
def graphe(E):
  g={}
  for x in E:
    if x['type']=='way' and x.get('tags',{}).get('highway') and x['tags']['highway'] not in('motorway','trunk','construction'):
      G=[(a['lat'],a['lon']) for a in x['geometry'] if a]
      for a,b in zip(G,G[1:]):d=dist(a,b);g.setdefault(a,[]).append((b,d));g.setdefault(b,[]).append((a,d))
  vus=set();best=[]
  for a in g:
    if a in vus:continue
    c=[a];vus.add(a)
    for u in c:
      for v,_ in g[u]:
        if v not in vus:vus.add(v);c.append(v)
    if len(c)>len(best):best=c
  return {a:g[a] for a in best}
def pres(g,p):return min(g,key=lambda q:dist(p,q))
def chemin(g,a,b):
  a,b=pres(g,a),pres(g,b);D={a:0};P={};T=[(0,a)]
  while T:
    d,u=heapq.heappop(T)
    if u==b:break
    if d>D[u]:continue
    for v,w in g[u]:
      if d+w<D.get(v,1e9):D[v]=d+w;P[v]=u;heapq.heappush(T,(d+w,v))
  r=[b]
  while r[-1]!=a:r.append(P[r[-1]])
  return r[::-1]
CSS='.bois{fill:#d6dcc3}.eau{fill:#b4c9d0}.riv{fill:none;stroke:#b4c9d0;stroke-width:10}.bati{fill:#cfc3b0}.rue{fill:none;stroke:#fbf9f5;stroke-width:10}.sent{fill:none;stroke:#8f8370;stroke-width:3.2;stroke-dasharray:10 8}.rail{fill:none;stroke:#8b8175;stroke-width:3}'
def carte(nom,E,c,haut,trait=(),pts=(),noms=()):
  ml=111200;mo=ml*math.cos(math.radians(c[0]));k=H/haut
  f=lambda q,z:((W/2+(q[1]-c[1])*mo*k)*z,(H/2-(q[0]-c[0])*ml*k)*z)
  def d(G,z=False):
    G=[tuple(round(v) for v in f(q,2)) for q in G];o=[G[0]]
    for q in G[1:]:
      if math.hypot(q[0]-o[-1][0],q[1]-o[-1][1])>2.4:o.append(q)
    return f'M{o[0][0]},{o[0][1]}'+('l'+' '.join(f'{b[0]-a[0]},{b[1]-a[1]}' for a,b in zip(o,o[1:])) if o[1:] else '')+('z' if z else '')
  def vu(G):
    q=[f(x,1) for x in G];return min(a for a,_ in q)<W+20 and max(a for a,_ in q)>-20 and min(b for _,b in q)<H+20 and max(b for _,b in q)>-20
  C={k_:'' for k_ in('bois','eau','riv','bati','rue','sent','rail')}
  for x in E:
    t=x.get('tags',{})
    if x['type']=='node':continue
    for G in anneaux(x):
      if len(G)<2 or not vu(G):continue
      h=t.get('highway')
      if t.get('natural') in('wood','scrub') or t.get('landuse')=='forest':C['bois']+=d(G,True)
      elif t.get('natural')=='water':C['eau']+=d(G,True)
      elif t.get('building') and x['type']=='way':C['bati']+=d(G,True)
      elif t.get('waterway') and not t.get('tunnel'):C['riv']+=d(G)
      elif t.get('railway')=='rail':C['rail']+=d(G)
      elif h in('path','footway','track','steps','bridleway','cycleway'):C['sent']+=d(G)
      elif h:C['rue']+=d(G)
  open(f'medias/balade-{nom}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*2} {H*2}" width="{W*2}" height="{H*2}"><style>{CSS}</style><rect width="100%" height="100%" fill="#ebe4d7"/>'+''.join(f'<path class="{a}" d="{b}"/>' for a,b in C.items() if b)+'</svg>')
  r=lambda q:[round(v,1) for v in f(q,1)]
  R,T,j=[0],[0],0
  if len(trait)==1:
    G=trait[0]
    for u,v in zip(G,G[1:]):T.append(T[-1]+dist(u,v))
    for q,_ in pts[1:]:i=min(range(j+1,len(G)),key=lambda z:dist(G[z],q));R.append(round(T[i]-T[j]));j=i
  return dict(**(dict(geo=[[round(q[0],5),round(q[1],5)] for q,_ in pts]) if pts else {}),**(dict(metres=R) if len(trait)==1 and pts else {}),trait=['M'+' '.join('%g,%g'%tuple(r(q)) for q in G) for G in trait],pts=[r(q)+[n] for q,n in pts],noms=[[r(q)[0]+a,r(q)[1]+b,n,an] for q,n,a,b,an in noms])
if __name__=='__main__':
  M,B,L=charge('mex2'),charge('blyes2'),charge('leyment2');g=graphe(M)
  nom=lambda n:[[(a['lat'],a['lon']) for a in x['geometry']] for x in M if x['type']=='way' and x.get('tags',{}).get('name')==n]
  v=[q for G in nom('Place Vaugelas') for q in G];gare,vau,mon,ste=(45.901738,5.19319),(sum(a for a,_ in v)/len(v),sum(b for _,b in v)/len(v)),(45.9049123,5.1920508),(45.9073113,5.1930363)
  tm=chemin(g,gare,vau)+chemin(g,vau,mon)+chemin(g,mon,ste);print('Meximieux 1944 :',round(lng(tm)),'m')
  # la boucle de la Coulée Verte : onze repères, reliés par les vraies rues et les vrais sentiers
  N=charge('mex4');gn=graphe(N);RP=[(45.90176,5.19316),(45.90365,5.19243),(45.90479,5.19033),(45.91129,5.18871),(45.9124,5.19356),(45.91465,5.19629),(45.91433,5.19678),(45.90693,5.19544),(45.90618,5.19461),(45.90365,5.19243),(45.90176,5.19316)]
  cv=[];[cv.extend(chemin(gn,a,b)) for a,b in zip(RP,RP[1:])];print('Coulisses de Meximieux :',round(lng(cv)),'m')
  # l'étang de Fétan et le point de vue de Villieu, aller et retour depuis la gare
  F=charge('fetan4');gf=graphe(F);RF=[(45.90176, 5.19316), (45.92564, 5.21858), (45.92391, 5.21861)]
  cf=[];[cf.extend(chemin(gf,a,b)) for a,b in zip(RF,RF[1:])];print('Étang de Fétan, aller :',round(lng(cf)),'m')
  P=dict(
   fetan=carte('fetan',F,(45.9140,5.2060),3000,[cf],[(gare,1),((45.91572,5.20216),2),((45.92478,5.21170),3),((45.9239544,5.2186516),4)],[((45.9215,5.2250),'Villieu',0,0,'middle'),((45.9065,5.1950),'Meximieux',-14,0,'end')]),
   coulisses=carte('coulisses',N,(45.9082,5.1926),1640,[cv],[(gare,1),((45.9069,5.1893),2),((45.91433,5.19678),3),(vau,4)],[((45.9105,5.1967),'La Coulée Verte',14,0,'start')]),
   m44=carte('m44',M,(45.9045,5.1926),900,[tm],[(gare,1),(vau,2),(mon,3),(ste,4)]),
   aubepin=carte('aubepin',M,(45.9060,5.1834),300,(),(),[((45.9059,5.1839),'lac',0,0,'middle'),((45.9058,5.1831),'ru',-22,0,'end')]),
   perouges=carte('perouges',M,(45.9033,5.1797),330,nom('Rue des Rondes'),[((45.9030,5.1809),1),((45.90385,5.1796),2),((45.90343,5.17955),3)]),
   leyment=carte('leyment',L,(45.9160,5.3060),1900,(),(),[((45.91831,5.30886),'dep',-10,34,'end'),((45.9218,5.2972),'Leyment',14,-6,'start'),((45.9120,5.3110),'bois',0,0,'middle')]),
   blyes=carte('blyes',B,(45.8465,5.2400),2300,(),(),[((45.8480,5.2500),'Blyes',16,-4,'start'),((45.8462,5.2342),'L’Ain',14,0,'start'),((45.8505,5.2368),'lac',16,-14,'start'),((45.8425,5.2487),'ru',-20,6,'end')]))
  json.dump(P,open('moteur/neuf/plans.json','w'),ensure_ascii=False,indent=1);print({n:os.path.getsize(f'medias/balade-{n}.svg')//1000 for n in P},'ko')
