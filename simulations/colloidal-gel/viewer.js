'use strict'
const el=id=>document.getElementById(id), log=Math.log10, N=13213,L=60/1.12
const runs=JSON.parse(el('records').textContent),cv=el('film'),g=cv.getContext('2d')
const fmt=n=>Number(n.toPrecision(3)).toString(),pct=n=>(100*n/N).toFixed(2)+'%'
const axes=m=>['x','y','z'].filter((_,k)=>m&(1<<k)).join('')
const msec=22500
let T,blob,time=0,turn=0,yaw=0,tilt=0,section=1,go=true,orbit=true,drag,last,dirty=true,prev=-1
const col=['#477fc5','#4797cf','#4aaad3','#4fc0d9','#58d0d5','#65dfd7','#84eadb','#afeedc','#f7e4b0','#ffda91','#ffcc72','#ffb45d','#ff9c55','#ff884e','#ff7847','#ff6240']
const balls=col.map(color=>{
 const c=document.createElement('canvas');c.width=c.height=48
 const b=c.getContext('2d'),grad=b.createRadialGradient(16,13,1,24,24,24)
 grad.addColorStop(0,'#fffced');grad.addColorStop(.16,color);grad.addColorStop(.54,color);grad.addColorStop(1,'#10192b')
 b.fillStyle=grad;b.beginPath();b.arc(24,24,23.9,0,2*Math.PI);b.fill()
 b.fillStyle='#ffffffaa';b.beginPath();b.ellipse(15,12,5,2,-.6,0,2*Math.PI);b.fill();return c
})
const a=new Float32Array(N*3),b=new Float32Array(N*3),tone=new Uint8Array(N),X=new Float32Array(N),Y=new Float32Array(N),bins=new Int32Array(512),links=new Int32Array(N)
function unpack(i){
 let j=i*N*5,k=j+N*5
 for(let n=0;n<N;n++,j+=5,k+=5){
  const u=blob[j]|blob[j+1]<<8|blob[j+2]<<16,v=blob[k]|blob[k+1]<<8|blob[k+2]<<16
  a[3*n]=(u&4095);a[3*n+1]=u>>>12;a[3*n+2]=blob[j+3]|(blob[j+4]&15)<<8
  b[3*n]=(v&4095);b[3*n+1]=v>>>12;b[3*n+2]=blob[k+3]|(blob[k+4]&15)<<8
  for(let m=3*n;m<3*n+3;m++)b[m]=((b[m]-a[m]+6144)&4095)-2048
  tone[n]=blob[j+4]>>4
 }
}
function wrap(v){return (v+4096)%4096/4096-.5}
function draw(){
 let f=40*time/msec;if(el("exact").checked)f=Math.round(f);let i=Math.min(39,Math.floor(f)),s=f-i
 if(i!==prev){unpack(i);prev=i}
 let th=yaw-.54+turn,ph=tilt+.36+.18*Math.sin(turn*1.4),c=Math.cos(th),h=Math.sin(th),d=Math.cos(ph),l=Math.sin(ph)
 let W=cv.width,K=W*.552,r=K/L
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
 for(let n=0,m=0;n<N;n++,m+=3){
  let z=wrap(a[m+2]+s*b[m+2]);if(Math.abs(z)>section*.5)continue
  let x=wrap(a[m]+s*b[m]),y=wrap(a[m+1]+s*b[m+1]),v=c*z-h*x
  X[n]=W/2+K*(c*x+h*z);Y[n]=W/2+K*(d*y-l*v)
  let bin=256+Math.floor(280*(l*y+d*v));links[n]=bins[bin];bins[bin]=n
 }
 let offset=(i+(s>=.5))*N*5
 for(let z=0;z<512;z++){
  g.globalAlpha=Math.min(1,.58+.0012*z)
  for(let n=bins[z];n>=0;n=links[n])g.drawImage(balls[s<.5?tone[n]:blob[offset+n*5+4]>>4],X[n]-r/2,Y[n]-r/2,r,r)
 }
 g.globalAlpha=1;cage(true)
 const row=T.curve[3*Math.round(f)]
 el('mass').textContent=row[1].toLocaleString('en-US');el('frac').textContent=pct(row[1])
 el('state').textContent='Faces  '+(row[3]==='-'?'—':row[3])+'   ·   Periodic wrap  '+(axes(row[2])||'—')
 el('seek').value=Math.round(f);el('clock').textContent=row[0].toLocaleString('en-US')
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
 time=turn=yaw=tilt=0;prev=-1;section=1;el('slice').value=100;el('amount').textContent='100%';go=orbit=true;last=undefined;sync()
}
function choose(j){
 T=runs[j];el('run').value=j
 const raw=atob(T.frames);blob=new Uint8Array(raw.length)
 for(let n=0;n<raw.length;n++)blob[n]=raw.charCodeAt(n)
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
el('play').onclick=()=>{if(time>=msec&&go===false)time=0;go=!go;sync()}
el('reset').onclick=restart
el('home').onclick=()=>{turn=yaw=tilt=0;section=1;el('slice').value=100;el('amount').textContent='100%';dirty=true}
el('orbit').onclick=()=>{orbit=!orbit;sync()}
el('seek').oninput=e=>{time=msec*e.target.value/40;go=false;sync()}
el('slice').oninput=e=>{section=e.target.value/100;el('amount').textContent=e.target.value+'%';dirty=true}
cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,yaw,tilt]}
cv.onpointermove=e=>{if(!drag)return;let k=4/cv.clientWidth;yaw=drag[2]+(e.clientX-drag[0])*k;tilt=drag[3]+(drag[1]-e.clientY)*k;dirty=true}
cv.onlostpointercapture=()=>drag=null
function run(now){
 if(last===undefined||now-last>=32||dirty){
  const dt=last===undefined?0:Math.min(150,now-last);last=now
  if(go){time=Math.min(msec,time+dt);if(orbit&&!drag)turn+=.000056*dt}
  if(go||dirty)draw();dirty=false
 }
 requestAnimationFrame(run)
}
if('scrollRestoration'in history)history.scrollRestoration='manual'
window.addEventListener('load',()=>{choose(Math.max(0,runs.findIndex(r=>r.name==='0.059_7_42')));requestAnimationFrame(run)},{once:true})
