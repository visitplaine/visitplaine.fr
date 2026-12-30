# -*- coding: utf-8 -*-
# Plan à plat des 53 communes (contours geo.api.gouv.fr, Licence Ouverte), pour y poser des points au bon endroit.
import json,math,sys
A=json.load(open(sys.argv[1]));N=[x.strip() for x in open(sys.argv[2],encoding='utf-8') if x.strip()]
ap=lambda s:s.replace("'",'’')
C={ap(x['nom']):x['contour'] for x in A};import re
D=json.loads((lambda s:s[s.index('=')+1:].rstrip().rstrip(';'))(open('accueil/vivre-data.js').read()));N=[n for n,_ in D['carte']]
R=6378137;mx=lambda o:R*math.radians(o);my=lambda a:R*math.log(math.tan(math.pi/4+math.radians(a)/2))
def an(c): return [c] if isinstance(c[0][0],(int,float)) else [q for x in c for q in an(x)]
P={n:an(C[n]['coordinates']) for n in N};T=[(mx(o),my(a)) for L in P.values() for l in L for o,a in l]
x0,x1,y0,y1=min(t[0] for t in T),max(t[0] for t in T),min(t[1] for t in T),max(t[1] for t in T);W=700;k=(W-20)/(x1-x0);H=round((y1-y0)*k+20)
def ch(l):
  o=[]
  for a,b in l:
    p=(round((mx(a)-x0)*k+10),round((y1-my(b))*k+10))
    if not o or o[-1]!=p:o.append(p)
  return 'M'+'L'.join(f'{a} {b}' for a,b in o)+'Z' if len(o)>3 else ''
json.dump(dict(w=W,h=H,x0=x0,y1=y1,k=k,com=[[n,''.join(ch(l) for l in P[n])] for n in N]),open('moteur/neuf/ut/plat.json','w'),ensure_ascii=False,separators=(',',':'))
print(W,H,k)
