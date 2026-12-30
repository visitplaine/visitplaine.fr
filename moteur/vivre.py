# Vivre ici : marchés, déchèteries, mairies, dates utiles. Horaires relevés à la source le 29/12/2026.
import sys,json,os
ICI=os.path.dirname(os.path.abspath(__file__))
# jour (1 = lundi), commune, lieu, début, fin (heures) ; None = pas d'horaire précis publié
MAR=[(1,'Lagnieu','Place de l’Industrie',None,None),(1,'Blyes','Place du Prieuré',17,18.5),(2,'Villebois','Place des Verchères',9,12),(3,'Ambérieu-en-Bugey','Place du Champ-de-Mars',7,12.5),(3,'Meximieux','Place du Lieutenant-Giraud',7,12),(3,'Lhuis','Place du Champ-de-Mars',8,None),(5,'Lagnieu','Place de la Liberté',None,None),(5,'Ambronay','',None,None),(5,'Douvres','Place du village',8,12),(5,'Saint-Rambert-en-Bugey','Place des Écoles',15.5,18.5),(5,'Saint-Éloi','Sous la halle',16,19),(5,'Saint-Jean-de-Niost','Place de Vavres',16,19),(6,'Ambérieu-en-Bugey','Place du Champ-de-Mars',7,12.5),(6,'L’Abergement-de-Varey','',8,12),(7,'Loyettes','Place des Mariniers',8,13),(7,'Villieu-Loyes-Mollon','Place Saint-Pierre',8,12)]
SANS=[('2027-01-01','Lagnieu')]   # marchés annulés, annoncés par la mairie
J=[[8.5,12],[13.5,18]];A=[[13.5,18]]   # journée, après-midi
DEC=[('Ambérieu-en-Bugey',[J]*6),('Lagnieu',[J]*6),('Lhuis',[A,0,A,0,J,J]),('Loyettes',[A,A,J,A,J,J]),('Meximieux',[J]*6),('Saint-Rambert-en-Bugey',[A,A,A,J,J,J]),('Villebois',[A,0,A,A,J,J])]
FERIES=['2026-12-25','2027-01-01','2027-03-29','2027-05-01','2027-05-06','2027-05-08','2027-05-17','2027-07-14','2027-08-15','2027-11-01','2027-11-11','2027-12-25']
AMB='https://ville-amberieuenbugey.fr/'
# fermetures annoncées par les mairies : premier jour, dernier jour, heure de fermeture (0 = toute la journée)
CLO={"Ambérieu-en-Bugey": [["2026-12-31", "2026-12-31", 12]], "Bettant": [["2026-12-31", "2026-12-31", 0]], "Briord": [["2026-12-24", "2027-01-03", 0]], "Douvres": [["2026-12-30", "2027-01-03", 0]], "Lagnieu": [["2026-12-31", "2026-12-31", 16.5], ["2027-01-02", "2027-01-02", 0]], "Leyment": [["2027-01-02", "2027-01-02", 0]], "Meximieux": [["2026-12-31", "2026-12-31", 13], ["2027-01-02", "2027-01-02", 0]], "Serrières-de-Briord": [["2026-12-31", "2027-01-03", 0]], "Torcieu": [["2026-12-21", "2027-01-04", 0]]}
# mairies dont les horaires n'ont pas pu être confirmés sur leur propre site le 30/12/2026
DOUTE=["Arandas", "Argis", "Bénonces", "Chazey-sur-Ain", "Conand", "Joyeux", "Lhuis", "Nivollet-Montgriffon", "Oncieu", "Ordonnaz", "Saint-Vulbas", "Seillonnaz", "Souclin"]
# titre, détail, jour de fin (la ligne disparaît le lendemain), source, adresse. En français : ce sont des informations locales.
INFOS=[
('Déchèteries fermées','Du 31 décembre à midi au 1er janvier inclus.','2027-01-01','Communauté de communes','https://cc-plainedelain.fr/evenement/fermetures-des-decheteries/'),
('Pas de marché à Lagnieu le 1er janvier','La mairie ferme à 16 h 30 le 31 décembre, et toute la journée le samedi 2 janvier.','2027-01-02','Ville de Lagnieu','https://lagnieu.fr/'),
('Don du sang à Ambérieu','Lundi 4 janvier, de 8 h 45 à 12 h 30 et de 15 h à 18 h 30, à l’Espace 1500. Sur rendez-vous.','2027-01-04','Ville d’Ambérieu',AMB+'evenement/don-de-sang-5/'),
('Une mutuelle négociée par la ville d’Ambérieu','Réunion d’information le samedi 16 janvier, de 9 h 30 à midi, à l’Espace 1500.','2027-01-16','Ville d’Ambérieu',AMB+'complementaire-sante-energie-commune-rdv-le-16-janvier-pour-une-reunion-dinformation/'),
('Donnez votre sapin','Six points de collecte à Ambérieu jusqu’au 20 janvier, sans décorations ni neige artificielle.','2027-01-20','Ville d’Ambérieu',AMB+'offrez-une-seconde-vie-a-votre-sapin/'),
('Vœux à Ambérieu','Jeudi 21 janvier à 18 h, à l’Espace 1500. Ouvert à tous les habitants.','2027-01-21','Ville d’Ambérieu',AMB+'ceremonie-des-voeux-a-la-population-rendez-vous-le-21-janvier-2027/'),
('Recensement à Ambérieu','Du 21 janvier au 27 février. C’est obligatoire, et vous pouvez répondre en ligne.','2027-02-27','Ville d’Ambérieu',AMB+'recensement-de-la-population-2027/'),
]
V=dict(
nom=('Vivre ici','Living here','本地生活'),titre=('Vivre dans la Plaine de l’Ain','Living in the Plaine de l’Ain','在法国安省平原生活'),
h=('Vivre ici.','Living here.','在这里生活。'),p=('Le marché du jour, la déchèterie ouverte, votre mairie et les dates à ne pas rater.','Today’s market, the recycling centre that is open, and your town hall.','今日集市、开放的垃圾回收站和您的市政厅。'),
auj=('Aujourd’hui','Today','今天'),mar=('Les marchés','Markets','集市'),dec=('Les déchèteries','Recycling centres','垃圾回收站'),
sem=('Les marchés de la semaine','Markets this week','本周集市'),info=('À noter','',''),mai=('Votre mairie','Your town hall','您的市政厅'),
ch=('Choisissez votre commune','Choose your town','选择您所在的市镇'),aide=('Un coup de main','Getting help','获取帮助'),
s1=('Marchés : www.plainedelain-tourisme.com, droits réservés, et Ville de Lagnieu. Les jours fériés, vérifiez auprès de la mairie.','Markets: Plaine de l’Ain Tourisme and the town of Lagnieu. On public holidays, check with the town hall.','集市信息：Plaine de l’Ain Tourisme 与拉尼厄市政府。节假日请向市政厅确认。'),
s2=('Déchèteries : communauté de communes, horaires hors été.','Recycling centres: local authority, hours outside summer.','垃圾回收站：市镇联合体，非夏季时间。'),
s3=('Horaires des mairies : service-public.gouv.fr, licence ouverte, et sites des mairies lus le 30 décembre 2026.','Town hall hours: service-public.gouv.fr, open licence.','市政厅时间：service-public.gouv.fr，开放许可。'),
matin=('le matin','morning','上午'),
A=((('Vos papiers et vos droits, avec quelqu’un','Paperwork, with someone to help','有人协助办理手续'),'France Services','https://cc-plainedelain.fr/les-services/solidarite-et-proximite/les-maisons-france-services/'),(('Un minibus à 2,50 €, sur réservation','A minibus for €2.50, booked ahead','预约小巴，2.50 欧元'),'Touquan','https://cc-plainedelain.fr/les-services/se-deplacer/touquan-transport-a-la-demande/'),(('Jour de collecte et tri','Bin days and sorting','垃圾收集日与分类'),'Communauté de communes','https://cc-plainedelain.fr/les-services/gerer-vos-dechets/les-calendriers-de-collecte/'),(('Un emploi près de chez vous','A job nearby','附近的工作'),'Parc industriel','https://www.plainedelain.fr/emploi/')),
tr=('Les prochains trains','Next trains','下一班火车'),
v=('Une date, une info utile dans votre commune ?','Something useful happening in your town?','您的市镇有实用信息？'),vb=('Nous l’écrire','Tell us','告诉我们'),
JS=(('lundi mardi mercredi jeudi vendredi samedi dimanche').split(),'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(),'星期一 星期二 星期三 星期四 星期五 星期六 星期日'.split()),
js=(dict(rien='Pas de marché aujourd’hui.',ferie='Jour férié : appelez la mairie avant de vous déplacer.',ouv='Ouverte jusqu’à %',va='Ouvre à %',fer='Fermée aujourd’hui',fini='Fermée, c’est fini pour aujourd’hui',ete='Horaires d’été : à vérifier',ann='annulé',tel='Appeler',site='Site',non='Horaires non publiés',fermem='Mairie : fermée aujourd’hui'),
 dict(rien='No market today.',ferie='Public holiday: call the town hall before you go.',ouv='Open until %',va='Opens at %',fer='Closed today',fini='Closed for today',ete='Summer hours: please check',ann='cancelled',tel='Call',site='Website',non='Hours not published'),
 dict(rien='今天没有集市。',ferie='节假日：出行前请致电市政厅。',ouv='开放至 %',va='% 开放',fer='今日关闭',fini='今日已关闭',ete='夏季时间：请确认',ann='取消',tel='电话',site='网站',non='未公布时间')))
def hr(i,x):
  h=int(x);m=round((x-h)*60)
  return f'{h} h'+(f' {m:02d}' if m else '') if i==0 else f'{h}:{m:02d}'
def plage(i,a,b):
  if a is None:return V['matin'][i]
  if b is None:return ('dès '+hr(0,a),'from '+hr(1,a),hr(2,a)+' 起')[i]
  return hr(i,a)+(' à ','–','–')[i]+hr(i,b)
def mairies():return json.load(open(ICI+'/mairies.json'))
SOIN=((('Danger immédiat','Le SAMU','15'),('Danger immédiat, partout en Europe','Depuis un portable, même étranger','112'),('Urgences à Ambérieu, 24 h/24','Hôpital privé d’Ambérieu','04 74 38 95 95'),('Pharmacie de garde','La nuit, le dimanche, les jours fériés. 0,35 € la minute, gratuit sur 3237.fr','3237')),
(('Life-threatening emergency','Ambulance and doctors (SAMU)','15'),('Any emergency, anywhere in Europe','Works from any mobile','112'),('Emergency room in Ambérieu, 24 hours','Hôpital privé d’Ambérieu','04 74 38 95 95'),('Duty pharmacy','At night, on Sundays and public holidays','3237')),
(('生命危险','急救中心（SAMU）','15'),('欧洲通用紧急电话','任何手机均可拨打','112'),('安贝略急诊，24 小时','Hôpital privé d’Ambérieu','04 74 38 95 95'),('值班药房','夜间、周日及节假日','3237')))
FS=(('Ambérieu-en-Bugey','5 rue Berthelot','09 70 21 19 25',('Lundi, mercredi, jeudi : 8 h 45 à 12 h 15, 13 h 30 à 16 h 45','Mardi : 8 h 45 à 12 h 15','Vendredi : 8 h 45 à 12 h 15, 13 h 30 à 16 h 15')),
('Saint-Rambert-en-Bugey','108 rue du Docteur-Temporal','06 22 95 90 58',('Lundi : 9 h à 12 h 30, 13 h 30 à 17 h','Mardi et jeudi : 8 h 30 à 12 h 30, 13 h 30 à 18 h','Mercredi : 8 h 30 à 12 h 30, 13 h 30 à 17 h','Vendredi : 9 h à 12 h 30')),
('Meximieux','En mairie, 3 rue du Ban-Thévenin','09 70 21 19 25',('Mercredi : 9 h à 12 h, 13 h 30 à 16 h 30',)),
('Briord','En mairie, 593 route des Écoles','09 70 21 19 25',('Lundi : 9 h à 12 h','Jeudi : 13 h 30 à 16 h 30')),
('Sault-Brénaz','En mairie, Grande rue','09 70 21 19 25',('Lundi : 13 h 30 à 16 h 30','Jeudi : 9 h à 12 h')))
FST=(('Vos papiers, avec quelqu’un.','Impôts, CAF, retraite, France Travail, carte grise : un conseiller vous aide, gratuitement.','Horaires : communauté de communes, relevé du 29 décembre 2026.'),('Paperwork, with someone beside you.','Tax, benefits, pensions, job centre, vehicle papers: an adviser helps you, free of charge.','Hours: Communauté de communes, checked on 29 December 2026.'),('有人陪您办手续。','税务、补助、养老金、就业、车辆证件：顾问免费协助。','时间来源：市镇联合体，核对于 2026 年 12 月 29 日。'))
SOI=('Se soigner','Health','就医')
from blocs import img,haut,t,mos
from sorties import tuiles as sorties
from photos import leg
from zones_vue import CENTRE
CR='class="src" style="padding:0 var(--m) 40px"'
def donnees():return dict(i=0,mar=[[d,c,l,plage(0,a,b)] for d,c,l,a,b in MAR],sans=SANS,dec=DEC,fer=FERIES,t=V['js'][0],mai=[m+CENTRE.get(m[0],[None,None]) for m in mairies()])
def js():return '<script>{const D='+json.dumps(donnees(),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';'+open(ICI+'/vivre.js').read()+'}</script>'
def commune(h='h2'):
  return f'<section class="com" id="mairie"><div class="vue"><img id="vue" src="/medias/ciel-lagnieu-1280.webp" alt="Votre commune, vue du ciel"></div><div class="d"><{h}>Votre commune</{h}><label for="com" class="src" style="position:absolute;clip-path:inset(50%)">Choisissez votre commune</label><select id="com">'+''.join(f'<option{" selected" if m[0]=="Lagnieu" else ""}>{m[0]}</option>' for m in mairies())+'</select><div id="ma" role="status"></div></div></section>'
def ouvert():return '<section class="jour" id="aujourdhui"><h2>Ouvert aujourd’hui</h2><div><ul id="mj"></ul><ul id="dj"></ul></div></section>'
NUM='<section class="num"><div><b><a href="tel:15">15</a></b><span>Le SAMU</span></div><div><b><a href="tel:18">18</a></b><span>Les pompiers</span></div><div><b><a href="tel:17">17</a></b><span>La police, la gendarmerie</span></div><div><b><a href="tel:112">112</a></b><span>Partout en Europe</span></div><div><b><a href="tel:3237">3237</a></b><span>La pharmacie de garde, 0,35 € la minute. Gratuit sur 3237.fr</span></div></section>'
def notes():return '<section class="sec deux notes"><div><h2>À noter</h2></div><div class="liste regles">'+''.join(f'<div data-fin="{f}"><h3>{a}</h3><p>{d} <a class="src" style="text-decoration:underline" href="{u}" rel="noopener">{s}</a></p></div>' for a,d,f,s,u in INFOS)+'</div></section>'
def accueil(lien,date):
  return f'<section class="film court">{img("pont","max(100vw,120vh)",True,leg("pont",0))}<div><h1 id="jour">Vivre ici.</h1><p>L’Albarine, à Saint-Rambert-en-Bugey.</p></div></section>'+ouvert()\
  +f'<h2 class="tit">On sort ?</h2>'+sorties(0,date,4)+f'<p style="padding:22px var(--m) 60px"><a class="plus" href="{lien(0,"agenda")}">Toutes les sorties</a></p>'+commune()+notes()\
  +mos(t(0,'rambert','Les marchés','Du lundi au dimanche.',lien(0,'marches'),'',(4,1))+t(0,'passerelle','Se soigner','Urgences, garde, médecins.',lien(0,'sante'),'',(4,1))+t(0,'mairie','Vos démarches','Quelqu’un vous aide, gratuitement.',lien(0,'demarches'),'P',(4,1)))+NUM\
  +f'<section class="fin"><h2>Il se passe quelque chose chez vous ?</h2><a class="bt" href="mailto:contact@visitplaine.fr?subject=Vivre%20ici">Nous l’écrire</a></section>'+js()
def communes(lien):return commune('h1')+f'<p class="src" style="padding:18px var(--m)">{V["s3"][0]} Vue du ciel : IGN.</p>'+js()
def marches(lien):
  sem=''.join(f'<div data-j="{d}"><h3>{V["JS"][0][d-1].capitalize()}</h3><ul>'+''.join(f'<li><b>{c}</b><span>{plage(0,a,b)}{", " if l else ""}{l}</span></li>' for q,c,l,a,b in MAR if q==d)+'</ul></div>' for d in(1,2,3,5,6,7))
  return haut(0,'rambert','Les marchés.','Il y en a un presque tous les jours. Pas le jeudi.')+f'<section class="sec"><div class="sem">{sem}</div><p class="src" style="margin-top:30px">{V["s1"][0]}</p></section>'+('' if '--neuves' in sys.argv else ouvert())+mos(t(0,'fromagerie','Le soir, à Saint-Rambert','Le vendredi, de 15 h 30 à 18 h 30, place des Écoles.',lien(0,'commune'),'P',(6,1))+t(0,'hotel','Le dimanche, à Loyettes','De 8 h à 13 h, place des Mariniers.',lien(0,'commune'),'P',(6,1)))+js()
def sante(lien):
  n_=lambda n:n.replace(' ','')
  return haut(0,'passerelle','Se soigner.','Les numéros à garder dans son téléphone.')+NUM+'<section class="sec pale deux"><div><h2>Urgences d’Ambérieu</h2><p>Hôpital privé d’Ambérieu, jour et nuit.</p></div><div><a class="gros" style="font-size:clamp(40px,6vw,92px)" href="tel:0474389595">04 74 38 95 95</a><p class="src" style="margin-top:22px"><a href="https://www.sante.fr/node/1264585">Santé.fr</a>, <a href="https://www.3237.fr/">3237.fr</a></p></div></section>'
def demarches(lien):
  n_=lambda n:n.replace(' ','')
  return haut(0,'biblio' if '--neuves' in sys.argv else 'mairie','Vos papiers, avec quelqu’un.','Impôts, CAF, retraite, France Travail, carte grise : un conseiller vous aide, gratuitement.')+'<section class="sec deux"><div><h2>France Services, près de chez vous</h2></div><div class="liste">'+''.join(f'<div><h3>{c}</h3><a class="num1" href="tel:{n_(n)}">{n}</a><small>{r}<br>{"<br>".join(h)}</small></div>' for c,r,n,h in FS)+f'<p class="src" style="margin-top:18px"><a href="https://cc-plainedelain.fr/les-services/solidarite-et-proximite/les-maisons-france-services/">{FST[0][2]}</a></p></div></section>'\
  +'<section class="sec bleu deux"><div><h2>Et aussi</h2></div><div class="liste">'+''.join(f'<a href="{u}" rel="noopener"><h3>{a[0]}</h3><span style="color:var(--g)">{b}</span></a>' for a,b,u in V['A'])+'</div></section>'+('' if '--neuves' in sys.argv else commune()+js())
