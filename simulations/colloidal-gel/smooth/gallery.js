'use strict'
const el=id=>document.getElementById(id), log=Math.log10, N=13213,L=60/1.12
const runs=JSON.parse(el('records').textContent),cv=el('film'),g=cv.getContext('2d')
const fmt=n=>Number(n.toPrecision(3)).toString(),pct=n=>(100*n/N).toFixed(2)+'%'
const axes=m=>['x','y','z'].filter((_,k)=>m&(1<<k)).join('')
const msec=90000,substeps=4,segments=120*substeps
function elevation(t){return .09+.88*Math.sin(2*Math.PI*t/54000+.31)}
function timestamp(ms){const sec=Math.floor(ms/1000);return Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0')}
let T,blob,time=0,turn=0,yaw=0,tilt=0,section=1,go=true,orbit=true,drag,last,dirty=true,prev=-1
const col=['#477fc5','#4797cf','#4aaad3','#4fc0d9','#58d0d5','#65dfd7','#84eadb','#afeedc','#f7e4b0','#ffda91','#ffcc72','#ffb45d','#ff9c55','#ff884e','#ff7847','#ff6240']
const palette=Array.from({length:256},(_,k)=>{
 const f=k/17,i=Math.min(14,Math.floor(f)),v=f-i
 return '#'+[1,3,5].map(j=>Math.round((1-v)*parseInt(col[i].slice(j,j+2),16)+v*parseInt(col[i+1].slice(j,j+2),16)).toString(16).padStart(2,'0')).join('')
})
const atlas=document.createElement('canvas');atlas.width=atlas.height=16*48
palette.forEach((color,k)=>{
 const c=document.createElement('canvas');c.width=c.height=48
 const b=c.getContext('2d'),grad=b.createRadialGradient(16,13,1,24,24,24)
 grad.addColorStop(0,'#fffced');grad.addColorStop(.16,color);grad.addColorStop(.54,color);grad.addColorStop(1,'#10192b')
 b.fillStyle=grad;b.beginPath();b.arc(24,24,23.9,0,2*Math.PI);b.fill()
 b.fillStyle='#ffffffaa';b.beginPath();b.ellipse(15,12,5,2,-.6,0,2*Math.PI);b.fill();atlas.getContext("2d").drawImage(c,(k%16)*48,(k>>4)*48)
})
const X=new Float32Array(N),Y=new Float32Array(N),bins=new Int32Array(512),links=new Int32Array(N)
const A=new Float32Array(N*4),B=A.slice(),C=A.slice(),D=A.slice()
const massLUT=Float32Array.from({length:N+1},(_,m)=>255*Math.log2(Math.max(m,1))/Math.log2(N))
let filtered,serial=0,ready=false
async function decode(name){
 const raw=atob(el('xyz-'+name).textContent),bytes=new Uint8Array(raw.length)
 for(let n=0;n<bytes.length;n++)bytes[n]=raw.charCodeAt(n)
 const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))
 const packed=new Uint8Array(await new Response(stream).arrayBuffer())
 if(packed.length!==121*8*N)throw Error('Incomplete trajectory')
 const result=new Uint16Array(121*N*4)
 for(let f=0;f<=120;f++)for(let k=0;k<4;k++){
  let p=(8*f+2*k)*N,idx=4*f*N+k
  for(let n=0;n<N;n++,idx+=4)result[idx]=(packed[p+n]|packed[p+n+N]<<8)+(f?result[idx-4*N]:0)
 }
 return result
}
function filter(){
 const r=new Float32Array(121*N)
 for(let j=0;j<r.length;j++)r[j]=massLUT[blob[4*j+3]]
 const out=r.slice()
 // Symmetric Gaussian in playback time. Preserve exact endpoint colors.
 for(let i=1;i<120;i++){
  let sum=0
  out.fill(0,i*N,(i+1)*N)
  for(let z=-5;z<=5;z++){
   const w=Math.exp(-.5*(z/1.55)**2),k=Math.min(120,Math.max(0,i+z))*N
   sum+=w
   for(let j=0;j<N;j++)out[i*N+j]+=r[k+j]*w
  }
  for(let j=0;j<N;j++)out[i*N+j]/=sum
 }
 return out
}
const delta=(x,y)=>((y-x+32768)&65535)-32768
const tangent=(x,y)=>x*y<=0?0:2*x*y/(x+y)
function unpack(i,q=0){
 // Restrict the original Hermite curve to quarter q without refitting it.
 const phase=q/substeps,v=1/substeps
 const step=N*4
 for(let n=0;n<N;n++)for(let k=0;k<4;k++){
  const m=n*4+k,j=i*step+m,u=i*N+n
  let a,b,c,d
  if(k<3){
   a=blob[j];b=delta(a,blob[j+step])
   c=i?tangent(delta(blob[j-step],a),b):b
   d=i<119?tangent(b,delta(blob[j+step],blob[j+step*2])):b
  }else{
   a=filtered[u];b=filtered[u+N]-a
   c=i?tangent(a-filtered[u-N],b):b
   d=i<119?tangent(b,filtered[u+2*N]-filtered[u+N]):b
  }
  const c2=3*b-2*c-d,c3=c+d-2*b
  A[m]=a+phase*(c+phase*(c2+phase*c3))
  B[m]=v*(c+phase*(2*c2+3*phase*c3))
  C[m]=v*v*(c2+3*phase*c3)
  D[m]=v*v*v*c3
 }
}
function at(m,s){return A[m]+s*(B[m]+s*(C[m]+s*D[m]))}
function wrap(v){return (v+65536)%65536/65536-.5}
function draw(){
 const exact=el("exact").checked
 let frame=segments*time/msec
 if(exact)frame=Math.round(frame/substeps)*substeps
 const f=frame/substeps,i=Math.min(segments-1,Math.floor(frame)),s=frame-i
 if(i!==prev){unpack(Math.floor(i/substeps),i%substeps);prev=i}
 let th=yaw-.54+turn,ph=tilt+elevation(turn/.000056),c=Math.cos(th),h=Math.sin(th),d=Math.cos(ph),l=Math.sin(ph)
 let W=cv.width,K=W*.552*zoom,r=K/L
 g.clearRect(0,0,W,W)
 let corners=[]
 for(let j=0;j<8;j++){
  let x=(j&1)-.5,y=((j>>1)&1)-.5,z=(((j>>2)&1)-.5)*section,v=c*z-h*x
  corners.push([W/2+K*(c*x+h*z),W/2+K*(d*y-l*v),l*y+d*v])
 }
 function cage(front){
  g.strokeStyle=front?'#b5e8f2a0':'#b5e8f24a';g.lineWidth=1.4
  g.beginPath()
  for(let j=0;j<8;j++)for(let bit=1;bit<=4;bit*=2)if(!(j&bit)){
   let A=corners[j],B=corners[j+bit]
   if((A[2]+B[2]>=0)===front){g.moveTo(A[0],A[1]);g.lineTo(B[0],B[1])}
  }
  g.stroke()
 }
 cage(false);bins.fill(-1)
 for(let n=0,m=0;n<N;n++,m+=4){
  let z=wrap(at(m+2,s));if(Math.abs(z)>section*.5)continue
  let x=wrap(at(m,s)),y=wrap(at(m+1,s)),v=c*z-h*x
  X[n]=W/2+K*(c*x+h*z);Y[n]=W/2+K*(d*y-l*v)
  let bin=256+Math.floor(280*(l*y+d*v));links[n]=bins[bin];bins[bin]=n
 }
 let offset=Math.round(f)*N*4
 for(let z=0;z<512;z++){
  g.globalAlpha=Math.min(1,.58+.0012*z)
  for(let n=bins[z];n>=0;n=links[n]){
   const j=n*4+3
   const index=Math.round(exact?massLUT[blob[offset+j]]:at(j,s))
   g.drawImage(atlas,(index&15)*48,(index>>4)*48,48,48,X[n]-r/2,Y[n]-r/2,r,r)
  }
 }
 g.globalAlpha=1;cage(true)
 const row=T.curve[Math.round(f)]
 el('mass').textContent=row[1].toLocaleString('en-US');el('frac').textContent=pct(row[1])
 el('state').textContent='Faces  '+(row[3]==='-'?'—':row[3])+'   ·   Periodic wrap  '+(axes(row[2])||'—')
 el('seek').value=Math.round(frame);el('clock').textContent=row[0].toLocaleString('en-US')+' · '+timestamp(time)+' / 1:30'
}
function plot(id,x,series,label,logs=false){
 const tr=v=>logs?log(Math.max(v,1e-10)):v
 let lo=logs?Math.floor(tr(Math.min(...series.flat()))):0,hi=logs?Math.ceil(tr(Math.max(...series.flat()))):Math.max(...series.flat())*1.08
 if(hi===lo)hi=lo+1
 const px=v=>54+260*(tr(v)-tr(x[0]))/(tr(x.at(-1))-tr(x[0])),py=v=>148-130*(v-lo)/(hi-lo)
 let svg=''
 for(let i=0;i<=2;i++){
  let v=lo+(hi-lo)*i/2,Y=py(v)
  svg+='<path d="M54 '+Y+'H314" stroke="#304754"/><text x="48" y="'+(Y+4)+'" text-anchor="end">'+fmt(logs?10**v:v)+'</text>'
 }
 for(let j of [0,x.length-1])svg+='<text x="'+px(x[j])+'" text-anchor="'+(j?'end':'start')+'" y="165">'+x[j]+'</text>'
 series.forEach((arr,k)=>{
  let pts=arr.map((v,j)=>px(x[j])+','+py(tr(v))).join(' ')
  svg+='<polyline fill="none" stroke="'+(k?'#6fbccc':'#ffd391')+'" stroke-width="2" points="'+pts+'"/>'
 })
 el(id).innerHTML=svg+'<text x="184" y="185" text-anchor="middle">'+label+'</text>'
}
function sync(){
 el('play').textContent=go?'Pause':'Play';el('orbit').setAttribute('aria-pressed',String(orbit));el('orbit').textContent=orbit?'Orbit on':'Orbit off';dirty=true
}
function restart(){
 time=turn=yaw=tilt=0;zoom=1;prev=-1;section=1;el('slice').value=100;el('amount').textContent='100%';go=orbit=true;last=undefined;sync()
}
async function choose(j){
 const request=++serial
 ready=false;el('run').value=j;el('state').textContent='Loading 121 configurations…'
 try{
  const next=await decode(runs[j].name)
  if(request!==serial)return
  blob=next;filtered=filter();T=runs[j];ready=true
 }catch(err){
  if(request===serial)el('state').textContent='Unable to unpack data. Open in a current browser. '+err.message
  return
 }
 el('width').textContent=(1120*T.w).toFixed(2)+' nm';el('virial').textContent=fmt(T.b2)
 Array.from(el('rows').children).forEach((r,i)=>r.classList.toggle('active',i===j))
 plot('grow',T.curve.map(r=>r[0]),[T.curve.map(r=>100*r[1]/N)],'MC sweeps')
 plot('motion',T.lags,[T.msd],'lag / sweeps',true)
 plot('sq',Array.from({length:10},(_,i)=>i+1),[T.sq.at(-1),T.sq[0]],'qL / 2π')
 const first=T.curve.find(r=>r[2]),end=T.curve.at(-1)
 el('reading').textContent=(first?'First sampled periodic wrap at sweep '+first[0]+'. ':'No periodic wrap was observed. ')+
 'Final largest cluster: '+end[1].toLocaleString('en-US')+' particles at the well cutoff and '+T.end116.toLocaleString('en-US')+' at 1.16d. Late MSD rises from '+fmt(T.msd[0])+' to '+fmt(T.msd.at(-1))+' d².'
 restart()
}
runs.forEach((t,i)=>{
 const row=t.curve.at(-1),label=100*t.w,depth=Number(t.e.toFixed(4))
 el('run').add(new Option(label.toFixed(1)+'%   /   '+depth+'   /   '+t.seed+'   ·   '+row[0]/1000+'k sweeps',i))
 const tr=document.createElement('tr')
 tr.innerHTML=[label.toFixed(1)+'%',depth,t.seed,row[0],fmt(t.b2),row[1],pct(row[1]),t.curve.filter(r=>r[3]!=='-').length,t.curve.filter(r=>r[2]).length,'<button aria-label="Load '+t.name+'">Load ↗</button>'].map(s=>'<td>'+s+'</td>').join('')
 tr.onclick=()=>{choose(i);window.scrollTo(0,0)};el('rows').append(tr)
})
el('exact').onchange=()=>dirty=true
el('run').onchange=e=>choose(+e.target.value)
el('play').onclick=()=>{if(time>=msec&&!go){restart();return}go=!go;last=undefined;sync()}
el('reset').onclick=restart
el('home').onclick=()=>{turn=yaw=tilt=0;zoom=1;section=1;el('slice').value=100;el('amount').textContent='100%';dirty=true}
el('orbit').onclick=()=>{orbit=!orbit;sync()}
el('seek').oninput=e=>{time=msec*e.target.value/segments;go=false;sync()}
el('slice').oninput=e=>{section=e.target.value/100;el('amount').textContent=e.target.value+'%';dirty=true}
const pointers=new Map()
let zoom=1, pinch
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
    startZoom = getZoom();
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
enableTrackpadZoom(cv, () => zoom, value => { zoom=value; dirty=true }, () => pointers.size >= 2)
function span(){
 const [a,b]=pointers.values()
 return Math.hypot(a.x-b.x,a.y-b.y)
}
function beginGesture(){
 drag=null;pinch=null
 if(pointers.size===2)pinch={span:Math.max(1,span()),zoom}
 else if(pointers.size===1){
  const [p]=pointers.values()
  drag=[p.x,p.y,yaw,tilt]
 }
}
cv.onpointerdown=e=>{
 if(pointers.size>=2)return
 cv.setPointerCapture(e.pointerId)
 pointers.set(e.pointerId,{x:e.clientX,y:e.clientY})
 beginGesture()
}
cv.onpointermove=e=>{
 if(!pointers.has(e.pointerId))return
 pointers.set(e.pointerId,{x:e.clientX,y:e.clientY})
 if(pinch)zoom=Math.max(1,Math.min(24,pinch.zoom*span()/pinch.span))
 else if(drag){
  const k=4/cv.clientWidth
  yaw=drag[2]+(e.clientX-drag[0])*k
  tilt=drag[3]+(drag[1]-e.clientY)*k
 }
 dirty=true
}
function endGesture(e){
 if(pointers.delete(e.pointerId))beginGesture()
}
cv.onpointerup=cv.onpointercancel=cv.onlostpointercapture=endGesture
function run(now){
 if(ready&&(last===undefined||now-last>=15||dirty)){
  const dt=last===undefined?0:Math.max(0,now-last);last=now
  if(go){time=Math.min(msec,time+dt);if(orbit&&!pointers.size)turn+=.000056*dt}
  if(go||dirty)draw();dirty=false
 }
 requestAnimationFrame(run)
}
document.addEventListener('visibilitychange',()=>{last=undefined})
if('scrollRestoration'in history)history.scrollRestoration='manual'
window.addEventListener('load',()=>{choose(Math.max(0,runs.findIndex(r=>r.name==='0.059_7_42')));requestAnimationFrame(run)},{once:true})
