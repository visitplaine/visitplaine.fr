# -*- coding: utf-8 -*-
# Cinq balades. Distances et durées relevées le 30/12/2026 (voir les faits vérifiés).
import json,os
from urllib.parse import quote
from fab import im
N=('Balades','Walks','散步路线')
T=('Cinq balades dans la Plaine de l’Ain','Five easy walks near Pérouges, France','佩鲁日周边五条轻松散步路线')
D=('De 15 minutes à une heure et quart : les rues de Pérouges, Meximieux en 1944, un lac, un ruisseau, un bois. Distance, durée et point de départ.','From 15 minutes to an hour and a quarter: the lanes of Pérouges, Meximieux in 1944, a lake, a stream and a wood. Distance, time and where to start.','15 分钟至 1 小时 15 分钟：佩鲁日古巷、1944 年的梅克西米约、小湖、溪流与树林。附距离、时长与起点。')
H=('Cinq balades','Five walks','五条散步路线');S=('Faciles, de 15 minutes à une heure et quart.','Easy ones, from 15 minutes to an hour and a quarter.','轻松易走，15 分钟至 1 小时 15 分钟。')
# photo, lieu, titre, durée, distance, texte, étapes, départ (recherche sur la carte), page liée
B=(
('porte',('Pérouges',)*3,('Le tour de la cité','Round the old walls','环绕古城'),('1 h, sans se presser','1 hour, taking it slow','悠闲约 1 小时'),('',)*3,
 (('La porte d’En-Bas','La rue des Rondes, et les crochets de pierre des tisserands','La place et son tilleul, planté après la Révolution','Une part de galette'),('The lower gate','Rue des Rondes, and the weavers’ stone hooks','The square and its lime tree, planted after the Revolution','A slice of galette'),('下城门','Rue des Rondes 环街，留意昔日织工的石钩','广场与法国大革命后种下的椴树','来一块糖饼')),'Porte d’En-Bas, Pérouges','perouges'),
('plaque-merci',('Meximieux',)*3,('Sur les pas de 1944','In the steps of 1944','重走 1944 年之路'),('15 min','15 min','15 分钟'),('800 m','Half a mile','800 米'),
 (('La gare','La place Vaugelas','Le monument aux morts','La colline du château'),('The station','Place Vaugelas','The war memorial','The castle hill'),('火车站','Vaugelas 广场','阵亡将士纪念碑','城堡山')),'Gare de Meximieux-Pérouges','m44'),
('aubepin',('Meximieux',)*3,('Le lac de l’Aubépin','Lake Aubépin','Aubépin 小湖'),('21 min','21 min','21 分钟'),('1,2 km','¾ mile','1.2 公里'),
 (('Parking au 20 rue du Moulin, ou à pied depuis la gare, à 1,2 km','Le sentier fait le tour de l’eau'),('Car park at 20 rue du Moulin, or walk from the station, ¾ mile away','The path goes all the way round the water'),('停车：20 rue du Moulin；或从火车站步行 1.2 公里','小径环湖一周')),'20 rue du Moulin, Meximieux',None),
('blyes-pont',('Blyes',)*3,('Le Ru du Gua','The Ru du Gua stream','Ru du Gua 溪'),('1 h 15','1 h 15','1 小时 15 分钟'),('5 km','3 miles','5 公里'),
 (('Le prieuré','Le ruisseau','Le lac, et retour au village'),('The priory','The stream','The lake, then back to the village'),('修道院','溪流','小湖，然后返回村庄')),'Prieuré de Blyes',None),
('leyment-bois',('Leyment',)*3,('Le sentier de l’écureuil','The squirrel trail','松鼠小径'),('1 h','1 hour','1 小时'),('3,2 km','2 miles','3.2 公里'),
 (('Une boucle dans le bois de Leyment',),('A loop through Leyment wood',),('穿行 Leyment 树林的环线',)),'45.91831,5.30886',None))
X=dict(carte=('Ouvrir la carte','Open the map','打开地图'),src=('Distances et durées relevées le 30 décembre 2026. En hiver, prenez de bonnes chaussures. Cartes : ','Distances and times checked on 30 December 2026. Wear good shoes in winter. Maps: ','距离与时长核对于 2026 年 12 月 30 日。冬季请穿结实防滑的鞋。地图：'))
Q=('Vous avez combien de temps ?','How much time do you have?','您有多少时间？')
PLUS=dict(m44=('Lire le récit','Read the story','阅读这段历史'),perouges=('Voir Pérouges','See Pérouges','了解佩鲁日'))
PLAN=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'plans.json'),encoding='utf-8'))
MOT=dict(lac=('Le lac','The lake','小湖'),ru=('Le ruisseau','The stream','溪流'),dep=('Départ','Start','起点'),bois=('Le bois','The wood','树林'))
SEP=(', ',', ','，')
AC=('Carte dessinée','Drawn map','手绘地图')
# de la plus courte à la plus longue : carte, numéro dans B
ORDRE=(('m44',1),('aubepin',2),('perouges',0),('leyment',4),('blyes',3))
CSS="""<style>main{background:#f6f2ec}.bt0 img{display:block;width:100%;height:230px;object-fit:cover;object-position:50% 60%}.bt0 .tx{padding:26px 20px 14px}body main .bt0 h1{font-size:46px!important;font-weight:400!important;line-height:1!important;margin:0 0 8px}.bt0 p{font-size:18px;color:#5d564c;margin:0 0 14px}.bt0 ul{list-style:none;margin:0;padding:0}.bt0 li{border-top:1px solid #dcd3c3}.bt0 li a{display:grid;grid-template-columns:92px 1fr;align-items:baseline;padding:13px 0;color:inherit;text-decoration:none;font-size:17px}.bt0 li b{font-weight:600!important;font-size:19px!important}.bt0 li b{white-space:nowrap}:lang(zh) .bt0 li a{grid-template-columns:116px 1fr}.bt0 li i{display:none}.bt0 li a:hover span{text-decoration:underline;text-underline-offset:5px}
.prm{padding:56px 0 0;scroll-margin-top:20px}.prm .ti{padding:0 20px 18px}body main .prm h2{font-size:33px!important;line-height:1.1!important;margin:0 0 8px;font-weight:400!important}.prm .me{font-size:17px;color:#5d564c;margin:0}.prm .me b{color:var(--n);font-weight:600}.cdes{position:relative;background:#ebe4d7;aspect-ratio:600/520}.cdes img,.cdes svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.cdes .tr{fill:none;stroke:#a57f38;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}.cdes circle{fill:#28231d;r:17px}.cdes g text{fill:#fff;font:600 18px Commissioner,sans-serif}.cdes .nm{font:600 24px Commissioner,sans-serif;fill:#28231d;paint-order:stroke;stroke:#ebe4d7;stroke-width:5px;stroke-linejoin:round}
.prm ol{list-style:none;margin:0;padding:18px 20px 0}.prm li{display:grid;grid-template-columns:36px 1fr;font-size:17px;line-height:1.4;padding:7px 0;align-items:start}.prm li.s{grid-template-columns:1fr}.prm li.v{padding-left:36px;grid-template-columns:1fr}.prm li span{width:24px;height:24px;border-radius:50%;background:#28231d;color:#fff;font-size:14px;font-weight:600;display:grid;place-items:center}.prm .li2{padding:14px 20px 26px;margin:0;display:flex;flex-wrap:wrap;gap:6px 26px}.prm .li2 a{margin:0!important}.prm>img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}.prm>img.ent{aspect-ratio:auto}.srb{padding:34px 20px 40px;font-size:15px;line-height:1.45;color:#6b6357}.srb a{color:inherit}
@media(min-width:600px) and (max-width:999px){.bt0 img{height:340px}.bt0 .tx,.prm .ti,.prm ol,.prm .li2,.srb{padding-left:var(--m);padding-right:var(--m)}.prm>img:not(.ent){aspect-ratio:2/1}.cdes circle{r:13px}.cdes g text{font-size:14px}.cdes .nm{font-size:18px}}
@media(min-width:1000px){.bt0{display:grid;grid-template-columns:1fr 1.15fr;align-items:end}.bt0 img{order:2;height:clamp(560px,46vw,820px)}.bt0 .tx{padding:40px 5vw 30px max(var(--m),calc(50vw - 780px))}body main .bt0 h1{font-size:clamp(64px,5.8vw,100px)!important}.bt0 li a,:lang(zh) .bt0 li a{grid-template-columns:120px 1fr auto}.bt0 li i{display:block;font-style:normal;color:#6b6357;font-size:16px}
.prm{display:grid;grid-template-columns:1.35fr 1fr;grid-template-areas:"c t" "c o" "c p";grid-template-rows:auto auto 1fr;column-gap:clamp(40px,5vw,90px);padding:96px max(var(--m),calc(50vw - 780px)) 0}.cdes{grid-area:c;align-self:start}.prm .ti{grid-area:t;padding:0 0 14px}.prm .co{grid-area:o}.prm>img{grid-area:p;align-self:end}.prm>img:not(.ent){aspect-ratio:auto;height:clamp(200px,16.5vw,300px)}body main .prm h2{font-size:46px!important}.prm ol,.prm .li2{padding-left:0;padding-right:0}.cdes circle{r:13px}.cdes g text{font-size:14px}.cdes .nm{font-size:16px}.srb{padding:60px max(var(--m),calc(50vw - 780px))}}@media(min-width:1101px){.bt0{margin-top:-16px}}</style>"""
def plan(k,i,titre):
  P=PLAN[k];o=f'<div class="cdes"><img src="/medias/balade-{k}.svg" width="1200" height="1040" loading="lazy" decoding="async" alt="{AC[i]} : {titre}"><svg viewBox="0 0 600 520" aria-hidden="true">'
  o+=''.join(f'<path class="tr" d="{d}"/>' for d in P['trait'])+''.join(f'<text class="nm" x="{x:g}" y="{y:g}" text-anchor="{a}">{MOT[n][i] if n in MOT else n}</text>' for x,y,n,a in P['noms'])
  return o+''.join(f'<g transform="translate({x:g},{y:g})"><circle r="15"/><text dy="6" text-anchor="middle">{n}</text></g>' for x,y,n in P['pts'])+'</svg></div>'
def page(i,lien):
  h=f'{CSS}<section class="bt0">{im("mollon-ail",("Le bois au-dessus de Mollon, au printemps","The wood above Mollon in spring","春天 Mollon 上方的树林")[i],"(max-width:999px) 100vw,54vw",False)}<div class="tx"><h1>{H[i]}</h1><p>{Q[i]}</p><ul>'
  h+=''.join(f'<li><a href="#{k}"><b>{B[j][3][i].split(",")[0].replace("悠闲约 ","").replace("1 小时 15 分钟","1 小时 15 分")}</b><span>{B[j][2][i]}</span><i lang="fr">{B[j][1][i]}</i></a></li>' for k,j in ORDRE)+'</ul></div></section>'
  for c,j in ORDRE:
    p,l,t,d,k,E,q,pg=B[j];nb=len(PLAN[c]['pts']);a,_,z=d[i].partition(', ');z=z or k[i]
    if a[:3]=='悠闲约':a,z=a[3:].strip(),'悠闲漫步'
    h+=f'<section class="prm" id="{c}"><div class="ti"><h2>{t[i]}</h2><p class="me"><b>{a}</b>{SEP[i]+z[0].lower()+z[1:] if z else ""}{SEP[i]}<span lang="fr">{l[i]}</span></p></div>{plan(c,i,t[i])}<div class="co"><ol>'
    h+=''.join(f'<li><span>{n+1}</span>{e}</li>' if n<nb else f'<li class="{"v" if nb else "s"}">{e}</li>' for n,e in enumerate(E[i]))
    h+=f'</ol><p class="li2"><a class="plus" href="https://www.google.com/maps/search/?api=1&amp;query={quote(q)}" target="_blank" rel="noopener">{X["carte"][i]}</a>'+(f'<a class="plus" href="{lien(i,pg)}">{PLUS[pg][i]}</a>' if pg else '')+'</p></div>'+im(p,t[i],"(max-width:999px) 100vw,38vw",True,' class="ent"' if p=='plaque-merci' else '')+'</section>'
  return h+f'<p class="srb">{X["src"][i]}<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap</a>.</p>'
