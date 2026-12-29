# Pages d'entrée « depuis Lyon » et « depuis Genève ». Prix et durées : trajets.json. Voiture : trajet.py et textes.py.
from trajet import PX,MN,VERS
def eur(v,i):return (f'{v:.2f}'.replace('.',',')+' €') if i==0 else f'€{v:.2f}' if i==1 else f'{v:.2f} 欧元'
T=dict(
lyon=dict(nom=('Depuis Lyon','From Lyon','从里昂出发'),
 titre=('Pérouges depuis Lyon : une journée en train','Day trip from Lyon to Pérouges by train','里昂出发一日游：乘火车去佩鲁日'),
 desc=('Pérouges en train depuis Lyon : {m} minutes, {p}, puis 20 minutes à pied. Horaires, prix et idées pour la journée.','Pérouges by train from Lyon: {m} minutes, {p}, then a 20-minute walk. Times, fares and ideas for the day.','从里昂乘火车去佩鲁日：{m} 分钟，{p}，再步行 20 分钟。时间、票价与一日行程建议。'),
 h=('Lyon le matin, le Moyen Âge à midi.','Lyon in the morning, the Middle Ages by noon.','清晨在里昂，中午到中世纪。'),
 p=('Pérouges est à {m} minutes de train de Lyon Part-Dieu.','Pérouges is {m} minutes by train from Lyon Part-Dieu.','从 Lyon Part-Dieu 乘火车 {m} 分钟即到佩鲁日。'),
 e=((('Prenez le TER à Lyon Part-Dieu.','Descendez à Meximieux - Pérouges. {m} minutes, {p} l’aller.'),('Montez à pied.','Vingt minutes jusqu’à la porte de la cité. Ça monte un peu.'),('Prenez votre temps.','Les ruelles, le tilleul de la place, une part de galette au sucre.'),('Rentrez le soir.','Le dernier train pratique pour Lyon part vers {s}. Vérifiez l’heure du jour.')),
    (('Take the TER from Lyon Part-Dieu.','Get off at Meximieux - Pérouges. {m} minutes, {p} one way.'),('Walk up.','Twenty minutes to the town gate, slightly uphill.'),('Take your time.','The lanes, the lime tree on the square, a slice of sugar galette.'),('Head back in the evening.','The last handy train to Lyon leaves around {s}. Check the time on the day.')),
    (('在 Lyon Part-Dieu 乘 TER 火车。','在 Meximieux - Pérouges 下车。{m} 分钟，单程 {p}。'),('步行上山。','二十分钟到古城门，略有上坡。'),('慢慢逛。','小巷、广场上的椴树、一块糖饼。'),('傍晚返回。','回里昂的末班合适火车约 {s} 发车，请当天核对时间。')))),
geneve=dict(nom=('Depuis Genève','From Geneva','从日内瓦出发'),
 titre=('Pérouges depuis Genève : train et voiture','Day trip from Geneva to Pérouges, France','日内瓦出发一日游：法国佩鲁日'),
 desc=('De Genève à Pérouges : {m} en train avec un changement, {p}, ou environ {c} en voiture. Idées d’étapes en chemin.','Geneva to Pérouges: {m} by train with one change, {p}, or about {c} by car. Ideas for stops on the way.','从日内瓦到佩鲁日：乘火车 {m}，换乘一次，{p}；驾车约 {c}。附沿途停留建议。'),
 h=('La France médiévale, à {c} de Genève.','Medieval France, {c} from Geneva.','距日内瓦 {c}，走进中世纪法国。'),
 p=('En voiture, ou en train avec un seul changement.','By car, or by train with a single change.','驾车，或乘火车仅需换乘一次。'),
 e=((('En train, depuis Genève-Cornavin.','Un changement à Ambérieu, puis descendez à Meximieux - Pérouges. {m} de trajet, {p} l’aller.'),('Finissez à pied.','Vingt minutes de la gare à la porte de la cité.'),('En voiture, faites une étape.','Ambronay et son cloître sont à environ {a} de Genève, avant Pérouges.'),('Rentrez le soir.','Le dernier train pratique pour Genève part vers {s}. Vérifiez l’heure du jour.')),
    (('By train, from Genève-Cornavin.','One change at Ambérieu, then get off at Meximieux - Pérouges. {m} on board, {p} one way.'),('Finish on foot.','Twenty minutes from the station to the town gate.'),('Driving? Stop on the way.','Ambronay and its cloister are about {a} from Geneva, before Pérouges.'),('Head back in the evening.','The last handy train to Geneva leaves around {s}. Check the time on the day.')),
    (('从 Genève-Cornavin 乘火车。','在 Ambérieu 换乘，到 Meximieux - Pérouges 下车。车程 {m}，单程 {p}。'),('最后步行。','从车站到古城门二十分钟。'),('驾车可中途停留。','Ambronay 修道院回廊距日内瓦约 {a}，在佩鲁日之前。'),('傍晚返回。','回日内瓦的末班合适火车约 {s} 发车，请当天核对时间。')))))
S=dict(et=('Pas à pas','Step by step','分步指南'),au=('Avec une voiture','With a car','驾车前往'),aup=('Temps de route sans bouchon.','Driving times without traffic.','不堵车的驾车时间。'),
 b=('Calculer mon trajet','Plan my route','规划路线'),pr=('Prix TER relevé le 29 décembre 2026, plein tarif adulte.','TER fare checked on 29 December 2026, full adult fare.','TER 票价核对于 2026 年 12 月 29 日，成人全价。'),v=('Tout Pérouges','All about Pérouges','佩鲁日详情'))
def val(i,k,LIEUX,duree):
  t='lyo-mex' if k=='lyon' else 'gve-mex';d=duree(i);m=MN[t]
  return dict(m=m if k=='lyon' else d(m),p=eur(PX[t]['valeur'],i),s=VERS['perouges'][4 if k=='lyon' else 5],c=d(LIEUX['perouges']['route'][1]),a=d(LIEUX['ambronay']['route'][1]))
def textes(i,k,LIEUX,duree):
  w=val(i,k,LIEUX,duree);t=T[k];return [t[z][i].format(**w) for z in('titre','desc','h','p')]
def depuis(i,k,LIEUX,duree,haut,lien,img):
  w=val(i,k,LIEUX,duree);_,_,h,p=textes(i,k,LIEUX,duree);d=duree(i)
  Q=('ambronay','allymes','albarine','chazey','confluence') if k=='lyon' else ('ambronay','bugey','albarine','allymes','chazey')
  tps=lambda q:VERS[q][3] if k=='lyon' else LIEUX[q]['route'][1]
  return haut(i,'perouges',h,p)+f'<section class="sec deux notes"><div><h2>{S["et"][i]}</h2><p><a class="plus" href="{lien(i,"perouges")}">{S["v"][i]}</a></p></div><div class="liste regles">'+''.join(f'<div><h3>{a}</h3><p>{b.format(**w)}</p></div>' for a,b in T[k]['e'][i])+f'<div class="fin1"><p>{S["pr"][i]}</p></div></div></section>'\
  +f'<section class="sec photo">{img("galette" if k=="lyon" else "glycine","(max-width:760px) 100vw,50vw")}<div><h2>{S["au"][i]}</h2><p>{S["aup"][i]}</p><div class="liste" style="margin-top:18px">'+''.join(f'<a href="{lien(i,q)}"><h3 lang="fr">{LIEUX[q]["nom"]}</h3><span>{d(tps(q))}</span></a>' for q in sorted(Q,key=tps))+f'</div><a class="bt" href="{lien(i,"venir")}?a=perouges">{S["b"][i]}</a></div></section>'
