# Veille des prix et des horaires de la page « Venir ». Lecture seule : ne change rien, n'écrit rien en ligne.
# python3 -I moteur/veille.py   -> dit ce qui a bougé par rapport à trajets.json
import json,os,re,html,subprocess,datetime as D
from concurrent.futures import ThreadPoolExecutor
ICI=os.path.dirname(os.path.abspath(__file__));T=json.load(open(ICI+'/trajets.json'));P=T['prix']
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15'
def lire(u,*a):
  r=subprocess.run(['curl','-sL','-m','20','-A',UA,'-w','\n%{http_code}',*a,u],capture_output=True,text=True,errors='replace').stdout;t,_,c=r.rpartition('\n');return t,c
def texte(u):
  t,c=lire(u);t=re.sub(r'(?s)<(script|style|svg)[^>]*>.*?</\1>',' ',t);return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))),c
R=[]
def dit(ok,quoi,x=''):R.append(('OK   ' if ok else ok is None and 'ILLISIBLE ' or 'BOUGE ')+quoi+(' : '+x if x else ''))
def rhone():
  t,c=texte(P['rx']['source']);v=set(float(x.replace(',','.')) for x in re.findall(r'(\d+,\d\d) ?€',t))
  if c!='200' or not v:return dit(None,'Rhônexpress',c)
  a,b=P['rx']['valeur'],P['rx']['ar'];dit(a in v and b in v,'Rhônexpress',f"notés {a} et {b} €, la page officielle affiche {sorted(v)[:14]}")
def geneve():
  t,c=texte(P['gva']['source']);m=re.search(r'\((\d+(?:\.\d+)?) CHF\)',t)
  dit(None if not m else float(m[1])==P['gva']['valeur'],'Genève aéroport - Cornavin',f"noté {P['gva']['valeur']} CHF, lu {m[1] if m else c}")
def touquan():
  t,c=texte(P['touquan']['source']);v=re.findall(r'(\d+[,.]\d\d) ?€',t)
  dit(None if not v else P['touquan']['valeur'] in [float(x.replace(',','.')) for x in v],'Touquan',f"noté {P['touquan']['valeur']} €, lu {v[:6] or c}")
G=dict(lyo='Lyon Part Dieu',mex='Meximieux - Pérouges',vil='Villars-les-Dombes',amb='Ambérieu-en-Bugey',gve='Genève')
def trains(k,jour):
  a,b=k.split('-');t,c=lire('https://transport.opendata.ch/v1/connections','-G','--data-urlencode','from='+G[a],'--data-urlencode','to='+G[b],'-d',f'date={jour}','-d','time=09:00','-d','limit=6')
  try:d=min((x['to']['arrivalTimestamp']-x['from']['departureTimestamp'])//60 for x in json.loads(t)['connections'])
  except Exception:return dit(None,f'Durée {k}',c)
  dit(abs(d-T['minutes'][k])<=5,f'Durée {k}',f"notée {T['minutes'][k]} min, la plus courte le {jour} : {d} min")
def soir(g,h,jour):
  t,c=lire('https://transport.opendata.ch/v1/connections','-G','--data-urlencode','from='+G[g],'--data-urlencode','to='+G['lyo'],'-d',f'date={jour}','-d','time='+h,'-d','limit=2')
  try:l=[x['from']['departure'][:16] for x in json.loads(t)['connections'] if x['transfers']==0]
  except Exception:return dit(None,f'Train du soir {g}',c)
  dit(f'{jour}T{h}' in l,f'Train du soir {g} vers Lyon',f'noté {h}, trouvés {l}')
def lien(u):
  c=lire(u,'-o','/dev/null')[1];dit(True if c=='200' else None if c in('403','000') else False,'Lien '+u,c)
auj=D.date.today();sam=auj+D.timedelta((5-auj.weekday())%7 or 7);mer=auj+D.timedelta((2-auj.weekday())%7 or 7)
U=['https://www.rhonexpress.fr/en_GB','https://www.sbb.ch/en','https://www.sbb.ch/fr','https://store.lyonaeroports.com/en/car-rental','https://store.lyonaeroports.com/location-voiture','https://www.gva.ch/en/passengers/access-and-transport/car-rentals','https://www.gva.ch/fr/passagers/acces-et-transports/locations-de-voitures']
F=[(rhone,),(geneve,),(touquan,)]+[(trains,k,str(mer)) for k in('lyo-mex','lyo-vil','lyo-amb','gve-mex','gve-amb','gve-lyo')]+[(soir,g,h,str(sam)) for g,h in(('mex','20:16'),('vil','20:13'),('amb','22:02'))]+[(lien,u) for u in U]
with ThreadPoolExecutor(5) as e:list(e.map(lambda f:f[0](*f[1:]),F))
print('Prix relevés le',T['releve']);print('\n'.join(sorted(R)));print('À lire dans le navigateur (le site refuse la lecture automatique) : prix TER sur ter.sncf.com,',', '.join(f"{k} {v['valeur']} €" for k,v in P.items() if '-' in k))
