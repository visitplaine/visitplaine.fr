# -*- coding: utf-8 -*-
# Chaque mercredi : relève les séances de L'Horloge sur sa page publique (titres, jours, heures, liens ; rien d'autre), puis relancer fabrique.py.
# Ciné Festival : ses conditions interdisent la reprise, on garde seulement le lien.
import re,html,json,os,urllib.request,datetime
S=os.path.dirname(os.path.abspath(__file__))+'/ut/cinema.json';N=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).strip()
s=urllib.request.urlopen(urllib.request.Request('https://www.cinehorloge.fr/',headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode();s=s[s.index('class="agenda_specs'):]
a=datetime.date.today();fin=(a+datetime.timedelta(16)).strftime('%Y%m%d');o=[]
for j,b in re.findall(r'<li data-jour="(\d{8})"><ul>(.*?)</ul></li>',s,re.S):
  for l in re.findall(r'<li class="agenda_spec">(.*?)</li>',b,re.S):
    t=N(re.search(r'class="agenda_titre">(.*?)</a>',l,re.S)[1])
    for v,h in re.findall(r'href="([^"]+)" class="agenda_horaire"[^>]*>(.*?)</a>',l,re.S):
      h=N(h);assert v.startswith(('https://meximieuxhorloge.cine.boutique/','https://www.cinehorloge.fr/')) and re.match(r'\d+h\d*( |$)',h),(v,h)
      if j<=fin:o.append([j,t,h,v])
assert len(o)>5,'page illisible : on garde le relevé précédent'
json.dump({'releve':a.isoformat(),'seances':o},open(S,'w',encoding='utf-8'),ensure_ascii=False,indent=0);print(len(o),'séances, jusqu’au',o[-1][0])
