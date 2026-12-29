(()=>{const S=document.querySelector('.outil'),q=s=>S.querySelector(s),D=q('.direct'),B=D.querySelector('.bt'),Q=q('.quais'),N=q('.sens'),L=D.querySelector('.src'),v=n=>q(`[name=${n}]:checked`).value;
let retour=0,vu=0,tour=0,rt;
const u=new URLSearchParams(location.search);for(const n of['de','a']){const e=[...S.querySelectorAll(`[name=${n}]`)].find(e=>e.value==u.get(n));if(e)e.checked=true}
const bloc=()=>S.querySelector(`[data-r="${v('de')}-${v('a')}"]`);
function montre(){const c=q('[name=a]:checked').parentNode,w=c.parentNode;if(w.scrollWidth>w.clientWidth)w.scrollLeft=c.offsetLeft-w.offsetLeft-20;S.querySelectorAll('.traj').forEach(e=>e.hidden=e!=bloc());sens();history.replaceState(null,'',location.pathname+`?de=${v('de')}&a=${v('a')}`)}
const nom=k=>C.n[k]||C.g[k][0];
function sens(){const{a,b}=bloc().dataset;N.innerHTML='';[b,a].forEach((k,i)=>{const e=document.createElement('button');e.type='button';e.textContent=C.t.aller.replace('{}',nom(k));e.setAttribute('aria-pressed',i==retour);e.onclick=()=>{retour=i;sens();trains()};N.append(e)})}
// Lecture du flux SNCF des retards (format GTFS-RT)
function lit(b){let i=0;const o=[],n=()=>{let r=0,m=1,c;do{c=b[i++];r+=(c&127)*m;m*=128}while(c>127);return r};while(i<b.length){const k=n(),f=Math.floor(k/8),w=k&7;if(w==0)o.push([f,n()]);else if(w==2){const l=n();o.push([f,b.subarray(i,i+l)]);i+=l}else i+=w==5?4:8}return o}
const un=(m,f)=>{const e=m.find(x=>x[0]==f);return e&&e[1]},txt=new TextDecoder;
async function retards(){if(rt&&Date.now()-rt.t<6e4)return rt.d;const r=await fetch('https://proxy.transport.data.gouv.fr/resource/sncf-gtfs-rt-trip-updates',{signal:AbortSignal.timeout(9000)});if(!r.ok)throw 0;const d=new Map;
for(const[f,e]of lit(new Uint8Array(await r.arrayBuffer()))){if(f!=2)continue;let t=un(lit(e),3);if(!t)continue;t=lit(t);const h=lit(un(t,1)||new Uint8Array),sup=un(h,4)==3;for(const[g,s]of t){if(g!=2)continue;const p=lit(s),c=un(p,3);if(!c)continue;const y=lit(c);let l=un(y,1)||0;if(l>9e15)l-=2**64;const z=txt.decode(un(p,4)||new Uint8Array).match(/(\d{8})$/);if(z&&un(y,2))d.set(z[1]+(un(y,2)-l),sup||un(p,5)==1?-1:l)}}
rt={t:Date.now(),d};return d}
async function trains(){vu=1;B.hidden=true;const moi=++tour,{a,b}=bloc().dataset,[x,y]=retour?[b,a]:[a,b],url='https://transport.opendata.ch/v1/connections?'+new URLSearchParams({from:C.g[x][0],to:C.g[y][0],limit:6});
if(!Q.children.length)Q.textContent=C.t.att;const R=retards().catch(()=>new Map);let l;
try{const r=await fetch(url,{signal:AbortSignal.timeout(12000)});if(!r.ok)throw 0;l=(await r.json()).connections;const max=[a,b].includes('gve')?1:0,court=[a,b].includes('mex')&&[a,b].includes('lyo');/* durées annoncées trop courtes pour être vraies entre Lyon et Meximieux */l=l.filter(c=>c.transfers<=max&&c.from.departureTimestamp>Date.now()/1e3-60&&c.to.arrivalTimestamp-c.from.departureTimestamp<12600&&!(court&&c.to.arrivalTimestamp-c.from.departureTimestamp<1800)).sort((g,h)=>g.from.departureTimestamp-h.from.departureTimestamp).slice(0,4);if(!l.length)throw 0}catch(e){if(moi!=tour)return;Q.innerHTML=`<p>${C.t.non} <a class="plus" href="${C.s[0]}" target="_blank" rel="noopener">${C.s[1]}</a></p>`;L.hidden=true;return}
if(moi!=tour)return;const auj=new Date().toLocaleDateString('sv',{timeZone:'Europe/Paris'});
const peint=m=>{Q.innerHTML='<ul>'+l.map(c=>{const p=c.from.departure,t=C.g[x][1]+c.from.departureTimestamp;let s=m.has(t)?m.get(t):null,z=c.from.delay;if(z!=null&&s!=-1)s=Math.max(s||0,z*60);let e='',k='';if(s==-1){e=C.t.sup;k='non'}else if(s>=60){e='+'+Math.round(s/60)+' '+C.m;k='tard'}else if(s!=null)e=C.t.ok;
const w=Math.round((c.to.arrivalTimestamp-c.from.departureTimestamp)/60),j=p.slice(0,10)!=auj?` <small>${C.t.dem}</small>`:'';return`<li class="${k}"><b>${p.slice(11,16)}</b>${j}<span>${c.to.arrival.slice(11,16)}</span><span>${w<60||C.l==2&&w<60?w+' '+C.m:C.l==2?Math.floor(w/60)+' 小时 '+w%60+' 分钟':Math.floor(w/60)+' h '+String(w%60).padStart(2,'0')}${c.transfers?', '+C.t.chm:''}</span><i>${e}</i></li>`}).join('')+'</ul>';L.hidden=false};
peint(new Map);const m=await R;if(moi==tour)peint(m)}
S.addEventListener('change',e=>{if(e.target.name=='de'||e.target.name=='a'){retour=0;Q.innerHTML='';montre();trains()}});
B.onclick=trains;setInterval(()=>{if(vu&&!document.hidden)trains()},6e4);if(u.get('de')||u.get('a')){montre();trains()}else sens()})()
