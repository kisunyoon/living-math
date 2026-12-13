// Exercise embedded data, controls and rendering calls under Node.
const fs=require('fs'),assert=require('assert')
const html=fs.readFileSync('Gel-60um.html','utf8')
const raw=html.split('type="application/json">')[1].split('</script>')[0]
let particles=0,q=[]
const ctx={createRadialGradient(){return{addColorStop(){}}},arc(){},ellipse(){},fill(){},stroke(){},beginPath(){},lineTo(){},moveTo(){},clearRect(){},drawImage(o,x,y,w,h){assert(o && isFinite(x+y+w+h));particles++}}
const nodes={},make=()=>({children:[],classList:{toggle(){}},append(x){this.children.push(x)},add(){},setAttribute(){},getContext(){return ctx},width:1024})
const document={createElement:make,getElementById(id){return nodes[id]??=make()}},window={addEventListener(k,f){this[k]=f}},history={},requestAnimationFrame=f=>q.push(f),Option=class{}
document.getElementById('records').textContent=raw
eval(html.split('<script>')[1].split('</script>')[0]+`
window.load();q.shift()(3400);assert(time===0 && particles===N)
for(let j=0;j<runs.length;j++){
 choose(j);assert(blob.length===41*N*5)
 for(let f of [0,0.5,15,26.3,39.9,40]){
  particles=0;time=msec*f/40;draw();assert(particles===N)
 }
 assert(+el('mass').textContent.replaceAll(',','')===T.curve[120][1])
 el('slice').oninput({target:{value:5}});particles=0;draw();assert(particles>300&&particles<2000)
 el('reset').onclick();assert(time===0&&section===1)
 el('play').onclick();assert(!go)
 el('seek').oninput({target:{value:20}});draw();assert(time===11250)
}
console.log('OK',runs.length,'runs',N,'particles')
`)
