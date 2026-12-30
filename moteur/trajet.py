# L'outil « Comment j'y vais ». Les prix et les durées viennent de trajets.json : c'est le seul fichier à changer quand un prix bouge.
import json,os,datetime as D
from urllib.parse import quote
T=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/trajets.json'));PX=T['prix'];MN=T['minutes']
GARE=dict(mex=('Meximieux - Pérouges','87723585'),vil=('Villars-les-Dombes','87723759'),amb=('Ambérieu-en-Bugey','87743716'),lyo=('Lyon Part Dieu','87723197'),gve=('Genève','85010082'))
# lieu : gare, fin du trajet (à pied, en taxi, sur place), minutes, voiture depuis Lyon, dernier bon train du soir vers Lyon et vers Genève
VERS=dict(perouges=('mex','pied',20,37,'20:16','16:45'),ambronay=('amb','taxi',9,47,'22:02','17:05'),chazey=('mex','taxi',8,37,'20:16','16:45'),allymes=('amb','taxi',17,58,'22:02','17:05'),bugey=('amb','taxi',10,45,'22:02','17:05'),albarine=('amb','taxi',22,63,'22:02','17:05'),confluence=('mex','taxi',11,33,'20:16','16:45'),dombes=('vil','la',0,41,'20:13','18:48'))
DE=(('lys',('Aéroport de Lyon','Lyon airport','里昂机场'),'Aéroport de Lyon-Saint-Exupéry'),('gva',('Aéroport de Genève','Geneva airport','日内瓦机场'),'Aéroport de Genève'),('lyon',('Lyon centre','Central Lyon','里昂市区'),'Gare de Lyon Part-Dieu'))
X=dict(
 t=('Votre trajet','Your route','您的路线'),
 p=('On vous donne le trajet, le prix et le bon site pour le billet.','You get the route, the price and the right site for each ticket.','我们告诉您路线、票价，以及在哪个官网购票。'),
 de=('Je pars de','I am starting from','出发地'),a=('Je vais à','I am going to','目的地'),
 train=('En train','By train','乘火车'),sans=('Sans voiture','Without a car','不开车'),car=('En voiture','By car','驾车'),best=('Le plus simple','The easiest way','最方便'),
 un=('Par adulte, l’aller. Aller-retour : ','Per adult, one way. Return: ','成人单程票价。往返：'),
 hors=('Temps en route, sans l’attente entre deux trains.','Travel time, not counting waits between trains.','行程时间，不含换乘等候。'),
 taxi0=('Taxi en plus.','Taxi not included.','不含出租车费。'),
 rx=('Rhônexpress jusqu’à Lyon Part-Dieu','Rhônexpress to Lyon Part-Dieu','乘 Rhônexpress 到 Lyon Part-Dieu'),
 rxn=('Le tram direct, au pied de l’aéroport. Achetez avant de monter : à bord, c’est 4 € de plus.','The direct tram from the airport. Buy before you board: it costs €4 more on the tram.','机场直达有轨电车。请提前购票，车上购票加收 4 欧元。'),
 gva=('Train jusqu’à Genève-Cornavin','Train to Genève-Cornavin','乘火车到 Genève-Cornavin'),
 gvan=('La gare est sous l’aéroport. Billet « unireso, zone 10 ».','The station is under the airport. Ask for a “unireso, zone 10” ticket.','车站就在机场下方。购买 “unireso, zone 10” 车票。'),
 ter=('Train TER jusqu’à {}','TER train to {}','乘 TER 火车到 {}'),
 tap=('Sur le site, tapez : {} puis {}.','On the site, type: {} then {}.','在网站上输入：{}，然后 {}。'),
 chg=('Un changement, à Ambérieu.','One change, at Ambérieu.','在 Ambérieu 换乘一次。'),
 pied=('À pied jusqu’à la cité','Walk up to the old town','步行到古城'),
 piedn=('Ça monte un peu. En semaine, le minibus Touquan fait le trajet pour {} : réservez la veille avant midi au 04 8000 7000 (en français).','It is slightly uphill. On weekdays the Touquan minibus does it for {}: book by noon the day before on +33 4 8000 7000 (in French).','略有上坡。工作日可乘 Touquan 小巴，{}：请在前一天中午前致电 +33 4 8000 7000 预约（法语）。'),
 taxi=('Taxi jusqu’à l’arrivée','Taxi to the door','乘出租车抵达'),
 taxin=('Réservez-le avant de partir et demandez le prix.','Book it before you leave, and ask for the price.','请提前预约并询问价格。'),
 la=('Vous y êtes','You are there','到达'),lan=('La gare est dans le village, au milieu des étangs.','The station is in the village, among the ponds.','车站就在镇上，四周是池塘。'),
 soir=('Le soir, le dernier train utile pour {} part en général à {}. Certains jours, il est plus tôt.','In the evening, the last useful train to {} usually leaves at {}. On some days it is earlier.','晚上返回{}的末班车通常为 {}，部分日期会更早。'),
 buy=('Billet sur {}','Ticket on {}','在 {} 购票'),
 carp=('Sans trafic. Le prix de la location dépend du loueur et de la date.','Without traffic. Rental prices depend on the company and the date.','按不堵车计算。租车价格因公司和日期而异。'),carl=('Sans trafic.','Without traffic.','按不堵车计算。'),
 iti=('Ouvrir l’itinéraire','Open the route','打开导航'),loc=('Louer à l’aéroport','Rent at the airport','在机场租车'),
 releve=('Prix relevés le {}. Vérifiez avant de payer.','Prices checked on {}. Check again before you pay.','票价核对于 {}，付款前请再次确认。'),
 live=('Les prochains trains','Next trains','即将发车'),voir=('Voir les prochains trains','See the next trains','查看即将发车'),
 aller=('Vers {}','To {}','前往 {}'),
 att=('On regarde…','Checking…','查询中…'),non=('Horaires indisponibles pour l’instant. Regardez sur','Times are not available right now. Check','暂时无法获取时刻，请查看'),
 ok=('À l’heure','On time','准点'),sup=('Supprimé','Cancelled','取消'),dem=('demain','tomorrow','明天'),chm=('1 changement','1 change','换乘 1 次'),
 lsrc=('Horaires : <a href="https://transport.opendata.ch/">transport.opendata.ch</a>. Retards : SNCF, <a href="https://transport.data.gouv.fr/datasets/horaires-sncf">données ouvertes</a> (ODbL).','Times: <a href="https://transport.opendata.ch/">transport.opendata.ch</a>. Delays: SNCF <a href="https://transport.data.gouv.fr/datasets/horaires-sncf">open data</a> (ODbL).','时刻：<a href="https://transport.opendata.ch/">transport.opendata.ch</a>。晚点信息：法国国铁<a href="https://transport.data.gouv.fr/datasets/horaires-sncf">开放数据</a>（ODbL）。'),
 tous=('Le trajet en détail','See the full route','查看完整路线'))
def prix(i,v,m='EUR'):
  s=(f'{v:.2f}' if v%1 else f'{v:.0f}')
  if m=='CHF':return ('{} CHF' if i<2 else '{} 瑞士法郎').format(s.replace('.',',') if i==0 else s)
  return (s.replace('.',',')+' €','€'+s,s+' 欧元')[i]
def heure(i,h):return h.replace(':',' h ') if i==0 else h
def jour(i):
  d=D.date.fromisoformat(T['releve']);return (f"{'1er' if d.day==1 else d.day} "+'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()[d.month-1]+f' {d.year}',f"{d.day} "+'January February March April May June July August September October November December'.split()[d.month-1]+f' {d.year}',f'{d.year} 年 {d.month} 月 {d.day} 日')[i]
def tron(o,g):return {'lys':['rx','lyo-'+g],'gva':['gva']+(['gve-lyo','lyo-vil'] if g=='vil' else ['gve-'+g]),'lyon':['lyo-'+g]}[o]
def somme(i,S,ar=False):
  t={}
  for s in S:m=PX[s]['monnaie'];t[m]=round(t.get(m,0)+(PX[s].get('ar',PX[s]['valeur']*2) if ar else PX[s]['valeur']),2)
  return ' + '.join(prix(i,t[m],m) for m in('CHF','EUR') if m in t)
def total(o,k):g,_,f=VERS[k][:3];return sum(MN[s] for s in tron(o,g))+f
def simple(o,k):return k=='perouges' or(k=='dombes' and o!='gva')
nb=lambda s:f'<span class="nb">{s}</span>'
fr=lambda s:f'<span lang="fr">{s}</span>'
ext=lambda u,t,c='plus':f'<a class="{c}" href="{u}" target="_blank" rel="noopener">{t}</a>'
def bloc(i,o,k,LIEUX,duree,cache):
  x=lambda q:X[q][i];d=duree(i);g,fin,m,vl,sl,sg=VERS[k];S=tron(o,g);E=[]
  for s in S:
    if s=='rx':t,n,u,nom=x('rx'),x('rxn'),'https://www.rhonexpress.fr/'+('fr_FR' if i==0 else 'en_GB'),'rhonexpress.fr'
    elif s=='gva':t,n,u,nom=x('gva'),x('gvan'),'https://www.sbb.ch/'+('fr' if i==0 else 'en'),'sbb.ch'
    else:
      a,b=s.split('-');A=(('Genève Cornavin' if a=='gve' else GARE[a][0]),GARE[b][0]);t=x('ter').format(fr(GARE[b][0]));n=x('tap').format(f'<b lang="fr">{A[0]}</b>',f'<b lang="fr">{A[1]}</b>')+((('' if i==2 else ' ')+x('chg')) if s=='gve-mex' else '')
      if i==0 and a=='lyo':u,nom=PX[s]['source'],'ter.sncf.com';n=''
      elif i==0:u,nom=PX[s]['source'],'ter.sncf.com'
      else:u,nom='https://www.sncf-connect.com/en-en/','SNCF Connect'
    E.append((t,d(MN[s]),prix(i,PX[s]['valeur'],PX[s]['monnaie']),n,ext(u,x('buy').format(nom))))
  if fin=='la':E.append((x('la'),'','',x('lan'),''))
  else:E.append((x(fin),d(m),'',x(fin+'n').format(nb(prix(i,PX['touquan']['valeur']))) if fin=='pied' else x(fin+'n'),''))
  ville=(('Genève','Geneva','日内瓦') if o=='gva' else ('Lyon','Lyon','里昂'))[i];bt=simple(o,k)
  route=LIEUX[k]['route'][0 if o=='lys' else 1] if o!='lyon' else vl;dep=next(z[2] for z in DE if z[0]==o)
  loc={'lys':'https://store.lyonaeroports.com/'+('location-voiture' if i==0 else 'en/car-rental'),'gva':'https://www.gva.ch/'+('fr/passagers/acces-et-transports/locations-de-voitures' if i==0 else 'en/passengers/access-and-transport/car-rentals')}.get(o)
  gm=f'https://www.google.com/maps/dir/?api=1&amp;origin={quote(dep)}&amp;destination='+quote(LIEUX[k]['carte'])+'&amp;travelmode=driving'
  ici=f'<p class="ici">{x("best")}</p>'
  tr=f'<div class="opt"><div class="res">{ici if bt else ""}<h3>{x("train") if fin!="taxi" else x("sans")}</h3><p class="somme">{nb(somme(i,S))}</p><p class="temps">{d(total(o,k))}</p><p class="src">{x("un")}{nb(somme(i,S,True))}{("。" if i==2 else ".")}{"" if i==2 else " "}{x("taxi0")+("" if i==2 else " ") if fin=="taxi" else ""}{x("hors")}</p></div><ol class="ligne">'+''.join(f'<li><h4>{t}</h4><p class="dp">{(", " if i<2 else "，").join(nb(z) for z in(a,b) if z)}</p>{f"<p>{n}</p>" if n else ""}{l}</li>' for t,a,b,n,l in E)+f'<li class="soir"><p>{x("soir").format(ville,nb(heure(i,sg if o=="gva" else sl)))}</p></li></ol></div>'
  vo=f'<div class="opt voit"><div class="res">{"" if bt else ici}<h3>{x("car")}</h3><p class="somme">{d(route)}</p></div><div><p style="margin-top:0">{x("carp") if loc else x("carl")}</p>{ext(gm,x("iti"))}{ext(loc,x("loc")) if loc else ""}</div></div>'
  return f'<div class="traj" data-r="{o}-{k}" data-a="{"gve" if o=="gva" else "lyo"}" data-b="{g}"{" hidden" if cache else ""}>{tr+vo if bt else vo+tr}</div>'
def outil(i,LIEUX,img,duree,JS):
  x=lambda q:X[q][i]
  de=''.join(f'<label><input type="radio" name="de" value="{o}"{" checked" if o=="lys" else ""}><span>{n[i]}</span></label>' for o,n,_ in DE)
  a=''.join(f'<label><input type="radio" name="a" value="{k}"{" checked" if k=="perouges" else ""}>{img(LIEUX[k].get("petit",LIEUX[k]["ph"]),"150px")}<span lang="fr">{LIEUX[k]["nom"]}</span></label>' for k in VERS)
  C=dict(l=i,g={k:v for k,v in GARE.items()},t={q:x(q) for q in('aller','att','non','ok','sup','dem','chm')},m=('min','min','分钟')[i],n=dict(lyo=('Lyon','Lyon','里昂')[i],gve=('Genève','Geneva','日内瓦')[i]),s=('https://www.ter.sncf.com/auvergne-rhone-alpes','ter.sncf.com') if i==0 else ('https://www.sncf-connect.com/en-en/','SNCF Connect'))
  return f'''<section class="sec outil" id="trajet"><h2>{x('t')}</h2><p class="intro">{x('p')}</p><fieldset class="de"><legend>{x('de')}</legend><div>{de}</div></fieldset><fieldset class="vers"><legend>{x('a')}</legend><div>{a}</div></fieldset>
<div class="rep" aria-live="polite">{''.join(bloc(i,o,k,LIEUX,duree,(o,k)!=('lys','perouges')) for o,_,_ in DE for k in VERS)}</div>
<div class="direct"><h3>{x('live')}</h3><div class="sens"></div><button class="bt" type="button">{x('voir')}</button><div class="quais" aria-live="polite"></div><p class="src" hidden>{x('lsrc')}</p></div><p class="src rel">{x('releve').format(jour(i))}</p></section><script>const C={json.dumps(C,ensure_ascii=False)};{JS}</script>'''
def court(i,k,duree,d):
  x=lambda q:X[q][i];v=(', ',', ','，')[i];o2=[]
  for (o,n,_),r in zip(DE,(0,1,None)):
    import textes
    c=VERS[k][3] if r is None else textes.LIEUX[k]['route'][r]
    o2.append(f'<div><dt>{n[i]}</dt><dd>'+(f'{x("train")}{v}{nb(d(total(o,k)))}{v}{nb(somme(i,tron(o,VERS[k][0])))}' if simple(o,k) else f'{x("car")}{v}{nb(d(c))}')+'</dd></div>')
  return ''.join(o2)
