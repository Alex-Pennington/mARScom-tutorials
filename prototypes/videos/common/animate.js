const $=id=>document.getElementById(id);
$('title').textContent=title;
if(cut==='alpha') document.querySelector('.edition').textContent='PR1 · Tester guide';
$('tag').textContent=tag;
const steps=names.map((n,i)=>{let b=document.createElement('button'); b.innerHTML='<small>0'+(i+1)+'</small>'+n;$('steps').append(b);return b});
const frames={};
for(let n of new Set(stages.map(s=>s[1]))){
 if(cards[n])continue;
 const img=frames[n]=new Image();img.src='../first-five/shots/'+n+'.png';img.hidden=true;$('screens').append(img);
}
const lim=(v,a=0,b=1)=>Math.min(b,Math.max(v,a)),ease=v=>{v=lim(v);return v*v*(3-2*v)};
const pick=(a,t)=>a.findLastIndex(l=>l[0]<=t);
function camera(m){let [,z,x,y]=m;return z<=1?[0,0,1]:[lim(640-x*z,1280*(1-z),0),lim(360-y*z,720*(1-z),0),z]}
function focus(t,key){
 const plan=markers[key],i=pick(plan,t),m=plan[i],w=ease((t-m[0])/.83);
 const from=camera(plan[Math.max(i-1,0)]),to=camera(m);
 const [dx,dy,z]=to.map((v,j)=>from[j]+w*(v-from[j]));
 $('camera').style.transform='translate('+dx/12.8+'%,'+dy/7.2+'%) scale('+z+')';
 const spot=$('spot');spot.hidden=m.length<7;
 if(!spot.hidden){
 let [l,u,b,h]=m.slice(4),x=Math.max(2,l-6),y=Math.max(1,u-5);
 Object.assign(spot.style,{left:x/12.8+'%',top:y/7.2+'%',width:(Math.min(l+b+6,1279)-x)/12.8+'%',height:(Math.min(u+h+5,719)-y)/7.2+'%',borderWidth:Math.max(1,2.2/z)+'px',opacity:i===0?1:ease((t-m[0])/.2)});
 }
}
function opacity(el,a,t,delay){const v=ease((t-a)/delay);el.style.opacity=v;el.style.transform='translateY('+((1-v)*12)+'px)'}
// Re-sample every moving element at the film rate, and just the meter and progress at 8 Hz.
const moves=[
 ...notes.map(([a])=>[a,a+.5]), ...stages.map(([a])=>[a,a+.36]),
 ...Object.values(markers).flat().map(([a])=>[a,a+.88]),
 ...Object.values(cards).flatMap(c=>c[2].map(([a])=>[a,a+.5])),
 ...cues.map(([a,,,lead=.72])=>[a-lead,a+.36])
];
let lastNote=-1,lastKey='';
function render(t){
 const idx=Math.min(names.length-1,times.findLastIndex(a=>a<=t)),j=pick(notes,t),[start,key,code]=stages[pick(stages,t)];
 const card=cards[key];
 if(key!==lastKey){
  for(let [id,img] of Object.entries(frames))img.hidden=id!==key;
  $('camera').hidden=!!card;$('graphic').hidden=!card;
  $('mode').textContent=card?'Evaluator notes':'Station display';
  if(card){
   $('label').textContent=card[0];$('question').textContent=card[1];
   $('rows').innerHTML=card[2].map(([,k,v])=>'<div class="detail"><strong>'+k+'</strong><span>'+v+'</span></div>').join('');
  }
  lastKey=key;
 }
 $('pcode').textContent=code;
 if(j!==lastNote){
  $('stepTitle').innerText=notes[j][1];$('text').innerHTML=notes[j][2];lastNote=j;
 }
 $('point').hidden=t>=doneAt;$('done').hidden=t<doneAt;
 $('count').textContent='Part 0'+(idx+1)+' / 0'+names.length;
 if(card){
  const current=pick(card[2],t);
  document.querySelectorAll('.detail').forEach((a,i)=>{
   a.classList.toggle('lit',i===current);
   opacity(a,card[2][i][0],t,.42);
  });
  $('report').style.opacity=.25+.75*ease((t-start)/.32);
 }else focus(t,key);
 const press=$('tap');
 press.hidden=true;
 for(const [hit,what,bottom=65,lead=.72] of cues){
  const dt=t-hit;
  if(dt < -lead||dt>.29)continue;
  press.hidden=false;press.firstChild.textContent=what;press.style.bottom=bottom+'%';
  press.style.opacity=ease((dt+lead)/.14)*ease((.29-dt)/.2);
  press.style.transform='translateX(-50%) scale('+(1-.15*ease((dt+.16)/.13)*ease((.17-dt)/.18))+')';
 }
 $('portrait').style.transform='translateY('+((1-ease((t-notes[j][0])/.46))*2.8)+'%)';
 document.querySelectorAll('.sound i').forEach((e,i)=>e.style.transform='scaleY('+(0.46+Math.abs(Math.sin(t*14+1.4*i))*(meter[Math.min(meter.length-1,Math.floor(t*20))]||.08))+')');
 steps.forEach((s,i)=>{if(i===idx)s.setAttribute('aria-current','step');else s.removeAttribute('aria-current');s.style.setProperty('--p',100*lim((t-times[i])/(times[i+1]-times[i]))+'%')});
}
