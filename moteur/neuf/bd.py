# -*- coding: utf-8 -*-
# « Les belles dates » : le même agenda, posé sur Visiter, Vivre ici et Business. Mêmes données, même dessin ; seul l'onglet ouvert en premier change.
import json
from fab import im
import utile as UT
ICI=UT.ICI if hasattr(UT,'ICI') else __import__('os').path.dirname(__file__)
r=lambda f:open(ICI+'/bd/'+f,encoding='utf-8').read()
TX=(dict(h='Les belles dates',g='À ne pas manquer',w='Ce week-end',f='En famille',e='Entreprises',q='Choisir les dates',d='Du 22 au 29 juin 2027',n='Le Printemps de Pérouges',p='Rod Stewart, Vianney, Alice Cooper, Kool & The Gang. Huit soirs dans le parc d’un château.',v='Voir les # dates',a='Le parc du château, à Saint-Maurice-de-Rémens',js=dict(l='fr-FR',g=', gratuit',o='Rien d’annoncé pour l’instant.')),
 dict(h='Dates to save',g='Don’t miss',w='This weekend',f='With children',q='Choose the dates',d='22 to 29 June 2027',n='Le Printemps de Pérouges',p='Rod Stewart, Vianney, Alice Cooper, Kool & The Gang. Eight nights in the grounds of a château.',v='See all # dates',a='The château grounds in Saint-Maurice-de-Rémens',js=dict(l='en-GB',g=', free',o='Nothing announced yet.')),
 dict(h='精彩活动',g='不容错过',w='本周末',f='亲子活动',q='选择日期',d='2027 年 6 月 22 日至 29 日',n='Le Printemps de Pérouges',p='Rod Stewart、Vianney、Alice Cooper、Kool & The Gang。城堡公园里的八个音乐之夜。',v='查看全部 # 项活动',a='Saint-Maurice-de-Rémens 城堡公园',js=dict(l='zh-CN',g='，免费',o='暂无活动。')))
# rendez-vous des entreprises : relevés sur la page S'installer
PRO=(('2027-02-10','Forum d’orientation','Espace 1500, Ambérieu-en-Bugey'),('2027-03-30','Soirée métiers : maintenance, logistique','Parc industriel, 18 h 30'),('2027-04-01','Soirée métiers : menuiserie, logistique','Parc industriel, 18 h 30'),('2027-04-06','Soirée métiers : nucléaire','Parc industriel, 18 h 30'))
ONG=dict(visiter='gwf',vivre='wfg',business='egw')
def bloc(part,i=0,ident='agenda'):
  t=TX[i];ag=UT.TD.lien('/fr/agenda/',i);C=[]
  for e in UT.evs(i):
    C.append([e['fin'],e['debut'],e.get('js') or 0,e['id'],e['titre'],e['commune'],1 if e.get('gratuit') else 0,1 if e.get('enfants') else 0,e.get('une_phrase',''),e.get('v',0),1 if e['genre']=='Vie locale' else 0])
  D=dict(e=C,p=[[a,UT.TYP(b),UT.TYP(c)] for a,b,c in PRO] if not i else [],t=t['js'],a=ag,b='/fr/business/s-installer/#recruter')
  js=UT.ecrit('u-dates'+UT.SUF[i]+'.js','(()=>{const X='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n'+r('dates.js')+'})();')
  css=UT.ecrit('u-dates.css',r('dates.css'))
  B=''.join(f'<button data-o="{k}">{t[k]}</button>' for k in ONG[part])
  a,b=t['v'].split('#')
  return f'''<link rel="stylesheet" href="{css}"><section class="bd_" id="{ident}" data-p="{dict(visiter="v",vivre="h").get(part,"")}"><div class="bd_h"><h2>{t["h"]}</h2><div class="bd_o" role="group" aria-label="{t["q"]}">{B}</div></div>
<div class="bd_c"><a class="bd_u" data-fin="2027-06-29" href="{ag}?q=2027-06&amp;c=Saint-Maurice-de-R%C3%A9mens"><span class="bd_p">{im("remens-parc",t["a"],"(max-width:900px) 92vw,50vw",True)}</span><small>{t["d"]}</small><b lang="fr">{t["n"]}</b><span class="bd_q">{t["p"].replace("& ","&amp; ")}</span></a>
<div><div class="bd_l" aria-live="polite"></div><a class="bd_v" href="{ag}{dict(visiter="?p=v",vivre="?p=h").get(part,"")}"><span>{a}<span class="bd_n"></span>{b}</span></a></div></div></section><script src="{js}" defer></script>'''
