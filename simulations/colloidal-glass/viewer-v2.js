'use strict';
const $ = s => document.querySelector(s);
const canvases = [...document.querySelectorAll('article canvas')];
const panels = canvases.map(canvas => ({
  canvas, camera: {yaw:.15, pitch:-.24,zoom:1}, output: canvas.nextElementSibling, layer: document.createElement('canvas')
}));
const cache = new Map();
const colors = ['#728c9b','#ff9a48','#47dfcb','#e477a5','#e7bf62','#729ee6','#b992ea'];
const sprites = colors.map(color => {
  const c = document.createElement('canvas');
  c.width = c.height = 80;
  const ctx = c.getContext('2d');
  const g = ctx.createRadialGradient(25,22,1,38,37,40);
  [[0,'#ffffff'],[.12,'#f1f3ea'],[.27,color],[.6,color],[1,'#16212c']].forEach(([s,v])=>g.addColorStop(s,v));
  ctx.fillStyle=g; ctx.beginPath(); ctx.arc(40,40,38,0,2*Math.PI); ctx.fill();
  return c;
});
async function data(name) {
  if (!cache.has(name)) cache.set(name,(async()=>{
    const response=await fetch('simulations/colloidal-glass/'+name+'-v2.dat');
    if (!response.ok) throw Error('HTTP '+response.status);
    const stream=response.body.pipeThrough(new DecompressionStream('gzip'));
    return new Response(stream).json();
  })());
  try {return await cache.get(name);} catch(e){cache.delete(name);throw e;}
}
function decode(s) {
  if(s.xyz) return s;
  const b=Uint8Array.from(atob(s.track), c=>c.charCodeAt(0));
  const v=new DataView(b.buffer), stride=s.labels.length*3;
  s.xyz=new Int16Array(b.length/2);
  for(let i=0;i<s.xyz.length;i++) s.xyz[i]=v.getInt16(i*2,true)+(i>=stride?s.xyz[i-stride]:0);
  return s;
}
let scenes=[], time=0, running=false, last=0, generation=0, orbit=false;
let half=[5,5,1.5];
const clamp=v=>Math.max(0,Math.min(1,v));
function renderLayer(canvas,s,f,map,arrows,{yaw,pitch,zoom}) {
  const ctx=canvas.getContext('2d'),w=canvas.width,h=canvas.height;
  ctx.fillStyle='#0a1923';ctx.fillRect(0,0,w,h);
  const scale=Math.min(w,h)*.46*zoom/Math.hypot(...half);
  const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
  function project(x,y,z){
    const a=x*cy+z*sy,b=z*cy-x*sy;
    return [w/2+a*scale,h/2-(y*cp+b*sp)*scale,b*cp-y*sp];
  }
  const corners=Array.from({length:8},(_,i)=>project(...half.map((v,j)=>v*(i&(1<<j)?1:-1))));
  canvas.projectedCorners=corners;
  function line(a,b){ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);}
  ctx.strokeStyle='#385262';ctx.lineWidth=Math.max(1,scale*.025);ctx.beginPath();
  corners.forEach((p,i)=>{for(const bit of [1,2,4])if(!(i&bit))line(p,corners[i|bit]);});ctx.stroke();
  const n=s.labels.length,stride=n*3,xyz=s.xyz,fr=s.fraction;
  let hi=1;while(hi<fr.length-1 && fr[hi]<f)hi++;
  const alpha=clamp((f-fr[hi-1])/(fr[hi]-fr[hi-1])), points=new Array(n), list=[];
  const slice=Number($('#slice').value), cut=half[2]*slice/100;
  for(let i=0;i<n;i++){
    const start=i*3,a=(hi-1)*stride+start,b=a+stride;
    if(slice<100 && Math.abs(xyz[start+2])>cut*1000)continue;
    if((alpha<1 && xyz[a]===-30000)||(alpha>0 && xyz[b]===-30000))continue;
    const pos=[0,1,2].map(j=>(xyz[a+j]+alpha*(xyz[b+j]-xyz[a+j]))*.001);
    const p=project(...pos);p.push(i);points[i]=p;list.push(p);
  }
  list.sort((a,b)=>a[2]-b[2]);
  const size=scale*.93;
  for(const p of list){
    const label=s.labels[p[3]];
    ctx.globalAlpha=label?1:(map ? .17 : .42);
    ctx.drawImage(sprites[label?1+(label-1)%(colors.length-1):0],p[0]-size/2,p[1]-size/2,size,size);
  }
  ctx.globalAlpha=1;
  if(map){
    ctx.lineWidth=Math.max(1,scale*.044);ctx.strokeStyle='rgba(255,224,170,.66)';ctx.beginPath();
    for(const [i,j] of s.edges)if(points[i]&&points[j])line(points[i],points[j]);
    ctx.stroke();
  }
  if(arrows>0){
    ctx.globalAlpha=arrows;ctx.strokeStyle='#fff7db';ctx.lineWidth=Math.max(1.4,scale*.055);
    ctx.beginPath();
    for(const p of list){
      const i=p[3];if(!s.labels[i])continue;
      const a=i*3,b=(fr.length-1)*stride+a;
      const q=project(...[0,1,2].map(j=>(xyz[a+j]+3*(xyz[b+j]-xyz[a+j]))*.001));
      const angle=Math.atan2(q[1]-p[1],q[0]-p[0]), tip=Math.min(scale*.22,Math.hypot(q[0]-p[0],q[1]-p[1])*.42);
      line(p,q);for(const t of [-.52,.52])line(q,[q[0]-tip*Math.cos(angle+t),q[1]-tip*Math.sin(angle+t)]);
    }
    ctx.stroke();ctx.globalAlpha=1;
  }
}
function draw(){
  const mix=clamp((time-25)/2);
  scenes.forEach((s,i)=>{
    const {canvas:c,layer}=panels[i],dpr=Math.min(devicePixelRatio,2);
    const w=Math.round(c.clientWidth*dpr),h=Math.round(c.clientHeight*dpr);
    if(c.width!==w||c.height!==h){c.width=w;c.height=h;}
    renderLayer(c,s,mix===1?0:clamp(time/24),mix===1,clamp(time-32),panels[i].camera);
    if(mix>0&&mix<1){
      if(layer.width!==w||layer.height!==h){layer.width=w;layer.height=h;}
      renderLayer(layer,s,0,true,0,panels[i].camera);
      const ctx=c.getContext('2d');ctx.globalAlpha=mix;ctx.drawImage(layer,0,0);ctx.globalAlpha=1;
    }
  });
  $('#slider').value=Math.round(time*100);
  $('#clock').textContent=time.toFixed(1)+' / 40 s';
  $('#play').textContent=running?'Pause':'Play';
  for(const button of document.querySelectorAll('[data-at]'))button.setAttribute('aria-pressed',Number(button.dataset.at)===(time<26?0:time<32?28:34));
}
function tick(now){
  if(running&&scenes.length){
    const dt=last?(now-last)/1000:0;time=Math.min(40,time+dt);
    if(orbit)for(const {camera} of panels){camera.yaw+=dt*.075;camera.pitch+=.08*(Math.sin(time*.15)-Math.sin((time-dt)*.15));}
    if(time>=40)running=false;draw();
  }
  last=now;requestAnimationFrame(tick);
}
async function select(){
  const id=++generation, mode=$('#view').value, origin=Number($('#origin').value)-1;
  running=false;scenes=[];$('#status').textContent='Loading particle trajectories…';
  $('#tempLabel').hidden=mode!=='ka';panels[1].canvas.closest('article').hidden=mode==='field';
  $('.panels').classList.toggle('single',mode==='field');
  try{
    const base=await data('paired');
    const group=mode==='ka'?(await data('ka'))[$('#temp').value]:mode==='field'?await data('field'):base.groups.bd;
    if(id!==generation)return;
    scenes=(mode==='field'?[group]:[base.groups.experiment,group]).map(g=>decode(g.scenes[origin]));
    half=mode==='field'?[14.5,14,2.2]:[5,5,1.5];
    $('#modelName').textContent=mode==='ka'?'Binary Lennard–Jones · T = '+group.temperature:'Brownian dynamics';
    scenes.forEach((s,i)=>{
      const fast=s.labels.filter(Boolean).length,big=s.labels.filter(x=>x===1).length;
      panels[i].output.textContent=(i?'Start step '+s.time:'Start '+(18*s.time).toLocaleString()+' s')+' · '+s.labels.length.toLocaleString()+' particles · '+fast+' fast · largest cluster '+big+' · '+s.fraction.length+' time points';
    });
    $('#status').textContent=mode==='ka'?'Matched MSD · experiment '+(base.target/(2.36**2)).toFixed(5)+' d² · simulation '+group.msd.toFixed(5)+' σAA²':mode==='bd'?'Matched MSD · experiment '+base.target.toFixed(4)+' μm² · simulation '+base.modelMSD.toFixed(4)+' μm²':'Full confocal field · pooled fast-particle threshold '+group.threshold.toFixed(3)+' μm';
    time=0;running=true;last=performance.now();draw();
  }catch(e){if(id===generation)$('#status').textContent='Could not load trajectories. Reload to retry. '+e.message;}
}
for(const id of ['view','origin','temp'])$('#'+id).onchange=select;
$('#play').onclick=()=>{if(!scenes.length)return;if(time===40)time=0;running=!running;last=performance.now();draw();};
$('#restart').onclick=()=>{time=0;running=true;last=performance.now();draw();};
$('#slider').oninput=e=>{running=false;time=Number(e.target.value)/100;draw();};
for(const button of document.querySelectorAll('[data-at]'))button.onclick=()=>{time=Number(button.dataset.at);running=true;last=performance.now();draw();};
$('#slice').oninput=e=>{$('#pct').textContent=e.target.value+'%';draw();};
$('#orbit').onclick=()=>{orbit=!orbit;$('#orbit').setAttribute('aria-pressed',orbit);};
// Test the projected faces in screen space, allowing a small touch margin.
function nearCube(canvas,x,y){
  const corners=canvas.projectedCorners;
  if(!corners)return false;
  const rect=canvas.getBoundingClientRect(), ratio=canvas.width/rect.width;
  x=(x-rect.left)*ratio;y=(y-rect.top)*ratio;
  const ctx=canvas.getContext('2d');
  ctx.save();ctx.lineWidth=24*ratio;ctx.lineJoin='round';
  const hit=[[0,1,3,2],[4,5,7,6],[0,1,5,4],[2,3,7,6],[0,2,6,4],[1,3,7,5]].some(face=>{
    const path=new Path2D();
    face.forEach((i,k)=>{const [a,b]=corners[i];if(k)path.lineTo(a,b);else path.moveTo(a,b);});
    path.closePath();
    return ctx.isPointInPath(path,x,y)||ctx.isPointInStroke(path,x,y);
  });
  ctx.restore();return hit;
}
for(const {canvas,camera} of panels){
  const points=new Map();
  let gesture=null;
  function distance(){
    const [a,b]=points.values();
    return Math.hypot(a.x-b.x,a.y-b.y);
  }
  canvas.onpointerdown=e=>{
    if(e.button!==0 || points.size>=2)return;
    const x=e.clientX,y=e.clientY;
    points.set(e.pointerId,{x,y});
    canvas.setPointerCapture(e.pointerId);
    if(points.size===2){
      gesture={mode:'pinch',span:Math.max(1,distance()),zoom:camera.zoom};
    }else{
      const background=e.pointerType==='touch' && !nearCube(canvas,x,y);
      gesture={mode:background?'pending':'rotate',x,y,stamp:e.timeStamp};
    }
  };
  canvas.onpointermove=e=>{
    const prev=points.get(e.pointerId);
    if(!prev)return;
    const x=e.clientX,y=e.clientY;
    points.set(e.pointerId,{x,y});
    if(gesture.mode==='hold')return;
    if(gesture.mode==='pinch'){
      camera.zoom=Math.max(.4,Math.min(4,gesture.zoom*distance()/gesture.span));
      draw();return;
    }
    let dx=x-prev.x,dy=y-prev.y;
    if(gesture.mode==='pending'){
      dx=x-gesture.x;dy=y-gesture.y;
      const elapsed=Math.max(1,e.timeStamp-gesture.stamp);
      if(Math.abs(dy)>=18 && Math.abs(dy)>1.4*Math.abs(dx) && Math.abs(dy)/elapsed>=.35){
        gesture.mode='scroll';
      }else if(Math.hypot(dx,dy)>=5 && (elapsed>=100 || Math.abs(dx)>=18 || Math.hypot(dx,dy)>=36)){
        gesture.mode='rotate';
      }else{return;}
    }
    if(gesture.mode==='scroll'){window.scrollBy(0,-dy);return;}
    camera.yaw+=dx*.009;
    camera.pitch=Math.max(-1.5,Math.min(1.5,camera.pitch+dy*.009));
    draw();
  };
  function endGesture(e){
    if(!points.delete(e.pointerId))return;
    gesture=points.size?{mode:'hold'}:null;
  }
  canvas.onpointerup=canvas.onpointercancel=canvas.onlostpointercapture=endGesture;
}
window.addEventListener('resize',draw);
document.addEventListener('visibilitychange',()=>{last=performance.now();});
select();requestAnimationFrame(tick);
