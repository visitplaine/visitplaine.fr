# Vivre ici : marchés, déchèteries, mairies, dates utiles. Horaires relevés à la source le 29/12/2026.
import json,os
ICI=os.path.dirname(os.path.abspath(__file__))
# jour (1 = lundi), commune, lieu, début, fin (heures) ; None = pas d'horaire précis publié
MAR=[(1,'Lagnieu','Place de l’Industrie',None,None),(1,'Blyes','Place du Prieuré',17,18.5),(2,'Villebois','Place des Verchères',9,12),(3,'Ambérieu-en-Bugey','Place du Champ-de-Mars',7,12.5),(3,'Meximieux','Place du Lieutenant-Giraud',7,12),(3,'Lhuis','Place du Champ-de-Mars',8,None),(5,'Lagnieu','Place de la Liberté',None,None),(5,'Ambronay','',None,None),(5,'Douvres','Place du village',8,12),(5,'Saint-Rambert-en-Bugey','Place des Écoles',15.5,18.5),(5,'Saint-Éloi','Sous la halle',16,19),(5,'Saint-Jean-de-Niost','Place de Vavres',16,20),(6,'Ambérieu-en-Bugey','Place du Champ-de-Mars',7,12.5),(6,'L’Abergement-de-Varey','',8,12),(7,'Loyettes','Place des Mariniers',8,13),(7,'Villieu-Loyes-Mollon','Place Saint-Pierre',8,12)]
SANS=[('2027-01-01','Lagnieu')]   # marchés annulés, annoncés par la mairie
J=[[8.5,12],[13.5,18]];A=[[13.5,18]]   # journée, après-midi
DEC=[('Ambérieu-en-Bugey',[J]*6),('Lagnieu',[J]*6),('Lhuis',[A,0,A,0,J,J]),('Loyettes',[A,A,J,A,J,J]),('Meximieux',[J]*6),('Saint-Rambert-en-Bugey',[A,A,A,J,J,J]),('Villebois',[A,0,A,A,J,J])]
FERIES=['2026-12-25','2027-01-01','2027-03-29','2027-05-01','2027-05-06','2027-05-08','2027-05-17','2027-07-14','2027-08-15','2027-11-01','2027-11-11','2027-12-25']
AMB='https://ville-amberieuenbugey.fr/'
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
s1=('Marchés : Plaine de l’Ain Tourisme et Ville de Lagnieu. Les jours fériés, vérifiez auprès de la mairie.','Markets: Plaine de l’Ain Tourisme and the town of Lagnieu. On public holidays, check with the town hall.','集市信息：Plaine de l’Ain Tourisme 与拉尼厄市政府。节假日请向市政厅确认。'),
s2=('Déchèteries : communauté de communes, horaires hors été.','Recycling centres: local authority, hours outside summer.','垃圾回收站：市镇联合体，非夏季时间。'),
s3=('Horaires des mairies : service-public.gouv.fr, licence ouverte.','Town hall hours: service-public.gouv.fr, open licence.','市政厅时间：service-public.gouv.fr，开放许可。'),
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
def vivre(i,haut,lien):
  v=lambda k:V[k][i];Mr=mairies()
  sem=''.join(f'<div data-j="{d}"><h3>{(V["JS"][i][d-1]).capitalize()}</h3><ul>'+''.join(f'<li><b lang="fr">{c}</b> <span>{plage(i,a,b)}{", " if l and i<2 else "，" if l else ""}<span lang="fr">{l}</span></span></li>' for q,c,l,a,b in MAR if q==d)+'</ul></div>' for d in(1,2,3,5,6,7))
  inf='' if i else f'<section class="sec deux notes"><div><h2>{v("info")}</h2></div><div class="liste regles">'+''.join(f'<div data-fin="{f}"><h3>{t}</h3><p>{d} <a class="src" href="{u}">{s}</a></p></div>' for t,d,f,s,u in INFOS)+'</div></section>'
  D=dict(i=i,mar=[[d,c,l,plage(i,a,b)] for d,c,l,a,b in MAR],sans=SANS,dec=DEC,fer=FERIES,t=V['js'][i],mai=Mr)
  return haut(i,'ain',v('h'),v('p'))+f'<section class="sec jour"><h2 id="jour">{v("auj")}</h2><div class="cote"><div><h3>{v("mar")}</h3><div id="mj"></div></div><div><h3>{v("dec")}</h3><div id="dj"></div></div></div></section>'+inf\
  +f'<section class="sec pale deux"><div><h2>{v("mai")}</h2></div><div><label for="com">{v("ch")}</label><select id="com" lang="fr"><option value="">...</option>'+''.join(f'<option>{m[0]}</option>' for m in Mr)+f'</select><div id="ma" role="status"></div><p class="src">{v("s3")}</p></div></section>'\
  +f'<section class="sec haute"><h2>{v("sem")}</h2><div class="sem">{sem}</div><p class="src" style="margin-top:26px">{v("s1")} {v("s2")}</p></section>'\
  +f'<section class="sec deux"><div><h2>{v("aide")}</h2></div><div class="liste"><a href="{lien(i,"venir")}"><h3>{v("tr")}</h3><span>Visit Plaine</span></a>'+''.join(f'<a href="{u}" rel="noopener"><h3>{a[i]}</h3><span lang="fr">{b}</span></a>' for a,b,u in V['A'])+f'</div></section><section class="sec bleu"><h2 style="max-width:18em">{v("v")}</h2><a class="bt" href="mailto:contact@visitplaine.fr?subject=Vivre%20ici">{v("vb")}</a></section>'\
  +'<script>{const D='+json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';'+open(ICI+'/vivre.js').read()+'}</script>'
