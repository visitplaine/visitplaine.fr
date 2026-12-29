const $=(q,r=document)=>r.querySelector(q),S=$('.parc'),T=$('.terrain'),F=$('.fond'),N=$('.net'),C=$('.terrain canvas'),X=C.getContext('2d'),A=$('.tps input'),O=$('.cpt output'),B=$('.cpt b'),Q=$('.qui input'),K=$('.car'),Z=$('.ret'),calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
const [x0,y0,x1,y1]=D.c,R=6378137,my=a=>R*Math.log(Math.tan(Math.PI/4+a*Math.PI/360)),vus={};
// position de chaque point, entre 0 et 1 ; plusieurs entreprises à la même adresse : en spirale
const P=D.e.map((e,j)=>{const k=e[5]+','+e[6],n=vus[k]=(vus[k]||0)+1,a=n*2.4,r=n>1?.0042*Math.sqrt(n):0;return{j,n:e[0],f:e[1],m:e[2],t:e[3],a:e[4],u:e[7],x:(R*e[6]*Math.PI/180-x0)/(x1-x0)+r*Math.cos(a),y:(y1-my(e[5]))/(y1-y0)+r*Math.sin(a)*.67,o:0}});
let W=0,H=0,dp=1,cam={x:0,y:0,s:1},an=2026,fam=-1,choix=null,sur=null,file=0;
const tel=()=>innerWidth<=900,ray=p=>(tel()?2.6:3.4)+p.t*(tel()?.75:1.25),vis=p=>(!p.a||p.a<=an)&&(fam<0||p.f==fam);
const ecran=p=>[(p.x*W-cam.x)*cam.s,(p.y*H-cam.y)*cam.s];
function taille(){W=T.clientWidth;H=T.clientHeight;dp=Math.min(devicePixelRatio||1,2);C.width=W*dp;C.height=H*dp;if(choix)vise(choix,true);dessine()}
function dessine(){
  F.style.transform=`scale(${cam.s}) translate(${-cam.x}px,${-cam.y}px)`;X.setTransform(dp,0,0,dp,0,0);X.clearRect(0,0,W,H);let bouge=false;const zone=[];
  for(const p of P){const c=vis(p)?1:0;if(p.o!=c){p.o+=Math.sign(c-p.o)*(calme?1:.09);if(Math.abs(p.o-c)<.09)p.o=c;else bouge=true}}
  X.globalCompositeOperation='lighter';
  for(const p of P)if(p.o>0&&cam.s<3){const[x,y]=ecran(p),r=ray(p)*(1+1.6*(1-p.o)),g=X.createRadialGradient(x,y,0,x,y,r*3.6);g.addColorStop(0,D.k[p.f]);g.addColorStop(1,D.k[p.f]+'00');X.globalAlpha=.34*p.o;X.fillStyle=g;X.beginPath();X.arc(x,y,r*3.6,0,7);X.fill()}
  X.globalCompositeOperation='source-over';
  for(const p of P)if(p.o>0){const[x,y]=ecran(p);if(cam.s>=3&&p!=choix)continue;X.globalAlpha=p.o;X.fillStyle=D.k[p.f];X.beginPath();X.arc(x,y,ray(p)*(p==choix?1.5:1),0,7);X.fill();if(p==choix||p==sur){X.lineWidth=2;X.strokeStyle='#fff';X.beginPath();X.arc(x,y,ray(p)*1.5+7,0,7);X.stroke()}}
  X.globalAlpha=1;if(cam.s<3){X.textBaseline='middle';const g=tel()?16:20;X.font=`${g}px Philosopher,serif`;const L=(sur?[sur]:[]).concat(P.filter(p=>p!=sur&&p.o==1&&p.t>=(fam<0?6:4)));let q=0;
    for(const p of L){if(q>=(tel()?7:14)&&p!=sur)break;const[x,y]=ecran(p),w=X.measureText(p.n).width,d=x+ray(p)+w+16>W?-1:1,a=d>0?x+ray(p)+7:x-ray(p)-7-w,b=[a-4,y-g*.7,a+w+4,y+g*.7];if(p!=sur&&(b[0]<4||zone.some(z=>b[0]<z[2]&&b[2]>z[0]&&b[1]<z[3]&&b[3]>z[1])))continue;zone.push(b);q++;X.lineWidth=5;X.lineJoin='round';X.strokeStyle='rgba(8,24,40,.92)';X.strokeText(p.n,a,y);X.fillStyle='#fff';X.fillText(p.n,a,y)}}
  if(bouge)demande()}
function demande(){if(!file)file=requestAnimationFrame(()=>{file=0;dessine()})}
function compte(){if(choix&&choix.a){O.textContent=choix.a;B.textContent='Ouvert';B.nextSibling.textContent=' cette année-là';return demande()}O.textContent=an;const n=P.filter(vis).length;B.textContent=n;B.nextSibling.textContent=n>1?' établissements':' établissement';demande()}
let vol=0;function vole(c,fin){cancelAnimationFrame(vol);const d={...cam},t0=performance.now(),D0=calme?1:1150;const pas=t=>{const k=Math.min(1,(t-t0)/D0),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,s=d.s*Math.pow(c.s/d.s,e),u=c.s==d.s?e:(s-d.s)/(c.s-d.s)*d.s&&((1/d.s-1/s)/(1/d.s-1/c.s));cam={s,x:d.x+(c.x-d.x)*u,y:d.y+(c.y-d.y)*u};dessine();if(k<1)vol=requestAnimationFrame(pas);else{cam={...c};dessine();fin&&fin()}};vol=requestAnimationFrame(pas)}
function vise(p,sec){const r=T.getBoundingClientRect(),h0=Math.max(0,-r.top+60),h1=Math.min(H,innerHeight-r.top-(tel()?200:0)),cy=h1-h0>160?(h0+h1)/2:H/2,s=tel()?5:6,c={s,x:p.x*W-W/2/s,y:p.y*H-cy/s};N.hidden=true;
  const net=()=>{const i=new Image,g=(x1-x0)/W,a=x0+c.x*g,b=y1-c.y*g;i.onload=()=>{if(choix==p){N.src=i.src;N.hidden=false}};const w=Math.min(2000,Math.round(W*dp)),h=Math.min(2600,Math.round(w*H/W));i.src='https://data.geopf.fr/wms-r/wms?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=HR.ORTHOIMAGERY.ORTHOPHOTOS&STYLES=&CRS=EPSG:3857&FORMAT=image/jpeg&WIDTH='+w+'&HEIGHT='+h+'&BBOX='+[a,b-H/s*g,a+W/s*g,b]};
  if(sec){cam=c;net()}else vole(c,net)}
const el=(t,x,c)=>{const n=document.createElement(t);n.textContent=x;if(c)n.className=c;return n};
function ouvre(p){choix=p;sur=null;if(fam>=0&&fam!=p.f)filtre(-1);if(p.a>an){an=2026;A.value=2026;compte()}
  const r=T.getBoundingClientRect();if(r.top>innerHeight*.5||r.bottom<innerHeight*.5)T.scrollIntoView({block:'start',behavior:'instant'});
  K.textContent='';K.append(el('h2',p.n),el('p',p.m+'.'),el('p',D.t[p.t]+'.'));if(p.u){const a=el('a','Lire sa fiche','plus');a.href='/fr/entreprises/'+p.u+'/';K.append(a)}const g=el('a','Y aller','plus'),e=D.e[p.j];g.href='https://www.google.com/maps/search/?api=1&query='+e[5]+','+e[6];g.target='_blank';g.rel='noopener';K.append(g);K.hidden=false;Z.hidden=false;compte();S.classList.add('pres');vise(p)}
function ferme(){choix=null;K.hidden=true;Z.hidden=true;N.hidden=true;S.classList.remove('pres');Q.value='';compte();vole({x:0,y:0,s:1})}
function filtre(f){fam=fam==f?-1:f;document.querySelectorAll('.fam button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.f==fam));if(choix&&f>=0)ferme();else compte()}
const pres=v=>{const r=C.getBoundingClientRect(),a=v.clientX-r.left,b=v.clientY-r.top;let m=null,d=tel()?26:18;for(const p of P)if(p.o){const[x,y]=ecran(p),k=Math.hypot(x-a,y-b)-ray(p);if(k<d){d=k;m=p}}return m};
C.onclick=v=>{if(choix)return ferme();const p=pres(v);if(p){stop();ouvre(p)}};C.onpointermove=v=>{if(v.pointerType!='mouse'||choix)return;const p=pres(v);if(p!=sur){sur=p;C.style.cursor=p?'pointer':'';demande()}};C.onpointerleave=()=>{sur=null;demande()};
Z.onclick=ferme;addEventListener('keydown',e=>{if(e.key=='Escape'&&choix)ferme()});
document.querySelectorAll('.fam button').forEach(b=>b.onclick=()=>{stop();filtre(+b.dataset.f)});document.querySelectorAll('.mur button').forEach(b=>b.onclick=()=>{stop();ouvre(P[+b.dataset.e])});
Q.oninput=Q.onchange=()=>{const v=Q.value.trim().toLowerCase(),p=v&&P.find(p=>p.n.toLowerCase()==v);if(p&&p!=choix){stop();ouvre(p)}};Q.onkeydown=e=>{if(e.key!='Enter')return;const v=Q.value.trim().toLowerCase(),p=v&&P.find(p=>p.n.toLowerCase().includes(v));if(p){stop();Q.value=p.n;Q.blur();ouvre(p)}};
A.oninput=()=>{stop();an=+A.value;compte()};
let jeu=0;const stop=()=>{if(jeu){clearInterval(jeu);jeu=0;if(an!=+A.value||an<2026){an=+A.value;compte()}}};
new ResizeObserver(taille).observe(T);taille();document.fonts&&document.fonts.ready.then(demande);
if(calme)compte();else{an=1985;A.value=1985;compte();jeu=setInterval(()=>{an++;A.value=an;compte();if(an>=2026){clearInterval(jeu);jeu=0}},130)}
