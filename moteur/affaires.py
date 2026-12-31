# Business : accueil, actualités, s'installer, se rencontrer. En français. Chaque fait renvoie à sa source.
from blocs import img,haut,t,mos,film
import portes as P
W='contact@visitplaine.fr'
# date affichée, titre, une phrase, photo, source, adresse
ACT=[
('Projet, 2030','Safran veut fabriquer ses freins d’avion ici','450 millions d’euros à Saint-Vulbas. 70 emplois à l’ouverture, 125 à pleine capacité. L’usine n’est pas encore construite.','ciel-vulbas','Bilan de la concertation, août 2026','https://www.debatpublic.fr/sites/default/files/2026-08/260817%20Bilan_4U%20Safran%20PDF%20def.pdf'),
('Novembre 2026','Un studio de tournage à louer au parc','À La Pampa, 30 € HT l’heure.','ciel-parc','My Plaine de l’Ain','https://www.myplainedelain.fr/post/show/goodplan/le-mini-studio-de-tournage-de-la-pampa-est-disponible-a-la-location'),
('Octobre 2026','Le parc reçoit le label « site clés en main »','13 sites l’ont eu en France, dont 4 dans la région.','ciel-parc','My Plaine de l’Ain','https://www.myplainedelain.fr/post/show/news/le-pipa-labellise-site-cles-en-main'),
('Septembre 2026','Un BTS maintenance industrielle en apprentissage','Première rentrée au lycée Alexandre-Bérard, à Ambérieu.','ciel-amberieu','Communauté de communes','https://cc-plainedelain.fr/entreprendre/emploi-et-formation/'),
('Août 2026','Près de 1 100 élèves ingénieurs en piste à Transpolis','56 équipes, et des voitures construites de leurs mains.','ciel-remens','Formula Student, communauté de communes','https://cc-plainedelain.fr/economie/formula-student/'),
('Mai 2026','Le parc repasse les 8 000 emplois','176 postes de plus en un an. L’industrie en a créé 149.','ciel-parc','Le Journal des Entreprises','https://www.lejournaldesentreprises.com/breve/le-pipa-repasse-le-cap-des-8-000-emplois-2142510'),
('Mars 2026','Trois entreprises se réinstallent au parc','Martel Groupe avec 20 emplois, AUMS et Fleximetal.','ciel-parc','Syndicat du parc','https://www.plainedelain.fr/actualites/reimplantations-sur-le-pipa-12/'),
('En attente','EDF veut deux nouveaux réacteurs au Bugey','Le débat public s’est tenu du 28 janvier au 15 mai 2025. Il manque les autorisations.','ciel-vulbas','Communauté de communes','https://cc-plainedelain.fr/entreprendre/les-grands-projets/epr-2/'),
('En projet','Un campus de l’aéronautique sur la base d’Ambérieu','La Région y prépare des formations aux métiers de l’avion et de l’espace.','ciel-amberieu','Communauté de communes','https://cc-plainedelain.fr/entreprendre/les-grands-projets/le-campus-aeronautique-et-spatial/'),
('À l’atelier','Chez Ligne Roset, un an pour apprendre le geste','À Briord, deux tapissiers forment les nouveaux, dans l’atelier où se font les canapés.','ciel-briord','Ligne Roset','https://www.ligne-roset.com/en/french-craftsmanship'),
]
JDE='https://www.lejournaldesentreprises.com/'
CHIF='<section class="num tr"><div><b>8 001</b><span>salariés dans le parc industriel</span></div><div><b>188</b><span>entreprises sur ce même parc</span></div><div><b>5 800</b><span>établissements dans toute la Plaine</span></div></section><p class="src" style="padding:0 var(--m) 48px">Parc : 31 décembre 2025, <a href="https://www.lejournaldesentreprises.com/breve/le-pipa-repasse-le-cap-des-8-000-emplois-2142510" rel="noopener">Le Journal des Entreprises</a>. Plaine : communauté de communes.</p>'
import sys
def vil(lien,n,s_):return f'/fr/vivre-ici/communes/{s_}/' if '--neuves' in sys.argv else lien(0,'commune')+'?c='+n
def villes(lien):return '<h2 class="tit">Vous venez travailler ici ?</h2>'+mos(t(0,'ciel-amberieu','Ambérieu-en-Bugey','La gare, l’hôpital, le marché du mercredi.',vil(lien,'Ambérieu-en-Bugey','amberieu-en-bugey'),'P',(6,1))+t(0,'meximieux-ville','Meximieux','Lyon à 32 minutes en train.',vil(lien,'Meximieux','meximieux'),'P',(6,1))+t(0,'lagnieu-parc','Lagnieu','Le marché du lundi.',vil(lien,'Lagnieu','lagnieu'),'',(6,1))+t(0,'cloitre2','Ambronay','L’abbaye au milieu du bourg.',vil(lien,'Ambronay','ambronay'),'',(6,1)),'min(38vw,480px)')
def accueil(lien):
  a=ACT[0]
  return film('parc','8 001 personnes travaillent ici.','188 entreprises sur un seul parc, au bord du Rhône.',True,'parc')\
  +f'<section class="fin"><h2>Le parc, entreprise par entreprise.</h2><p>Qui fabrique, qui expédie, et depuis quand.</p><a class="bt" href="{lien(0,"parc")}">Ouvrir la carte</a></section>'\
  +f'<section class="une"><a class="a" href="{lien(0,"actus")}">{img(a[3],"(max-width:900px) 100vw,58vw")}<div><h2>{a[1]}</h2><p>{a[2]}</p></div></a><div class="c">'+''.join(f'<a href="{lien(0,"actus")}"><h3>{b[1]}</h3><p>{b[2]}</p></a>' for b in ACT[1:4])+'</div></section>'\
  +P.noms(0,lien,list(P.F)[:7],'Ils sont ici, ou ils arrivent')+villes(lien)+P.ajouter(0)
def actus(lien):
  a=ACT[0]
  return haut(0,a[3],a[1],a[2])+f'<p class="src" style="padding:22px var(--m) 0">Source : <a href="{a[5]}" rel="noopener">{a[4]}</a></p><section class="act">'+''.join(f'<article><time>{d}</time><div><h2>{h}</h2><p>{p}</p><small>Source : <a href="{u}" rel="noopener" style="display:inline;padding:0;border:0;text-decoration:underline">{s}</a></small></div></article>' for d,h,p,ph,s,u in ACT[1:])+f'</section><section class="fin"><h2>Vous embauchez, vous ouvrez, vous agrandissez ?</h2><a class="bt" href="mailto:{W}?subject=Actualit%C3%A9%20Business">Nous le dire</a></section>'
def installer(lien):
  return haut(0,'mairie','S’installer ici.','Les terrains, les aides, les contacts.')+CHIF+'<section class="sec bleu deux"><div><h2>À qui parler ?</h2></div><div class="liste">'+''.join(f'<a href="{u}" rel="noopener"><h3>{x[0]}</h3><span style="color:var(--g)">{b}</span></a>' for x,b,u in P.E_['A'][1:]+P.E_['A'][:1])+'</div></section>'+villes(lien)+f'<section class="dep"><h2>Vos équipes viennent d’où ?</h2><a class="l" href="{lien(0,"venir")}?de=lyon"><b>Lyon</b><i>32 min</i><span>en train</span></a><a class="l" href="{lien(0,"venir")}?de=gva"><b>Genève</b><i>1 h 51</i><span>en train</span></a></section>'
def rencontres(lien):
  return haut(0,'escalier','Les rencontres','Entre entreprises, écoles et salariés du parc.')+f'<section class="fin"><h2>Qui aimeriez-vous rencontrer ?</h2><p>Un voisin de zone, un fournisseur, une école, un futur collègue. Dites-nous qui vous cherchez.</p><a class="bt" href="mailto:{W}?subject=Se%20rencontrer">Je veux en être</a></section>'\
  +mos(t(0,'archives2','L’abbaye d’Ambronay','Un cloître, une église, des tours.',lien(0,'ambronay'),'P',(6,1))+t(0,'porte','Pérouges','À 32 minutes de Lyon en train.',lien(0,'perouges'),'P',(6,1)))
