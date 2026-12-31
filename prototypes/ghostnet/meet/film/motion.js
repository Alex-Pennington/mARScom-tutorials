const $=id=>document.getElementById(id),duration=81;
const names=['First look','The station','No radio','Practice copy','New message','Local check','Your report'];
const times=[0,4.75,15.85,29.9,50.4,57.7,71.65,81];
const notes=[
 [0,'Without a radio?','Can you practice handling radio messages on a computer? Let’s try it with a message we made up.'],
 [4.75,'Meet mARScom','One Linux computer runs the software for a high-frequency <b>(HF)</b> radio station.'],
 [10.6,'One operator screen','Use the keyboard to set up the station, write messages and check incoming traffic.'],
 [15.85,'Independent preview','The <b>GhostNet technical preview</b> asks what a new operator can do locally on a spare Linux computer.'],
 [20.15,'No radio connected','This is <b>TEST-A</b>, a fictitious station. All radio hardware stays disconnected.'],
 [24.4,'Check radio silence','Find <b>radio silence ON (EMCON)</b> in the status strip. Leave it on for the entire exercise.'],
 [29.9,'Open Practice traffic','<kbd>F8</kbd> opens <b>Station setup</b>. The <kbd>t</kbd> key opens Practice traffic. Look for the <b>OFF</b> row.'],
 [35.4,'Read the question','Press <kbd>t</kbd> again. Confirm only <b>Enter Practice traffic?</b> with <kbd>y</kbd>. Never approve a send.'],
 [38.95,'A separate copy','The <b>TRAINING</b> badge at the top right shows that we’re working with practice traffic.'],
 [44.3,'Read the band','Check that the <b>real station</b> is in radio silence. If the band does not confirm it, stop here.'],
 [50.4,'Write a practice note','<kbd>F8</kbd> leaves setup. <kbd>F2</kbd> opens a new message. <b>TRAIN-NCS</b> is the practice station.'],
 [54.25,'An invented message','<b>Lantern check</b> is our subject. The text is just one line. Everything here is fictitious.'],
 [57.7,'A local check','With <b>TRAINING</b> and real radio silence confirmed, press <span style="white-space:nowrap"><kbd>Ctrl</kbd> + <kbd>Enter</kbd></span> once.'],
 [62.2,'Look for “not sent”','Practice traffic refuses the message. If a send question appears, press <kbd>n</kbd> to decline and stop.'],
 [67.5,'That’s a pass','The help line confirms that nothing was queued for the air. This checks the local software only.'],
 [71.65,'Your observation','Your private report helps us find where the software or instructions need work.'],
 [76.4,'Before you try it','This independent preview is under review. <b>Wait for your invitation</b> and use the guide that comes with it.']
];
const stages=[[0,'ready'],[4.75,'overview'],[15.85,'home'],[31.86,'layer'],[34.48,'off'],[36.07,'enter'],[38.95,'active'],[51.94,'addr'],[53.87,'subject'],[55.0,'ready'],[62.2,'result'],[71.65,'report']];
const markers={
 home:[[15.85,1],[17,1.65,0,0,1,66,325,183],[19.35,1],[20.52,2.03,1280,0,1117,3,58,22],[22.94,1],[24.03,2.18,650,720,440,642,424,24],[28.84,1],[29.9,1.94,646,720,565,696,165,21]],
 layer:[[31.86,1],[32.25,1.91,658,696,572,545,184,21]],
 off:[[34.48,1.76,0,0,254,79,290,27]],
 enter:[[36.07,1.74,0,720,10,589,221,22],[37.82,1.74,0,720,424,588,213,24]],
 active:[[38.95,1],[39.32,2.29,1280,0,1011,3,96,22],[43.05,1],[44.5,2.14,1280,0,758,30,446,22],[49.16,1]],
 addr:[[51.94,1.65,0,0,211,96,576,29]],subject:[[53.87,1.65,0,0,211,131,576,29]],
 ready:[[0,1.75,0,0],[.48,2.25,246,154,211,168,284,30],[3.66,1.68,0,0],
 [55,1.65,0,0,211,167,576,141],[57.38,1],[58.38,1.77,0,720,10,567,156,21]],
 result:[[62.2,1.58,0,720,10,613,796,22],[63,2.38,0,720,10,613,320,22],[67.3,1.51,0,720,10,613,796,22]]
};
const cues=[[31.86,'F8'],[34.48,'t'],[36.07,'t'],[38.95,'y'],[51.17,'F8'],[51.94,'F2'],[62.2,'Ctrl + Enter']];
const steps=names.map((n,i)=>{let b=document.createElement('button'); b.innerHTML='<small>0'+(i+1)+'</small>'+n;$('steps').append(b);return b});
const frames={};
for(let n of new Set(stages.map(s=>s[1]))){
 if($(n))continue;
 const img=frames[n]=new Image();img.src='../shots/'+n+'.png';img.hidden=true;$('screens').append(img);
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
let lastNote=-1,lastKey='';
function render(t){
 const idx=Math.min(6,times.findLastIndex(a=>a<=t)),j=pick(notes,t),[start,key]=stages[pick(stages,t)];
 const graphic=!frames[key],chart=key==='overview';
 if(key!==lastKey){
  for(let [id,img] of Object.entries(frames))img.hidden=id!==key;
  $('camera').hidden=graphic;$('graphic').hidden=!graphic;$('overview').hidden=!chart;$('report').hidden=chart;
  $('mode').textContent=graphic?(chart?'Station overview':'Evaluator notes'):'Station display';
  $('info').textContent=graphic?(chart?'Software components':'Example only'):({home:'MAIN',layer:'Station setup',off:'Practice traffic',enter:'Practice traffic',active:'Practice traffic',addr:'New message',subject:'New message',ready:'New message',result:'New message'})[key]+'  /  TEST-A';
  lastKey=key;
 }
 if(j!==lastNote){
  $('stepTitle').innerText=notes[j][1];$('text').innerHTML=notes[j][2];
  $('point').hidden=t>=67.5;$('done').hidden=t<67.5;
  $('count').textContent='Part 0'+(idx+1)+' / 07';
  lastNote=j;
 }
 if(chart){
  const seg=t<8.15?0:t<9.7?1:t<11.9?2:3;
  document.querySelectorAll('.layer').forEach((a,i)=>{a.classList.toggle('live',seg===i);opacity(a,5.05+i*.28,t,.52)});
  $('signal').setAttribute('d',Array.from({length:131},(_,i)=>(i?'L':'M')+(i+5)+','+(40+Math.sin(i*.195-5*t)*(4+26*Math.pow(Math.sin(i*Math.PI/130),2)))).join(' '));
  opacity($('linux'),6.1,t,.65);$('linux').style.borderColor=seg===3?'#ffc252':'#85a590';$('bridge').style.opacity=ease((t-5.85)/.6);
 }else if(graphic){
  document.querySelectorAll('.detail').forEach((a,i)=>opacity(a,71.72+[0,.45,1.6,3.35][i],t,.42));
 }else focus(t,key);
 $('graphic').style.opacity=chart?Math.min(ease((t-4.74)/.38),ease((15.87-t)/.36)):ease((t-71.65)/.43);
 const typing=key==='ready'&&(t<4.35||t>=55&&t<57.37);
 $('reveal').hidden=$('pulse').hidden=!typing;
 if(typing){
   const n=Math.floor(26*lim(t<5?(t-.14)/2.8:(t-55)/1.45)),x=(217.1+n*9.60)/12.8;
   $('reveal').style.left=x+'%';$('reveal').style.width=(61-x)+'%';$('reveal').style.top='23.8%';
   $('pulse').style.left=x+'%';$('pulse').style.opacity=n===26&&Math.floor(t*4)%2?0:1;
 }
 const [hit,what]=cues.reduce((a,b)=>Math.abs(t-a[0])<=Math.abs(t-b[0])?a:b);
 const dt=t-hit,press=$('tap');press.hidden=dt<(hit===62.2?-1.8:hit===51.94?-.38:-.72)||dt>.29;
 if(!press.hidden){
  press.firstChild.textContent=what;press.style.bottom=hit===51.17||hit===51.94?'26%':hit===36.07?'43%':'65%';
  press.style.opacity=ease((dt+(hit===62.2?1.8:hit===51.94?.38:.72))/.14)*ease((.29-dt)/.2);
  press.style.transform='translateX(-50%) scale('+(1-.15*ease((dt+.16)/.13)*ease((.17-dt)/.18))+')';
 }
 $('portrait').style.transform='translateY('+((1-ease((t-notes[j][0])/.46))*2.8)+'%)';
 document.querySelectorAll('.sound i').forEach((e,i)=>e.style.transform='scaleY('+(0.46+Math.abs(Math.sin(t*14+1.4*i))*(meter[Math.min(meter.length-1,Math.floor(t*20))]||.08))+')');
 steps.forEach((s,i)=>{if(i===idx)s.setAttribute('aria-current','step');else s.removeAttribute('aria-current');s.style.setProperty('--p',100*lim((t-times[i])/(times[i+1]-times[i]))+'%')});
}
