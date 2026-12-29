# -*- coding: utf-8 -*-
# Le parc industriel : carte vivante. Données : registre public (Insee, base Sirene, Licence Ouverte 2.0), relevé du 29 décembre 2026.
# parc.json : nom, famille, métier, taille (0 à 9), année d'ouverture, latitude, longitude, fiche. Fond de nuit : IGN.
import json,os
import portes as P
ICI=os.path.dirname(os.path.abspath(__file__))
E=json.load(open(ICI+'/parc.json',encoding='utf-8'))
CADRE=(584649.9656,5751391.1346,589826.3220,5759141.3669)
FAM=(('Fabriquer','#ffb648'),('Expédier','#6fd6ff'),('Vendre en gros','#ffffff'),('Recycler','#86e58b'),('Construire','#ff8a68'),('Concevoir','#d3a6ff'),('Servir','#a9bccb'))
TAI=('1 ou 2 salariés','3 à 5 salariés','6 à 9 salariés','10 à 19 salariés','20 à 49 salariés','50 à 99 salariés','100 à 199 salariés','200 à 249 salariés','250 à 499 salariés','500 à 999 salariés')
def page(lien):
  n=lambda f:sum(1 for e in E if e[1]==f)
  fil=''.join(f'<button type="button" aria-pressed="false" data-f="{k}"><i style="background:{c}"></i>{a}<b>{n(k)}</b></button>' for k,(a,c) in enumerate(FAM))
  ouv={}
  for j,e in enumerate(E):ouv.setdefault((e[1],e[0]),j)
  G={k:[(x,j) for (f,x),j in ouv.items() if f==k] for k in range(len(FAM))}
  noms=''.join(f'<p><span>{a}</span>'+' '.join(f'<button type="button" data-e="{j}">{x}{"," if n<len(G[k])-1 else ""}</button>' for n,(x,j) in enumerate(G[k]))+'</p>' for k,(a,_) in enumerate(FAM))
  D=dict(e=E,c=CADRE,k=[c for _,c in FAM],t=TAI)
  return f'''<section class="parc" id="carte"><div class="terrain" role="img" aria-label="Le parc industriel de la Plaine de l’Ain vu du ciel, avec un point par établissement"><div class="fond"><img src="/medias/parc-nuit-900.webp" srcset="/medias/parc-nuit-900.webp 900w,/medias/parc-nuit-1800.webp 1800w" sizes="(max-width:900px) 160vw,100vw" width="1800" height="2695" alt="" fetchpriority="high"></div><img class="net" alt="" hidden><canvas aria-hidden="true"></canvas><button class="ret" type="button" hidden>Revoir tout le parc</button></div>
<div class="poste"><div class="hautp"><h1>Qui est arrivé quand ?</h1><p class="cpt"><output>1985</output><span><b>0</b> établissements</span></p></div>
<div class="cmd"><label class="tps"><span>Remonter le temps</span><input type="range" min="1985" max="2026" value="2026" step="1"></label><div class="fam" role="group" aria-label="Filtrer par métier">{fil}</div><label class="qui"><span>Chercher une entreprise</span><input list="lp" type="search" placeholder="Barilla, Mapei, Persan" autocomplete="off"></label><datalist id="lp">{''.join(f'<option value="{x}">' for x in sorted({e[0] for e in E}))}</datalist><div class="car" aria-live="polite" hidden></div></div></div></section>
<section class="num tr"><div><b>8 001</b><span>salariés</span></div><div><b>188</b><span>entreprises</span></div><div><b>{n(0)}</b><span>usines et ateliers sur la carte</span></div></section>
<section class="mur"><h2>Ils travaillent ici.</h2>{noms}</section>
<p class="src" style="padding:26px var(--m) 60px">Carte : {len(E)} établissements du parc avec au moins un salarié. Métier, taille et année d’ouverture du site : Insee, base Sirene, relevé du 29 décembre 2026. Seules les entreprises encore là sont comptées. L’année est celle du registre : un déménagement ou un changement de société la remet à zéro. Position d’après l’adresse, à quelques dizaines de mètres près. 8 001 salariés et 188 entreprises au 31 décembre 2025 : <a href="https://www.lejournaldesentreprises.com/breve/le-pipa-repasse-le-cap-des-8-000-emplois-2142510" rel="noopener">Le Journal des Entreprises</a>. Vue du ciel : IGN. Page indépendante, sans lien avec le gestionnaire du parc.</p>'''+P.ajouter(0)+'<script>{const D='+json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';'+open(ICI+'/parc.js',encoding='utf-8').read()+'}</script>'
