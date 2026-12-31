# Une page par lieu de séminaire : une adresse à lui, ses vrais chiffres, comment y venir, quoi faire autour.
import json,os
from urllib.parse import quote
CI=' class="ici"'
D=os.path.dirname(os.path.abspath(__file__))
F={
'abbaye-ambronay':dict(n='Abbaye d’Ambronay',h='Séminaire à l’abbaye d’Ambronay',c='Ambronay',cp='01500',rue='Place de l’Abbaye',
 titre='Séminaire à l’abbaye d’Ambronay : salles, chambres, prix',desc='Neuf salles de 6 à 136 personnes et 13 chambres dans une abbaye, à 9 minutes de la gare d’Ambérieu. Dès 300 € HT la journée.',
 p='On travaille dans l’abbaye, on marche dans le cloître, on dort à l’étage.',ph='cloitre',alt='Le cloître de l’abbaye d’Ambronay',tel='04 74 38 91 94',site='https://www.ambronay.org/location-et-seminaires/les-lieux',type='EventVenue',cap=136,
 dl=(('Réunir','6 à 136 personnes, neuf salles'),('Dormir','13 chambres, 25 personnes'),('Prix','Dès 300 € HT la journée')),
 t2='La journée tout compris',p2='Dès 13 personnes.',l2=('Un café et des viennoiseries en arrivant','Une salle avec écran, vidéoprojecteur et tableau','Le déjeuner, boissons comprises','Une pause sucrée l’après-midi'),
 n2='À table jusqu’à 20 personnes, en buffet ou en plateau au-delà.',
 ca='ambronay',pt='a',venir=(('Train','Gare d’Ambérieu, puis 9 min de voiture'),('Avion','41 min de voiture depuis l’aéroport de Lyon'),('Fauteuil','Accessible avec de l’aide')),
 ici=(('/fr/ambronay/','Une énigme dans l’abbaye','Deux heures, par équipes, dès 92 €'),('/fr/perouges/','Pérouges avec un guide','Dès 7 € par personne'))),
'bo-hotels-ambronay':dict(n='Bô Hôtels',h='Séminaire chez Bô Hôtels, à Ambronay',c='Ambronay',cp='01500',rue='2020 route d’Ambérieu',
 titre='Séminaire chez Bô Hôtels à Ambronay : salles et prix',desc='Deux salles, jusqu’à 60 personnes, et 69 chambres à 6 minutes de la gare d’Ambérieu. La grande salle est à 300 € la journée.',
 p='Tout le monde dort sur place, à six minutes de la gare.',ph=None,tel='04 28 87 05 10',site='https://www.bohotels.fr/seminaires/',type='Hotel',cap=60,
 dl=(('Réunir','60 personnes en conférence'),('Dormir','69 chambres, dès 89 €'),('Prix','150 € la demi-journée, 300 € la journée')),
 t2='Deux salles',p2='',l2=('La grande, 70 m² : 60 en conférence, 28 en classe, 24 en U','La petite, 29 m² : 15 en conférence, 8 en classe, 200 € la journée','Un écran tactile géant dans la grande'),
 n2='Piscine de mai à mi-octobre, salle de sport, bar, parking gratuit.',
 ca='ambronay',pt='h',venir=(('Train','Gare d’Ambérieu, puis 6 min de voiture'),('Avion','38 min de voiture depuis l’aéroport de Lyon'),('Fauteuil','Accessible seul')),
 ici=(('/fr/ambronay/','L’abbaye d’Ambronay','Le cloître se visite librement'),('/fr/perouges/','Pérouges avec un guide','Dès 7 € par personne'))),
'chateau-joyeux':dict(n='Château de Joyeux',h='Séminaire au château de Joyeux',c='Joyeux',cp='01800',rue='200 avenue du Château',
 titre='Séminaire au château de Joyeux, près de Pérouges',desc='Un château de 1900 dans son parc, au milieu des étangs. Jusqu’à 50 personnes à la journée, 20 couchages sur place, à 37 minutes de l’aéroport de Lyon.',
 p='Un château de 1900 dans son parc, au milieu des étangs de la Dombes.',ph=None,tel=None,site='https://www.chateaudejoyeux.net/copie-de-%C3%A9v%C3%A9nements',type='EventVenue',cap=50,
 dl=(('Réunir','50 personnes à la journée, 25 à table'),('Dormir','20 couchages au château, et 4 gîtes'),('Prix','Sur devis')),
 t2='Dans le château',p2='',l2=('Des pièces d’époque, équipées selon le besoin','Un chef ou un traiteur sur place','Jusqu’à 400 personnes dehors','Des ateliers : l’étang, les abeilles, les oiseaux'),
 n2='Les bénéfices paient la restauration du château.',
 ca='joyeux',pt='x',venir=(('Train','Gare de Meximieux, puis 19 min de voiture'),('Avion','37 min de voiture depuis l’aéroport de Lyon'),('Fauteuil','Non accessible')),
 ici=(('/fr/dombes/','Les étangs de la Dombes','Un millier, tout autour'),('/fr/perouges/','Pérouges avec un guide','Dès 7 € par personne'))),
'chateau-saint-sorlin':dict(n='Château de Saint-Sorlin',h='Séminaire au château de Saint-Sorlin',c='Saint-Sorlin-en-Bugey',cp='01150',rue='10 place de la Halle',
 titre='Séminaire au château de Saint-Sorlin : gîte de 77 lits',desc='Un gîte de 20 chambres dans le parc du château, une salle de 50 places et des salles de 25. Dès 1 990 € la nuit, à 14 minutes de la gare d’Ambérieu.',
 p='Vingt chambres dans le parc du château, au pied du Bugey.',ph=None,tel='04 74 35 08 68',site='https://chateausaintsorlin.com/location-de-salles-mariages-travail/',type='EventVenue',cap=50,
 dl=(('Réunir','50 personnes, ou des salles de 25'),('Dormir','20 chambres, 77 lits'),('Prix','1 990 à 2 150 € la nuit, le gîte entier')),
 t2='Salles et repas',p2='',l2=('La salle de 50 places, avec vidéoprojecteur : sur devis','Une salle de 25 : 200 € le week-end','Pension complète : 46 à 50 € par personne, dès 35 personnes'),
 n2='Le château est aussi un lycée. Le gîte ouvre donc le week-end et pendant les vacances de la zone A, sauf à Noël et début août. Adhésion : 50 € par groupe.',
 ca='sorlin',pt='x',venir=(('Train','Gare d’Ambérieu, puis 14 min de voiture'),('Avion','39 min de voiture depuis l’aéroport de Lyon'),('Fauteuil','Accessible, une chambre adaptée')),
 ici=(('/fr/bugey/','Les vignes du Bugey','Deux caves à Montagnieu, dégustation gratuite'),('/fr/perouges/','Pérouges avec un guide','Dès 7 € par personne'))),
'abbaye-saint-rambert':dict(n='Abbaye de Saint-Rambert',h='Séminaire à l’abbaye de Saint-Rambert',c='Saint-Rambert-en-Bugey',cp='01230',rue='53 route de Buges',
 titre='Séminaire à l’abbaye de Saint-Rambert : salles et prix',desc='Des salles de 72 à 147 € la journée et 28 chambres dans une abbaye du Bugey, à 22 minutes à pied de la gare. Groupes de 10 à 60 personnes.',
 p='Une maison d’accueil au calme, au-dessus de l’Albarine. On y vient à pied depuis la gare.',ph=None,tel='04 74 36 31 99',site='https://abbayesaintrambert.fr/seminaires-stages/',type='EventVenue',cap=60,
 dl=(('Réunir','Groupes de 10 à 60 personnes'),('Dormir','28 chambres, de 30 à 50 € la nuit'),('Prix','Salle de 72 à 147 € la journée')),
 t2='Salles et repas',p2='',l2=('Plusieurs salles, avec télévision ou vidéoprojecteur','Déjeuner à 17 €, dîner à 15 €','Pension complète dès 69 € par personne','Aux beaux jours, on travaille aussi dans le parc'),
 n2='L’abbaye appartient à des religieuses. Cotisation : 10 € par an.',
 ca='rambert',pt='x',venir=(('Train','Gare de Saint-Rambert, à 22 min à pied'),('Avion','52 min de voiture depuis l’aéroport de Lyon'),('Fauteuil','Accessible, deux chambres adaptées')),
 ici=(('/fr/albarine/','La vallée de l’Albarine','Une boucle facile de 3,5 km, à Chaley'),('/fr/ambronay/','L’abbaye d’Ambronay','Le cloître se visite librement'))),
'cite-de-perouges':dict(n='Salle de la cité',h='Se réunir dans la cité de Pérouges',c='Pérouges',cp='01800',rue='Cité de Pérouges',
 titre='Salle de réunion à Pérouges, dans la cité médiévale',desc='Une salle communale de 100 personnes dans la cité médiévale, à 350 € la journée. Une autre de 200 personnes à l’entrée. À 7 minutes de la gare de Meximieux.',
 p='Une salle de la commune, dans les murs du village médiéval.',ph='place',alt='La place du Tilleul, à Pérouges',tel='04 74 61 01 58',site='https://perouges.fr/location-de-salles/',type='EventVenue',cap=100,
 dl=(('Réunir','100 personnes'),('Dormir','Pas sur place'),('Prix','350 € la journée')),
 t2='Deux salles au choix',p2='',l2=('Dans la cité : 100 personnes, 40 € de chauffage en plus','La Caserne, à l’entrée : 200 personnes, 700 € la journée','À la Caserne, en option : cuisine 50 €, sono 50 €, chauffage ou climatisation 60 €'),
 n2='Tarifs à but lucratif. La mairie demande une convention, une assurance et une caution.',
 ca='perouges',pt='x',venir=(('Train','Gare de Meximieux, puis 7 min de voiture'),('Avion','32 min de voiture depuis l’aéroport de Lyon'),('Fauteuil','À demander à la mairie')),
 ici=(('/fr/perouges/','La cité avec un guide','Dès 7 € par personne'),('/fr/dombes/','Les étangs de la Dombes','Un millier, juste à côté')),src='Chiffres publiés par la mairie'),
'golf-de-la-sorelle':dict(n='Golf de la Sorelle',h='Séminaire au golf de la Sorelle',c='Villette-sur-Ain',cp='01320',rue='Domaine de Gravagneux',
 titre='Séminaire au golf de la Sorelle, près d’Ambérieu',desc='Une salle pour 19 personnes, 14 chambres dès 109 € et un golf de 18 trous à Villette-sur-Ain, à 19 minutes de la gare d’Ambérieu.',
 p='Une demeure du 15e siècle au milieu d’un golf, juste à côté de la Plaine de l’Ain.',ph=None,tel='04 74 35 47 27',site='https://www.golf-lasorelle.com/seminaires/',type='Hotel',cap=19,
 dl=(('Réunir','19 personnes, plus en privatisant'),('Dormir','14 chambres, dès 109 €'),('Prix','Salle sur devis')),
 t2='Sur place',p2='',l2=('Une salle à la lumière du jour, avec écran et vidéoprojecteur','Un restaurant, jusqu’à 100 couverts','Un golf de 18 trous','Une initiation pour ceux qui n’ont jamais joué'),
 n2='En 2026, l’hôtel ouvrait du 17 janvier au 19 décembre. Dates 2027 à demander.',
 ca='sorelle',pt='x',venir=(('Train','Gare d’Ambérieu, puis 19 min de voiture'),('Avion','45 min de voiture depuis l’aéroport de Lyon'),('Fauteuil','Accessible, une chambre adaptée')),
 ici=(('/fr/ambronay/','L’abbaye d’Ambronay','Le cloître se visite librement'),('/fr/perouges/','Pérouges avec un guide','Dès 7 € par personne'))),
}
def carte(m,k):
  # la carte m, avec le lieu k en doré ; Bô Hôtels n'apparaît que sur sa propre fiche
  P=json.load(open(D+'/plans-pro.json',encoding='utf-8'))[m];o=f'<div class="fcar"><img src="/medias/lieu-{m}.svg" width="2480" height="1040" loading="lazy" decoding="async" alt="Carte : {", ".join(n for _,_,n,_ in P["noms"])}"><svg viewBox="0 0 1240 520" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
  o+=''.join(f'<text x="{x:g}" y="{y:g}" text-anchor="{a}">{n}</text>' for x,y,n,a in P['noms'] if n!='Bô Hôtels' or k=='h')
  return o+''.join(f'<circle cx="{x:g}" cy="{y:g}" r="{14 if n==k else 9}"{CI if n==k else ""}/>' for x,y,n in P['pts'] if n!='h' or k=='h')+'</svg></div>'
def page(k,UT):
  f=F[k];dl=lambda X:'<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in X)+'</dl>';cr=carte(f['ca'],f['pt']);X=' target="_blank" rel="noopener"';bs=f'<a class="b" href="tel:{f["tel"].replace(" ","")}">Appeler {f["tel"]}</a><a class="plus" href="{f["site"]}"{X}>Son site</a>' if f['tel'] else f'<a class="b" href="{f["site"]}"{X}>Écrire au château, sur son site</a>'
  ph=UT.img(f['ph'],'(max-width:999px) 100vw,56vw',True,f['alt']) if f['ph'] else cr
  ld={'@context':'https://schema.org','@type':f['type'],'name':f['n'],**({'telephone':'+33 '+f['tel'][1:]} if f['tel'] else {}),'sameAs':f['site'],'address':{'@type':'PostalAddress','streetAddress':f['rue'],'postalCode':f['cp'],'addressLocality':f['c'],'addressCountry':'FR'}}
  if f['type']=='EventVenue':ld['maximumAttendeeCapacity']=f['cap']
  go='https://www.google.com/maps/search/?api=1&amp;query='+quote(f['n']+' '+f['c'])
  return UT.feuille('base','p-fiche')+f'''<div class="u fch"><section class="f1"><div class="im">{ph}</div><div class="tx"><h1>{f["h"]}</h1><p>{f["p"]}</p>{dl(f["dl"])}<div class="bs">{bs}</div></div></section>
<section class="f2"><div><h2>{f["t2"]}</h2>{f"<p>{f['p2']}</p>" if f["p2"] else ""}<ul>{"".join(f"<li>{x}</li>" for x in f["l2"])}</ul><p class="nt">{f["n2"]}</p></div><div><h2>Venir</h2>{dl(f["venir"])}<p class="nt"><a class="plus" href="{go}" target="_blank" rel="noopener">Ouvrir dans Maps</a></p></div></section>
{f'<section class="f3">{cr}</section>' if f["ph"] else ""}
<section class="f4"><h2>Entre deux réunions</h2><ul>{"".join(f'<li><a href="{u}"><b>{a}</b><span>{b}</span></a></li>' for u,a,b in f["ici"])}</ul><p class="nt"><a class="plus" href="/fr/business/seminaires/">Voir les sept lieux</a></p></section>
{UT.SRC("Nous n’avons pas encore essayé ce lieu. "+f.get("src","Chiffres publiés par le lieu et l’office de tourisme")+", relevés le 31 décembre 2026. Carte <a href='https://www.openstreetmap.org/copyright' target='_blank' rel='noopener'>© OpenStreetMap</a>.")}</div><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>'''
