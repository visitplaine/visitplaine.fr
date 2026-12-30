# relevé business du 30/12/2026 -> pro.json (aucun courriel, aucune personne)
import json,re,os,collections
I=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(os.path.dirname(I)))
D=json.load(open(R+'/../Visit Plaine - recherche/utilité - 2026-12-30/business.json'))
S='/private/tmp/claude-501/s/061901221153/scratchpad/moi/et53.json'
A,B=D['A_ou_s_installer'],D['B_s_installer'];fr=lambda n:f'{n:,}'.replace(',','\u00a0')
Z={z['nom']+z['commune']:z for z in A['zones']};PI=next(z for z in A['zones'] if 'PIPA' in z['nom']);CC='04 74 61 96 40';PP='04 74 61 53 78'
def o(n,g,s,px,i,c='Saint-Vulbas',t=PP,la=PI['lat'],lo=PI['lon'],a=None):return dict(n=n,g=g,c=c,s=s,px=px,i=i,t=t,la=la,lo=lo,**({'a':a} if a else {}))
O=[
o('Bureau de La Pampa','bureau','16 m²','216 € par mois',[['Pour qui','Une entreprise de moins de trois ans.'],['La première année','216 € par mois, charges comprises.'],['Loyer','56 € par mois la première année, 112 € la deuxième, 196 € la troisième. HT.'],['Charges','160 € par mois. Internet, réunions, secrétariat compris.'],['Caution','420 €.'],['Réponse','Environ une semaine, puis un comité sous vingt jours.']],t='04 74 40 30 30',a='270 allée des Lilas'),
o('Atelier de La Pampa','atelier','140 m²','371 € par mois',[['Pour qui','Une entreprise de moins de trois ans.'],['La première année','371 € par mois, charges comprises, hors énergie.'],['Loyer','261 € par mois la première année, 523 € la deuxième, 915 € la troisième. HT.'],['Charges','110 € par mois, plus l’électricité et le gaz.'],['Caution','1 960 €.']],t='04 74 40 30 30',a='270 allée des Lilas'),
o('Une place à LAB01','bureau','Bureaux partagés','20 € les 10 h',[['Services','Salle de réunion et adresse d’entreprise.'],['Ouvert','Mardi et jeudi de 9 h à 17 h, mercredi de 9 h à 20 h 30. À confirmer.'],['Où','Près de la gare.']],c='Ambérieu-en-Bugey',t=None,la=None,lo=None,a='48 rue Gustave Noblemaire'),
o('Une adresse au parc','bureau','Sans local','60 € par mois',[['Quoi','Domicilier son entreprise.'],['Engagement','Trois mois.']]),
o('Patagonia, bureau','bureau','55 m²','750 € par mois',[['Loyer','9 000 € par an, HT.'],['Charges','2 200 € par an.']]),
o('Bureaux de 97 m²','bureau','97 m²','1 083 € par mois',[['Loyer','13 000 € par an, HT.'],['Charges','1 800 € par an, et 600 € de taxe foncière.']]),
o('Bureau de 110 m²','bureau','110 m²','1 500 € par mois',[['Loyer','18 000 € par an, HT.'],['Charges','4 400 € par an.']]),
o('Patagonia, atelier','atelier','176 m²','1 175 € par mois',[['Espace','140 m² d’atelier, 36 m² de mezzanine. Deux cellules.'],['Loyer','14 100 € par an, HT.'],['Charges','1 680 € par an.']]),
o('Katanga','atelier','183 m²','200 000 €',[['Quoi','Dix cellules, à vendre. HT.']]),
o('Annapurna','atelier','280 à 330 m²','88 € le m² par an',[['Quoi','Huit cellules, à louer ou à vendre.'],['Achat','1 250 € le m², HT.']]),
o('Les Érables','atelier','297 m²','400 000 €',[['Quoi','À vendre. HT.']]),
o('Les Combières, n° 8','atelier','392 m²','3 392 € par mois',[['Espace','392 m², et 200 m² sous auvent.'],['Loyer','40 700 € par an, HT.'],['Charges','5 800 € par an.']]),
o('Les Combières, n° 1','atelier','400 m²','2 833 € par mois',[['Loyer','34 000 € par an, HT.'],['Charges','7 500 € par an.']]),
o('Totem, au camp des Fromentaux','atelier','460 m²','71 000 € par an',[['Espace','Bureaux et ateliers, en un ou plusieurs lots. 272 m² partagés en plus.'],['Voisin','Transpolis et ses pistes d’essai.'],['Annonce','Juin 2025, à confirmer.']],c='Saint-Maurice-de-Rémens',t=CC,la=next(z for z in A['zones'] if 'Fromentaux' in z['nom'])['lat'],lo=next(z for z in A['zones'] if 'Fromentaux' in z['nom'])['lon']),
o('Bâtiment, allée des Chênes','atelier','905 m²','1 575 000 €',[['Quoi','À vendre, sur 5 000 m² de terrain. HT.']],a='715 allée des Chênes'),
o('Locaux d’activités','entrepot','1 006 à 3 383 m²','75 € le m² par an',[['Surfaces','1 006, 1 841, 2 274 ou 3 383 m².'],['Charges','En plus.']]),
o('Entrepôt','entrepot','25 110 m²','63 € le m² par an',[['Charges','En plus.']]),
o('Usine à construire','entrepot','44 000 m²','Sur demande',[['Quoi','Livrable en moins d’un an, selon l’annonce. Se divise en deux.']]),
o('Terrain au parc industriel','terrain','Dès 2 500 m²','Sur demande',[['Taille','Jusqu’à 20 hectares.'],['Prêt à bâtir','Fouilles faites, hors zone inondable, réseaux à l’entrée.'],['Accès','Autoroute A42 à moins de 10 minutes.']])]
nz=0
for z in A['zones']:
  for l in z.get('lots') or []:
    nz+=1;i=[['Prix de départ',f'{l["prix_plancher_ht_m2"]} € le m², HT. Soit {fr(l["surface_m2"]*l["prix_plancher_ht_m2"])} €.'],['Pour quoi',l['vocation'][0].upper()+l['vocation'][1:]+'.'],['Hauteur',f'{l["hauteur_max_m"]} m au plus.']]
    if l.get('divisible'):i.append(['En morceaux','Oui, '+l['divisible']+'.'])
    if z.get('acces_publie'):i.append(['Accès',z['acces_publie'].replace('PIPA','parc industriel')+'.'])
    i.append(['Où ça en est','Les candidatures ont fermé le 5 août 2026. Demandez ce qui reste.']);O.append(o(z['nom'].replace("'",'’'),'terrain',fr(l['surface_m2'])+' m²',f'{l["prix_plancher_ht_m2"]} € le m²',i,c=z['commune'],t=CC,la=z['lat'],lo=z['lon']))
for z in A['zones']:
  if z is PI or z.get('lots'):continue
  i=[]
  g,s=z.get('gare') or z.get('gare_proche'),z.get('sortie') or z.get('sortie_proche')
  for v in z.values():
    if isinstance(v,dict) and v.get('km_vol_oiseau') is not None:i.append(['Autoroute' if 'A42' in v['nom'] else 'Gare',f'{v["nom"]}, {str(v["km_vol_oiseau"]).replace(".",",")} km à vol d’oiseau.'])
  if z.get('surface_dessinee_ha'):i.append(['Taille',f'Environ {round(z["surface_dessinee_ha"])} hectares.'])
  O.append(o(z['nom'][0].upper()+z['nom'][1:],'zone','Zone d’activité','',i,c=z['commune'],t=CC,la=z['lat'],lo=z['lon']))
C={x['commune'].replace("'",'’'):[x['taxe_fonciere_batie_commune_2026'],1 if x['aide_finalite_regionale'] else 0,[r for r in x['risques']]] for x in B['communes']}
# ---- séminaires : ce que les lieux annoncent, jamais un hôtel, un bar ou un restaurant avant accord
def s(n,c,g,cap,px,i,t=None,ph=None,u=None):return {k:v for k,v in dict(n=n,c=c,g='',gs=g.split(),s=cap,px=px,i=i,t=t,ph=ph,u=u).items() if v is not None}
SE=[s('Abbaye d’Ambronay','Ambronay','dormir grand moyen petit','6 à 136 personnes','Sur devis',[['Salles','Neuf, dans l’abbaye.'],['Dormir','13 chambres, 25 personnes.'],['Entre deux réunions','Le cloître, l’église, et une énigme à résoudre à plusieurs.']],'04 74 38 74 00','cloitre','/fr/ambronay/'),
s('Abbaye de Saint-Rambert','Saint-Rambert-en-Bugey','dormir moyen petit','40 personnes','30 à 50 € la nuit',[['Salles','Deux salles de 20.'],['Dormir','28 chambres.'],['Manger','Pension complète, 69 €.']],'04 74 36 31 99','rambert'),
s('Château de Saint-Sorlin','Saint-Sorlin-en-Bugey','dormir petit','25 personnes','1 990 € la nuit, tout le château',[['Dormir','69 à 77 lits.'],['Quand','Surtout le week-end et les vacances.'],['Manger','21 à 25 € le repas.']]),
s('Château de Joyeux','Joyeux','petit','25 à table, 50 debout','Sur devis',[['Dehors','Jusqu’à 400 personnes.'],['Fauteuil','Non.']]),
s('Centre international de rencontres','Saint-Vulbas','grand moyen','Jusqu’à 880 personnes','Sur devis',[['Salles','Une grande de 750 m², et quatre de 40 à 60 personnes.'],['Équipement','Son, wifi, climatisation.']],'04 74 46 22 70','ciel-vulbas'),
s('Salles du parc industriel','Saint-Vulbas','petit moyen','20 à 60 personnes','100 € HT la demi-journée',[['Journée','150 € HT.'],['Équipement','Écran, wifi, coin cuisine, terrasse.'],['Fauteuil','Oui.'],['Venir','La gare de Meximieux est à 10 minutes.']],PP,'ciel-parc'),
s('Centre Innovance','Villieu-Loyes-Mollon','grand','Jusqu’à 1 200 personnes','2 242 € HT la journée',[['Scène','126 m², son et lumière, loges.'],['La grande salle seule','1 906 € HT.'],['La petite salle','336 € HT.']]),
s('Auditorium de Villieu','Villieu-Loyes-Mollon','grand','138 fauteuils','916 € HT la journée',[['Écran','35 m².'],['Salle de réunion','235 € HT.']]),
s('Salle polyvalente de Villieu','Villieu-Loyes-Mollon','grand moyen','120 personnes','1 010 € HT la journée',[['Équipement','200 m² et une cuisine.']]),
s('La Caserne','Pérouges','grand moyen','200 personnes','700 € la journée',[['Deux jours','1 000 €.'],['En option','Cuisine, son, climatisation.']]),
s('Salle de la cité','Pérouges','moyen','100 personnes','350 € la journée',[['Où','Dans la cité médiévale.'],['Chauffage','40 €.']],None,'place','/fr/perouges/'),
s('Le Refuge de Rapan','Pérouges','moyen','55 personnes','300 € la journée',[['Chauffage','40 €.']]),
s('Espace Vaugelas','Meximieux','grand','624 places assises','Sur devis',[['Scène','120 m², équipée.'],['Venir','À cinq minutes à pied de la gare.']],'04 74 46 08 80','meximieux-ville'),
s('Grande salle de Lagnieu','Lagnieu','grand','660 personnes','Sur devis',[['Salle','700 m², scène de 120 m².'],['Équipement','Micros, lumières, loges.']]),
s('Salle de réunion de LAB01','Ambérieu-en-Bugey','petit','En ville','Sur devis',[['Où','48 rue Gustave Noblemaire, près de la gare.']]),
s('Espace 1500','Ambérieu-en-Bugey','grand','Deux salles','Sur devis',[],'04 74 34 52 73')]
# ---- entreprises de 10 salariés et plus, hors du parc : registre Sirene, sans commerce de détail ni restauration
NA={'08':'Carrière','10.1':'Viande','10.5':'Lait et fromage','13':'Textile','14':'Vêtements','16':'Bois, palettes','18':'Imprimerie','20.3':'Peintures','20.4':'Cosmétiques','20':'Chimie','21':'Pharmacie','22':'Plastique','23.1':'Verre','23.6':'Béton','23.7':'Pierre','23':'Matériaux','24':'Métal','25.1':'Charpente métallique','25.5':'Métallerie','25.6':'Mécanique, traitement des métaux','25.7':'Outillage','25':'Métal','26':'Électronique','27':'Matériel électrique','28.2':'Ventilation, machines','28':'Machines','29':'Pièces automobiles','30':'Transport, construction','31':'Meubles','32':'Fabrication','33':'Réparation, installation','35':'Énergie','36':'Eau','37':'Assainissement','38':'Déchets, recyclage','39':'Dépollution','41':'Construction','42':'Travaux publics','43.1':'Terrassement','43.21':'Électricité','43.22':'Plomberie, chauffage','43.3':'Finitions du bâtiment','43.9':'Toiture, maçonnerie','43':'Bâtiment','45':'Automobile, camions','46':'Vente aux professionnels','49.1':'Train','49.2':'Fret ferroviaire','49.3':'Autocars','49.4':'Transport routier','52':'Logistique','62':'Informatique','71':'Ingénierie, contrôle','72':'Recherche','77':'Location de matériel','81':'Espaces verts, nettoyage','82.92':'Conditionnement'}
GR={**{k:'faire' for k in map(str,range(10,34))},'08':'faire','41':'batir','42':'batir','43':'batir','45':'vendre','46':'vendre','49':'rouler','52':'rouler',**{k:'eau' for k in('35','36','37','38','39')},'62':'penser','71':'penser','72':'penser','77':'vendre','81.30':'batir','82.92':'faire'}
NM={'ROSET SAS':'Ligne Roset','VERALLIA FRANCE (SGE)':'Verallia',"REGIE DEPART DES TRANSPORTS DE L'AIN (RDTA)":'Régie des transports de l’Ain','SOCIETE DES FILIERES BALLOFFET':'Filières Balloffet','SOC EXPLOIT ETABLISSEMENTS BALLIVY':'Ballivy','INTERNATIONAL COATING PRODUCTS PAR ABREVIATION ICP':'International Coating Products',"SOCIETE NATIONALE D'ACTIFS DE TRANSITION":'Actifs de transition, fret','SOCIETE FRANCAISE DE GRENAILLAGE DE PRECONTRAINTE - SFGP':'SFGP','AGRI-SERVICES-ENVIRONNEMENT':'Agri-Services-Environnement','SOC GERANCE DISTRIBUTIONS EAU (SOGEDO)':'Sogedo','LES ATELIERS SOLIDAIRES DU BUGEY (ASB) (ASB)':'Ateliers solidaires du Bugey',"MONTAGE D'EQUIPEMENTS AERAULIQUES PAR ABREVIATION M.E.A.":'MEA, équipements aérauliques','APTER -APPLICATIONS TERTIAIRE':'Apter','AIR REGULATION SYSTEM A.R.S. (ARS)':'Air Regulation System','SOCIETE DU VEHICULE INDUSTRIEL (SVI)':'SVI, véhicules industriels','XELLENT SAS (CONTITRADE FRANCE)':'Contitrade','BMRA (POINT P AUVERGNE-RHONE-ALPES)':'Point P','ETABLISSEMENTS J  ROSTAING':'Rostaing','FAURE PLAINE DE L\'AIN (GUDERZO)':'Faure, autocars Guderzo','ZIEHL-ABEGG FRANCE (FMV)':'Ziehl-Abegg','ETUDE LOGICIELS CONSEILS INFORMAT (ELCI)':'ELCI','ANJOS INJECTION PLASTIQUE (A.I.P.)':'Anjos Injection Plastique','ETS JACQUET ET FILS (AIN RECYCLAGE AUTOMOBILE A.R.A.)':'Jacquet, recyclage automobile','BERNARD AGRICULTURE (ETABLISSEMENTS PIERRE BERNARD) (B.A.)':'Bernard Agriculture','TRAVAUX SPECIAUX ET MICROPIEUX (TSM)':'TSM, micropieux','COMPTOIR GENERAL FERS ET QUINCAILLERIE (CGFQ)':'Comptoir des fers','G M EMBALLAGES':'GM Emballages','A G P':'AGP','S I D E R':'Sider','M V I (MVI)':'MVI','R.S. PLASTIQUE (RS PLASTIQUE)':'RS Plastique'}
SIG={'CSF','SNCF','ICP','PCH','LDV','AIA','TP','EDF','SVI','ISEA','ACMET','SAMSE','SMD','BCM','HA','AFI','CLAAS','FEDEX'}
def nom(n):
  if n in NM:return NM[n]
  n=re.sub(r'\s*\([^)]*\)','',n).strip();n=re.sub(r"^(SOCIETE NOUVELLE|SOCIETE|SARL|SAS|SA|ETS|ETABLISSEMENTS|ENTREPRISE) (?=\S{3})",'',n);n=re.sub(r' (SAS|SARL|SA|FRANCE|FR)$','',n)
  p=lambda w:w if w in SIG or re.search(r'\d|\.',w) or(len(w)<=3 and not re.search('[AEIOUY]',w)) else w.lower() if w in('ET','DE','DU','DES','LA','LE') else w[0]+w[1:].lower()
  x=' '.join(re.sub(r"[A-ZÀ-Ü0-9.]+",lambda m:p(m[0]),w) if '.' not in w else w for w in n.split());x=x.replace("L'","L’").replace("'",'’');return x[0].upper()+x[1:]
EF={'11':'10 à 19','12':'20 à 49','21':'50 à 99','22':'100 à 199','31':'200 à 249','32':'250 à 499','41':'500 à 999','42':'1 000 et plus'}
def cherche(t,k):
  for j in(5,4,2):
    if k[:j] in t:return t[k[:j]]
def adr(a):
  a=re.sub(r'\s*\d{5} .*$','',a);a=re.sub(r"[A-ZÀ-Ü']+",lambda m:m[0] if m[0] in('ZA','ZI','ZAC','RD','RN') else m[0].lower() if m[0] in('RUE','ROUTE','AVENUE','CHEMIN','ALLEE','PLACE','DE','DU','DES','LA','LE','LES','ET','EN','IMPASSE','LIEU','DIT','LIEUDIT','RTE') else m[0][0]+m[0][1:].lower(),a);return a.replace("'",'’').strip()
AC={'Citroen':'Citroën','Juyeres':'Juyères','Moulin A Papier':'Moulin à papier','Chateau':'Château','Freres':'Frères','Leon':'Léon','Andre':'André','Vepres':'Vêpres','Liberation':'Libération','Geneve':'Genève','Vercheres':'Verchères','Verchers':'Verchères','Trefilerie':'Tréfilerie','Lechere':'Léchère','Montee':'montée','montee':'montée','Boeuf':'Bœuf','Depot':'Dépôt','Panisettte':'Panisette','Mecanique':'Mécanique','Metallerie':'Métallerie','Securite':'Sécurité','Electricite':'Électricité','Reseau':'Réseau','Metalliques':'Métalliques','Cosmetique':'Cosmétique','Cotiere':'Côtière','Sechoir':'Séchoir','Amberieu':'Ambérieu','Generale':'Générale','Precision':'Précision','Metal':'Métal','Rhone':'Rhône','Regiorail':'Régiorail','Pises':'Pisés','L’industrie':'l’Industrie','L’artisanat':'l’Artisanat','L’europe':'l’Europe','Paul':'Paul','rte':'route','Rte':'route','General':'Général','Acmet':'Acmet','FEDEX':'FedEx','Brior’D’Ures':'Brior’d’ures','CLAAS':'Claas','SAMSE':'Samse','Charpente':'Charpente','Vaux Fevroux':'Vaux-Févroux'}
def acc(x):
  for a,b in AC.items():x=re.sub(r'(?<![\w’])'+a+r'(?!\w)',b,x)
  return x
def rue(a):
  a=acc(a);m=re.search(r'(\d+ (?:[A-B] )?)?(rue|avenue|route|chemin|impasse|montée|place) .*$',a);a=(m[0] if m else re.sub(r'^(ZA|ZI|ZAC|Z\.A\.?|Z I|Ld|lieu dit|lieu-dit|Zone Industrielle|Zone Artisanale)\s+','',a));a=re.sub(r'\s+',' ',a).strip(' -').replace(' N 75','').replace('Rosset','Rosset');a={'75 route':'Route nationale 75','Du Moulin à papier':'Le Moulin à papier','De Juyères':'Zone de Juyères'}.get(a,a);return a[0].upper()+a[1:]
EN={}
for x in json.load(open(S)):
  if x['com'] in('Saint-Vulbas','Blyes','Sainte-Julie') or x['nj']=='1000' or 'PROT' in x['adr'] or not x['la'] or re.search('NOTAIRE|SELARL|SCM |FONCIER|JUENET|BLANDON|GARAGE|PIMASTINE|SCI ',x['n']):continue
  g=cherche(GR,x['naf']);m=cherche(NA,x['naf'])
  if x['naf'][:2]=='81' and x['naf']!='81.30Z' or not g or not m:continue
  n=acc(nom(x['n']));m={'SNCF RESEAU':'Voies ferrées'}.get(x['n'],m);k=(n,x['com'])
  if k in EN and int(EN[k]['e'])>=int(x['eff']):continue
  EN[k]=dict(n=n,c=x['com'].replace("'",'’'),g=g,m=m,e=x['eff'],s=EF.get(x['eff'],'')+' salariés',a=rue(adr(x['adr'])),la=round(float(x['la']),5),lo=round(float(x['lo']),5))
EN=sorted(EN.values(),key=lambda x:(-int(x['e']),x['n']));PR={'Ligne Roset':'ligne-roset','Verallia':'verallia','Transpolis':'transpolis'}
for x in EN:
  x.pop('e');x['i']=[['Métier',x['m']+'.'],['Taille',x['s']+'.']]
  if x['n'] in PR and x['c'] in('Briord','Lagnieu','Saint-Maurice-de-Rémens'):x['u']='/fr/entreprises/'+PR[x['n']]+'/'
json.dump(dict(offres=O,communes=C,salles=SE,boites=EN),open(I+'/pro.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(O),nz,len(SE),len(EN),collections.Counter(x['g'] for x in EN));print(' ; '.join(x['n']+' ['+x['m']+', '+x['a']+']' for x in EN))
