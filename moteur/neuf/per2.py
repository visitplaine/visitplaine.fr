# -*- coding: utf-8 -*-
# Pérouges, racontée comme à un ami : des photos de tailles différentes, une chose dite à la fois, puis tout l'utile.
import re
import utile as UT
from fab import im
X=dict(
 a=('Elle est là-haut, derrière les arbres. Avant de monter, faites le tour du lac de l’Aubépin. Quand il fait beau, on dirait l’Angleterre.','There it is, up behind the trees. Before you climb, walk round Lake Aubépin. On a fine day it could be England.','它就在树林后面的山上。上山之前，先绕 Aubépin 小湖走一圈。天气好的时候，宛如英格兰。'),
 a2=('Le lac est à Meximieux, au pied de la cité, et on en fait le tour en vingt minutes.','In Meximieux, at the foot of the town. Twenty minutes to walk round it.','位于古城山脚下的 Meximieux，绕湖一圈约二十分钟。'),
 al=('Train, parking, prix','Train, parking, prices','火车、停车与价格'),
 b=('En 1468, on a attaqué la ville et elle a tenu. Sur la porte d’En-Bas, une inscription se moque encore des assaillants : ils n’auraient emporté que les portes, avec les gonds.','In 1468 the town was attacked, and it held. An inscription on the lower gate still mocks the attackers, who are said to have left with nothing but the doors and their hinges.','1468 年，敌军来攻，古城守住了。下城门上的铭文至今还在嘲笑进攻者：据说他们只带走了门板和铰链。'),
 c=('Le sol est en galets partout : mettez des chaussures plates, et prenez un porte-bébé plutôt que la poussette.','The ground is cobbled everywhere, so wear flat shoes and bring a baby carrier rather than a pushchair.','地面全是鹅卵石。请穿平底鞋；带婴儿最好用背带，不要推婴儿车。'),
 d=('Le tilleul a été planté juste après la Révolution, au milieu de la place.','The lime tree was planted just after the French Revolution, in the middle of the square.','这棵椴树在法国大革命之后不久种下，就在广场中央。'),
 d2=('De là, prenez n’importe quelle ruelle et, rue des Rondes, cherchez les crochets de pierre des maisons de tisserands.','From there, take any lane. In Rue des Rondes, look for the stone hooks on the weavers’ houses.','从这里随意走进一条小巷。在 Rue des Rondes，找一找织工房屋上的石钩。'),
 e=('En 1911, il restait 82 habitants et les maisons s’écroulaient. Un comité s’est créé à Lyon pour leur trouver des acheteurs. La restauration a duré des décennies.','By 1911 there were 82 people left and the houses were falling down. A committee was set up in Lyon to find buyers. Restoration went on for decades.','1911 年，这里只剩 82 位居民，房屋接连倒塌。里昂成立了委员会，为老屋寻找买主。修复持续了几十年。'),
 noel=('À Noël','At Christmas','圣诞时节'),
 g=('La galette se fait ici depuis 1912, avec une pâte levée, du beurre, du sucre et un peu de citron. Prenez des espèces : il n’y a pas de distributeur dans la cité.','The galette has been made here since 1912, with raised dough, butter, sugar and a little lemon. Bring some cash: there is no cash machine in the old town.','当地从 1912 年起制作糖饼：发酵面团、黄油、糖，加一点柠檬。请带些现金：古城内没有取款机。'),
 h=('En avril, la glycine fleurit rue de la Halle.','In April, the wisteria flowers in Rue de la Halle.','四月，Rue de la Halle 的紫藤盛开。'),
 s=('Le dernier train pour Lyon part en général à 20 h 16. Le mieux, c’est de rester dormir.','The last train to Lyon usually leaves at 20:16. Best of all, stay the night.','开往里昂的末班火车通常在 20:16 发车。最好住上一晚。'),
 sl=('Rester une nuit','Stay the night','住上一晚'),soir=('La rue du Prince','Rue du Prince','Rue du Prince'),
 u=('Avant de venir','Before you come','出发之前'),pr=('Le programme d’un après-midi','An afternoon, hour by hour','半日行程'),gp=('Le plan','The map','地图'),
 f=('On a tourné ici <i lang="fr">Les Trois Mousquetaires</i>, en 1932 puis en 1961, <i lang="fr">Monsieur Vincent</i> en 1947 et <i lang="en">The Hour of the Pig</i> en 1993.','<i lang="fr">Les Trois Mousquetaires</i> was filmed here, in 1932 and again in 1961, then <i lang="fr">Monsieur Vincent</i> in 1947 and <i>The Hour of the Pig</i> in 1993.','这里拍过 1932 年和 1961 年的 <i lang="fr">Les Trois Mousquetaires</i>、1947 年的 <i lang="fr">Monsieur Vincent</i>，以及 1993 年的 <i lang="en">The Hour of the Pig</i>。'),
 hi=('L’histoire de la cité, avec les sources','The history of the town, with sources','古城历史与资料来源'),
 au=('Une visite audio, gratuite, suit la ronde des rues.','A free audio tour follows the lanes.','有一条环绕小巷的语音导览，免费。'),al2=('Écouter','Listen','收听'))
ALT=dict(aub=('Pérouges sur sa colline, vue des champs','Pérouges on its hill, seen from the fields','从田野望山丘上的佩鲁日'),porte=('La porte d’En-Bas','The lower gate','下城门'),lierre=('Une rue de Pérouges, une façade couverte de lierre','A street in Pérouges, an ivy-covered front','佩鲁日街道，爬满常春藤的墙面'),til=('Le tilleul, sur la place','The lime tree on the square','广场上的椴树'),det=('Au détour d’une rue','Round a corner','街巷转角'),noel=('Une ruelle à Noël','A lane at Christmas','圣诞时节的小巷'),gal=('La galette de Pérouges','The Pérouges galette','佩鲁日糖饼'),gly=('La rue de la Halle et sa glycine','Rue de la Halle and its wisteria','Rue de la Halle 与紫藤'),soir=('La rue du Prince, à Pérouges','Rue du Prince, Pérouges','佩鲁日的 Rue du Prince'))
CSS='''main{overflow-x:clip}.pe{font-size:17px}.pe img{height:auto;width:100%;display:block;background:#e9e2d6}.pe figure{margin:0;overflow:hidden}.pe figcaption{font-size:15px;color:#6f675c;margin-top:9px}
.pe .q{font:400 27px/1.24 Philosopher,Georgia,serif;letter-spacing:-.005em;text-wrap:pretty;margin:0;color:#28231d}.pe small{display:block;font-size:16px;line-height:1.45;color:#665f55;margin-top:18px;max-width:22em}.pe .fl{display:inline-flex;align-items:center;min-height:48px;margin-top:12px;font-size:18px;font-weight:500;color:inherit;text-decoration:underline;text-decoration-color:#c9a769;text-decoration-thickness:2px;text-underline-offset:7px}.pe .fl:hover{text-decoration-color:currentColor}
.pe section{padding:0;margin:0}.pe h2{font:400 44px/1 Philosopher,Georgia,serif;letter-spacing:-.02em;margin:0}
.s1 img{max-height:52svh;object-fit:cover;object-position:16% 0}.pe h1{font:400 clamp(74px,21.5vw,170px)/.9 Philosopher,Georgia,serif;letter-spacing:-.035em;margin:24px 0 20px -.04em}.s1>div{padding:0 20px}
.pe .s2{padding-top:104px}.s2 .q{padding:26px 40px 0 20px}
.pe .s3{padding:120px 0 0 20px}.s3 .q{padding-right:48px;margin-bottom:34px}.s3 figure{margin-left:16vw}
.pe .s4{padding-top:104px}.s4>div{padding:28px 20px 0}.pe .s4 .q+.q{margin:34px 0 0 18vw}
.pe .s5{padding:126px 20px 0;display:grid;grid-template-columns:repeat(12,1fr)}.s5 .p1{grid-column:1/9}.s5 .p2{grid-column:6/13;margin-top:-64px;border:solid #fbf9f5;border-width:12px 0 0 12px}.s5 .q{grid-column:1/-1;margin-top:34px;padding-right:16px}
.pe .s6{margin-top:120px;background:#25150c}.pe .s6 .q{color:#fff7ea;padding:30px 30px 60px 20px}
.pe .s6b{padding:110px 0 0}.s6b figure{margin-right:16vw}.s6b .q{padding:22px 20px 0}
.pe .s7{padding-top:110px}.s7>div{padding:24px 26px 0 20px}.s7 figcaption{padding-left:20px}
.pe .s8{padding:130px 20px 0;scroll-margin-top:0}.s8 dl{margin:26px 0 0}.s8 dl div{padding:14px 0;border-top:1px solid #e2dacd}.s8 dt{font-weight:600;font-size:17px}.s8 dd{margin:3px 0 0;color:#554e45;line-height:1.45;max-width:34em}.s8 .ln,.s9 .ln{display:flex;flex-wrap:wrap;gap:0 32px;margin-top:10px}
.pe .s9{padding:120px 20px 0}.s9 .q i{font-style:italic}.s9 details{margin-top:56px}.s9 summary{cursor:pointer;list-style:none}.s9 summary::-webkit-details-marker{display:none}.pe .recits{display:block;margin-top:16px}.pe .recits article{display:block;background:none!important;margin:0!important;border-radius:0!important;border-top:1px solid #e2dacd;padding:22px 0}.pe .recits article>div{padding:0!important}.pe .recits .an{font:400 40px/1 Philosopher,Georgia,serif;color:#28231d;margin:0;letter-spacing:-.02em}.pe .recits h3{font:400 25px/1.15 Philosopher,Georgia,serif;margin:12px 0 6px}.pe .recits p{margin-top:0;max-width:36em;font-size:17px}
body.in{background:#fbf9f5!important}
@media(prefers-reduced-motion:no-preference){@supports(animation-timeline:view()){.pe figure img{animation:pose linear both;animation-timeline:view();animation-range:entry 0% cover 55%}@keyframes pose{from{transform:scale(1.06)}to{transform:none}}.s1 img{animation:none!important}}}
@media(min-width:900px){.pe .q{font-size:clamp(28px,2.5vw,42px);line-height:1.2}
.s1{display:grid;grid-template-columns:54vw 1fr;align-items:end}.s1 img{height:min(100svh,1100px);max-height:none;object-position:12% 50%}.s1>div{padding:0 4vw 9vh}.pe h1{font-size:clamp(100px,9.9vw,200px);margin:0 0 5vh -.04em}
.pe .s2{padding:180px 0 0;display:grid;grid-template-columns:66vw 1fr;gap:4vw;align-items:end}.pe .s2 .q{padding:0 4vw 0 0;font-size:clamp(23px,2vw,34px)}
.pe .s3{padding:200px 0 0 8vw;display:grid;grid-template-columns:32vw 38vw;gap:12vw;align-items:start}.s3 .q{padding:18vh 0 0;margin:0}.s3 figure{margin:0}
.pe .s4{padding:190px 0 0;display:grid;grid-template-columns:48vw 1fr;gap:6vw}.s4>div{padding:0 7vw 0 0;display:flex;flex-direction:column;justify-content:space-between}.pe .s4 .q+.q{margin:0 0 4vh 5vw}
.pe .s5{padding:210px 8vw 0;gap:0}.s5 .p1{grid-column:1/5}.s5 .p2{grid-column:5/9;margin:16vh 0 0 1.4vw;border:0}.pe .s5 .q{grid-column:9/13;margin:0 0 0 3vw;padding:0;font-size:clamp(23px,2vw,34px);align-self:end}
.pe .s6{margin-top:210px;display:grid;grid-template-columns:1fr 60vw;align-items:center}.s6 figure{order:2}.pe .s6 .q{padding:0 4vw 0 8vw}
.pe .s6b{padding:190px 0 0 30vw}.s6b figure{margin:0}.pe .s6b .q{padding:24px 0 0}
.pe .s7{padding:190px 0 0 8vw;display:grid;grid-template-columns:48vw 26vw;gap:6vw;align-items:end}.s7>div{padding:0 0 30px}.s7 figcaption{padding:0}
.pe .s8{padding:210px 8vw 0;display:grid;grid-template-columns:30vw 1fr}.pe h2{font-size:60px;padding-right:4vw;text-wrap:balance}.s8 dl{margin:0;grid-column:2}.s8 dl div{display:grid;grid-template-columns:170px 1fr}.s8 dl div:first-child{border:0;padding-top:0}.s8 dd{margin:0}.s8 .ln{grid-column:2}
.pe .s9{padding:180px 8vw 0}.s9>.q{max-width:28em}.pe .recits article>div{display:grid;grid-template-columns:30vw 1fr;column-gap:0}.pe .recits .an{grid-row:1/9;font-size:60px}.pe .recits article>div>*:not(.an){grid-column:2}.pe .recits h3{margin-top:4px}}
@media(max-width:899px){body.in{background:var(--p,#f6f2ec)!important}.pe{padding:0 12px 28px;display:grid;gap:12px}
.pe section,.pe .s2,.pe .s3,.pe .s4,.pe .s5,.pe .s6,.pe .s6b,.pe .s7{margin:0;padding:0;background:#fff;border-radius:18px;overflow:hidden;display:flex;flex-direction:column}
.pe section>figure{order:-1;margin:0;width:100%;position:relative}.pe section>figure img{aspect-ratio:4/3;object-fit:cover}.pe .s3 img,.pe .s4 img{aspect-ratio:1;object-position:50% 70%}
.pe section>.q,.pe section>div{padding:20px 20px 24px;margin:0}.pe .s4 .q+.q{margin:12px 0 0}
.pe section>figure figcaption{position:absolute;left:0;right:0;bottom:0;margin:0;padding:34px 20px 12px;color:#fff;font-weight:500;background:linear-gradient(#0f0b0800,#0f0b08b8)}
.pe .s1{margin:0 -12px;border-radius:0;position:relative;background:#28231d}.pe .s1 img{height:min(68svh,560px);max-height:none;aspect-ratio:auto;object-position:14% 0;filter:brightness(.84) saturate(.86)}.pe .s1>figure:after{content:"";position:absolute;inset:0;background:linear-gradient(#0f0b0800 20%,#0f0b0899 52%,#0f0b08e6 80%,#0f0b08f2)}
.pe .s1>div{position:absolute;left:0;right:0;bottom:0;padding:0 20px 22px;color:#fff}.pe h1{font-size:44px;font-weight:700;line-height:1.05;letter-spacing:-.005em;margin:0 0 10px}.pe .s1 .q{color:#fff;font-size:18px!important}.pe .s1 small{color:#e7e2d9;margin-top:10px;font-size:15px}.pe .s1 .fl{margin-top:4px}
.pe .s5{display:grid;grid-template-columns:1fr 1fr;gap:0 2px}.s5 .p1,.s5 .p2{grid-column:auto;margin:0;border:0}.pe .s5>figure img{aspect-ratio:3/4}.pe .s5 .q{grid-column:1/-1}
.pe .s6{background:#25150c}.pe .s6 .q{padding:20px 20px 26px}
.pe .s8,.pe .s9{padding:26px 20px 20px;display:block}.pe .s9>.q,.pe .s9>div{padding:0}.pe .s9>div[style]{height:22px!important}.pe .s9 details{margin-top:18px}.pe h2{font-size:32px}.s8 dl{margin-top:16px}.pe .ln{margin-top:2px;gap:0 24px}.pe .ln .fl{margin-top:4px}}'''
def page(i,lien,recits,audio,plan):
  t=lambda k:X[k][i]
  def f(n,a,sz,c='',cap=''):return f'<figure{" class="+c if c else ""}>{im(n,ALT[a][i],sz,a!="aub")}'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
  q=lambda k:f'<p class="q">'+t(k).replace('porte d’En-Bas','<span style="white-space:nowrap">porte d’En-Bas</span>')+'</p>'
  u=UT.lx([x for x in UT.VI_['lieux'] if x.get('u')=='/fr/perouges/'],i)[0]
  dl=''.join(f'<div><dt>{a}</dt><dd>{b if i else UT.TYP(b)}</dd></div>' for a,b in [[UT.TD.t('Adresse',i),f'{u["a"]}, {u["c"]}']]+u['i'])
  return '''<style>'''+CSS+f'''</style><div class="pe"><section class="s1">{f("colline","aub","(min-width:900px) 54vw,100vw")}<div><h1{' lang="fr"' if i<2 else ''}>{("Pérouges","Pérouges","佩鲁日")[i]}</h1>{q("a")}<small>{t("a2")}</small><a class="fl" href="#utile">{t("al")}</a></div></section>
<section class="s2">{f("porte","porte","(min-width:900px) 66vw,100vw")}{q("b")}</section>
<section class="s3">{q("c")}{f("perouges-lierre","lierre","(min-width:900px) 38vw,82vw")}</section>
<section class="s4">{f("tilleul","til","(min-width:900px) 48vw,100vw")}<div>{q("d")}{q("d2")}</div></section>
<section class="s5">{f("perouges-detour","det","(min-width:900px) 28vw,60vw","p1")}{f("perouges-noel","noel","(min-width:900px) 28vw,55vw","p2",t("noel"))}{q("e")}</section>
<section class="s6">{f("galette","gal","(min-width:900px) 60vw,100vw")}{q("g")}</section>
<section class="s6b">{f("glycine","gly","(min-width:900px) 70vw,84vw")}{q("h")}</section>
<section class="s7">{f("ruelle","soir","(min-width:900px) 48vw,100vw","",t("soir"))}<div>{q("s")}<a class="fl" href="{lien(i,"weekend")}">{t("sl")}</a></div></section>
<section class="s8" id="utile"><h2>{t("u")}</h2><dl>{dl}</dl><p class="ln"><a class="fl" href="{lien(i,"itineraires")}?t=demi&amp;m=train">{t("pr")}</a><a class="fl" href="{plan}" target="_blank" rel="noopener">{t("gp")}</a></p></section>
<section class="s9">{q("f")}<p class="ln"><a class="fl" href="{lien(i,"tournages")}">{("Tourner ici","Film here","在此拍摄")[i]}</a></p><div style="height:44px"></div>{q("au")}<p class="ln"><a class="fl" href="{audio}" target="_blank" rel="noopener">{t("al2")}</a></p><details><summary class="fl">{t("hi")}</summary>{recits}</details></section></div>'''
