// compteur de visites sans cookie : la page et le domaine d'origine, rien d'autre ; « Ne pas me compter » dans Confidentialité
(function(){var K='vpcompte',L=(document.documentElement.lang||'fr').slice(0,2),T={fr:['Ne pas me compter','C’est noté, vous n’êtes plus compté. Me compter à nouveau'],en:['Don’t count me','Done, you are no longer counted. Count me again'],zh:['不要统计我的访问','已停止统计。重新统计']},t=T[L]||T.fr;
function non(){try{return localStorage.getItem(K)==='non'}catch(e){return false}}
document.querySelectorAll('[data-compte]').forEach(function(b){function m(){b.textContent=t[non()?1:0]}m();b.hidden=false;b.addEventListener('click',function(){try{non()?localStorage.removeItem(K):localStorage.setItem(K,'non')}catch(e){}m()})});
var c=document.querySelector('link[rel=canonical]');
if(!c||location.hostname!=='visitplaine.fr'||navigator.webdriver||non())return;
var r='',u=navigator.userAgent;try{var h=new URL(document.referrer).hostname;if(h!==location.hostname)r='https://'+h}catch(e){}
if(!r&&!document.referrer)r=/Instagram/.test(u)?'https://instagram.com':/FBAN|FBAV/.test(u)?'https://facebook.com':'';
function go(){fetch('https://visitplaine.goatcounter.com/count?p='+encodeURIComponent(new URL(c.href).pathname)+(r?'&r='+encodeURIComponent(r):'')+'&rnd='+Math.random().toString(36).slice(2,7),{mode:'no-cors',credentials:'omit',referrerPolicy:'no-referrer',keepalive:true}).catch(function(){})}
document.prerendering?document.addEventListener('prerenderingchange',go,{once:true}):go()})();
