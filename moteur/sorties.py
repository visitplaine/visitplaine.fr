# Sorties datées et visites à écouter toute l'année. Relevé du 29 décembre 2026, Plaine de l'Ain Tourisme (fiche de chaque événement).
from blocs import img,t,mos
from photos import leg
B='https://www.plainedelain-tourisme.com/evenements/'
import sys
# photo d'un autre lieu que celui de la sortie : retirée ou remplacée par la commune vue du ciel
PHN={'visite-libre-et-ateliers-a-la-ferme-de-bozzi':'','cycle-de-conferences-connaitre-et-comprendre-larchitecture':'ciel-amberieu','spectacle-terrier':'ciel-meximieux'} if '--neuves' in sys.argv else {}
def image(u,ph,i):
  if '--neuves' in sys.argv:return ''  # nouvelle présentation : des cartes de texte, la photo est en tête de page
  ph=PHN.get(u.strip('/'),ph)
  return img(ph,"(max-width:900px) 100vw,34vw",False,leg(ph,i)) if ph else ''
# titre, commune, début, fin, photo, précision (heures, prix), adresse de la fiche
EV=[
(('Crèches des cinq continents','Nativity scenes from five continents','五大洲耶稣诞生场景展'),'Ambérieu-en-Bugey','2026-12-29','2027-01-03','ciel-amberieu',('Église Saint-Symphorien, 15 h à 18 h, aussi 10 h à 12 h sauf dimanche et fêtes. Fermé lundi. Gratuit.','Church of Saint-Symphorien, 3 to 6 pm, also 10 am to noon except Sundays and public holidays. Closed Monday. Free.','圣桑福里安教堂，15:00 至 18:00；除周日和节假日外，10:00 至 12:00 也开放。周一关闭，免费。'),'exposition-des-creches-des-5-continents/'),
(('Escape game à l’abbaye','Escape game at the abbey','修道院密室逃脱'),'Ambronay','2026-12-29','2027-03-18','galerie',('De 4 à 8 joueurs, 92 à 136 €. Dates sur réservation.','4 to 8 players, €92 to €136. Booking required.','4 至 8 人，92 至 136 欧元，需预订。'),'escape-game-a-labbaye-dambronay/'),
(('Expo de Noël à la poterie','Christmas show at the pottery','陶艺坊圣诞展'),'Lhuis','2026-12-29','2026-12-31','ciel-lhuis',('Tous les jours de 14 h à 18 h. Entrée libre.','Every day, 2 to 6 pm. Free entry.','每天 14:00 至 18:00，免费入场。'),'expo-de-noel/'),
(('La ferme de Bozzi','Bozzi farm','Bozzi 农场'),'Ambronay','2026-12-29','2027-12-31','mairie',('Aussi les 1er et 3e week-ends du mois. De 10 h à 17 h, 7 €, sur réservation.','Also the 1st and 3rd weekends of the month. 10 am to 5 pm, €7, book ahead.','每月第一、第三个周末亦开放，10:00 至 17:00，7 欧元，需预约。'),'visite-libre-et-ateliers-a-la-ferme-de-bozzi/'),
(('Réveillon du nouvel an','New Year’s Eve party','跨年晚会'),'Saint-Sorlin-en-Bugey','2026-12-31','2026-12-31','ciel-sorlin',('Dîner et soirée dansante dès 19 h. 70 €.','Dinner and dancing from 7 pm. €70.','19:00 起晚餐与舞会，70 欧元。'),'reveillon-du-nouvel-an/'),
(('Ciné des petits','Film for small children','儿童电影'),'Meximieux','2027-01-03','2027-01-03','ciel-meximieux',('« Le quatuor à cornes », 10 h 30, cinéma L’Horloge. Enfant 4,80 €.','A French cartoon, 10:30 am, L’Horloge cinema. Children €4.80.','10:30，L’Horloge 影院，儿童 4.80 欧元（法语）。'),'cine-poussins-le-quatuor-a-cornes/'),
(('Pourquoi des châteaux forts ?','Why castles?','为什么要建城堡？'),'Ambérieu-en-Bugey','2027-01-07','2027-01-07','cour',('Conférence, de 14 h à 16 h, château des Échelles.','A talk in French, 2 to 4 pm, Château des Échelles.','法语讲座，14:00 至 16:00，Château des Échelles。'),'cycle-de-conferences-connaitre-et-comprendre-larchitecture/'),
(('Terrier, marionnettes','Terrier, a puppet show','木偶剧 Terrier'),'Meximieux','2027-01-12','2027-01-12','bois',('20 h, Espace Vaugelas. Gratuit.','8 pm, Espace Vaugelas. Free.','20:00，Espace Vaugelas，免费。'),'spectacle-terrier/'),
]
AUD=[
('perouges','Pérouges','porte',('Dans la ronde des rues.','Round the lanes.','环绕小巷。'),'visite-audio-guidee-perouges-entrez-dans-la-ronde/'),
('gourdans','Saint-Maurice-de-Gourdans','fresque',('L’église peinte, ouverte de 7 h à 19 h.','The painted church, open 7 am to 7 pm.','壁画教堂，7:00 至 19:00 开放。'),'visite-audio-flash-saint-maurice-lhistoire-dune-eglise-merveilleuse/'),
('allymes','Les Allymes','tour',('Le château. L’entrée se paie sur place, 7 €.','The castle. Entry is paid on site, €7.','城堡，现场购票 7 欧元。'),'visite-audio-guidee-le-chateau-des-allymes/'),
('sorlin','Saint-Sorlin-en-Bugey','ciel-sorlin',('Le bourg vigneron.','The winegrowers’ village.','葡萄酒小镇。'),'visite-audio-guidee-sorlin-en-bugey-le-joli-bourg-vigneron/'),
('briord','Briord','ciel-briord',('L’aqueduc romain. Prenez une lampe et des bottes.','The Roman aqueduct. Bring a torch and boots.','罗马水渠，请带手电和雨靴。'),'visite-audio-guidee-les-dessous-de-briord-voyage-a-lepoque-gallo-romaine/'),
('lhuis','Lhuis','ciel-lhuis',('Une histoire à écouter en marchant.','A story to listen to as you walk.','边走边听的故事。'),'visite-contee-sonore-de-lhuis/'),
]
X=dict(aud=('Quand vous voulez.','Whenever you like.','随时可去。'),audp=('Des visites à écouter sur votre téléphone, gratuites, toute l’année.','Free audio tours on your phone, all year.','手机免费语音导览，全年可用。'),
 src=('Dates, horaires et prix : www.plainedelain-tourisme.com, relevé du 29 décembre 2026. Droits réservés.','Dates, times and prices: www.plainedelain-tourisme.com, checked on 29 December 2026. All rights reserved.','日期、时间与价格：www.plainedelain-tourisme.com，核对于 2026 年 12 月 29 日。版权所有。'))
JS="<script>{const I=new Date(Date.now()-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10);document.querySelectorAll('[data-fin]').forEach(e=>{if(e.dataset.fin<I)e.remove()});document.querySelectorAll('.ev').forEach(e=>{const m=+e.dataset.n;if(m)[...e.children].slice(m).forEach(x=>x.remove())})}</script>"
MER=('Le mercredi','Wednesdays','每周三')
quand=lambda e,i,u,date:MER[i] if 'bozzi' in u else date(e,i)
def tuiles(i,date,n=0):
  return f'<section class="ev" data-n="{n}">'+''.join(f'<a href="{B}{u}" data-fin="{f}">{image(u,ph,i)}<span><i>{quand((h,v,d,f),i,u,date)}, <b lang="fr" style="font-weight:400">{v}</b></i><h2>{h[i]}</h2><small>{s[i]}</small></span></a>' for h,v,d,f,ph,s,u in EV)+'</section>'+JS
def ecoute(i):
  G=((7,'P'),(5,'P'),(4,''),(4,''),(4,''),(12,'P'))
  return f'<h2 class="tit">{X["aud"][i]}</h2><p style="padding:0 var(--m) 34px;font-size:19px">{X["audp"][i]}</p>'+mos(''.join(t(i,ph,v,s[i],B+u,c,(g,1),nom=True) for (k,v,ph,s,u),(g,c) in zip(AUD,((7,'P'),(5,'P'),(3,''),(3,''),(3,''),(3,'')))),'min(38vw,500px)')

def schema(i,URL):
  # sorties datées, pour Google ; la ferme de Bozzi, ouverte toute l'année, n'est pas un évènement
  return [{'@context':'https://schema.org','@type':'Event','name':h[i],'startDate':d,'endDate':f,'eventAttendanceMode':'https://schema.org/OfflineEventAttendanceMode','eventStatus':'https://schema.org/EventScheduled','description':s[i],'image':URL+'/medias/'+PHN.get(u.strip('/'),ph)+'-1280.webp','url':B+u,'location':{'@type':'Place','name':v,'address':{'@type':'PostalAddress','addressLocality':v,'addressRegion':'Ain','addressCountry':'FR'}}} for h,v,d,f,ph,s,u in EV if 'bozzi' not in u]
