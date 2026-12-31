'use strict';
const $=id=>document.getElementById(id);
const {frames}=lesson;
const voice=$('voice');
const duration=65;
const times=[0,8,15.6,25,33.1,49,56.8,65];
const changes=[0,10.8,18.45,26.95,35.12,51.65,58.65];
const targets=['','fkey-F8','action-t','action-t','confirm-yes','action-t','confirm-yes'];
const names=['Start','Station setup','Practice traffic','Turn on','Confirm on','Turn off','Confirm off'];
const titles=['Start on MAIN','Open Station setup','Find Practice traffic','Read the question','Check the badge','Leave practice','Back to your station'];
// Short narration prompts for this proof. Full T02 text is available from Lesson text.
const notes=[
 'Practice traffic lets you work with sample messages. The station keeps them separate from your own traffic.',
 'Press @ for <b>Station setup</b>. Check the label at the top left. You can only switch practice traffic on or off in this layer.',
 'Press @ for <b>Practice traffic</b>. The first row reads <b>OFF</b>. You’re still using your station’s own store.',
 'Press @ again. Look for <b>Enter Practice traffic?</b> Read it before you answer. Choosing <b>No</b> leaves things as they are.',
 'Press @ on the keyboard. Check for <b>TRAINING</b> in the title bar. Nothing you do in practice goes on the air.',
 'Press @ to go back to your own traffic. This time, the question should ask <b>Leave Practice traffic?</b>',
 'Press @ to confirm. The <b>TRAINING</b> badge disappears. The help line says practice traffic is off.'
];
const caution='<b>F11</b> here affects only the practice copy. This station is already silent. A real station outside radio silence can still transmit.';
const finished='The help line confirms that practice traffic is <b>off</b>. You’re back in your station’s own store.';
const practice=[
 'Find <b>MAIN</b> at the top left. Switch to <b>Station setup</b> to get to practice traffic.',
 'Check the <b>Station setup</b> label. Find <b>Practice traffic</b> in the action bar and open it.',
 'The first row reads <b>OFF</b>. Ask to turn practice traffic on.',
 'Check that the question says <b>Enter Practice traffic?</b> Confirm it on the keyboard.',
 'Look for the <b>TRAINING</b> badge. F11 affects only the practice copy. A real station outside radio silence can still transmit. Now leave practice.',
 'Check that the question says <b>Leave Practice traffic?</b> Confirm it to return to your own traffic.',
 finished
];
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
const movie=new URLSearchParams(location.search).has('film');
if(movie) document.body.classList.add('film');
let zoom=!reduced.matches,trying=false,position=0,step=0,shown=0,practiceIndex=0,playing=false,raf=0;
const shotNodes=[],tabs=[];
const fmt=t=>Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0');
const pad=n=>String(n).padStart(2,'0');
const clamp=(n,a=0,b=1)=>Math.max(a,Math.min(b,n));
const ease=x=>{x=clamp(x);return x*x*(3-2*x)};
function icon(el,id){el.querySelector('use').setAttribute('href','#'+id)}
function label(el,name){el.setAttribute('aria-label',name);el.title=name}
function keycap(n){return '<kbd>'+frames[n].show+'</kbd>'}
for(const [i,f] of frames.entries()){
 const pic=new Image();pic.src=f.image;pic.alt='mARScom simulator — '+f.screen+' · '+names[i];pic.hidden=i!==0;
 $('screens').append(pic);shotNodes.push(pic);
 const b=document.createElement('button');b.innerHTML='<small>'+pad(i+1)+'</small><span>'+names[i]+'</span>';
 label(b,'Step '+(i+1)+' • '+names[i]+' · '+fmt(times[i]));
 b.onclick=()=>go(i);$('steps').append(b);tabs.push(b);
}
// Each target is measured in the running kiosk. The camera never replaces or retypes station text.
const spots=[
 // Start, target, magnification. Zoom out before each key changes the screen.
 [[0,'rail-MAIN',1],[.65,'rail-MAIN',1.75],[3.2,'rail-MAIN',1],[5.5,'',1],[7.5,'fkey-F8',1.86]],
 [[10.8,'layer',1.12],[11.15,'layer',2.1],[14.35,'layer',1],[15.4,'action-t',1.94]],
 [[18.45,'training-on',1],[18.84,'training-on',1.93],[23.5,'training-on',1],[24.6,'action-t',1.94]],
 [[26.95,'confirm',1],[28.5,'confirm-question',1.78],[32.9,'confirm-yes',1.78]],
 [[35.12,'training',1],[35.5,'training',2.04],[37.7,'training-band',1],[40.8,'st-emcon',1.86],[45.4,'st-emcon',1],[48.6,'action-t',1.86]],
 [[51.65,'confirm',1],[52.9,'confirm-question',1.84],[56.55,'confirm-yes',1.84]],
 [[58.65,'training-on',1],[59.45,'training-on',1.7],[60.96,'training-on',1],[61.5,'help-line',1.78],[64,'help-line',1]]
];
function getCamera(i,name,z){
 if(!name)return [0,0,1];
 const [x,y,w,h]=frames[i].boxes[name];
 return [name==='confirm-yes'?0:clamp(640-(x+w/2)*z,1280*(1-z),0),clamp(360-(y+h/2)*z,720*(1-z),0),z];
}
function focus(i,t){
 const list=spots[i];
 const j=list.findLastIndex(c=>c[0]<=t);
 const [at,name,scale]=list[Math.max(j,0)];
 const target=trying?targets[i+1]||'help-line':name;
 const from=j>0?getCamera(i,list[j-1][1],list[j-1][2]):[0,0,1];
 const to=getCamera(i,name,scale);
 const alpha=j<=0?1:ease((t-at)/.78);
 const [x,y,z]=zoom&&!trying?to.map((v,k)=>from[k]+(v-from[k])*alpha):[0,0,1];
 $('camera').style.transform='translate('+(x/12.8)+'%,'+(y/7.2)+'%) scale('+z+')';
 const box=$('spot');
 box.hidden=!target;
 if(!target)return;
 const [l,u,w,h]=frames[i].boxes[target];
 const left=clamp(l-7,1,1279),top=clamp(u-5,1,719);
 const border=Math.max(1.25,2.1/z);
 Object.assign(box.style,{
    left:left/12.8+'%',top:top/7.2+'%',width:(Math.min(l+w+7,1279)-left)/12.8+'%',
    height:(Math.min(u+h+5,719)-top)/7.2+'%',borderWidth:border+'px',
    opacity:trying?1:i===0&&t<.01?.72:j===0?.88:.78+.22*ease((t-at)/.25)
 });
}
function render(t){
 position=clamp(t,0,duration);
 step=trying?practiceIndex:Math.min(6,times.findLastIndex(v=>v<=position));
 const frame=trying?step:changes.findLastIndex(v=>v<=position);
 if(frame!==shown){shotNodes[shown].hidden=true;shotNodes[frame].hidden=false;shown=frame}
 focus(shown,position);
 const ending=step===6&&(trying||position>=changes[6]+.28);
 const warn=step===4&&(trying||position>=40.1);
 const state=[step,ending,warn,trying].join(':');
 if($('stage').dataset.state!==state){
   $('stage').dataset.state=state;
   $('count').textContent=ending?'Complete':'Step '+pad(step+1)+' / 07';
   $('point').hidden=ending;$('done').hidden=!ending;
   $('stepTitle').textContent=trying?(ending?'Practice complete':names[step]):warn?'Check radio silence':ending?'Practice complete':titles[step];
   $('text').innerHTML=trying?practice[step]:warn?caution:ending?finished:notes[step].replace('@',step?keycap(step):'');
   $('practiceKey').hidden=!trying;
   if(trying)$('practiceKey').innerHTML=ending?'Try again':'Press '+keycap(step+1)+' <span>or tap here</span>';
   $('progressText').textContent='Step '+(step+1)+' / 7';
   tabs.forEach((tab,i)=>{
     if(i===step)tab.setAttribute('aria-current','step');else tab.removeAttribute('aria-current');
     tab.disabled=trying&&i>step;
   });
 }
 // The keyboard cue and every moving part share the narration clock, including on seek and pause.
 const dt=position-changes[step],keyVisible=!trying&&step>0&&dt>=-1.18&&dt<.66;
 $('tap').hidden=!keyVisible;
 if(keyVisible){
   const tap=$('tap');
   tap.firstChild.textContent=frames[step].show;
   const phase=ease((dt+1.18)/.22)*ease((.66-dt)/.24);
   const press=ease((dt+.22)/.15)*ease((.18-dt)/.19);
   tap.style.opacity=reduced.matches?1:phase;
   tap.style.bottom='68%';
   tap.style.transform='translateX(-50%) scale('+(reduced.matches?1:.9+phase*.1-press*.16)+')';
 }
 const bar=$('portrait');
 const slide=trying||reduced.matches||step===0?1:ease((position-times[step])/.48);
 bar.style.transform='translateY('+(1-slide)*4+'%)';
 const wave=!trying&&!voice.muted&&(playing||movie)&&!reduced.matches;
 document.querySelectorAll('.sound i').forEach((el,j)=>el.style.transform='scaleY('+(wave?.42+Math.abs(Math.sin(17*position+j*1.23))*.84:1)+')');
 tabs.forEach((b,i)=>{
   const part=trying?Number(i<=step):clamp((position-times[i])/(times[i+1]-times[i]));
   b.style.setProperty('--p',(part*100)+'%');
 });
 $('clock').textContent=fmt(position);
 $('seek').value=step+clamp((position-times[step])/(times[step+1]-times[step]));
 $('seek').setAttribute('aria-valuetext',fmt(position)+' of 1:05, '+names[step]);
 $('prev').disabled=step===0;
 $('next').disabled=step===6;
}
function controls(){
 const end=position>=duration;
 icon($('toggle'),trying||end?'restart':playing?'pause':'play');
 const prompt=trying?'Restart':end?'Replay':playing?'Pause':position>0?'Resume':'Play lesson';
 $('toggle').querySelector('span').textContent=prompt;
 label($('toggle'),prompt);
 $('zoom').setAttribute('aria-pressed',zoom);
 label($('zoom'),'Auto zoom '+(zoom?'on':'off'));
 icon($('mute'),voice.muted?'muted':'volume');
 label($('mute'),voice.muted?'Unmute narration':'Mute narration');
}
function tick(){
 if(!playing)return;
 render(voice.currentTime);
 if(position>=duration||voice.ended){halt();render(duration);controls();return}
 raf=requestAnimationFrame(tick);
}
function halt(){
 cancelAnimationFrame(raf);playing=false;voice.pause();
 controls();
}
function seek(t){
 t=clamp(t,0,duration);
 if(t===duration)halt();
 voice.currentTime=t;
 render(t);controls();
}
async function toggle(){
 if(trying){practiceIndex=0;render(0);controls();return}
 if(playing){halt();return}
 if(position>=duration-.01)seek(0);
 playing=true;controls();
 try{await voice.play();cancelAnimationFrame(raf);tick()}
 catch(e){if(e.name!=='AbortError'){halt();$('text').textContent='Audio playback is unavailable. Select a step below or use Try it.'}}
}
function go(i){
 if(i<0||i>6)return;
 if(trying){if(i>practiceIndex)return;practiceIndex=i;render(times[i]);controls();return}
 // A paused step shows the result of that action. During playback, include the lead-in.
 seek(playing?times[i]:[0,12.1,19.8,29.5,36.45,53.8,62.4][i]);
}
function setMode(practiceMode){
 if(trying===practiceMode)return;
 halt();trying=practiceMode;practiceIndex=0;
 document.body.classList.toggle('tryMode',trying);
 $('watch').setAttribute('aria-pressed',!trying);$('try').setAttribute('aria-pressed',trying);
 $('progressText').hidden=!trying;
 seek(0);
}
function advance(){
 if(practiceIndex===6){toggle();return}
 practiceIndex++;
 render(times[practiceIndex]);controls();
}
$('watch').onclick=()=>setMode(false);$('try').onclick=()=>setMode(true);
$('practiceKey').onclick=advance;
$('toggle').onclick=toggle;
$('prev').onclick=()=>go(step-1);$('next').onclick=()=>go(step+1);
$('seek').oninput=e=>{
 const v=Number(e.target.value),i=Math.min(6,Math.floor(v));
 seek(times[i]+(v-i)*(times[i+1]-times[i]));
};
$('mute').onclick=()=>{voice.muted=!voice.muted;controls();render(position)};
$('zoom').onclick=()=>{zoom=!zoom;controls();render(position)};
$('speed').onclick=()=>{
 const rates=[1,1.25,1.5,2,.75];
 voice.playbackRate=rates[(rates.indexOf(voice.playbackRate)+1)%rates.length];
 $('speed').textContent=voice.playbackRate+'×';
 label($('speed'),'Playback speed, '+voice.playbackRate+' times');
};
$('fullBtn').onclick=async()=>{
 try{if(document.fullscreenElement)await document.exitFullscreen();else await document.body.requestFullscreen()}
 catch{showScreen()}
};
document.addEventListener('fullscreenchange',()=>{
 icon($('fullBtn'),document.fullscreenElement?'shrink':'full');
 label($('fullBtn'),document.fullscreenElement?'Exit full screen':'Full screen');
});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing)halt()});
voice.onended=()=>{halt();render(duration);controls()};
const modal=$('modal');
modal.setAttribute('aria-labelledby','modalTitle');
let resume=false;
function show(title,html,big=false){
 resume=playing;halt();
 modal.classList.toggle('big',big);$('modalTitle').textContent=title;
 $('body').innerHTML=html;
 modal.showModal();modal.scrollTop=0;
}
modal.onclose=()=>{if(resume&&!document.hidden)toggle();resume=false};
$('close').onclick=()=>modal.close();
modal.onclick=e=>{if(e.target===modal)modal.close()};
function showScreen(){
 show('Station display · '+frames[shown].screen,'',true);
 const pic=new Image();pic.src=frames[shown].image;pic.alt=shotNodes[shown].alt;$('body').append(pic);
}
$('inspect').onclick=showScreen;
const safe=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
function para(s){return '<p>'+safe(s).replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>')+'</p>'}
const stamp='<small>T02 · Web '+lesson.web.slice(0,8)+' · Tutorials '+lesson.tutorials.slice(0,8)+'</small>';
$('read').onclick=()=>show('T02 · Practice with sample traffic',frames.map((f,i)=>'<h3>'+pad(i+1)+' &nbsp; '+names[i]+'</h3>'+para(f.text)).join('')+stamp);
$('guide').onclick=()=>{
 const section=k=>lesson.card.split('BEGIN_'+k+'\n')[1].split('\nEND')[0].trim();
 const parts=section('TEXT').split(/\n\n/).map(s=>{
  const [intro,...list]=s.split(/\n - /);
  return para(intro)+(list.length?'<ul>'+list.map(x=>'<li>'+safe(x)+'</li>').join('')+'</ul>':'');
 }).join('');
 show('Guide card · Training mode',parts+'<h3>Example</h3>'+para(section('EXAMPLE'))+stamp);
};
$('help').onclick=()=>show('Keyboard shortcuts',[
 ['Play or pause','Space'],['Previous or next step','← →'],['Mute narration','M'],['Automatic zoom','Z'],['Open the Training guide card','?'],['Close this panel','Esc']
].map(([a,k])=>'<div class="shortcut">'+a+'<kbd>'+k+'</kbd></div>').join('')+'<h3>Try it</h3>'+para('Follow the technician’s prompts. Use the indicated keys on your keyboard or tap the key below each instruction. This walkthrough uses captured screens. It cannot operate a station.'));
document.addEventListener('keydown',e=>{
 if(modal.open||e.altKey||e.metaKey||e.ctrlKey||e.repeat)return;
 const k=e.key.toLowerCase();
 if(trying&&step<6&&k===frames[step+1].key.toLowerCase()){e.preventDefault();advance();return}
 if(k==='?'){$('guide').click();return}
 if(k==='arrowleft'||k==='arrowright'){
  if(e.target===$('seek')){e.preventDefault();seek(position+(k==='arrowright'?1:-1));return}
  e.preventDefault();go(step+(k==='arrowleft'?-1:1));return;
 }
 if(trying)return;
 if(k==='m')$('mute').click();
 if(k==='z')$('zoom').click();
 if(k===' '&&(!e.target.closest('button')||e.target.closest('#toggle'))){e.preventDefault();toggle()}
});
render(0);controls();
