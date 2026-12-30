# -*- coding: utf-8 -*-
# Meximieux 1944, en trois langues. Ordre des textes : fr, en, zh.
# Faits relus le 30/12/2026 : ville, association du château, US Army (histoire officielle), Warfare History Network, et les plaques.
# Aucun bilan écrit (les sources ne donnent pas les mêmes chiffres). Les noms des soldats se lisent sur la pierre, jamais recopiés : certains y sont mal orthographiés.
from fab import im
W='contact@visitplaine.fr'
NOM=('Meximieux 1944','Meximieux 1944','梅克西米约 1944')
TITRE=('Meximieux 1944 : sur les pas des soldats américains','Meximieux 1944: where Americans fell, near Lyon','梅克西米约 1944：里昂附近的美军战场')
DESC=('Le 1er septembre 1944, des Américains et des résistants défendent Meximieux contre des chars allemands. Le récit, le mémorial et la marche à faire aujourd’hui.','On 1 September 1944, American soldiers and French Resistance fighters held Meximieux against German tanks. The story, the memorial and the walk you can take today.','1944 年 9 月 1 日，美军士兵与法国抵抗战士在梅克西米约抵挡德军坦克。战斗经过、纪念碑，以及今天可以走的路线。')
H1=('Des Américains sont tombés ici.<br>La ville s’en souvient.','Americans fell here.<br>The town remembers.','美国士兵在此牺牲。<br>小城至今铭记。')
SOUS=('Meximieux, 1er septembre 1944. À une demi-heure de Lyon en train.','Meximieux, 1 September 1944. Half an hour from Lyon by train.','梅克西米约，1944 年 9 月 1 日。距里昂火车半小时。')
CIT=('Aux soldats de l’armée américaine et des Forces françaises combattantes de l’intérieur, tombés au cours ou des suites de la bataille de Meximieux du 1er septembre 1944.','To the soldiers of the American Army and of the French Forces of the Interior who fell in the Battle of Meximieux on 1 September 1944, or died as a result of it.','献给在 1944 年 9 月 1 日梅克西米约之战中阵亡或因战伤去世的美国陆军士兵与法国内地军战士。')
PAR=('La ville de Meximieux, reconnaissante.','With gratitude, the town of Meximieux.','梅克西米约市敬立，永志感激。')
ALT=(('Meximieux, vue du ciel','Meximieux from the air','俯瞰梅克西米约'),('La plaque de remerciement, sur le monument aux morts de Meximieux','The plaque of thanks on the Meximieux memorial','梅克西米约纪念碑上的致谢石碑'),('Plaque de marbre avec les noms de neuf soldats américains','Marble plaque with the names of nine American soldiers','刻有九位美国士兵姓名的大理石碑'))
T1=('Ce qui s’est passé','What happened','战斗经过')
JO=(
(('30 août','30 August','8 月 30 日'),('Une jeep arrive','A jeep drives in','一辆吉普车驶来'),('Quelques Américains du 179e régiment d’infanterie entrent dans Meximieux. Les habitants sortent les accueillir.','A few Americans from the 179th Infantry reach Meximieux. People come out to greet them.','第 179 步兵团的几名美国士兵抵达梅克西米约，居民纷纷出门迎接。')),
(('1er septembre, 9 h','1 September, 9 am','9 月 1 日，9 时'),('L’attaque','The attack','进攻开始'),('La 11e division blindée allemande commence à encercler la ville. On se bat dans le quartier de la gare.','The German 11th Panzer Division begins to surround the town. There is fighting around the railway station.','德军第 11 装甲师开始包围小城，火车站一带爆发战斗。')),
(('À midi','Midday','正午'),('Les chars','The tanks','坦克'),('Des chars allemands entrent jusqu’au centre. Deux chasseurs de chars américains les attendent.','German tanks drive into the centre. Two American tank destroyers are waiting for them.','德军坦克冲入市中心，两辆美军坦克歼击车正严阵以待。')),
(('L’après-midi','That afternoon','当天下午'),('Rue par rue','Street by street','逐街争夺'),('Américains et résistants tiennent ensemble. Le château, sur la colline, est perdu.','Americans and Resistance fighters hold on together. The castle on the hill is lost.','美军与抵抗战士并肩坚守。山上的城堡失守。')),
(('La nuit','That night','当天夜里'),('Le petit séminaire','The seminary','小修院'),('C’est le poste de commandement du régiment, et là qu’on soigne les blessés. Il tient. Aujourd’hui, c’est la mairie.','It is the regiment’s command post, and where the wounded are treated. It holds. Today it is the town hall.','这里既是团指挥所，也是救治伤员的地方。它守住了。如今，这里是市政厅。')),
(('2 septembre','2 September','9 月 2 日'),('Avant l’aube','Before dawn','黎明之前'),('Les Allemands se retirent. Meximieux est libre.','The Germans pull back. Meximieux is free.','德军撤退，梅克西米约重获自由。')))
T2=('Neuf noms','Nine names','九个名字')
P2=('Ils sont gravés dans le marbre, sur le monument aux morts. Prenez une minute pour les lire.','They are carved in marble, on the town memorial. Take a minute to read them.','它们刻在小城阵亡将士纪念碑的大理石上。请停留片刻，读一读这些名字。')
T3=('Le chemin, aujourd’hui','Walk it today','今天，重走这条路')
P3=('800 mètres, en montée. Une quinzaine de minutes, sans les arrêts.','Half a mile, uphill. About fifteen minutes, without the stops.','全程 800 米，上坡。不计停留，约 15 分钟。')
PAS=(
(('La gare','The station','火车站'),('Vous arrivez dans l’un des premiers quartiers attaqués. Les trains de Lyon s’arrêtent ici.','You arrive in one of the first areas attacked. Trains from Lyon stop here.','您抵达的地方，是最先遭到进攻的街区之一。里昂来的火车在此停靠。')),
(('La place Vaugelas','Place Vaugelas','Place Vaugelas'),('L’hôtel du Lion d’Or était au milieu des combats. Il est toujours sur la place.','The Lion d’Or hotel was in the middle of the fighting. It still stands on the square.','Lion d’Or 旅馆当年正处于战斗中心，至今仍立于广场上。')),
(('La place du Général Davison','Place du Général Davison','Place du Général Davison'),('Elle porte le nom de Michael Davison, l’Américain qui commandait un bataillon ici. Le monument et l’église sont à quelques pas.','Named after Michael Davison, the American who led a battalion here. The memorial and the church are a few steps away.','以迈克尔·戴维森命名，他是当年在此指挥一个营的美国军官。纪念碑与教堂近在咫尺。')),
(('La colline du château','The castle hill','城堡山'),('Dans l’allée du château, une stèle rappelle ceux qui sont tombés. Du parc, on voit Pérouges, la plaine et, par temps clair, les Alpes.','On the castle drive, a stone honours those who fell. From the park you see Pérouges, the plain and, on a clear day, the Alps.','城堡小路旁立有石碑，纪念牺牲者。从公园可望见佩鲁日与平原，晴天还能看到阿尔卑斯山。')))
T4=('Quelqu’un de votre famille était ici ?','Was someone from your family here?','您的家人曾在这里吗？')
P4=('Écrivez-nous avant de venir. On vous aidera à trouver les bons endroits.','Write to us before you come. We will help you find the right places, in English.','来之前请写信给我们，我们会帮您找到相关地点。')
FIN=('Le 179e régiment appartenait à la 45e division d’infanterie, une division de la Garde nationale venue de l’Oklahoma, du Colorado, de l’Arizona et du Nouveau-Mexique.','The 179th Infantry Regiment belonged to the 45th Infantry Division, a National Guard division from Oklahoma, Colorado, Arizona and New Mexico.','第 179 步兵团隶属美军第 45 步兵师，该师原为俄克拉何马、科罗拉多、亚利桑那和新墨西哥四州的国民警卫队。')
SRC=(('Ville de Meximieux','https://ville-meximieux.fr/ma-ville/decouvrir-meximieux/'),('Patrimoine et Mémoire du Château de Meximieux','https://chateau-meximieux.fr/bataille-de-meximieux/'),('US Army','https://www.ibiblio.org/hyperwar/USA/USA-E-Riviera/USA-E-Riviera-10.html'),('Warfare History Network','https://warfarehistorynetwork.com/article/battle-of-meximieux-american-infantry-french-resistance/'))
CSS='<style>.merci{display:grid;grid-template-columns:1.25fr 1fr;gap:64px;align-items:center}.merci img,.noms9 img{width:100%;height:auto;display:block}.merci blockquote{margin:0}.merci blockquote p{font:400 clamp(25px,2.5vw,37px)/1.28 var(--t);margin:0 0 22px;max-width:none}.merci footer{color:var(--g);font-size:18px;background:none;padding:0;margin:0}.q44 h2{font-size:clamp(40px,4.4vw,64px);margin-bottom:14px}.q44 ol{list-style:none;margin:0;padding:0}.q44 li{display:grid;grid-template-columns:190px 1fr;gap:18px;padding:19px 0;border-top:1px solid var(--l)}.q44 time,.q44 b{color:var(--g);font-weight:500;padding-top:4px}.q44 h3{font-size:25px;line-height:1.15;margin-bottom:5px}.q44 li p{max-width:32em}.q44 ol,.q44 .ch{max-width:900px}.q44 .ch{color:var(--g);margin-bottom:22px}.noms9{background:var(--p);display:grid;grid-template-columns:1.5fr 1fr;gap:64px;align-items:center;padding:72px var(--m)}.noms9 h2,.fam44 h2{font-size:clamp(34px,3.8vw,54px);line-height:1.08;margin-bottom:14px}.noms9 p{max-width:26em}.fam44 p{margin-bottom:10px;margin-top:0}.q44.pas li{grid-template-columns:60px 1fr}@media(max-width:900px){.merci,.noms9{grid-template-columns:minmax(0,1fr);gap:26px}.noms9{padding:44px var(--m)}.q44 li{grid-template-columns:92px 1fr;gap:12px}.q44.pas li{grid-template-columns:26px 1fr}}</style>'
def page(i,source):
  lg=' lang="fr"' if i else ''
  jo=''.join(f'<li><time>{t[i]}</time><div><h3>{a[i]}</h3><p>{b[i]}</p></div></li>' for t,a,b in JO)
  pas=''.join(f'<li><b>{n}</b><div><h3>{a[i]}</h3><p>{b[i]}</p></div></li>' for n,(a,b) in enumerate(PAS,1))
  return f'''<section class="film court">{im("ciel-meximieux",ALT[0][i],"max(100vw,140vh)",False)}<div><h1>{H1[i]}</h1><p>{SOUS[i]}</p></div></section>{CSS}
<section class="sec merci"><div>{im("plaque-merci",ALT[1][i],"(max-width:900px) 100vw,55vw")}</div><blockquote><p>{CIT[i]}</p><footer>{PAR[i]}</footer></blockquote></section>
<section class="sec q44"><h2>{T1[i]}</h2><ol>{jo}</ol></section>
<section class="noms9">{im("plaque-noms",ALT[2][i],"(max-width:900px) 100vw,60vw")}<div><h2>{T2[i]}</h2><p>{P2[i]}</p></div></section>
<section class="sec q44 pas"><h2>{T3[i]}</h2><p class="ch">{P3[i]}</p><ol>{pas}</ol></section>
<section class="sec fam44"><h2>{T4[i]}</h2><p>{P4[i]}</p><p><a class="plus" href="mailto:{W}?subject=Meximieux%201944">{W}</a></p></section>
<section class="sec"><p class="src">{FIN[i]}</p>{source(i,SRC)}</section>'''
