# -*- coding: utf-8 -*-
# L'accueil Visiter en anglais et en chinois : la page française, traduite texte par texte. Un texte sans traduction arrête la fabrication.
import re,json,html,os
ICI=os.path.dirname(os.path.abspath(__file__))
MEME='Paris|Lyon|Pérouges|Ambronay|L’Albarine|Les Allymes|Saint-Maurice|La confluence|Chazey-sur-Ain|Le Bugey|La Dombes'.split('|')
TXT='''Drapeau français|French flag|法国国旗
France, entre Lyon et Genève|France, between Lyon and Geneva|法国，里昂与日内瓦之间
La Plaine de l’Ain|The Plaine de l’Ain|法国安省平原
Une cité médiévale à 32 minutes de Lyon en train.|A medieval town, 32 minutes from Lyon by train.|中世纪古城，从里昂乘火车 32 分钟。
Un cloître gothique dans une abbaye de l’an 800.|A Gothic cloister in an abbey founded around 800.|哥特式回廊，修道院约建于公元 800 年。
Une vallée à remonter jusqu’en haut de la cascade.|A valley to follow, all the way up to the waterfall.|沿山谷而上，直到瀑布之巅。
Une forteresse du XIVe siècle, l’hiver aussi.|A 14th-century fortress, in winter too.|十四世纪要塞，冬日亦美。
Une église peinte, là où l’Ain rejoint le Rhône.|A painted church, where the Ain meets the Rhône.|安河汇入罗讷河之处，一座彩绘教堂。
Découvrir Pérouges|See Pérouges|探索 Pérouges
Aujourd’hui|Today|今天
Pérouges est ouverte|Pérouges is open|佩鲁日开放
La Plaine de l’Ain sur la carte de France, à l’est, entre Lyon et Genève|The Plaine de l’Ain on a map of France, in the east, between Lyon and Geneva|安省平原在法国地图上的位置：东部，里昂与日内瓦之间
Genève|Geneva|日内瓦
Paris|Paris|巴黎
Lyon|Lyon|里昂
Changer de vue|Change the view|切换画面
Arrêter le défilement|Pause the slideshow|暂停播放
Préparer ma visite|Plan my visit|规划我的行程
Je pars de|I leave from|出发地
En|By|交通
train|train|火车
voiture|car|汽车
Le|On|日期
Pour|For|时长
une demi-journée|half a day|半天
une journée|one day|一天
deux jours|two days|两天
trois jours|three days|三天
À|Travellers|人数
Voir mon programme|See my plan|查看行程
Où aller|Where to go|去哪里
Huit lieux, entre une demi-heure et une heure de Lyon en voiture.|Eight places, half an hour to an hour from Lyon by car.|八处景点，从里昂驾车约半小时至一小时。
Les lieux|The places|景点
Carte de la Plaine de l’Ain et de ses 53 communes|Map of the Plaine de l’Ain and its 53 towns and villages|安省平原及其 53 个市镇地图
Les 53 communes de la Plaine de l’Ain. Touchez un nom.|The 53 towns and villages of the Plaine de l’Ain. Tap a name.|安省平原的 53 个市镇。请点选地名。
En ce moment|What’s on|近期活动
Trier l’agenda|Filter the events|筛选活动
Cette semaine|This week|本周
Plus tard|Later|之后
Pendant mon séjour|During my stay|我的行程期间
Gratuit|Free|免费
Avec les enfants|With children|亲子
Précédent|Previous|上一个
Suivant|Next|下一个
Événements|Events|活动
Que faire|What to do|玩什么
Vos envies|What you like|您的兴趣
Vieilles pierres|Old stones|古迹
Au bord de l’eau|By the water|水边
Marcher, pédaler|Walk and cycle|徒步与骑行
À goûter|To taste|美味
Se perdre dans les rues de Pérouges|Get lost in the lanes of Pérouges|漫步佩鲁日的小巷
Accès libre|Free to enter|自由进入
S’asseoir dans le cloître d’Ambronay|Sit in the cloister at Ambronay|在 Ambronay 回廊小坐
Monter à la forteresse des Allymes|Climb to the fortress of Les Allymes|登上 Les Allymes 要塞
Voir l’église peinte de Saint-Maurice-de-Gourdans|See the painted church of Saint-Maurice-de-Gourdans|参观 Saint-Maurice-de-Gourdans 彩绘教堂
De 7 h à 19 h|7 am to 7 pm|7:00 至 19:00
Longer l’Albarine à Saint-Rambert|Follow the Albarine in Saint-Rambert|在 Saint-Rambert 沿 Albarine 河漫步
Voir l’Ain rejoindre le Rhône|Watch the Ain meet the Rhône|看安河汇入罗讷河
Deux sentiers|Two trails|两条散步路线
Souffler au bord d’un étang|Take a breath by a pond|在池塘边歇一歇
À Lagnieu|In Lagnieu|位于 Lagnieu
Voir la brume se lever à Tenay|See the mist lift in Tenay|看 Tenay 晨雾散去
Dans la vallée de l’Albarine|In the Albarine valley|Albarine 河谷
Suivre la vallée de l’Albarine à pied|Walk the Albarine valley|徒步 Albarine 河谷
Regarder Pérouges depuis les champs|Look at Pérouges from the fields|从田野眺望佩鲁日
Côté sud|From the south|南侧
Finir à pied jusqu’aux Allymes|Walk the last stretch to Les Allymes|步行走完通往 Les Allymes 的最后一段
10 min de sentier|A 10-minute path|散步路线 10 分钟
Pédaler sur une ancienne voie ferrée|Cycle along an old railway line|沿旧铁路线骑行
De Villebois à Lagnieu|From Villebois to Lagnieu|从 Villebois 到 Lagnieu
La galette de Pérouges, au sucre et au beurre|The Pérouges galette, sugar and butter|佩鲁日糖饼，黄油与糖
À Pérouges|In Pérouges|位于佩鲁日
Le marché du vendredi|The Friday market|周五集市
Saint-Rambert, 15 h 30|Saint-Rambert, 3.30 pm|Saint-Rambert，15:30
Une part, à emporter dans la rue|One slice, to eat as you walk|来一块，边走边吃
Le cerdon, rosé à bulles du Bugey|Cerdon, the sparkling rosé of the Bugey|Cerdon，Bugey 的桃红起泡酒
Avec modération|Drink responsibly|请适量饮酒
On vient pour Pérouges.|You come for Pérouges.|为佩鲁日而来，
On reste pour la rivière,|You stay for the river,|为河流、回廊
le cloître et la galette.|the cloister and the galette.|和糖饼而留。
Les toits de Pérouges vus du ciel|The roofs of Pérouges from the air|俯瞰佩鲁日屋顶
Réserver une visite|Book a visit|预订参观
Vous réservez directement chez l’organisateur.|You book directly with the organiser.|直接向主办方预订。
Pérouges avec un guide|Pérouges with a guide|导游带您游佩鲁日
Une heure sur les galets, d’avril à octobre.|One hour on the cobbles, April to October.|石板路上一小时，四月至十月。
Dès avril|From April|四月起
Voir les dates|See the dates|查看日期
Escape game à l’abbaye d’Ambronay|Escape game at Ambronay abbey|Ambronay 修道院密室逃脱
De 4 à 8 joueurs, jusqu’au 18 mars.|4 to 8 players, until 18 March.|4 至 8 人，至 3 月 18 日。
92 à 136 €|€92 to €136|92 至 136 欧元
Réserver|Book|预订
Le château des Allymes|Les Allymes castle|Les Allymes 城堡
Le billet se prend sur place.|Tickets are sold at the door.|现场购票。
7 €|€7|7 欧元
Voir les horaires|See opening times|查看开放时间
Six visites à écouter|Six audio tours|六段语音导览
Sur votre téléphone, quand vous voulez.|On your phone, whenever you like.|用手机，随时收听。
Écouter|Listen|收听
Préparer sa venue|Plan your trip|出行准备
En train|By train|火车
En avion|By plane|飞机
En voiture|By car|驾车
Vos papiers|Passport|护照与签证
La météo|The weather|天气
32 minutes depuis Lyon Part-Dieu|32 minutes from Lyon Part-Dieu|从里昂 Part-Dieu 站出发 32 分钟
On descend à Meximieux-Pérouges. La cité est à 20 minutes à pied de la gare. De Genève, on change à Ambérieu.|Get off at Meximieux-Pérouges. The old town is a 20-minute walk from the station. From Geneva, change at Ambérieu.|在 Meximieux-Pérouges 站下车，步行 20 分钟到古城。从日内瓦出发，在 Ambérieu 换乘。
Acheter un billet de train|Buy a train ticket|购买火车票
Deux aéroports, Lyon et Genève|Two airports, Lyon and Geneva|两个机场：里昂与日内瓦
Lyon-Saint-Exupéry est tout proche. Genève est à environ une heure et demie de route.|Lyon-Saint-Exupéry is close by. Geneva is about an hour and a half by road.|里昂圣埃克苏佩里机场就在附近。日内瓦机场约一个半小时车程。
Je décolle de|I fly from|出发城市
Vers|To|目的地
Voir les vols|See flights|查看航班
Les temps de route|Driving times|驾车时间
Calculés sans trafic.|Without traffic.|不含堵车。
Lieu|Place|地点
De Lyon|From Lyon|从里昂
De Genève|From Geneva|从日内瓦
Que faut-il pour entrer en France ?|What do you need to enter France?|入境法国需要什么？
J’ai un passeport de ce pays|I have a passport from|我的护照签发地
Choisir un pays|Choose a country|请选择
Un autre pays|Another country|其他国家或地区
À Pérouges, les prochains jours|In Pérouges, over the next few days|佩鲁日未来几天
Lecture de la météo.|Loading the weather.|正在读取天气。
Pérouges vue des champs|Pérouges seen from the fields|从田野看佩鲁日
Questions fréquentes|Frequent questions|常见问题
Où est la Plaine de l’Ain ?|Where is the Plaine de l’Ain?|安省平原在哪里？
Dans l’est de la France, en Auvergne-Rhône-Alpes, entre Lyon et Genève. Ce sont 53 communes, de la plaine aux premières montagnes du Bugey.|In the east of France, in Auvergne-Rhône-Alpes, between Lyon and Geneva. It is 53 towns and villages, from the plain to the first mountains of the Bugey.|位于法国东部奥弗涅-罗讷-阿尔卑斯大区，里昂与日内瓦之间。共 53 个市镇，从平原一直延伸到 Bugey 山麓。
Peut-on venir sans voiture ?|Can I come without a car?|不开车可以来吗？
À Pérouges, oui : 32 minutes de train depuis Lyon, puis 20 minutes à pied. Pour aller d’un lieu à l’autre, la voiture est plus simple. Il existe aussi un minibus sur réservation, Touquan, à 2,50 € le trajet.|To Pérouges, yes: 32 minutes by train from Lyon, then a 20-minute walk. To go from one place to the next, a car is easier. There is also a minibus you book ahead, Touquan, at €2.50 a trip.|去佩鲁日可以：从里昂乘火车 32 分钟，再步行 20 分钟。往返各景点，自驾更方便。也有需预约的小巴 Touquan，每程 2.50 欧元。
Faut-il payer pour entrer à Pérouges ?|Do I have to pay to enter Pérouges?|进入佩鲁日要门票吗？
Non. On entre dans la cité librement, tous les jours.|No. You can walk into the old town freely, every day.|不需要。古城每天自由进入。
Combien de temps faut-il prévoir ?|How long should I plan?|需要安排多长时间？
Une demi-journée pour Pérouges. Deux jours pour ajouter Ambronay, les Allymes et la vallée de l’Albarine.|Half a day for Pérouges. Two days to add Ambronay, Les Allymes and the Albarine valley.|佩鲁日半天即可。若加上 Ambronay、Les Allymes 和 Albarine 河谷，请安排两天。
Quelle est la meilleure saison ?|When is the best time to come?|什么季节最好？
D’avril à octobre pour les visites avec un guide, à Pérouges. En septembre pour le festival de musique baroque d’Ambronay. L’hiver, les rues sont calmes.|April to October for guided tours of Pérouges. September for the baroque music festival in Ambronay. In winter, the lanes are quiet.|四月至十月，佩鲁日有导游讲解。九月，Ambronay 有巴洛克音乐节。冬天，小巷格外宁静。
Que goûter absolument ?|What should I taste?|一定要尝什么？
La galette de Pérouges, une pâte levée étalée très fine, du beurre et du sucre, encore tiède. Et le cerdon, un rosé à bulles du Bugey.|The Pérouges galette, raised dough rolled very thin, with butter and sugar, still warm. And cerdon, a sparkling rosé from the Bugey.|佩鲁日糖饼：发酵面团擀得很薄，加黄油与糖，趁热吃。还有 Cerdon，Bugey 的桃红起泡酒。
La place du Tilleul, à Pérouges|The lime tree square, in Pérouges|佩鲁日的椴树广场
Tourner un film|Film here|来此拍摄
Les décors, et ce qu’on peut y faire|The locations, and what you can do there|取景地与拍摄须知
Le parc industriel vu du ciel|The industrial park from the air|俯瞰工业园
Business|Business|商务
S’installer, recruter, se rencontrer|The companies already here|已落户的企业
Le village d’Argis|The upper cloister, Ambronay|Ambronay 修道院上层回廊
Vivre ici|Travel agencies|旅行社
Votre commune, les marchés, les services|Bringing a group? We write back.|带团前来？我们会回复您。
Une cité du Moyen Âge restée debout. On y marche sur les galets, on repart avec une part de galette au sucre.|A town from the Middle Ages, still standing. You walk on cobbles and leave with a slice of sugar galette.|一座保存至今的中世纪古城。走在石板路上，临走带一块糖饼。
Une abbaye fondée vers l’an 800, et son cloître gothique. En septembre, un festival de musique baroque la remplit.|An abbey founded around 800, and its Gothic cloister. In September, a baroque music festival fills it.|约建于公元 800 年的修道院与哥特式回廊。九月，巴洛克音乐节在此举行。
Cloître gratuit|Cloister free|回廊免费
Une forteresse du XIVe siècle au-dessus d’Ambérieu. Les dix dernières minutes se font à pied.|A 14th-century fortress above Ambérieu. You walk the last ten minutes.|Ambérieu 上方的十四世纪要塞。最后十分钟需步行。
7 €, sur place|€7, at the door|7 欧元，现场购票
Une rivière à remonter par la vallée, jusqu’à la cascade de la Charabotte et ses 115 mètres.|A river to follow up its valley, to the Charabotte waterfall, 115 metres high.|沿河谷上行，直到落差 115 米的 Charabotte 瀑布。
Là où l’Ain rejoint le Rhône, à Saint-Maurice-de-Gourdans. Deux sentiers, et une église peinte au village.|Where the Ain meets the Rhône, in Saint-Maurice-de-Gourdans. Two trails, and a painted church in the village.|安河在 Saint-Maurice-de-Gourdans 汇入罗讷河。两条散步路线，村里还有一座彩绘教堂。
Six hectares de parc autour d’un château, au bord de l’Ain. Le parc est ouvert, le château était en travaux en 2026.|Six hectares of parkland around a castle, on the river Ain. The park is open, the castle was under repair in 2026.|安河畔的城堡与六公顷园林。园林开放，城堡 2026 年曾在维修。
Parc libre|Park free|园林免费
Des vignes en coteau, des chemins, et le cerdon, un rosé à bulles.|Hillside vineyards, footpaths, and cerdon, a sparkling rosé.|山坡葡萄园、小径，还有桃红起泡酒 Cerdon。
Un millier d’étangs, juste à côté. À 35 minutes de Lyon en train, gare de Villars.|A thousand ponds, right next door. 35 minutes from Lyon by train, Villars station.|近旁的上千个池塘。从里昂乘火车 35 分钟，Villars 站下车。
Crèches des cinq continents|Nativity scenes from five continents|五大洲耶稣诞生像展
Église Saint-Symphorien, 15 h à 18 h, et 10 h à 12 h sauf dimanche|Saint-Symphorien church, 3 pm to 6 pm, also 10 am to noon except Sunday|Saint-Symphorien 教堂，15:00 至 18:00，周日除外上午 10:00 至 12:00 亦开放
Expo de Noël à la poterie|Christmas show at the pottery|陶艺工坊圣诞展
De 14 h à 18 h|2 pm to 6 pm|14:00 至 18:00
Escape game à l’abbaye|Escape game at the abbey|修道院密室逃脱
Sur réservation, 4 à 8 joueurs|Book ahead, 4 to 8 players|需预订，4 至 8 人
Dès 92 €|From €92|92 欧元起
Réveillon dansant|New Year’s Eve dinner and dance|跨年晚宴舞会
Dîner dès 19 h|Dinner from 7 pm|19:00 开始用餐
70 €|€70|70 欧元
Terrier, marionnettes|Terrier, a puppet show|木偶剧 Terrier
20 h, Espace Vaugelas|8 pm, Espace Vaugelas|20:00，Espace Vaugelas
Pérouges, les écouteurs sur les oreilles|Pérouges, with your headphones on|戴上耳机游佩鲁日
Visite audio, quand vous voulez|Audio tour, whenever you like|语音导览，随时可听
De 15 h 30 à 18 h 30, place des Écoles|3.30 pm to 6.30 pm, place des Écoles|15:30 至 18:30，place des Écoles
Le marché du samedi|The Saturday market|周六集市
De 7 h à 12 h 30, place du Champ-de-Mars|7 am to 12.30 pm, place du Champ-de-Mars|7:00 至 12:30，place du Champ-de-Mars
La ferme de Bozzi|The Bozzi farm|Bozzi 农场
Le mercredi et deux week-ends par mois, sur réservation|Wednesdays and two weekends a month, book ahead|每周三及每月两个周末，需预约
Que faire en janvier|In January and after|一月及以后
En janvier et après|In January and after|一月及以后
Itinéraires d’un à trois jours|Itineraries, one to three days|一至三日行程
Douze siècles d’histoire|Twelve centuries of history|十二个世纪的历史
Agenda|What’s on|活动
Tout l’agenda|All events|全部活动
Les marchés|The markets|集市
Porte à porte, avec les prix|Door to door, with prices|全程路线与价格
Pérouges, rue du Prince|Rue du Prince, Pérouges|佩鲁日 Rue du Prince
Ambronay, l’étage du cloître|The upper cloister, Ambronay|Ambronay 上层回廊
La galette de Pérouges|The Pérouges galette|佩鲁日糖饼
L’Albarine à Saint-Rambert|The Albarine in Saint-Rambert|Saint-Rambert 的 Albarine 河
Le marché du vendredi, Saint-Rambert|The Friday market, Saint-Rambert|Saint-Rambert 周五集市
La route du Bugey|A road in the Bugey|Bugey 山路'''
PAYS='France|France|法国;Afrique du Sud|South Africa|南非;Algérie|Algeria|阿尔及利亚;Allemagne|Germany|德国;Arabie saoudite|Saudi Arabia|沙特阿拉伯;Argentine|Argentina|阿根廷;Australie|Australia|澳大利亚;Autriche|Austria|奥地利;Belgique|Belgium|比利时;Bénin|Benin|贝宁;Brésil|Brazil|巴西;Bulgarie|Bulgaria|保加利亚;Cameroun|Cameroon|喀麦隆;Canada|Canada|加拿大;Chili|Chile|智利;Chine|China|中国;Chypre|Cyprus|塞浦路斯;Colombie|Colombia|哥伦比亚;Corée du Sud|South Korea|韩国;Côte d’Ivoire|Ivory Coast|科特迪瓦;Croatie|Croatia|克罗地亚;Danemark|Denmark|丹麦;Égypte|Egypt|埃及;Émirats arabes unis|United Arab Emirates|阿联酋;Espagne|Spain|西班牙;Estonie|Estonia|爱沙尼亚;États-Unis|United States|美国;Finlande|Finland|芬兰;Grèce|Greece|希腊;Hong Kong|Hong Kong|香港;Hongrie|Hungary|匈牙利;Inde|India|印度;Indonésie|Indonesia|印度尼西亚;Irlande|Ireland|爱尔兰;Islande|Iceland|冰岛;Israël|Israel|以色列;Italie|Italy|意大利;Japon|Japan|日本;Jordanie|Jordan|约旦;Kenya|Kenya|肯尼亚;Lettonie|Latvia|拉脱维亚;Liban|Lebanon|黎巴嫩;Liechtenstein|Liechtenstein|列支敦士登;Lituanie|Lithuania|立陶宛;Luxembourg|Luxembourg|卢森堡;Macao|Macao|澳门;Madagascar|Madagascar|马达加斯加;Malaisie|Malaysia|马来西亚;Mali|Mali|马里;Malte|Malta|马耳他;Maroc|Morocco|摩洛哥;Maurice|Mauritius|毛里求斯;Mexique|Mexico|墨西哥;Nigeria|Nigeria|尼日利亚;Norvège|Norway|挪威;Nouvelle-Zélande|New Zealand|新西兰;Pakistan|Pakistan|巴基斯坦;Pays-Bas|Netherlands|荷兰;Pérou|Peru|秘鲁;Philippines|Philippines|菲律宾;Pologne|Poland|波兰;Portugal|Portugal|葡萄牙;Qatar|Qatar|卡塔尔;Roumanie|Romania|罗马尼亚;Royaume-Uni|United Kingdom|英国;Russie|Russia|俄罗斯;Rwanda|Rwanda|卢旺达;Sénégal|Senegal|塞内加尔;Singapour|Singapore|新加坡;Slovaquie|Slovakia|斯洛伐克;Slovénie|Slovenia|斯洛文尼亚;Suède|Sweden|瑞典;Suisse|Switzerland|瑞士;Taïwan|Taiwan|台湾;Tchéquie|Czechia|捷克;Thaïlande|Thailand|泰国;Togo|Togo|多哥;Tunisie|Tunisia|突尼斯;Turquie|Turkey|土耳其;Uruguay|Uruguay|乌拉圭;Viêt Nam|Vietnam|越南'
LIG=[x.split('|') for x in TXT.split('\n')+PAYS.split(';')]
for x in LIG:assert len(x)==3,x
DIC=[None,{a:b for a,b,_ in LIG},{a:c for a,_,c in LIG}]
def mot(i,s):
  s=s.strip()
  if s in DIC[i]:return DIC[i][s]
  if s in MEME or not re.search('[A-Za-zÀ-ÿ]',s):return s
  m=re.fullmatch(r'(\d) adultes?',s)
  if m:return (m[1]+(' adult' if m[1]=='1' else ' adults')) if i==1 else m[1]+' 位成人'
  if re.fullmatch(r'\d+ min|\d h \d\d',s):return s if i==1 else re.sub(r'(\d) h (\d\d)',r'\1 小时 \2 分钟',s).replace(' min',' 分钟')
  raise SystemExit(f'Sans traduction ({i}) : {s}')
E_=lambda s:html.escape(s,quote=True).replace('&#x27;','’')
def corps(i,c,lien):
  c=re.sub(r'(>)([^<]+)(<)',lambda m:m[1]+(E_(mot(i,html.unescape(m[2]))) if m[2].strip() else m[2])+m[3],c)
  c=re.sub(r'(aria-label|alt)="([^"]+)"',lambda m:f'{m[1]}="{E_(mot(i,html.unescape(m[2])))}"',c)
  c=c.replace('value="Londres"',f'value="{("","London","Shanghai")[i]}"')
  # les pays, dans l'ordre de la langue
  a=c.find('<option value="f">');b=c.find('<option value="a">');O=re.findall(r'<option value="\w">[^<]+</option>',c[a:b]);N=lambda o:re.sub('<[^>]+>','',o)
  tete='中国 香港 澳门 台湾 新加坡 马来西亚'.split()
  O=sorted(O,key=N) if i==1 else sorted(O,key=lambda o:tete.index(N(o)) if N(o) in tete else 9)
  c=c[:a]+''.join(O)+c[b:]
  # la porte « Vivre ici » parle aux habitants : ici, les agences de voyage
  c=re.sub(r'<a href="/fr/vivre-ici/"><img[^>]+>',lambda m:f'<a href="{lien("/fr/agences/")}">'+GAL(i),c)
  return re.sub(r'href="(/fr/[^"#]*)',lambda m:'href="'+lien(m[1]),c)
def GAL(i):
  import fab
  return fab.im('galerie',('','The upper cloister, Ambronay','Ambronay 修道院上层回廊')[i],'50vw')
# rendez-vous qui ont du sens sans parler français
GARDE=('Crèches des','Expo de Noël','Escape game','Réveillon','Terrier','Pérouges, les','Le marché','La ferme de')
def data(i,d,lien):
  d=json.loads(d.replace('<\\/','</'))
  for l in d['l'].values():l['p']=mot(i,l['p']);l['e']=l['e'] and mot(i,l['e']);l['u']=lien(l['u'])
  d['h']=[[n,mot(i,t),k] for n,t,k in d['h']]
  d['ev']=[dict(e,t=mot(i,e['t']),d=mot(i,e['d']),px=e['px'] and mot(i,e['px']),u=lien(e['u']) if e['u'][:4]=='/fr/' else e['u']) for e in d['ev'] if e['t'].startswith(GARDE)]
  return json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def menu(i,M,lien):
  t=lambda s:mot(i,s);u=lambda x:lien(x) if x[:4]=='/fr/' else x
  return tuple((t(n),k,[(t(a),u(b)) for a,b in L],tuple((p,t(a),u(b)) for p,a,b in P)) for n,k,L,P in M)
# ---- le script : chaque phrase française y est remplacée
JSX=open(ICI+'/v.lang.txt').read().split('\n===\n')
def script(i,s):
  for b in JSX:
    x=b.strip('\n').split('\n---\n');assert len(x)==3,b
    assert x[0] in s,('introuvable',x[0]);s=s.replace(x[0],x[i])
  r=[m for m in re.findall(r"'[^'\n]*'|`[^`]*`",re.sub(r'//.*','',s)) if re.search('[éèêàçîôûÉÀ]|(?<![\\w.#-])(le|la|les|des|une|jour|pour|avec|votre)(?![\\w-])',re.sub('<[^>]+>','',m)) and not re.search(r'Pérouges|Ambérieu|[Rr]ue des Rondes|^.le.$|[?]de=',m)]
  assert not r,('français restant',r)
  return s
