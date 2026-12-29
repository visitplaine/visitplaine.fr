(()=>{const D={};const LG=(document.documentElement.lang||'fr').slice(0,2),$=(q,r=document)=>r.querySelector(q),$$=(q,r=document)=>[...r.querySelectorAll(q)],Z=n=>String(n).padStart(2,'0'),NB='\u00a0';
document.documentElement.classList.add('js');
const PA=new Date(new Date().toLocaleString('en-US',{timeZone:'Europe/Paris'})),iso=d=>d.getFullYear()+'-'+Z(d.getMonth()+1)+'-'+Z(d.getDate()),IS=iso(PA),plus=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x};
const jour=(s,o)=>new Date(s+'T12:00').toLocaleDateString('fr-FR',o),eur=x=>x.toFixed(2).replace('.',',')+NB+'€',he=t=>t.replace(/^0/,'').replace(':',NB+'h'+NB);
const el=(t,x,c)=>{const n=document.createElement(t);if(x!=null)n.textContent=x;if(c)n.className=c;return n};
const img=(n,alt)=>{const i=new Image;i.alt=alt||'';const m=D.neuf.includes(n)?'img/':D.m;i.src=m+n+'-1280.webp';i.onerror=()=>{i.onerror=null;i.src=m+n+'-800.webp'};return i};
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
const onglets=(B,f)=>B.forEach((b,i)=>{b.onclick=()=>{B.forEach(x=>{x.setAttribute('aria-selected',x==b);x.tabIndex=x==b?0:-1});f(b)};b.onkeydown=e=>{const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(d){e.preventDefault();const n=B[(i+d+B.length)%B.length];n.focus();n.click()}}});
// ---- en-tête : il s'efface en descendant, revient en remontant
const T=$('#tete'),PAN=$$('.pan'),BO=$$('[aria-controls^="m-"],.loupe,.burger');let av=0;
const fixe=document.body.classList.contains('in')&&!document.body.classList.contains('sur');
function defile(){const y=scrollY,o=T.classList.contains('ouvert');T.classList.toggle('blanc',fixe||y>60);if(!o)T.classList.toggle('cache',y>av&&y>400);av=y}
addEventListener('scroll',defile,{passive:true});defile();
function menu(b){const id=b&&b.getAttribute('aria-controls'),o=b&&b.getAttribute('aria-expanded')=='true';PAN.forEach(p=>p.hidden=!(p.id==id&&!o));BO.forEach(x=>x.setAttribute('aria-expanded',x==b&&!o));T.classList.toggle('ouvert',!!b&&!o);document.body.style.overflow=!!b&&!o&&id=='tiroir'?'hidden':'';if(id=='cherche'&&!o)$('#mot').focus()}
BO.forEach(b=>b.onclick=()=>menu(b));
addEventListener('keydown',e=>{if(e.key=='Escape'&&T.classList.contains('ouvert')){const b=BO.find(x=>x.getAttribute('aria-expanded')=='true');menu(null);b&&b.focus()}});
document.addEventListener('click',e=>{if(!T.contains(e.target)&&T.classList.contains('ouvert'))menu(null)});
// liens du menu qui ouvrent le bon onglet
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;menu(null);const v=a.dataset.va,s=a.getAttribute('href');if(v){const b=$(`${s} [data-v="${v}"]`);b&&b.click()}});
// ---- recherche
const nu=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/’/g,"'"),ICI=location.pathname,MOTS={en:['Nothing here yet. Write to us','Link copied','Copy refused'],zh:['暂无结果，请给我们写信','链接已复制','无法复制']}[LG]||['Rien ici pour l’instant. Écrivez-nous','Copié, il reste à coller','Copie refusée'];let IDX=null;
// l'index de recherche n'est chargé que si on cherche
const index=()=>IDX?Promise.resolve():fetch('/accueil/recherche-'+LG+'.json').then(r=>r.json()).then(j=>{IDX=j.map(([t,u,k,p])=>[t,u.startsWith(ICI+'#')?u.slice(ICI.length):u,k,p]).sort((x,y)=>(y[1][0]=='#')-(x[1][0]=='#'))});
async function cherche(){try{await index()}catch(e){return}const q=nu($('#mot').value).trim(),U=$('#trouve');U.textContent='';const vus=new Set,mots=q.split(/\s+/),R=(q?IDX.filter(x=>mots.every(m=>nu(x.join(' ')).includes(m.replace(/s$/,'')))):IDX.slice(0,8)).map((x,i)=>[q?(x[0].toLowerCase().includes($('#mot').value.trim().toLowerCase())?0:nu(x[0]).includes(q)?1:2):0,i,x]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(z=>z[2]).filter(x=>!vus.has(x[0])&&vus.add(x[0])).slice(0,10);R.forEach(([t,u,,p])=>{const l=el('li'),a=el('a',t),[h,v]=u[0]=='#'?u.split(':'):[u];a.append(el('small',p));a.href=h;if(v)a.dataset.va=v;l.append(a);U.append(l)});if(!R.length){const l=el('li'),a=el('a',MOTS[0]);a.href='mailto:contact@visitplaine.fr';l.append(a);U.append(l)}}
$('#mot').oninput=cherche;$('#mot').onfocus=cherche;
// ---- partagé : météo, soleil, distances
const CI={clearsky:'ciel clair',fair:'belles éclaircies',partlycloudy:'nuages et soleil',cloudy:'ciel couvert',fog:'brouillard',lightrain:'pluie fine',rain:'pluie',heavyrain:'forte pluie',lightrainshowers:'averses',rainshowers:'averses',heavyrainshowers:'fortes averses',lightsnow:'un peu de neige',snow:'neige',heavysnow:'forte neige',lightsleet:'pluie et neige',sleet:'pluie et neige',snowshowers:'averses de neige',lightsnowshowers:'averses de neige'};
const memoire={};
const meteo=(la,lo)=>memoire[la+','+lo]=memoire[la+','+lo]||fetch(`https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=${(+la).toFixed(2)}&lon=${(+lo).toFixed(2)}`).then(r=>r.json()).then(j=>{const Q={};j.properties.timeseries.forEach(t=>{const d=new Date(new Date(t.time).toLocaleString('en-US',{timeZone:'Europe/Paris'})),k=iso(d),q=Q[k]=Q[k]||{t:[]};q.t.push(t.data.instant.details.air_temperature);const n=t.data.next_6_hours||t.data.next_1_hours;if(n&&(d.getHours()<=13||!q.c))q.c=n.summary.symbol_code.replace(/_.*$/,'').replace('andthunder','')});return Object.entries(Q).map(([k,q])=>({k,max:Math.round(Math.max(...q.t)),min:Math.round(Math.min(...q.t)),c:CI[q.c]||''}))});
const Maj=s=>s.replace(/^./,c=>c.toUpperCase());
function soleil(la,lo,J){const r=Math.PI/180,n=Math.floor((Date.UTC(J.getFullYear(),J.getMonth(),J.getDate())-Date.UTC(J.getFullYear(),0,0))/864e5),g=2*Math.PI/365*(n-1),eq=229.18*(.000075+.001868*Math.cos(g)-.032077*Math.sin(g)-.014615*Math.cos(2*g)-.040849*Math.sin(2*g)),d=.006918-.399912*Math.cos(g)+.070257*Math.sin(g)-.006758*Math.cos(2*g)+.000907*Math.sin(2*g),h=Math.acos(Math.cos(90.833*r)/(Math.cos(la*r)*Math.cos(d))-Math.tan(la*r)*Math.tan(d))/r,u=m=>new Date(Date.UTC(J.getFullYear(),J.getMonth(),J.getDate())+m*6e4).toLocaleTimeString('fr-FR',{timeZone:'Europe/Paris',hour:'2-digit',minute:'2-digit'});return[u(720-4*(lo+h)-eq),u(720-4*(lo-h)-eq)].map(he)}
const km=(a,b)=>{const r=Math.PI/180,x=(b[1]-a[1])*r*Math.cos((a[0]+b[0])/2*r),y=(b[0]-a[0])*r;return Math.hypot(x,y)*6371};
const mn=t=>{const[a,b]=t.split(':');return a*60+ +b},HM=()=>PA.getHours()*60+PA.getMinutes();
// la SNCF annonce 31 min au plus court pour Meximieux : les trains plus courts ne sont pas montrés tant que ce n'est pas éclairci
let TR=null;const jourTrain=(a,d)=>((TR[a]||{})[d.replace(/-/g,'')]||[]).filter(t=>!/mex/.test(a)||mn(t[1])-mn(t[0])>=30);
const trains=D.tr?fetch('/accueil/trains.json').then(r=>r.json()).then(j=>TR=j):new Promise(()=>{});
// ---- partager : la feuille du téléphone, sinon le texte est copié
async function partage(z,u,t,x){if(navigator.share&&matchMedia('(pointer:coarse)').matches){try{await navigator.share(x?{title:t,text:x}:{title:t,url:u})}catch(e){}return}const m=x||u;let ok=1;try{await navigator.clipboard.writeText(m)}catch(e){const i=el('textarea',m);document.body.append(i);i.select();ok=document.execCommand('copy');i.remove()}const o=z.textContent;z.textContent=MOTS[ok?1:2];setTimeout(()=>z.textContent=o,2600)}
// ---- une adresse du type page.html#section:onglet ouvre le bon onglet
addEventListener('load',()=>{const[s,v]=decodeURIComponent(location.hash).split(':');if(!s||!/^#[\w-]+$/.test(s))return;if(v){const b=$(`${s} [data-v="${v}"]`);b&&b.click()}const z=$(s);z&&setTimeout(()=>z.scrollIntoView(),60)});
const io=new IntersectionObserver(E=>E.forEach(e=>{if(e.isIntersecting){e.target.classList.add('lu');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});$$('.dit p').forEach(p=>io.observe(p));
})()