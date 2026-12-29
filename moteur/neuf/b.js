onglets($$('.q5 button'),b=>$$('.rep3>div').forEach(m=>m.hidden=m.id!='p-'+b.dataset.v));
onglets($$('#ici .lst button'),b=>$$('#ici .cont>div').forEach(m=>m.hidden=m.id!='e-'+b.dataset.v));
$$('.fle button').forEach((b,i)=>b.onclick=()=>$('.rail').scrollBy({left:(i?1:-1)*612}));
// ---- la carte : un point par établissement
const S=$('.terr svg'),nom=$('.nom'),an=$('.an input'),sn='http://www.w3.org/2000/svg';let f='',v='',tim;
const PT=D.e.map((e,i)=>{const c=document.createElementNS(sn,'circle');c.setAttribute('cx',e[5]);c.setAttribute('cy',e[6]);c.setAttribute('r',12+e[3]*4.4);c.onmouseenter=c.onclick=()=>montre(i);c.onmouseleave=()=>nom.hidden=true;return c});
[...D.e.keys()].sort((a,b)=>D.e[b][3]-D.e[a][3]).forEach(i=>S.append(PT[i]));
function montre(i){const e=D.e[i],r=PT[i].getBoundingClientRect(),o=$('.terr').getBoundingClientRect();nom.textContent='';nom.append(el('b',e[0]),e[2]+', depuis '+e[4]);nom.hidden=false;nom.style.left=Math.max(120,Math.min(o.width-120,r.left-o.left+r.width/2))+'px';nom.style.top=Math.max(84,r.top-o.top)+'px';PT.forEach((c,j)=>c.classList.toggle('vu',j==i))}
function carte(){const a=+an.value,ok=D.e.map(e=>(f===''||e[1]==f)&&(!v||nu(e[0]+' '+e[2]+' '+D.f[e[1]]).includes(v)));PT.forEach((c,i)=>{const s=D.e[i][4]<=a;c.style.opacity=!s?0:ok[i]?.9:.1;c.style.pointerEvents=s&&ok[i]?'':'none'});$('.an output').textContent=a;const n=D.e.filter((e,i)=>e[4]<=a&&ok[i]).length;$('#eta').textContent=n+' établissement'+(n>1?'s':'');
const u=$('#res');u.textContent='';const L=D.e.map((e,i)=>[e,i]).filter(([e,i])=>ok[i]&&e[4]<=a).sort((x,y)=>y[0][3]-x[0][3]);$('.nbr').textContent=L.length?L.length+' établissement'+(L.length>1?'s':'')+', du plus grand au plus petit':'Personne sous ce nom sur le parc.';L.forEach(([e,i])=>{const l=el('li'),b=el('button');b.append(el('b',e[0]),el('i','depuis '+e[4]),el('span',e[2]+', '+D.t[e[3]]));b.onmouseenter=b.onfocus=b.onclick=()=>montre(i);b.onmouseleave=b.onblur=()=>nom.hidden=true;l.append(b);u.append(l)})}
an.oninput=()=>{clearInterval(tim);tim=0;carte()};$('#q').oninput=e=>{v=nu(e.target.value.trim());carte()};
$$('.liste .fil button').forEach(b=>b.onclick=()=>{f=b.dataset.v;$$('.liste .fil button').forEach(x=>x.setAttribute('aria-pressed',x==b));carte()});
$('.jouer').onclick=()=>{clearInterval(tim);an.value=1985;carte();tim=setInterval(()=>{an.value=+an.value+1;carte();if(+an.value>=2026){clearInterval(tim);tim=0}},calme?0:110)};
const q=new URLSearchParams(location.search).get('q');if(q){$('#q').value=q;v=nu(q)}carte();
// ---- le trajet du matin : le dernier train qui arrive à temps, avec 25 min pour le bus et l'entrée
const duree=m=>m<60?m+' minutes':he(Math.floor(m/60)+':'+Z(m%60));
function rte(){const o=$('.rte'),g=$('#d2').value,h=mn($('#h2').value),d=[1,2,3,4,5,6,7].map(i=>plus(PA,i)).find(d=>d.getDay()>0&&d.getDay()<6&&!D.fer.includes(iso(d))),s=iso(d),l=g=='gve'?'gve-amb':'lyo-mex',G=g=='gve'?'Ambérieu':'Meximieux-Pérouges',V=g=='gve'?'Genève':'Lyon Part-Dieu',T=jourTrain(l,s).filter(t=>mn(t[1])<=h-25).slice(-3).reverse();o.textContent='';if(!T.length){o.append(el('li','Aucun train direct n’arrive assez tôt. Venez en voiture, ou commencez plus tard.'));return}
const t=T[0],li=(a,b,c)=>{const x=el('li');x.append(el('b',a),el('span',b));if(c)x.append(el('small',c));o.append(x)};li(he(t[0]),V,duree(mn(t[1])-mn(t[0]))+' de train');li(he(t[1]),G,'Puis le bus à la demande vers le parc, à réserver : 2,20 €');li(he($('#h2').value),'Au travail',jour(s,{weekday:'long',day:'numeric',month:'long'})+(T[1]?'. Train d’avant : '+he(T[1][0]):''))}
['#d2','#h2'].forEach(x=>$(x).onchange=rte);trains.then(rte).catch(()=>{$('.rte').textContent='Les horaires ne répondent pas pour l’instant.'});
