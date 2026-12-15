'use strict';
const $ = s => document.querySelector(s);
const canvases = [...document.querySelectorAll('article canvas')];
// Rows map world coordinates into the screen's right, up and depth axes.
function rotateView(camera,yaw,pitch){
  const m=camera.orientation;
  const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
  for(let i=0;i<3;i++){
    const right=m[i],up=m[i+3],depth=m[i+6];
    const nextDepth=depth*cy-right*sy;
    m[i]=right*cy+depth*sy;
    m[i+3]=up*cp+nextDepth*sp;
    m[i+6]=nextDepth*cp-up*sp;
  }
}
function initialCamera(){
  const camera={orientation:[1,0,0,0,1,0,0,0,1],zoom:1};
  rotateView(camera,.15,-.24);
  return camera;
}
const camera = initialCamera();
const panels = canvases.map(canvas => ({
  canvas, output: canvas.nextElementSibling, layer: document.createElement('canvas')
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
async function readAsset(name) {
  if (!cache.has(name)) cache.set(name,(async()=>{
    const response=await fetch('simulations/colloidal-glass/'+name);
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
let scrubPointer=null;
let scenes=[], time=0, running=false, last=0, generation=0, orbit=true;
let orbitPhase=0;
const activePointers=new Set();

const clamp=v=>Math.max(0,Math.min(1,v));
function renderLayer(canvas,s,f,map,reveal,arrows,{orientation:m,zoom}) {
  const ctx=canvas.getContext('2d'),w=canvas.width,h=canvas.height;
  ctx.fillStyle='#0a1923';ctx.fillRect(0,0,w,h);
  const half=s.half;
  const scale=Math.min(w,h)*.46*zoom/Math.hypot(...half);
  function project(x,y,z){
    const right=m[0]*x+m[1]*y+m[2]*z;
    const up=m[3]*x+m[4]*y+m[5]*z;
    return [w/2+right*scale,h/2-up*scale,m[6]*x+m[7]*y+m[8]*z];
  }
  const corners=Array.from({length:8},(_,i)=>project(...half.map((v,j)=>v*(i&(1<<j)?1:-1))));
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
    const x=p[0]-size/2,y=p[1]-size/2;
    if(!label || reveal<1){
      ctx.globalAlpha=map ? .17 : .42;
      ctx.drawImage(sprites[0],x,y,size,size);
    }
    if(label && reveal>0){
      ctx.globalAlpha=reveal;
      ctx.drawImage(sprites[1+(label-1)%(colors.length-1)],x,y,size,size);
    }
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
const motionPlaybackSeconds=24;
function draw(){
  const reveal=clamp((time-24)/2);
  const mix=clamp((time-27)/2);
  scenes.forEach((s,i)=>{
    const {canvas:c,layer}=panels[i],dpr=Math.min(devicePixelRatio,2);
    const w=Math.round(c.clientWidth*dpr),h=Math.round(c.clientHeight*dpr);
    if(c.width!==w||c.height!==h){c.width=w;c.height=h;}
    renderLayer(c,s,mix===1?0:clamp(time/motionPlaybackSeconds),mix===1,reveal,clamp(time-32),camera);
    if(mix>0&&mix<1){
      if(layer.width!==w||layer.height!==h){layer.width=w;layer.height=h;}
      renderLayer(layer,s,0,true,1,0,camera);
      const ctx=c.getContext('2d');ctx.globalAlpha=mix;ctx.drawImage(layer,0,0);ctx.globalAlpha=1;
    }
  });
  const slider=$('#slider');
  const elapsed=Math.round(clamp(time/motionPlaybackSeconds)*Number(slider.max));
  slider.value=elapsed;
  slider.setAttribute('aria-valuetext',formatNumber(elapsed)+' seconds');
  $('#clock').textContent=formatNumber(elapsed)+' / '+formatNumber(Number(slider.max))+' s';
  $('#play').textContent=running?'Pause':'Play';
  for(const button of document.querySelectorAll('[data-at]'))button.setAttribute('aria-pressed',Number(button.dataset.at)===(time<27?0:time<32?29:34));
}
function tick(now){
  const dt=last?Math.max(0,(now-last)/1000):0;
  const autoRotate=orbit && activePointers.size===0;
  if(scenes.length && (running || autoRotate)){
    if(running && scrubPointer===null){
      time=(time+dt)%40;
    }
    if(autoRotate){
      const step=Math.min(dt,.1);
      const previousTilt=.28*Math.sin(orbitPhase);
      orbitPhase=(orbitPhase+step*2*Math.PI/64)%(2*Math.PI);
      rotateView(camera,0,-previousTilt);
      rotateView(camera,step*2*Math.PI/100,.28*Math.sin(orbitPhase));
    }
    draw();
  }
  last=now;requestAnimationFrame(tick);
}
function formatNumber(n) {
  return n.toLocaleString('en-US',{maximumFractionDigits:2});
}
function withClusterOverlay(track, clusters) {
  if (track.time !== clusters.time || track.labels.length !== clusters.labels.length) {
    throw Error('Incompatible cluster data');
  }
  return {...track, labels:clusters.labels, edges:clusters.edges};
}
async function loadExperiment(aged) {
  if (aged) {
    const asset=await readAsset('glass-exp-v2.dat');
    return {scene:asset.scenes[1], half:asset.summary.half, stats:asset.stats};
  }
  const [field,weeks]=await Promise.all([readAsset('field-v2.dat'),readAsset('weeks-v2.dat')]);
  return {scene:withClusterOverlay(field.scenes[2],weeks.scenes.field[2]), half:[14.5,14,2.2], stats:weeks.stats.field};
}
function setModelLink(selector, link) {
  const anchor=$(selector);
  anchor.hidden=!link;
  if (link) {
    anchor.href=link[0];
    anchor.textContent=link[1];
  } else {
    anchor.removeAttribute('href');
    anchor.textContent='';
  }
}
const maxZoom=24;
async function select(){
  const id=++generation, mode=$('#view').value;
  const aged=mode==='glass';
  scrubPointer=null;
  $('#slider').max=aged?3000:1000;
  time=0;
  running=false;scenes=[];$('#status').textContent='Loading particle trajectories…';
  $('#fieldResults').hidden=true;
  try{
    const model=simulationModels[defaultModels[mode]];
    if (!model) throw Error('No simulation registered for '+mode);
    const [experiment,simulation]=await Promise.all([
      loadExperiment(aged), model.load({experimentId:mode,readAsset})
    ]);
    if(id!==generation)return;
    const expStats=experiment.stats;
    $('#fieldCutoff').textContent=expStats.threshold.toFixed(3);
    $('#experimentName').textContent=aged?'Confocal experiment · aged glass':'Confocal experiment · supercooled liquid';
    $('#sequenceNote').textContent=aged?'3,000 s at φ = 0.596 in 26 recorded time points':'1,008 s at φ = 0.562 in 57 recorded time points';
    const folder='simulations/colloidal-glass/'+(aged?'aged-glass':'weeks');
    $('#windowsLink').href=folder+'/windows.csv';
    $('#degreesLink').href=folder+'/figure5d.csv';
    $('#analysisLink').href='https://github.com/kisunyoon/living-math/tree/main/'+folder;
    scenes=[experiment,simulation].map(({scene,half})=>({...decode(scene),half}));
    $('#modelName').textContent=model.title;
    $('#modelRow').textContent=model.tableLabel;
    $('#modelNotes').textContent=model.notes;
    $('#modelFieldNote').textContent=model.fieldNote || '';
    setModelLink('#modelMeasurements',model.measurements);
    setModelLink('#modelReference',model.reference);
    scenes.forEach((s,i)=>{
      const fast=s.labels.filter(Boolean).length,big=s.labels.filter(x=>x===1).length;
      panels[i].output.textContent=(i && simulation.caption?simulation.caption+' · ':'')+s.labels.length.toLocaleString()+' particles · '+fast+' fast · largest cluster '+big+' · '+s.fraction.length+' time points';
    });
    $('#status').textContent=simulation.status || '';
    const cells=$('#fieldResults tbody').rows;
    [expStats,simulation.stats].forEach((result,i)=>{
      const values=[result.windows,result.median,result.maximum,result.at15+' / '+result.windows];
      values.forEach((value,j)=>cells[i].cells[j+1].textContent=value);
    });
    $('#fieldResults').hidden=false;
    time=0;running=true;last=performance.now();draw();
  }catch(e){if(id===generation)$('#status').textContent='Could not load trajectories. Reload to retry. '+e.message;}
}
$('#view').onchange=select;
$('#play').onclick=()=>{if(!scenes.length)return;running=!running;last=performance.now();draw();};
const sequenceSlider=$('#slider');
sequenceSlider.onpointerdown=e=>{
  if(!e.isPrimary || e.button!==0)return;
  scrubPointer=e.pointerId;
  sequenceSlider.setPointerCapture(e.pointerId);
};
function endScrub(e){
  if(scrubPointer!==e.pointerId)return;
  scrubPointer=null;
  last=performance.now();
}
sequenceSlider.onpointerup=sequenceSlider.onpointercancel=sequenceSlider.onlostpointercapture=endScrub;
sequenceSlider.oninput=()=>{
  if(!scenes.length)return;
  time=motionPlaybackSeconds*Number(sequenceSlider.value)/Number(sequenceSlider.max);
  last=performance.now();
  draw();
};
for(const button of document.querySelectorAll('[data-at]'))button.onclick=()=>{time=Number(button.dataset.at);running=true;last=performance.now();draw();};
$('#slice').oninput=e=>{$('#pct').textContent=e.target.value+'%';draw();};
$('#orbit').onclick=()=>{orbit=!orbit;$('#orbit').setAttribute('aria-pressed',orbit);};
function enableTrackpadZoom(canvas, getZoom, setZoom, hasTouchPoints) {
  let startZoom = null;
  const apply = value => setZoom(Math.max(1, Math.min(24, value)));
  canvas.addEventListener('wheel', event => {
    if (!event.ctrlKey) return;
    event.preventDefault();
    if (startZoom !== null || hasTouchPoints()) return;
    const unit = event.deltaMode === 1 ? 16 : event.deltaMode === 2 ? canvas.clientHeight : 1;
    apply(getZoom() * Math.exp(-event.deltaY * unit * 0.01));
  }, {passive:false});
  canvas.addEventListener('gesturestart', event => {
    event.preventDefault();
    startZoom = hasTouchPoints() ? null : getZoom();
  }, {passive:false});
  canvas.addEventListener('gesturechange', event => {
    event.preventDefault();
    if (startZoom !== null && !hasTouchPoints() && event.scale > 0) apply(startZoom * event.scale);
  }, {passive:false});
  canvas.addEventListener('gestureend', event => {
    event.preventDefault();
    startZoom = null;
  }, {passive:false});
}
for(const {canvas} of panels){
  let drag=null, pinch=null, mouseId=null;
  const touchOnly=()=>matchMedia('(hover: none) and (pointer: coarse)').matches;
  enableTrackpadZoom(canvas, () => camera.zoom, value => { camera.zoom=value; draw() },
    () => touchOnly() || activePointers.size>0);

  function rotateTo(x,y){
    rotateView(camera,(x-drag.x)*.009,(y-drag.y)*.009);
    drag={x,y};
    draw();
  }
  function updateTouch(e){
    e.preventDefault();
    const touches=e.targetTouches;
    if(touches.length)activePointers.add(canvas);
    else activePointers.delete(canvas);
    if(touches.length===1){
      const {clientX:x,clientY:y}=touches[0];
      if(e.type==='touchmove' && drag)rotateTo(x,y);
      else drag={x,y};
      pinch=null;
    }else if(touches.length===2){
      drag=null;
      const [a,b]=touches;
      const span=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);
      if(e.type==='touchmove' && pinch){
        camera.zoom=Math.max(1,Math.min(maxZoom,pinch.zoom*span/pinch.span));
        draw();
      }else pinch={zoom:camera.zoom,span:Math.max(1,span)};
    }else{
      drag=null;pinch=null;
    }
  }
  for(const event of ['touchstart','touchmove','touchend','touchcancel']){
    canvas.addEventListener(event,updateTouch,{passive:false});
  }
  canvas.onpointerdown=e=>{
    if(e.pointerType==='touch' || e.button!==0 || mouseId!==null)return;
    mouseId=e.pointerId;
    drag={x:e.clientX,y:e.clientY};
    activePointers.add(mouseId);
    canvas.setPointerCapture(mouseId);
  };
  canvas.onpointermove=e=>{
    if(e.pointerId===mouseId && drag)rotateTo(e.clientX,e.clientY);
  };
  canvas.onpointerup=canvas.onpointercancel=canvas.onlostpointercapture=e=>{
    if(e.pointerId!==mouseId)return;
    activePointers.delete(mouseId);
    mouseId=null;drag=null;
  };
}
window.addEventListener('resize',draw);
document.addEventListener('visibilitychange',()=>{last=performance.now();});
const initialView=new URLSearchParams(location.search).get('view');
if(['field','glass'].includes(initialView))$('#view').value=initialView;
select();requestAnimationFrame(tick);
