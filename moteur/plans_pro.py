# Les cartes des lieux de séminaire, depuis OpenStreetMap (ODbL, citée sur les pages).
# python3 moteur/plans_pro.py dossier_overpass  ->  medias/lieu-*.svg et moteur/neuf/plans-pro.json
import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import plans as P
P.W=1240 # large : le téléphone montre le milieu, l'ordinateur montre tout
GA,GM,GR=(45.9537693,5.3422468),(45.9017380,5.1931900),(45.9472,5.4388)
# nom de la carte : centre, hauteur en mètres, points (position, clé, nom, décalage, ancre)
C=dict(
 ambronay=((45.9803,5.3530),8300,[(GA,'g','Gare d’Ambérieu',22,8,'start'),((45.9847239,5.3481490),'h','Bô Hôtels',-24,8,'end'),((46.0067497,5.3619706),'a','Abbaye',-24,8,'end')]),
 joyeux=((45.9310,5.1470),10800,[(GM,'g','Gare de Meximieux',0,42,'middle'),((45.9034,5.1795),'p','Pérouges',-20,8,'end'),((45.96601,5.098904),'x','Château de Joyeux',26,8,'start')]),
 sorelle=((45.9766,5.3007),9400,[(GA,'g','Gare d’Ambérieu',-20,8,'end'),((45.999355,5.258942),'x','Golf de la Sorelle',26,8,'start')]),
 sorlin=((45.9180,5.3585),11400,[(GA,'g','Gare d’Ambérieu',22,8,'start'),((45.882623,5.374619),'x','Saint-Sorlin',26,8,'start')]),
 rambert=((45.9495,5.4370),1500,[(GR,'g','Gare',22,8,'start'),((45.95145,5.43505),'x','Abbaye',26,8,'start')]),
 perouges=((45.9060,5.1865),1300,[(GM,'g','Gare de Meximieux',-20,8,'end'),((45.9034,5.1795),'x','La cité',26,8,'start')]))
if __name__=='__main__':
  O={}
  for n,(c,h,L) in C.items():
    E=json.load(open(f'{sys.argv[1]}/{n}.json'))['elements'];O[n]=P.carte('pro',E,c,h,(),[(q,k) for q,k,*_ in L],[(q,t,a,b,an) for q,_,t,a,b,an in L]);os.replace('medias/balade-pro.svg',f'medias/lieu-{n}.svg');print(n,O[n]['pts'],os.path.getsize(f'medias/lieu-{n}.svg')//1000,'ko')
  json.dump(O,open('moteur/neuf/plans-pro.json','w'),ensure_ascii=False)
