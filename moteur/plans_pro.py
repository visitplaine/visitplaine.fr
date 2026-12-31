# La carte des lieux de séminaire autour d'Ambronay, depuis OpenStreetMap (ODbL, citée sur les pages).
# python3 moteur/plans_pro.py fichier_overpass.json  ->  medias/lieu-ambronay.svg et moteur/neuf/plans-pro.json
import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import plans as P
E=json.load(open(sys.argv[1]))['elements']
o=P.carte('pro',E,(45.9803,5.3530),8300,(),[((45.9537693,5.3422468),'g'),((45.9847239,5.3481490),'h'),((46.0067497,5.3619706),'a')],[((45.9537693,5.3422468),'Gare d’Ambérieu',22,8,'start'),((45.9847239,5.3481490),'Bô Hôtels',-24,8,'end'),((46.0067497,5.3619706),'Abbaye',-24,8,'end')])
os.replace('medias/balade-pro.svg','medias/lieu-ambronay.svg')
json.dump(o,open('moteur/neuf/plans-pro.json','w'),ensure_ascii=False);print(o['pts'],os.path.getsize('medias/lieu-ambronay.svg')//1000,'ko')
