# Les deux autres portes : Entreprises et Vivre ici. Ordre partout : français, anglais, chinois.
# Chaque fait vient d'une source publique citée sur la page. Une entreprise peut corriger sa fiche.
import json,os
from urllib.parse import quote
ICI=os.path.dirname(os.path.abspath(__file__));W='contact@visitplaine.fr'
PIPA=('Parc industriel de la Plaine de l’Ain, 25 septembre 2026','https://www.plainedelain.fr/wp-content/uploads/2026/09/Liste_des_entreprises_PIPA_25092026.pdf')
CCPA='Communauté de communes de la Plaine de l’Ain'
# clé : nom, commune, métier, grand chiffre, légende du chiffre, phrase, [(titre, texte)...], site, sources
F={
'ligne-roset':dict(nom='Ligne Roset',ville='Briord',metier=('Canapés et meubles','Sofas and furniture','沙发与家具'),n='1860',leg=('L’année où tout commence.','The year it all began.','创业之年。'),
 phrase=('Des canapés presque entièrement faits à la main, au bord du Rhône.','Sofas made almost entirely by hand, beside the Rhône.','罗讷河畔，几乎全手工制作的沙发。'),
 t=(('Un an de formation','A year of training','一年培训'),('Couture, tapisserie, cuir : à Briord, les gestes s’apprennent pendant un an, à l’atelier. Le groupe emploie environ 700 personnes.','Sewing, upholstery, leather: in Briord, new hands train for a year in the workshop. The group employs about 700 people.','缝纫、软包、皮革：在布里奥尔，新人要在车间学习一年。集团约有 700 名员工。')),
 u=(('L’usine d’origine a rouvert.','The first factory is open again.','老厂房重新开放。'),('Antoine Roset l’achète en 1860, aux Granges de Montagnieu. Restaurée, elle abrite un magasin d’usine, une école interne et l’histoire de la maison.','Antoine Roset bought it in 1860, at Les Granges de Montagnieu. Now restored, it holds a factory shop, a training school and the story of the house.','1860 年，安托万·罗塞在蒙塔尼厄买下这座厂房。修复后，这里设有工厂店、内部培训学校和品牌历史展示。')),
 site='https://www.ligne-roset.com/',src=(('Ligne Roset','https://www.ligne-roset.com/en/french-craftsmanship'),('Le Journal des Entreprises','https://www.lejournaldesentreprises.com/article/ligne-roset-ouvre-une-nouvelle-ecole-pour-asseoir-le-succes-de-ses-meubles-made-france-2113571'))),
'verallia':dict(nom='Verallia',ville='Lagnieu',metier=('Pots en verre','Glass jars','玻璃罐'),n='4 M',leg=('de pots en verre par jour (2019).','glass jars a day (2019).','每天生产 400 万只玻璃罐（2019 年）。'),
 phrase=('Le pot de confiture de votre cuisine vient peut-être d’ici.','The jam jar in your kitchen may come from here.','您厨房里的果酱罐，也许就产自这里。'),
 t=(('Des pots pour l’alimentation','Jars for food','食品玻璃罐'),('L’usine de Lagnieu fabrique des pots pour l’alimentation, pour des artisans comme pour de grands groupes.','The Lagnieu plant makes food jars, for small producers and for large groups.','拉尼厄工厂生产食品玻璃罐，客户既有手工作坊，也有大型集团。')),
 u=(('Un four reconstruit.','A furnace rebuilt.','重建熔炉。'),('En 2019, l’entreprise investit 24 millions d’euros pour reconstruire un de ses deux fours et moderniser ses lignes.','In 2019 the company spent 24 million euros rebuilding one of its two furnaces and modernising the lines.','2019 年，公司投资 2400 万欧元重建其中一座熔炉，并改造生产线。')),
 site='https://www.verallia.com/',src=(('Verallia','https://www.verallia.com/en/communique-de-presse/verallia-investit-24-millions-deuros-pour-moderniser-son-usine-de-lagnieu/'),)),
'opmobility':dict(nom='OPmobility',ville='Sainte-Julie',metier=('Recherche automobile','Automotive research','汽车研发'),n='413',leg=('personnes au centre de recherche.','people at the research centre.','名研发中心员工。'),
 phrase=('La carrosserie des voitures de demain se dessine à Sainte-Julie.','Tomorrow’s car bodies take shape in Sainte-Julie.','未来汽车的车身，在圣朱莉成形。'),
 t=(('Sigmatech, le centre de recherche.','Sigmatech, the research centre.','Sigmatech 研发中心。'),('Les équipes y travaillent sur des systèmes de carrosserie intelligents.','Teams here work on smart body systems.','团队在此研发智能车身系统。')),
 u=(('L’ancien Plastic Omnium','Formerly Plastic Omnium','前身为 Plastic Omnium'),('Jusqu’en 2024, le groupe s’appelait Plastic Omnium.','Until 2024, the group was called Plastic Omnium.','2024 年之前，集团名为 Plastic Omnium（彼欧）。')),
 site='https://www.opmobility.com/',src=(PIPA,('OPmobility','https://www.opmobility.com/'))),
'biomerieux':dict(nom='bioMérieux',ville='Saint-Vulbas',metier=('Diagnostic médical','Medical diagnostics','医疗诊断'),n='60 %',leg=('des envois du groupe passent par ici (2023).','of the group’s shipments pass through here (2023).','的集团货物经此发往各地（2023 年）。'),
 phrase=('Des tests médicaux partent d’ici vers le monde entier.','Medical tests leave here for the whole world.','医疗检测试剂从这里发往世界各地。'),
 t=(('4 500 colis par jour.','4,500 parcels a day.','每天 4500 件包裹。'),('Le centre de Saint-Vulbas prépare et expédie les kits de diagnostic. 185 personnes y travaillent.','The Saint-Vulbas centre prepares and ships diagnostic kits. 185 people work there.','圣维尔巴中心负责诊断试剂盒的备货与发运，共有 185 名员工。')),
 u=(('Agrandi en 2023.','Extended in 2023.','2023 年扩建。'),('Vingt millions d’euros, 4 500 m² de plus et 25 postes créés : le site couvre maintenant 15 000 m².','Twenty million euros, 4,500 m² more and 25 new jobs: the site now covers 15,000 m².','投资 2000 万欧元，新增 4500 平方米和 25 个岗位，总面积达 1.5 万平方米。')),
 site='https://www.biomerieux.com/',src=(PIPA,('Le Journal des Entreprises','https://www.lejournaldesentreprises.com/article/biomerieux-renforce-sa-logistique-internationale-dans-lain-2074034'))),
'k-line':dict(nom='K•LINE',ville='Saint-Vulbas',metier=('Fenêtres en aluminium','Aluminium windows','铝合金门窗'),n='406',leg=('personnes à Saint-Vulbas.','people in Saint-Vulbas.','名圣维尔巴员工。'),
 phrase=('La lumière de beaucoup de maisons passe par ici.','Light for a lot of homes starts here.','许多人家的光线，从这里开始。'),
 t=(('Une usine ouverte en 2018.','A factory opened in 2018.','2018 年投产的工厂。'),('K•LINE fabrique des fenêtres et des portes en aluminium. L’entreprise appartient au groupe vendéen Liébot.','K•LINE makes aluminium windows and doors. It belongs to the Liébot group.','K•LINE 生产铝合金门窗，隶属于利埃博集团。')),
 u=(('L’usine voisine, Ex’al','Ex’al, the factory next door','隔壁的 Ex’al 工厂'),('Juste à côté, Ex’al, du même groupe, met en forme les profilés. 98 personnes y travaillent.','Right next door, sister company Ex’al shapes the profiles. 98 people work there.','隔壁的姐妹公司 Ex’al 负责型材挤压，共有 98 名员工。')),
 site='https://www.k-line.fr/',src=(PIPA,('Le Journal des Entreprises','https://www.lejournaldesentreprises.com/breve/le-groupe-liebot-inaugure-sa-deuxieme-usine-dans-lain-1524641'))),
'safran':dict(nom='Safran',ville='Saint-Vulbas',metier=('Freins d’avion, projet','Aircraft brakes, planned','飞机刹车（筹建中）'),n='2030',leg=('ouverture prévue.','planned opening.','计划投产。'),
 phrase=('Safran veut fabriquer ici les freins carbone des avions.','Safran wants to make carbon aircraft brakes here.','赛峰计划在这里制造飞机碳刹车。'),
 t=(('Une usine à 450 millions d’euros.','A 450 million euro factory.','投资 4.5 亿欧元的工厂。'),('Safran a choisi le Parc industriel de la Plaine de l’Ain en juillet 2025. Il est prévu 70 emplois à l’ouverture, 125 à pleine capacité, et plus de 200 si une deuxième phase est décidée.','Safran chose the Plaine de l’Ain industrial park in July 2025. It plans 70 jobs at opening, 125 at full capacity, and over 200 if a second phase goes ahead.','2025 年 7 月，赛峰选定安省平原工业园。计划投产时 70 个岗位，满产时 125 个；如启动二期，将超过 200 个。')),
 u=(('Où en est le projet ?','Where does it stand?','项目进展如何？'),('Les habitants ont donné leur avis du 27 mai au 17 juillet 2026. L’usine n’est pas encore construite.','Residents had their say from 27 May to 17 July 2026. The factory is not built yet.','2026 年 5 月 27 日至 7 月 17 日已征询居民意见，工厂尚未建成。')),
 site='https://www.safran-group.com/fr',src=(('Le Journal des Entreprises','https://www.lejournaldesentreprises.com/article/safran-fait-atterrir-sa-nouvelle-usine-de-freins-carbone-dans-la-plaine-de-lain-2124734'),('Bilan de la concertation, août 2026','https://www.debatpublic.fr/sites/default/files/2026-08/260817%20Bilan_4U%20Safran%20PDF%20def.pdf'),('Safran','https://www.safran-group.com/fr/actualite/nouvelle-usine-freins-carbone-participez-aux-concertations-prealables-du-projet-2026-06-16'))),
'edf-bugey':dict(nom='Centrale du Bugey',ville='Saint-Vulbas',metier=('Électricité','Electricity','电力'),n='1/3',leg=('des besoins en électricité de la région.','of the region’s electricity needs.','的大区用电需求。'),
 phrase=('Les tours qu’on voit de loin, au bord du Rhône.','The cooling towers you see from afar, beside the Rhône.','罗讷河畔，远远就能望见的冷却塔。'),
 t=(('Quatre réacteurs.','Four reactors.','四座反应堆。'),('Ils ont démarré en 1978 et 1979. La centrale a produit 23 TWh en 2025. Environ 2 000 personnes y travaillent, entre EDF et ses partenaires.','They started up in 1978 and 1979. The plant produced 23 TWh in 2025. About 2,000 people work there, for EDF and its partners.','四座反应堆于 1978 至 1979 年启动，2025 年发电 230 亿千瓦时。法国电力公司及合作企业约有 2000 人在此工作。')),
 u=(('Deux nouveaux réacteurs à l’étude.','Two new reactors under study.','两座新反应堆在规划中。'),('Le débat public s’est tenu du 28 janvier au 15 mai 2025. EDF a confirmé vouloir poursuivre ; les autorisations restent à obtenir.','A public debate ran from 28 January to 15 May 2025. EDF has confirmed it wants to go ahead; permits are still needed.','公众辩论于 2025 年 1 月 28 日至 5 月 15 日举行。法国电力公司确认继续推进，仍需获得许可。')),
 site='https://www.edf.fr/centrale-nucleaire-bugey',src=(('EDF','https://www.edf.fr/centrale-nucleaire-bugey'),(CCPA,'https://cc-plainedelain.fr/entreprendre/les-grands-projets/epr-2/'))),
'transpolis':dict(nom='Transpolis',ville='Saint-Maurice-de-Rémens',metier=('Essais de véhicules','Vehicle testing','车辆测试'),n='12 km',leg=('de rues, rien que pour les essais.','of streets, built only for testing.','专供测试的街道。'),
 phrase=('Une ville entière où personne n’habite.','A whole town where nobody lives.','一座无人居住的完整城市。'),
 t=(('Les pistes d’essai','The test tracks','试车场'),('Sur 80 hectares d’ancien terrain militaire : des rues, un bout d’autoroute, des routes de campagne et des zones de crash-test.','On 80 hectares of former military land: streets, a stretch of motorway, country roads and crash-test areas.','在 80 公顷的旧军用地上，建有街道、一段高速公路、乡间道路和碰撞测试区。')),
 u=(('La course des étudiants','The student race','大学生赛车'),('En août 2026, 56 équipes et près de 1 100 élèves ingénieurs y ont fait rouler les voitures qu’ils avaient construites.','In August 2026, 56 teams and nearly 1,100 engineering students raced the cars they had built.','2026 年 8 月，56 支车队、近 1100 名工科学生驾驶自制赛车在此比赛。')),
 site='https://transpolis.fr/',src=((CCPA,'https://cc-plainedelain.fr/entreprendre/le-territoire/les-grands-equipements/'),('Formula Student','https://cc-plainedelain.fr/economie/formula-student/'))),
'aia':dict(nom='Atelier industriel de l’aéronautique',ville='Ambérieu-en-Bugey',metier=('Aéronautique militaire','Military aviation','军用航空'),n='800',leg=('personnes et plus à l’atelier.','people and more at the workshop.','余名员工。'),
 phrase=('L’électronique des avions militaires se répare ici.','Where the electronics of military aircraft are repaired.','军用飞机的电子设备在这里维修。'),
 t=(('L’atelier d’Ambérieu','The Ambérieu workshop','Ambérieu 工厂'),('Électronique de bord, moyens de communication, équipements de sécurité et de survie : tout est contrôlé et remis en état à Ambérieu.','On-board electronics, communications, safety and survival gear: all of it is checked and repaired in Ambérieu.','机载电子、通信、安全与救生设备，都在安贝略检测和修复。')),
 u=(('Un campus en projet.','A campus in the making.','筹建中的校园。'),('La Région prépare sur la base un campus des métiers de l’aéronautique et de l’espace.','The Region is preparing a campus for aviation and space careers on the base.','大区正筹划在基地建设航空航天职业校园。')),
 site='',src=((CCPA,'https://cc-plainedelain.fr/entreprendre/le-territoire/les-grands-equipements/'),('Campus aéronautique et spatial','https://cc-plainedelain.fr/entreprendre/les-grands-projets/le-campus-aeronautique-et-spatial/'))),
'boehringer-ingelheim':dict(nom='Boehringer Ingelheim',ville='Saint-Vulbas',metier=('Vaccins pour animaux','Animal vaccines','动物疫苗'),n='115',leg=('personnes à Saint-Vulbas.','people in Saint-Vulbas.','名圣维尔巴员工。'),
 phrase=('Des vaccins pour les animaux, étudiés ici.','Animal vaccines, researched here.','动物疫苗，在这里研究。'),
 t=(('Un centre de recherche.','A research centre.','研究中心。'),('Le centre de Saint-Vulbas travaille sur les vaccins destinés à la santé animale.','The Saint-Vulbas centre works on vaccines for animal health.','圣维尔巴中心专注于动物保健疫苗。')),
 u=None,site='https://www.boehringer-ingelheim.com/fr/',src=(PIPA,)),
}
E_=dict(
titre=('Entreprises de la Plaine de l’Ain','Business in the Plaine de l’Ain','法国安省平原企业'),
h=('Fabriqué ici.','Made here.','本地制造。'),
p=('Des canapés, des pots en verre, des fenêtres, des vaccins. Et demain, peut-être, des freins d’avion.','Sofas, glass jars, windows, vaccines. And one day, perhaps, aircraft brakes.','沙发、玻璃罐、门窗、疫苗，将来或许还有飞机刹车。'),
c=(('5 800','établissements dans la Plaine de l’Ain','businesses in the Plaine de l’Ain','家机构落户安省平原'),('188','entreprises au Parc industriel de la Plaine de l’Ain','companies in the Plaine de l’Ain industrial park','家企业入驻安省平原工业园'),('8 001','salariés dans ce parc','jobs in the park','个园区就业岗位')),
qui=('Qui fait quoi ?','Who makes what?','谁在制造什么？'),
tous=('Toutes les entreprises','All companies','所有企业'),
agir=('Par où commencer ?','Where to start','从哪里开始？'),
A=((('Acheter chez un commerçant d’ici','Shop local','本地购物'),'Amblamex','https://amblamex.fr/'),(('Trouver un emploi','Find a job','寻找工作'),'Parc industriel','https://www.plainedelain.fr/emploi/'),(('Trouver un terrain ou des locaux','Find land or premises','寻找土地或厂房'),'Parc industriel','https://www.plainedelain.fr/implantation/'),(('Créer ou reprendre une entreprise','Start or take over a business','创办或接手企业'),'Plaine de l’Ain','https://cc-plainedelain.fr/entreprendre/simplanter-creer/accompagner-a-la-creation/')),
v=('Et vous, que faites-vous ici ?','And what do you make here?','您在这里做什么？'),
vp=('Grande usine ou atelier d’une personne : racontez-nous votre métier. On vérifie, on écrit votre fiche en trois langues, et vous la relisez avant la mise en ligne.','Large factory or one-person workshop: tell us what you do. We check, we write your page in three languages, and you read it before it goes online.','无论大工厂还是一人工坊，请告诉我们您的行业。我们核实信息，用三种语言撰写介绍，发布前先请您过目。'),
vb=('Présenter mon entreprise','Tell us about your business','介绍我的企业'),
ou=('Où','Where','地点'),me=('Métier','Trade','行业'),si=('Site officiel','Official website','官方网站'),ca=('Ouvrir la carte','Open the map','打开地图'),
note=('Fiche écrite à partir de sources publiques, sans partenariat.','Written from public sources. No partnership.','根据公开资料撰写，并非合作推广。'),
co=('Vous y travaillez ? Corrigez ou complétez cette fiche.','Do you work here? Correct or complete this page.','您在这里工作？欢迎更正或补充。'),
aussi=('À découvrir aussi','More companies','更多企业'),source=('Sources :','Sources:','资料来源：'))
def sources(i,S):return f'<p class="src">{E_["source"][i]} '+', '.join(f'<a href="{u}" lang="fr">{n}</a>' for n,u in S)+'</p>'
def mail(o,c=''):return f'mailto:{W}?subject={quote(o)}'+(f'&amp;body={quote(c)}' if c else '')
def rangs(i,lien,K):return '<div class="liste fab">'+''.join(f'<a href="{lien(i,"e:"+k)}"><h3 lang="fr">{F[k]["nom"]}</h3><span>{F[k]["metier"][i]}</span><span lang="fr">{F[k]["ville"]}</span></a>' for k in K)+'</div>'
CORPS=('Bonjour,\n\nEntreprise et commune :\nCe que nous faisons, en une phrase :\nSite internet :\n\nJe joins 3 photos. J’ai le droit de les utiliser et j’autorise Visit Plaine à les publier avec ces informations.\nOui / Non :\n\nPersonne à contacter (ne sera pas publiée) :\n','Hello,\n\nCompany and town:\nWhat we do, in one sentence:\nWebsite:\n\nI attach 3 photos. I have the right to use them and I allow Visit Plaine to publish them with this information.\nYes / No:\n\nContact person (will not be published):\n','您好，\n\n企业名称与市镇：\n一句话介绍业务：\n网站：\n\n附上 3 张照片。我有权使用这些照片，并授权 Visit Plaine 将其与上述信息一同发布。\n是 / 否：\n\n联系人（不会公开）：\n')
from blocs import img,haut,t,mos,film,duo
VUE={'Briord':'ciel-briord','Lagnieu':'ciel-lagnieu','Saint-Maurice-de-Rémens':'ciel-remens','Ambérieu-en-Bugey':'ciel-amberieu'}
SOL={'edf-bugey':'sault-rhone','biomerieux':'vulbas-ruisseau','boehringer-ingelheim':'porche','k-line':'blyes-bois','opmobility':'route','verallia':'lagnieu-automne'}
vue=lambda k:SOL[k] if k in SOL else VUE.get(F[k]['ville'],'ciel-parc')
def noms(i,lien,K,h='',cl=''):return f'<section class="noms {cl}">'+(f'<h2>{h}</h2>' if h else '')+''.join(f'<a href="{lien(i,"e:"+k)}"><b lang="fr">{F[k]["nom"]}</b><span>{F[k]["metier"][i]}<br><span lang="fr">{F[k]["ville"]}</span></span></a>' for k in K)+'</section>'
def ajouter(i):
  T=(('Votre entreprise n’y est pas ?','Une phrase, trois photos, votre accord. On écrit la fiche, vous la relisez, on la met en ligne.','Envoyer mes trois photos'),('Is your company missing?','One sentence, three photos, your consent. We write the page, you read it, we put it online.','Send my three photos'),('您的企业不在其中？','一句话、三张照片和您的授权。我们撰写，您审阅，然后发布。','发送三张照片'))[i]
  return f'<section class="fin"><h2>{T[0]}</h2><p>{T[1]}</p><a class="bt" href="{mail("Visit Plaine, "+E_["vb"][i],CORPS[i])}">{T[2]}</a></section>'
def entreprises(i,lien):
  e=lambda k:E_[k][i]
  C='<section class="num tr">'+''.join(f'<div><b>{c[0] if i!=1 else c[0].replace(" ",",")}</b><span>{c[i+1]}</span></div>' for c in E_['c'])+'</section>'
  return haut(i,'ciel-parc',e('h'),e('p'))+noms(i,lien,F)+C+sources(i,((CCPA,'https://cc-plainedelain.fr/entreprendre/le-territoire/lenvironnement-economique/'),(('Le Journal des Entreprises, au 31 décembre 2025','Le Journal des Entreprises, as of 31 December 2025','Le Journal des Entreprises，截至 2025 年 12 月 31 日')[i],'https://www.lejournaldesentreprises.com/breve/le-pipa-repasse-le-cap-des-8-000-emplois-2142510'))).replace('class="src"','class="src" style="padding:0 var(--m) 48px"')+ajouter(i)
def fiche(i,k,lien):
  f=F[k];e=lambda q:E_[q][i];K=list(F);SITE=f'<div><dt>{e("si")}</dt><dd><a class="plus" href="{f["site"]}" lang="fr" rel="noopener">{f["site"].split("/")[2].replace("www.","")}</a></dd></div>' if f['site'] else '';j=K.index(k);S=(K[j+1:]+K[:j])[:4]
  return haut(i,vue(k),f['nom'],f['phrase'][i],' lang="fr"')+f'<section class="sec deux"><div><div class="gros">{f["n"]}</div><p>{f["leg"][i]}</p></div><div>'+''.join(f'<h2{" style=margin-top:44px" if n else ""}>{x[0][i]}</h2><p>{x[1][i]}</p>' for n,x in enumerate(x for x in(f['t'],f['u']) if x))+'</div></section>'\
  +f'<section class="sec pale deux"><div><h2 lang="fr">{f["ville"]}</h2><p><a class="plus" href="https://www.google.com/maps/search/?api=1&amp;query={quote(f["nom"]+" "+f["ville"])}" target="_blank" rel="noopener">{e("ca")}</a></p></div><div><dl class="liste"><div><dt>{e("me")}</dt><dd>{f["metier"][i]}</dd></div>{SITE}</dl><p class="src">{e("note")}</p>{sources(i,f["src"])}<p><a class="plus nl" href="{mail("Visit Plaine, "+f["nom"])}">{e("co")}</a></p></div></section>'+noms(i,lien,S,e('aussi'),'s')
