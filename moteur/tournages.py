import sys
# Page Tournages : ce qui est possible, sous conditions, ou non, et qui appeler. Règles et zones relevées le 29/12/2026.
import json,os
from urllib.parse import quote
ICI=os.path.dirname(os.path.abspath(__file__))
GEO='https://www.geoportail.gouv.fr/donnees/restrictions-uas-categorie-ouverte-et-aeromodelisme'
MIN='https://www.ecologie.gouv.fr/politiques-publiques/exploitation-drones-categorie-ouverte'
SPE='https://www.ecologie.gouv.fr/politiques-publiques/exploitation-drones-categorie-specifique'
DIP='https://www.diplomatie.gouv.fr/fr/salle-de-presse/conditions-de-tournage-en-france/'
BUR='https://www.auvergnerhonealpes-cinema.fr/professionnels/accueil-des-tournages/bureaux-daccueil-des-tournages/'
CNC='https://www.cnc.fr/web/en/funds/the-tax-rebate-for-international-productions-trip_190742'
X=dict(
titre=('Tournage près de Lyon : lieux et autorisations','Filming near Lyon, France: locations and permits','里昂附近拍摄：取景地与许可'),
desc=('Tourner dans la Plaine de l’Ain, près de Lyon : ce qui est possible, ce qui ne l’est pas, et qui appeler dans chacune des 53 communes.','Film in the Plaine de l’Ain, near Lyon: what is possible, what is not, and who to call in each of its 53 towns and villages.','在里昂附近的安省平原拍摄：哪些可行，哪些不可行，以及 53 个市镇各自的联系人。'),
h=('Le décor est déjà là.','The set is already built.','现成的布景。'),
p=('Dites-nous votre idée. On vous dit si elle est possible ici, et qui appeler.','Tell us your idea. We tell you whether it can be done here, and who to call.','告诉我们您的想法。我们告诉您这里能否实现，以及该联系谁。'),
q=('C’est possible ?','Can we do it?','可以拍吗？'),
oui=('Oui','Yes','可以'),acc=('Avec un accord','With permission','需许可'),non=('Non','No','不可以'),
o=(((('Une petite équipe dans la rue','Caméra à l’épaule ou sur trépied, sans bloquer le passage. Demandez leur accord aux personnes filmées.',DIP),),
    (('Une fiction, une rue fermée, des camions','La mairie décide. Elle peut demander un plan, une assurance et des dates.',DIP),
     ('Un château, une abbaye, une maison','L’accord écrit du propriétaire ou du responsable du lieu, avant tout.',DIP),
     ('Un drone hors des villages','Avec un pilote formé, et jusqu’à 120 mètres au plus. Souvent moins près des aérodromes.',MIN),
     ('Un drone au-dessus d’un village ou la nuit','Seulement avec un vol déclaré ou autorisé. Pour une dérogation, le préfet demande au moins 30 jours.',SPE),
     ('Une falaise, un étang, un bord de rivière protégé','Les règles changent d’un site à l’autre. On les vérifie avant le repérage.',GEO)),
    (('Un drone près de la centrale du Bugey','La carte officielle interdit le vol.',GEO),
     ('Une autorisation signée par nous','On ne délivre aucun permis. On vous dit à qui la demander.',None))),
   ((('A small crew in the street','Handheld or on a tripod, without blocking the way. Ask the people you film for their consent.',DIP),),
    (('Drama, a closed street, trucks','The town hall decides. It may ask for a plan, insurance and dates.',DIP),
     ('A castle, an abbey, a house','Written consent from the owner or manager comes first.',DIP),
     ('A drone outside the villages','With a trained pilot, up to 120 metres at most. Often lower near airfields.',MIN),
     ('A drone above a village, or at night','Only as a declared or authorised flight. For an exemption, the prefect needs at least 30 days.',SPE),
     ('A protected cliff, pond or river bank','The rules change from site to site. We check them before you scout.',GEO)),
    (('A drone near the Bugey nuclear plant','The official map bans flying there.',GEO),
     ('A permit signed by us','We do not issue permits. We tell you who to ask.',None))),
   ((('小型摄制组在街头拍摄','手持或使用三脚架，不阻碍通行。请征得被拍摄者同意。',DIP),),
    (('剧情片、封路、停放卡车','由市政厅决定，可能要求提供平面图、保险和日期。',DIP),
     ('城堡、修道院、民宅','首先需要业主或管理方的书面同意。',DIP),
     ('在村镇以外使用无人机','须由受过培训的飞手操作，最高 120 米，机场附近往往更低。',MIN),
     ('在村镇上空或夜间使用无人机','仅限已申报或获批的飞行。申请豁免，省长至少需要 30 天。',SPE),
     ('受保护的悬崖、池塘或河岸','各处规定不同，我们会在勘景前核实。',GEO)),
    (('在比热核电站附近使用无人机','官方地图禁止飞行。',GEO),
     ('由我们签发许可','我们不签发任何许可，但会告诉您该向谁申请。',None)))),
src=('La règle','The rule','规定'),
c=('Et dans cette commune ?','And in this village?','这个市镇呢？'),cp=('Choisissez : vous aurez le drone, la nature protégée et la mairie à appeler.','Pick one to see drone rules, protected areas and the town hall to call.','选择后可查看无人机规定、自然保护区和市政厅联系方式。'),
ch=('Choisissez une commune','Choose a town or village','选择市镇'),
note=('Zones de drone : carte officielle Géoportail, catégorie ouverte. Nature : inventaire national. Relevé du 29 décembre 2026, parts arrondies. Vérifiez la carte le jour du vol.','Drone zones: official Géoportail map, open category. Nature: national inventory. Checked on 29 December 2026, shares are rounded. Check the map on the day you fly.','无人机区域：Géoportail 官方地图（开放类）。自然保护：国家名录。2026 年 12 月 29 日核对，比例为约数。飞行当天请再次查看地图。'),
js=(dict(dr='Drone',na='Nature protégée',ma='Mairie',v='Au-dessus du village : vol déclaré ou autorisé seulement.',h='Ailleurs : jusqu’à {h} m sur {p} % de la commune environ.',i='Vol interdit sur {p} % de la commune environ.',r='Aucune zone relevée.',s='Site',o='un drone, un tournage'),
    dict(dr='Drone',na='Protected nature',ma='Town hall',v='Above the village: declared or authorised flights only.',h='Elsewhere: up to {h} m over about {p}% of the area.',i='No flying over about {p}% of the area.',r='No protected area found.',s='Website'),
    dict(dr='无人机',na='自然保护区',ma='市政厅',v='村镇上空：仅限已申报或获批的飞行。',h='其他区域：约 {p}% 的面积最高可飞 {h} 米。',i='约 {p}% 的面积禁止飞行。',r='未发现保护区。',s='网站')),
fal=('Falaises à oiseaux','Nesting cliffs','鸟类栖息悬崖'),
a=('Trois portes à connaître','Three doors to know','三个关键联系方'),
A=((('La mairie','Pour la rue, le stationnement et les lieux de la commune. Souvent la première à appeler.',None),
    ('Le bureau des tournages de la région','À Lyon, gratuit et officiel : décors, techniciens, prestataires, aide aux autorisations.',BUR),
    ('Le CNC, à Paris','Pour un film étranger : un crédit d’impôt de 30 % des dépenses éligibles en France, et de 40 % si les effets visuels faits en France dépassent 2 millions d’euros. À partir de 250 000 € ou de la moitié du budget, avec 5 jours de tournage pour une fiction, et un test culturel à passer.',CNC)),
   (('The town hall','For streets, parking and municipal sites. Usually the first call to make.',None),
    ('The regional film office','In Lyon, free and official: locations, crew, suppliers, help with permits.',BUR),
    ('The CNC, in Paris','For foreign productions: a tax rebate of 30% of eligible spending in France, or 40% with more than €2 million of French visual effects. From €250,000 or half the budget, with 5 shooting days for live action, and a cultural test to pass.',CNC)),
   (('市政厅','负责街道、停车和市镇场所，通常是第一个要联系的部门。',None),
    ('大区影视拍摄办公室','位于里昂，免费的官方机构：取景地、技术人员、供应商、许可协助。',BUR),
    ('法国国家电影中心（CNC），巴黎','面向外国制作：法国境内合格支出 30% 的退税；视觉特效支出超过 200 万欧元时为 40%。支出须达 25 万欧元或预算的一半，真人剧情片须在法国拍摄至少 5 天，并通过文化测试。',CNC))),
off=('Site officiel','Official site','官方网站'),
f=('Déjà tournés à Pérouges','Already filmed in Pérouges','曾在佩鲁日取景'),
l=('Une ville du Moyen Âge, une forteresse, une vallée.','A medieval town, a fortress, a valley.','中世纪古城、要塞、河谷。'),
e=('Racontez-nous la scène.','Tell us about the scene.','说说您的场景。'),ep=('Le lieu rêvé, les dates, la taille de l’équipe, un drone ou non. Même si l’idée paraît folle.','The place you have in mind, the dates, the crew size, drone or no drone. Even if it sounds crazy.','理想地点、日期、团队规模、是否使用无人机。再大胆的想法也可以。'),
eb=('Décrire mon tournage','Describe my shoot','描述我的拍摄'),
m=('Production et pays :\nType de projet (film, série, pub, clip, photo) :\nLa scène en quelques mots :\nLieu souhaité :\nDates :\nTaille de l’équipe et véhicules :\nDrone, nuit, rue fermée, effets :\n','Production company and country:\nProject (film, series, advert, music video, photo):\nThe scene in a few words:\nPlace you have in mind:\nDates:\nCrew size and vehicles:\nDrone, night, closed street, effects:\n','制作公司与国家：\n项目类型（电影、剧集、广告、MV、照片）：\n场景简述：\n理想地点：\n日期：\n团队人数与车辆：\n无人机、夜间、封路、特效：\n'))
from blocs import img,haut,t,mos,fig
from photos import leg
def tournages(i,lien,LIEUX,FILMS):
  x=lambda k:X[k][i];Z=json.load(open(ICI+'/zones.json'));M={m[0]:m for m in json.load(open(ICI+'/mairies.json'))}
  ligne=lambda t_,d,u,lab:f'<div><h3>{t_}</h3><p>{d}'+(f' <a class="src" style="text-decoration:underline" href="{u}" rel="noopener">{lab}</a>' if u else '')+'</p></div>'
  poss=''.join(f'<details class="v"{" open" if n==0 else ""}><summary>{x(k)}<span>{"<br>".join(a[0] for a in x("o")[n])}</span></summary><div class="liste regles">'+''.join(ligne(*a,x('src')) for a in x('o')[n])+'</div></details>' for n,k in enumerate(('oui','acc','non')))
  D=dict(z=Z,m={k:[v[2],v[3]] for k,v in M.items()},t=x('js'),f=x('fal'))
  mail='mailto:contact@visitplaine.fr?subject='+quote(('Tournage','Film shoot','影视拍摄')[i])+'&amp;body='+quote(x('m').replace('\n','\r\n'))
  L=(('halle','perouges',7,'P'),(('puits' if '--neuves' in sys.argv else 'cour'),'allymes',5,''),('galerie','ambronay',5,''),('brume','albarine',7,'P'),('venelle','perouges',4,''),('neige','allymes',4,''),('charabotte','albarine',4,'P'))
  return haut(i,'cour' if '--neuves' in sys.argv else 'ruelle',x('h'),x('p'))+f'<h2 class="tit">{x("l")}</h2>'+mos(''.join(t(i,ph,LIEUX[q]['nom'],leg(ph,i),lien(i,q),c,(g,1),nom=True) for ph,q,g,c in L),'min(40vw,540px)')\
  +f'<section class="sec"><h2 style="margin-bottom:26px">{x("q")}</h2>{poss}</section>'\
  +f'<section class="sec bleu deux lieu"><div><h2>{x("c")}</h2><p>{x("cp")}</p></div><div><label for="com">{x("ch")}</label><select id="com" lang="fr"><option value="">...</option>'+''.join(f'<option>{k}</option>' for k in M)+f'</select><dl id="ou" role="status"></dl><p class="src">{x("note")}</p></div></section>'\
  +f'<section class="noms s"><h2>{x("f")}</h2>'+''.join(f'<div><b lang="fr">{a}</b><span>{b}</span></div>' for a,b in FILMS)+'</section>'\
  +f'<section class="sec haute deux"><div><h2>{x("a")}</h2></div><div class="liste regles">'+''.join(ligne(t_,d,u or (lien(0,'commune')),x('off') if u else ('Les 53 mairies','All 53 town halls (in French)','53 个市政厅（法语）')[i]) for t_,d,u in x('A'))+'</div></section>'\
  +f'<section class="fin"><h2>{x("e")}</h2><p>{x("ep")}</p><a class="bt" href="{mail}">{x("eb")}</a></section>'\
  +'<script>{const D='+json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+''';const T=D.t,C=document.querySelector('#com'),O=document.querySelector('#ou'),e=(t,x,l)=>{const n=document.createElement(t);n.textContent=x;if(l)n.lang='fr';return n},R=(t,P)=>{const d=document.createElement('div'),b=document.createElement('dd');P.forEach(p=>b.append(p));d.append(e('dt',t),b);O.append(d)},v=()=>{O.textContent='';const z=D.z[C.value];if(!z)return;const P=[];if(z.v)P.push(e('p',T.v));z.h.forEach(([h,p])=>P.push(e('p',T.h.replace('{h}',h).replace('{p}',p))));if(z.i)P.push(e('p',T.i.replace('{p}',z.i)));R(T.dr,P);R(T.na,z.n.length?z.n.map(n=>n=='#'?e('p',D.f):e('p',n,1)):[e('p',T.r)]);const m=D.m[C.value],p=document.createElement('p');[[m[0]&&'tel:'+m[0].replace(/ /g,''),m[0]],[m[1],T.s]].forEach(([h,t])=>{if(h){const a=e('a',t);a.className='plus';a.href=h;p.append(a)}});R(T.ma,[p])};C.value='Pérouges';C.onchange=v;v()}</script>'''
