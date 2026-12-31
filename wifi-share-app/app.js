document.querySelectorAll('[data-panel]').forEach(function(b){b.addEventListener('click',function(){
document.querySelectorAll('[data-panel]').forEach(function(x){x.setAttribute('aria-selected','false')});
b.setAttribute('aria-selected','true');
document.querySelectorAll('.panel').forEach(function(p){p.classList.remove('on')});
document.getElementById(b.dataset.panel).classList.add('on');});});
var s=document.getElementById('sessions'),e=document.getElementById('earn');
function calc(){var n=Math.max(0,Math.min(10000,Number(s.value)||0));e.textContent=n.toFixed(0)+' credits';}
s.addEventListener('input',calc);calc();
var at=document.getElementById('attest'),am=document.getElementById('attestMsg');
at.addEventListener('change',function(){am.textContent=at.checked?'Attestation noted on this device. Now join the waitlist as a host below.':'Host signup on the waitlist asks for this attestation. We provide the software, we do not approve any host provider arrangement.';});
var code=localStorage.getItem('wifiRef');
if(!code){code='IN-'+Math.random().toString(36).slice(2,8).toUpperCase();localStorage.setItem('wifiRef',code);}
document.getElementById('refCode').textContent=code;
var from=new URLSearchParams(location.search).get('ref');
if(from&&from!==code){localStorage.setItem('wifiRefFrom',from);document.getElementById('refFrom').textContent='Invited by '+from+'. Put that code in the waitlist form referral field.';}
var link='https://chris007hanna-cpu.github.io/wifi-share-app/?ref='+code;
document.getElementById('copyRef').addEventListener('click',function(){
navigator.clipboard.writeText(link).then(function(){document.getElementById('copyMsg').textContent='Invite link copied. '+link;});});
document.getElementById('shareRef').addEventListener('click',function(){
if(navigator.share){navigator.share({title:'WiFi Share',text:'Rideshare for internet. Free beta first. Guests use credits, hosts earn credits, businesses sponsor nodes. Join the beta list.',url:link});}
else{document.getElementById('copyMsg').textContent=link;}});
var deferred=null,ib=document.getElementById('installBtn');
window.addEventListener('beforeinstallprompt',function(ev){ev.preventDefault();deferred=ev;ib.hidden=false;});
ib.addEventListener('click',function(){if(deferred){deferred.prompt();deferred=null;ib.hidden=true;}});
if('serviceWorker' in navigator){navigator.serviceWorker.register('sw.js');}
