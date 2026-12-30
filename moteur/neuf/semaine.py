# -*- coding: utf-8 -*-
# Deux pages neuves, à montrer avant de publier : le week-end à la française, et le téléphone. Ordre des textes : fr, en, zh.
# Trains lus dans les horaires ouverts de la SNCF pour les week-ends du 9 et du 16 janvier 2027. Tables et bar : leurs propres sites, lus le 30/12/2026.
import json,os
from fab import im
ICI=os.path.dirname(os.path.abspath(__file__));RES=json.load(open(ICI+'/../reseau.json'));W='contact@visitplaine.fr'
WN=('Un week-end à la française','A French weekend','法式周末')
WT=('Un week-end à la française, près de Lyon','A French weekend near Lyon, without a car','里昂附近的法式周末，无需开车')
WD=('Deux jours et une nuit à Pérouges et Meximieux, en train : les ruelles, la galette, le pain du dimanche. Heure par heure.','Two days and one night in Pérouges and Meximieux, by train: old lanes, warm galette, Sunday bread. Hour by hour.','乘火车游佩鲁日与梅克西米约，两天一夜：古巷、热糖饼、周日面包，逐时安排。')
WH=('Vivre à la française,<br>le temps d’un week‑end.','Live like the French<br>for a weekend.','像法国人一样，<br>过一个周末。')
WS=('Un petit train, une cité médiévale, une nuit. Sans voiture.','One small train, one medieval town, one night. No car.','一趟区间火车，一座中世纪古城，住一晚。无需开车。')
H=lambda h,m:(f'{h} h'+(f' {m:02d}' if m else ''),f'{h}:{m:02d}',f'{h}:{m:02d}')
WE=((('Samedi','Saturday','周六'),('glycine',('Une façade de Pérouges','A house front in Pérouges','佩鲁日民居')),(
((10,12),('Le train','The train','乘火车'),('Lyon Part-Dieu, Meximieux-Pérouges. 32 minutes, sans réservation.','Lyon Part-Dieu to Meximieux-Pérouges. 32 minutes, no booking.','里昂 Part-Dieu 站至 Meximieux-Pérouges 站，32 分钟，无需预订座位。')),
((11,5),('Monter à Pérouges','Walk up to Pérouges','步行上山到佩鲁日'),('Vingt minutes à pied. En haut, des galets et des maisons de pierre.','Twenty minutes on foot. At the top, cobbles and stone houses.','步行约 20 分钟。山上是卵石路与石屋。')),
((12,30),('Déjeuner dans la cité','Lunch inside the walls','在古城午餐'),('À table, dans les vieux murs. Réservez avant de venir.','A table inside the old walls. Book before you come.','在老城墙内用餐。请提前预订。')),
((15,0),('Une part de galette','A slice of galette','来一块糖饼'),('Tiède, au sucre et au beurre. On la fait ici depuis 1912.','Warm, with sugar and butter. Made here since 1912.','温热，加糖与黄油。自 1912 年起在此制作。')),
((19,30),('Dîner à Meximieux','Dinner in Meximieux','在梅克西米约晚餐'),('On redescend à pied, 20 minutes. Réservez votre table.','Walk back down, 20 minutes. Book your table.','步行下山约 20 分钟。请提前订位。')),
((21,30),('Un dernier verre','One last drink','睡前小酌'),('À Meximieux. On prend son temps, demain rien ne presse.','In Meximieux. Take your time, there is no rush tomorrow.','在梅克西米约。慢慢来，明天不赶时间。')))),
(('Dimanche','Sunday','周日'),('colline',('Pérouges, vue des champs','Pérouges from the fields','从田野望佩鲁日')),(
((9,0),('Le pain du dimanche','Sunday bread','周日的面包'),('À la boulangerie, à Meximieux. On dit bonjour, puis on demande une baguette.','At the bakery, in Meximieux. Say “bonjour” first, then ask for “une baguette”.','在梅克西米约的面包店。先说“bonjour”（您好），再要“une baguette”（一根法棍）。')),
((9,30),('La vieille ville','The old town','老城'),('Montez jusqu’à l’église. En septembre 1944, des soldats américains se sont battus ici.','Walk up to the church. In September 1944, American soldiers fought here.','一路走到教堂。1944 年 9 月，美国士兵曾在此作战。')),
((10,30),('La messe, si vous voulez','Sunday Mass, if you like','周日弥撒（可选）'),('À l’église Saint-Apollinaire. Entrez, asseyez-vous où vous voulez.','At Saint-Apollinaire church. Walk in, sit where you want.','在 Saint-Apollinaire 教堂。随意进入，随意就座。')),
((11,45),('Déjeuner tôt','An early lunch','早点吃午餐'),('À Meximieux, avant le lac et le train. Réservez.','In Meximieux, before the lake and the train. Book ahead.','在梅克西米约，之后去湖边，再乘火车。请提前预订。')),
((13,0),('Le tour du lac','Around the lake','环湖散步'),('L’Aubépin, un petit lac. Vingt minutes pour en faire le tour.','The Aubépin, a small lake. Twenty minutes all the way round.','Aubépin 小湖，绕行一圈约 20 分钟。')),
((14,16),('Le train du retour','The train home','返程火车'),('À Lyon à 14 h 48. Il y en a d’autres à 16 h 16, 18 h 16, 19 h 16 et 20 h 16.','In Lyon at 14:48. Later trains at 16:16, 18:16, 19:16 and 20:16.','14:48 抵达里昂。之后还有 16:16、18:16、19:16 和 20:16 的车次。')))))
SQ=('Vous n’êtes jamais seul.','You are never on your own.','一路有人照应。')
SER=((('Où dormir','Where to sleep','住在哪里'),('À Pérouges ou à Meximieux, à 20 minutes à pied l’une de l’autre. Réservez avant de prendre le train.','In Pérouges or in Meximieux, a 20-minute walk apart. Book before you take the train.','佩鲁日或梅克西米约，两地步行约 20 分钟。请先订好住宿再乘车。')),
(('Votre téléphone passe','Your phone works','手机有信号'),('À Pérouges et à Meximieux, les quatre réseaux français sont très bons.','In Pérouges and Meximieux, all four French networks are rated very good.','在佩鲁日与梅克西米约，法国四大网络信号均为“很好”。')),
(('En cas d’urgence','In an emergency','紧急情况'),('Appelez le 112, gratuit. Les urgences d’Ambérieu sont ouvertes jour et nuit.','Call 112, free of charge. The emergency room in Ambérieu is open day and night.','拨打 112，免费。Ambérieu 急诊昼夜开放。')),
(('Une question','A question','有疑问'),('Écrivez-nous.','Write to us in English.','请写信给我们。')))
WSRC=('Trains : week-ends des 9 et 16 janvier 2027, données ouvertes de la SNCF. Tables et boulangerie : vérifiez leurs jours d’ouverture.','Trains: weekends of 9 and 16 January 2027, SNCF open data. Restaurants and bakery: check their opening days.','火车：2027 年 1 月 9 日与 16 日两个周末，SNCF 开放数据。餐厅与面包店：请先确认营业日。')
CSS='''<style>.jrs2{display:grid;grid-template-columns:.8fr 1fr;gap:20px;padding:20px var(--m) 0}.jrs2 figure{margin:0;position:relative;border-radius:18px;overflow:hidden;min-height:420px}.jrs2 figure img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.jrs2 figure:after{content:"";position:absolute;inset:50% 0 0;background:linear-gradient(#1a151000,#1a1510c4)}.jrs2 figcaption{position:absolute;z-index:1;left:28px;bottom:26px;color:#fff}.jrs2 h2{font-size:clamp(38px,4vw,60px);line-height:1}.jrs2 ol{list-style:none;margin:0;background:#fff;border-radius:18px;padding:10px clamp(18px,2.4vw,36px)}.jrs2 li{display:grid;grid-template-columns:86px 1fr;gap:14px;padding:18px 0;border-top:1px solid var(--l)}.jrs2 li:first-child{border:0}.jrs2 time{font-weight:600;padding-top:3px;font-variant-numeric:tabular-nums}.jrs2 h3{font-size:24px;line-height:1.1;margin-bottom:5px}.jrs2 li p{color:var(--g);font-size:16px}
.qr2{display:grid;grid-template-columns:repeat(2,1fr);gap:20px;margin-top:22px}.qr2>div{background:#fff;border-radius:18px;padding:22px clamp(18px,2vw,28px)}.qr2 h3{font-size:24px;line-height:1.1;margin-bottom:7px}.qr2 p{color:var(--g);font-size:16.5px}.rx2{width:100%}.rx2 th,.rx2 td{padding:13px 10px 13px 0!important;text-align:left}.rx2 :is(th,td){border-top:1px solid var(--l);vertical-align:middle!important}.rx2 thead th{border:0;font-weight:500}.rx2 tbody th{font:400 20px/1.15 var(--t);color:var(--n)}
@media(max-width:900px){.jrs2{grid-template-columns:1fr;gap:12px;padding-top:12px}.jrs2 figure{min-height:0;aspect-ratio:16/11}.jrs2 figcaption{left:18px;bottom:16px}.jrs2 li{grid-template-columns:72px 1fr;gap:10px}.jrs2 time{font-size:15.5px}.qr2{grid-template-columns:1fr;gap:12px}.rx2 :is(th,td){border-top:1px solid var(--l);vertical-align:middle!important}.rx2 thead th{border:0;font-weight:500}.rx2 tbody th{font-size:17px}.rx2 td{font-size:14.5px}.rx2 thead th{font-size:12.5px}}</style>'''
mail=lambda i,s:f' <a class="plus" style="padding:0" href="mailto:{W}?subject={s}">{W}</a>'
def weekend(i,boite,venir):
  h=f'<section class="film court">{im("place",("La place de Pérouges","The square in Pérouges","佩鲁日广场")[i],"max(100vw,120vh)",False)}<div><h1>{WH[i]}</h1><p>{WS[i]}</p></div></section>{CSS}'
  for j,(p,a),L in WE:h+=f'<section class="jrs2"><figure>{im(p,a[i],"(max-width:900px) 100vw,45vw")}<figcaption><h2>{j[i]}</h2></figcaption></figure><ol>'+''.join(f'<li><time>{H(*t)[i]}</time><div><h3>{x[i]}</h3><p>{b[i]}</p></div></li>' for t,x,b in L)+'</ol></section>'
  h+=f'<section class="sec"><h2>{SQ[i]}</h2><div class="qr2">'+''.join(f'<div><h3>{a[i]}</h3><p>{b[i]}{mail(i,"Weekend") if k==3 else ""}</p></div>' for k,(a,b) in enumerate(SER))+f'</div>{boite(venir,("Préparer le trajet","Plan the trip","规划路线")[i])}<p class="src" style="margin-top:26px">{WSRC[i]}</p></section>'
  return h
# ---- le téléphone
PN=('Votre téléphone','Your phone here','手机信号')
PT=('Le réseau mobile dans la Plaine de l’Ain','Will your phone work near Pérouges, France?','在佩鲁日一带手机有信号吗？')
C=RES['com'];N=sum(all(v in('TBC','BC') for v in x.values()) for x in C.values())
PD=(f'Dans {N} communes sur {len(C)}, les quatre réseaux sont bons. Lieu par lieu, et ce qu’il faut savoir quand on vient de l’étranger.',f'In {N} of our {len(C)} towns, all four French networks are good. Place by place, plus roaming, eSIM and emergency numbers.',f'{len(C)} 个市镇中有 {N} 个，四大网络信号均良好。逐地查看，并了解漫游、eSIM 与紧急电话。')
PH=('Votre téléphone passe ici.','Will your phone work here?','您的手机在这里有信号吗？')
PS=(f'Dans {N} communes sur {len(C)}, les quatre réseaux sont bons.',f'Yes, almost everywhere. In {N} of our {len(C)} towns, all four networks are good.',f'几乎处处都有。{len(C)} 个市镇中有 {N} 个，四大网络信号均良好。')
OP=(('OF','Orange'),('SFR0','SFR'),('BOUY','Bouygues'),('FREE','Free'))
NE=dict(TBC=('Très bon','Very good','很好'),BC=('Bon','Good','良好'),CL=('Faible','Weak','较弱'))
LX=(('perouges',('Pérouges',)*3),('ambronay',('Ambronay',)*3),('albarine',('L’Albarine','The Albarine','Albarine 河谷')),('chazey',('Chazey-sur-Ain',)*3),('parc',('Le parc industriel','The industrial park','工业园')),('confluence',('La confluence','The confluence','两河交汇处')),('allymes',('Les Allymes',)*3))
PL=('Lieu par lieu','Place by place','逐地查看')
PSRC=('Internet en 4G. Très bon : dehors, et le plus souvent dedans. Bon : dehors, parfois dedans. Faible : dehors seulement, le plus souvent. Calculs des opérateurs au 30 septembre 2026, publiés par l’Arcep.','4G data. Very good: outdoors, and mostly indoors. Good: outdoors, sometimes indoors. Weak: mostly outdoors only. Operators’ own estimates on 30 September 2026, published by Arcep, the French regulator.','4G 上网。很好：室外及多数室内可用。良好：室外可用，部分室内可用。较弱：多数情况下仅室外可用。数据为运营商 2026 年 9 月 30 日测算，由法国监管机构 Arcep 公布。')
PQ=((('Quel réseau vais-je avoir ?','Which network will I get?','会连上哪个网络？'),('Votre téléphone choisit seul entre Orange, SFR, Bouygues et Free. Si l’un passe mal, changez dans les réglages.','Your phone picks one by itself: Orange, SFR, Bouygues or Free. If it is weak, choose another in your settings.','手机会自动选择 Orange、SFR、Bouygues 或 Free。若信号弱，可在设置中手动切换。')),
(('Je viens de l’Union européenne','I live in the EU','我来自欧盟'),('Votre forfait marche ici sans supplément, dans la limite d’usage de votre opérateur.','Your plan works here at no extra cost, within your operator’s fair use limit.','您的套餐在此可用，不另收费，以运营商合理使用额度为限。')),
(('Je viens d’ailleurs','I come from further away','我来自其他国家或地区'),('Suisse, Royaume-Uni, États-Unis, Chine : demandez le prix à votre opérateur avant de partir, ou prenez une carte eSIM européenne.','Switzerland, UK, US, China: ask your operator for the price before you leave, or buy a European eSIM.','来自瑞士、英国、美国或中国：出发前请向运营商确认资费，或购买欧洲 eSIM。')),
(('En cas d’urgence','In an emergency','紧急情况'),('Le 112. Il est gratuit et marche partout en Europe.','Call 112. It is free and works everywhere in Europe.','拨打 112，全欧洲通用且免费。')))
def phone(i):
  r=RES['lieux'];t='<table class="rx2"><thead><tr><th></th>'+''.join(f'<th>{o}</th>' for _,o in OP)+'</tr></thead><tbody>'+''.join(f'<tr><th>{a[i]}</th>'+''.join(f'<td>{NE[r[k][o]][i]}</td>' for o,_ in OP)+'</tr>' for k,a in LX)+'</tbody></table>'
  return f'<section class="film court">{im("pont",("L’Albarine à Saint-Rambert-en-Bugey","The Albarine at Saint-Rambert-en-Bugey","圣朗贝尔的阿尔巴林河")[i],"max(100vw,120vh)",False)}<div><h1>{PH[i]}</h1><p>{PS[i]}</p></div></section>{CSS}<section class="sec"><h2 style="margin-bottom:20px">{PL[i]}</h2>{t}<p class="src" style="margin-top:16px;max-width:52em">{PSRC[i]}</p></section><section class="sec"><div class="qr2">'+''.join(f'<div><h3>{a[i]}</h3><p>{b[i]}</p></div>' for a,b in PQ)+'</div></section>'
