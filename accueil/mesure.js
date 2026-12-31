// Mesure des visites. Rien ne part vers Google, et aucun cookie n'est posé, avant un « Accepter ».
(()=>{const ID='G-28W8GLE195',JOURS=180,L=document.documentElement.lang.slice(0,2),
T={fr:['Google Analytics peut-il compter votre visite ? Deux cookies, aucune publicité.','En savoir plus','Refuser','Accepter','Cookies','/fr/confidentialite/','Choix actuel : accepté.','Choix actuel : refusé.'],
en:['May Google Analytics count your visit? Two cookies, no advertising.','Learn more','Decline','Accept','Cookies','/en/privacy/','Current choice: accepted.','Current choice: declined.'],
zh:['是否同意 Google Analytics 统计您的访问？仅两个 Cookie，不用于广告。','了解详情','拒绝','同意','Cookie','/zh/privacy/','当前选择：已同意。','当前选择：已拒绝。']}[L]||null;
if(!T)return;
let mem=null;
const lire=()=>{try{mem=JSON.parse(localStorage.vpmesure||'null')}catch(e){}return mem&&Date.now()-mem.d<JOURS*864e5?mem.c:null},
ecrire=c=>{mem={c,d:Date.now()};try{localStorage.vpmesure=JSON.stringify(mem)}catch(e){}},
effacer=()=>{for(const x of document.cookie.split(';')){const n=x.split('=')[0].trim();if(/^_ga(_|$)/.test(n))for(const d of ['','; domain='+location.hostname,'; domain=.'+location.hostname])document.cookie=n+'=; path=/; max-age=0'+d}};
let parti=false;
function compter(){window['ga-disable-'+ID]=false;if(parti||location.hostname!=='visitplaine.fr')return;parti=true;
  window.dataLayer=window.dataLayer||[];const g=window.gtag=function(){dataLayer.push(arguments)};
  g('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});
  // l'adresse envoyée ne contient ni la commune ni les envies du visiteur, seulement l'origine des campagnes
  const q=new URLSearchParams(location.search),u=new URLSearchParams();q.forEach((v,k)=>{if(/^utm_/.test(k))u.set(k,v)});
  let r=document.referrer;try{const v=new URL(r);if(v.host===location.host)r=v.origin+v.pathname}catch(e){}
  // « set » et non « config » : Google ignore ces réglages quand ils sont donnés dans « config » (vérifié le 31/12/2026)
  g('set',{page_location:location.origin+location.pathname+(u+''?'?'+u:''),page_referrer:r,allow_google_signals:false,allow_ad_personalization_signals:false,cookie_expires:JOURS*86400});g('js',new Date());g('config',ID);
  const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.append(s)}
function choisir(c){ecrire(c);if(c==='oui')compter();else{window['ga-disable-'+ID]=true;effacer()}}
let B=null,retour=null;
function fermer(){if(B){B.remove();B=null;if(retour)retour.focus();retour=null}}
function ouvrir(depuis){if(B)return;retour=depuis||null;const c=lire();B=document.createElement('section');B.id='mesure';B.setAttribute('aria-label',T[4]);
  const p=document.createElement('p'),a=document.createElement('a'),d=document.createElement('div');a.href=T[5];a.textContent=T[1];
  p.append(T[0]+(depuis&&c?' '+T[c==='oui'?6:7]:'')+' ',a);
  for(const[t,v]of[[T[2],'non'],[T[3],'oui']]){const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=()=>{choisir(v);fermer()};d.append(b)}
  B.append(p,d);document.body.append(B);if(depuis)d.firstChild.focus()}
const c=lire();
if(c==='oui')compter();else{effacer();
  // la question attend que le visiteur commence à descendre : elle ne cache jamais la première image ni son titre
  if(!c){const f=()=>{if(lire())removeEventListener('scroll',f);else if(scrollY>240||document.documentElement.scrollHeight-innerHeight<=240){removeEventListener('scroll',f);ouvrir()}};addEventListener('scroll',f,{passive:true});f()}}
// pour changer d'avis : un lien « Cookies » en bas de chaque page, à côté de Confidentialité
document.querySelectorAll('footer a[href$="'+T[5]+'"]').forEach(a=>{const b=a.cloneNode(false);b.href='#mesure';b.textContent=T[4];b.setAttribute('role','button');b.removeAttribute('aria-current');b.onclick=e=>{e.preventDefault();ouvrir(b)};a.after(' ',b)});
document.querySelectorAll('[data-mesure]').forEach(b=>b.onclick=()=>ouvrir(b))})();
