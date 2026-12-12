'use strict';
const {sin:S,cos:C,PI,abs:A,pow:P,sqrt:Q}=Math,T=2*PI;
let rng=11, R=()=> (rng=rng*16807%2147483647)/2147483647
const stars=Array.from({length:510},()=>[R()*800-400,R()*800-400,R(),R()*6])
let g,t
function dot(x,y,r,f){g.fillStyle=f;g.beginPath();g.arc(x,y,r,0,T);g.fill()}
function grad(q,colors){colors.forEach((v,i)=>q.addColorStop(i/(colors.length-1),v));return q}
function glow(x,y,r,f){dot(x,y,r,grad(g.createRadialGradient(x,y,0,x,y,r),[f,f.slice(0,7)+'00']))}
function line(f,w,n,fn){g.beginPath();for(let i=0;i<=n;i++)g.lineTo(...fn(i/n));g.strokeStyle=f;g.lineWidth=w;g.stroke()}
function oval(x,y,a,b,r,f){g.fillStyle=f;g.beginPath();g.ellipse(x,y,a,b,r,0,T);g.fill()}
function render(ctx,index,time){
 g=ctx;t=time;rng=43;g.save();let d=g.canvas.width/800;g.setTransform(d,0,0,d,400*d,400*d)
 let [light,dark,accent]=['12395c 01091c 76eaff','361539 0b041a ff8bca','20525a 011418 fdfacc','422410 110a0b fdb94e','063d40 02101b 32ffdd','231354 08051c 9993ff','112541 040918 72caff','4a0d1d 0e030d fc4340','23203d 07081c ffa688','093548 060b22 1ddfff','172d39 030b13 e1f9ff','11383c 010e18 48f5dc','2d1052 060518 ad87ff','3f2518 0d0707 ffd58f','0a254b 02071a 72bfff'][index].split(' ').map(x=>'#'+x)
 g.fillStyle=grad(g.createRadialGradient(0,-70,10,0,0,500),[light,dark]);g.fillRect(-400,-400,800,800)
 g.globalCompositeOperation='lighter'
 for(let [x,y,s,a] of stars){g.globalAlpha=s*.43;dot(x+8*S(t*.3+a),y+12*C(t*.43+a),s*1.35,accent)}
 g.globalAlpha=1;[jelly,null,puff,null,null,null,null,null,null,harmonic,radiolaria,fourier,orbital,filaments,neurons][index]();g.restore()
}
function jelly(){
 g.translate(0,-94+16*S(t*1.8));g.rotate(.2+.055*S(t))
 let squeeze=1+.065*C(t*1.8)
 for(let i=0;i<154;i++){
 let a=R()*T,l=229+R()*205,x=174*C(a)*squeeze,b=R()*10
 line(i%4?'#59cbff46':'#f895ff88',.55+R()*1.2,67,s=>[x*(1-.45*s)+s*37*S(t*1.3-6*s+a)+s*b*S(19*s-t*2+a)+s*s*54,14+39*S(a)+l*s])
 }
 for(let j=0;j<8;j++)for(let k=0;k<17;k++){
 let a=j*2.39
 line(j%2?'#80d9ff22':'#c4a4ff22',1.25,90,s=>[(j-3.5)*22+23*S(9*s-t+a)+17*C(29*s+a-t*3+k*.08)+s*s*46,315*s+10*S(k*.13+a+s*29-t*3)])
 }
 g.scale(squeeze,1/squeeze)
 glow(0,-78,257,'#1759afaa')
 for(let i=0;i<210;i++){
 let a=i*T/210
 line(i%3?'#469cff2a':'#96fbff63',1.1,40,s=>{
 let v=s*1.68,r=221*S(v)*(1+.055*S(16*a+t)*s**4)
 return [r*C(a),-185*C(v)+r*.22*S(a)+10*S(16*a+t)*s**3]})
 }
 for(let j=0;j<70;j++)line('#47baff1c',1,200,s=>[218*S(s*T)*(1+.05*S(16*T*s+t))*C(j*.018),20-192*S(j*.018)+49*C(s*T)*C(j*.018)+10*S(16*T*s+t)])
 for(let i=0;i<1300;i++){let a=R()*T,v=R()*1.65;dot(218*S(v)*C(a),-185*C(v)+48*S(v)*S(a),R()*1.8,'#cafaff9a')}
 for(let j=0;j<9;j++)glow(100*C(j*.7),-47+24*S(j*.7),53,'#ec79ff69')
}
function puff(){
 g.globalCompositeOperation='source-over'
 line('#95a979',6,70,s=>[42*s*s-9*s*S(t),-35+445*s])
 g.globalCompositeOperation='lighter';g.translate(0,-34);g.rotate(.055*S(t))
 for(let i=0;i<330;i++){
 let a=i*2.399963,z=1-2*i/330,r=261*Q(1-z*z)+R()*22,b=.025*S(3*t+i),x=r*C(a+b),y=r*S(a+b)
 g.globalAlpha=.25+.69*(1+z)/2
 line('#fbe3a5bb',1,12,s=>[x*s+7*S(s*PI)*C(a+t),y*s]);dot(x,y,2.3,'#fffddc')
 for(let k=0;k<32;k++){
 let v=k*T/32,h=26+R()*24
 line('#fffce699',.74,6,s=>[x+h*s*C(v)+s*s*(23*C(a)+6*S(t*3+i)),y+h*s*S(v)+s*s*23*S(a)])
 }
 }
 g.globalAlpha=1;glow(0,0,60,'#ffa342')
}
function harmonic(){
 g.scale(1.13,1.13);g.rotate(.3+t*.09)
 for(let i=0;i<232;i++){
 let a=i*T/232+t*.18
 function pt(u){
 let v=u*PI,b=S(v),h=C(v),m=b*b*b*C(3*a+.68*t),r=181+144*m+83*(3*h*h-1)*.5+18*S(6*v-2*t)
 return [r*b*C(a),r*(h*.87+.49*b*S(a))]}
 line(i%4?'#46ffc837':'#bde9ff98',.95,98,pt)
 for(let k=0;k<29;k++)dot(...pt(R()),1.4*R(),'#99fffb98')
 if(i%4===0)line('#557aff60',.95,108,s=>{
 let v=PI*i/232,b=S(v),h=C(v),a=s*T,r=181+144*b*b*b*C(3*a+.68*t)+83*(3*h*h-1)*.5+18*S(6*v-2*t)
 return [r*b*C(a),r*(h*.87+.49*b*S(a))]})
 }
}

// Fibonacci sampling on a unit sphere, with an orthographic camera.
function globe(i,n,yaw=0,tilt=0){
 const h=1-2*(i+.5)/n,r=Q(1-h*h),a=i*PI*(3-Q(5))+yaw
 return [r*C(a),h*C(tilt)-r*S(a)*S(tilt),r*S(a)*C(tilt)+h*S(tilt)]
}
const shellMeshes=[96,390].map(n=>{
 const points=Array.from({length:n},(_,i)=>globe(i,n))
 return points.map(([x,y,z],i)=>{
  const neighbours=[]
  points.forEach(([a,b,c],j)=>{if(i<j&&2-2*(x*a+y*b+z*c)<21/n)neighbours.push(j)})
  return neighbours
 })
})
// Independent, reproducible phases and rates, separate from the scene's random stream.
const poreScale=(()=>{
 let seed=9371
 const rand=()=> (seed=seed*16807%2147483647)/2147483647
 const pores=shellMeshes[1].map(()=>[T*rand(),T*rand(),2.35+2.1*rand(),5.1+2.4*rand()])
 return (i,time)=>{
  const [a,b,w,v]=pores[i]
  return 1+.085*S(w*time+a)+.035*S(v*time+b)
 }
})()
function radiolaria(){
 g.rotate(.16);glow(0,0,270,'#538ba34a')
 shellMeshes.forEach((mesh,j)=>{
  const radius=j?229:127,n=mesh.length,angle=t*(j?.115:-.18)
  const p=mesh.map((_,i)=>globe(i,n,angle,.48+.2*S(.36*t)))
  for(let i=0;i<n;i++){
   const [x,y,z]=p[i],r=radius+2*S(t*1.2+i*.3)
   g.globalAlpha=.55+.41*z
   for(let k of mesh[i]){
    const [u,v]=p[k],l=radius+2*S(t*1.2+k*.3)
    line(j?'#beeafaab':'#d5ac74ba',1.15,1,s=>s?[u*l,v*l]:[r*x,r*y])
   }
   if(j){
    g.save();g.translate(r*x,r*y);g.rotate(Math.atan2(y,x))
    const f=poreScale(i,t)
    g.strokeStyle='#e4fbffa1';g.lineWidth=1.5;g.beginPath();g.ellipse(0,0,(17*A(z)+.8)*f,17*f,0,0,T);g.stroke()
    if(i%4===0){
     let h=82+18*S(t+i),u=Q(1-z*z)*h
     for(let dir of [-1,1])line('#e2f8ffbe',1,4,s=>[u*s,dir*(1-s)*6+s*S(i+2*t)*2])
     dot(u,S(i+2*t)*2,2.3,'#fff0c5');glow(u,0,11,'#ffce937c')
    }
    g.restore()
   }
   dot(r*x,r*y,2,j?'#c9faff':'#ffd694')
  }
  g.globalAlpha=1
 })
 glow(0,0,92,'#ffab526a')
 for(let i=0;i<440;i++){
  const [x,y,z]=globe(i,440,t*.3,.7)
  dot(52*x,52*y,1.3+z*.6,'#ffdb92ce')
 }
}
function fourier(){
 g.rotate(t*.075-.2)
 for(let i=0;i<360;i++){
  let a=T*i/360
  line(i%12===0?'#adffdfb0':i%3?'#14d9c036':'#4e83ff49',i%12?1:1.55,144,s=>{
   let u=T*s,r=222+49*S(3*u+2*a+.82*t)+27*S(5*u-3*a-.56*t)+11*S(8*u+a+t)
   
   return [r*C(u),r*S(u)*C(a+.26*S(t*.5))+.21*r*S(2*a+t*.43)]
  })
 }
}
function orbital(){
 // Brightness weighting of the lobes of a coherent pair of real d modes.
 const b=.64*t,cb=C(b)
 g.rotate(-.33+.13*S(t*.44))
 for(let i=0;i<34000;i++){
  let a=T*R(),z=2*R()-1,h=Q(1-z*z),x=h*C(a),y=h*S(a)
  const r=355*P(R(),.68),u=2*x*y,v=x*x-y*y
  let w=u*u+v*v+2*u*v*cb
  let q=r/154,density=w*q**4*Math.exp(4-4*q)
  let X=x*r+z*r*.22,Y=y*r*.93-z*r*.3
  if(density<.018)continue
  g.globalAlpha=Math.min(1,density*1.65)
  g.fillStyle=z>0?'#e5acff':'#9170f9'
  let size=1.55+1.72*(.5+.5*S(i*7+t*1.8))
  g.fillRect(X,Y,size,size)
 }
 g.globalAlpha=1;glow(0,0,43,'#f4baff88')
}
function filaments(){
 g.rotate(-.22);glow(0,0,290,'#af621b3a')
 for(let i=0;i<1850;i++){
  const [x,y,z]=globe(i,1850,t*.065,.55),r=265+32*R(),phase=i*2.4
  const bend=.59+.24*S(t*.77+3*z)+.065*S(phase+t*1.7)
  let curve=s=>{
   let a=bend*s*s+.055*s*S(s*7-t*1.8+phase),l=r*s
   return [l*(x*C(a)-y*S(a))+19*s*s*S(t+2*y),l*(x*S(a)+y*C(a))]
  }
  g.globalAlpha=.54+.42*z
  line(i%7?'#ffb45e72':'#ffe8b7bb',.68,23,curve)
  let end=curve(1)
  dot(...end,1+2.25*R(),'#fff3c2')
  if(i%6===0)glow(...end,11,'#ffc9758a')
  if(i%5===0)dot(...curve((.16*t+R())%1),1.4,'#ffefc3')
 }
 g.globalAlpha=1;glow(0,0,48,'#ffdc83af')
}
function neurons(){
 g.rotate(t*.032)
 function branch(x,y,a,l,k,delay){
  let b=a+.14*S(1.36*t+delay+3*x/100),dx=l*C(b),dy=l*S(b),jitter=R()*6
  const pt=s=>{let offset=.149*S(PI*s)*S(7*s+jitter+t*.57)
   return [x+s*dx-offset*dy,y+s*dy+offset*dx]}
  let pulse=(t*.34+delay)%1*8-(6-k)
  line(k>3?'#629efbc9':'#599dff8a',.45+k*.28,9,pt)
  if(pulse>=0&&pulse<1){let p=pt(pulse);glow(...p,9,'#27dfff9a');dot(...p,1.75,'#ecffff')}
  if(k===0){dot(x+dx,y+dy,R()*1.6+.6,'#8cdfff');return}
  for(let dir of [-1,1])branch(x+dx,y+dy,b+dir*(.18+.63*R()),l*.73,k-1,delay)
 }
 for(let i=0;i<32;i++){
  let a=T*i/32
  branch(38*C(a),38*S(a),a,60+R()*41,6,R())
 }
 glow(0,0,96,'#58bbffb0')
 for(let i=0;i<520;i++){
  const [x,y]=globe(i,520,t*.36,.3)
  dot(x*47,y*47,1.4,'#d7ffffaa')
 }
}
