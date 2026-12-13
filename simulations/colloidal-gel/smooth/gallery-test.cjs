// Exercise embedded data, controls and rendering calls under Node.
const fs=require('fs'),assert=require('assert')
const html=fs.readFileSync(process.argv[2],'utf8')
const raw=html.split('type="application/json">')[1].split('</script>')[0]
let particles=0,q=[]
const ctx={createRadialGradient(){return{addColorStop(){}}},arc(){},ellipse(){},fill(){},stroke(){},beginPath(){},lineTo(){},moveTo(){},clearRect(){},drawImage(o,...a){assert(o&&a.every(Number.isFinite));if(a.length==8)particles++}}
const nodes={},make=()=>({children:[],classList:{toggle(){}},append(x){this.children.push(x)},add(){},setAttribute(){},getContext(){return ctx},width:1024})
const document={addEventListener(){},createElement:make,getElementById(id){return nodes[id]??=make()}},window={addEventListener(k,f){this[k]=f}},history={},requestAnimationFrame=f=>q.push(f),Option=class{}
document.getElementById('records').textContent=raw
for(const match of html.matchAll(/<script id="(xyz-[^"]+)" type="application\/octet-stream">([^<]+)<\/script>/g))document.getElementById(match[1]).textContent=match[2]
eval('(async()=>{'+html.split('<script>')[1].split('</script>')[0]+`
for(let j=0;j<runs.length;j++){
 await choose(j);assert(ready);assert(blob.length===121*N*4)
 for(let i=0;i<=120;i++){
  let biggest=0
  for(let n=0;n<N;n++)biggest=Math.max(biggest,blob[(i*N+n)*4+3])
  assert(biggest===T.curve[i][1])
 }
 for(let f of [0,0.5,15,26.3,39.9,40,90.3,119.9,120]){
  particles=0;time=msec*f/120;draw();assert(particles===N)
 }
 assert(+el('mass').textContent.replaceAll(',','')===T.curve[120][1])
 el('exact').checked=true;time=0;draw();el('exact').checked=false
 el('slice').oninput({target:{value:5}});particles=0;draw();assert(particles>300&&particles<2000)
 el('reset').onclick();assert(time===0&&section===1)
 el('play').onclick();assert(!go)
 el('seek').oninput({target:{value:240}});draw();assert(time===45000)
 if(T.name==='0.059_7_42'){
  let jump=0
  for(let i=0;i<120;i++){
   unpack(i,3)
   for(let n=0;n<N;n++){
    let m=n*4+3
    assert(Math.abs(at(m,1)-filtered[(i+1)*N+n])<0.001)
    for(let k=0;k<3;k++)assert(Math.abs(delta(Math.round(at(m-3+k,1)),blob[((i+1)*N+n)*4+k]))===0)
    jump=Math.max(jump,Math.abs(at(m,.5)-at(m,.49999)))
   }
  }
  console.log('midpoint jump',jump)
 }
}
console.log('Verified',runs.length,'runs')
})()`)
