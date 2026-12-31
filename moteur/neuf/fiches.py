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
