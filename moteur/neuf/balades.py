# -*- coding: utf-8 -*-
# Cinq balades. Distances et durées relevées le 30/12/2026 (voir les faits vérifiés).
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
 (('Une boucle dans le bois de Leyment',),('A loop through Leyment wood',),('穿行 Leyment 树林的环线',)),'Bois de Leyment, Ain',None))
X=dict(carte=('Ouvrir la carte','Open the map','打开地图'),plus=('Lire la suite','Read more','了解更多'),src=('Distances et durées relevées le 30 décembre 2026. En hiver, prenez de bonnes chaussures.','Distances and times checked on 30 December 2026. Wear good shoes in winter.','距离与时长核对于 2026 年 12 月 30 日。冬季请穿结实防滑的鞋。'))
CSS='''<style>.bal{display:grid;grid-template-columns:repeat(6,1fr);gap:20px;padding:20px var(--m) 0}.bal article{grid-column:span 2;background:#fff;border-radius:18px;overflow:hidden;display:flex;flex-direction:column}@media(min-width:1001px){.bal article:nth-child(-n+2){grid-column:span 3}}.bal img{aspect-ratio:16/9;height:auto;width:100%;object-fit:cover}.bal .tx{padding:22px clamp(18px,2vw,30px) 14px;display:flex;flex-direction:column;flex:1}.bal small{font-size:15px;color:var(--g)}.bal h2{font-size:clamp(26px,2.3vw,34px);line-height:1.05;margin:4px 0 8px}.bal .du{font-weight:600}.bal .du span{font-weight:400;color:var(--g);margin-left:12px}.bal ol{list-style:none;margin:14px 0 8px;padding:0}.bal li{position:relative;padding:5px 0 5px 20px;line-height:1.35}.bal li:before{content:"";position:absolute;left:0;top:13px;width:7px;height:7px;border-radius:50%;background:var(--o)}.bal .li2{margin-top:auto;padding-top:6px;display:flex;gap:6px 22px;flex-wrap:wrap}.bal .li2 a{margin:0!important}@media(max-width:1000px){.bal{grid-template-columns:1fr;gap:12px;padding-top:12px}.bal article,.bal article:has(img){grid-column:auto}}</style>'''
def page(i,lien):
  h=f'<section class="film court">{im("mollon-ail",("Le bois au-dessus de Mollon, au printemps","The wood above Mollon in spring","春天 Mollon 上方的树林")[i],"max(100vw,120vh)",False)}<div><h1>{H[i]}</h1><p>{S[i]}</p></div></section>{CSS}<section class="bal">'
  for p,l,t,d,k,E,q,pg in B:
    h+='<article>'+(im(p,t[i],"(max-width:1000px) 100vw,48vw") if p else '')+f'<div class="tx"><small lang="fr">{l[i]}</small><h2>{t[i]}</h2><p class="du">{d[i]}'+(f'<span>{k[i]}</span>' if k[i] else '')+'</p><ol>'+''.join(f'<li>{e}</li>' for e in E[i])+f'</ol><p class="li2"><a class="plus" href="https://www.google.com/maps/search/?api=1&amp;query={quote(q)}" target="_blank" rel="noopener">{X["carte"][i]}</a>'+(f'<a class="plus" href="{lien(i,pg)}">{X["plus"][i]}</a>' if pg else '')+'</p></div></article>'
  return h+f'</section><section class="sec"><p class="src">{X["src"][i]}</p></section>'
