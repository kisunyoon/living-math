// Exercise embedded data, controls and rendering calls under Node.
const fs=require('fs'),assert=require('assert')
const html=fs.readFileSync(process.argv[2],'utf8')
const raw=html.split('type="application/json">')[1].split('</script>')[0]
let particles=0,q=[]
const ctx={createRadialGradient(){return{addColorStop(){}}},arc(){},ellipse(){},fill(){},stroke(){},beginPath(){},lineTo(){},moveTo(){},clearRect(){},drawImage(o,...a){assert(o&&a.every(Number.isFinite));if(a.length==8)particles++}}
const nodes={},make=()=>({children:[],classList:{toggle(){}},append(x){this.children.push(x)},add(){},setAttribute(){},getContext(){return ctx},width:1024})
const document={createElement:make,getElementById(id){return nodes[id]??=make()}},window={addEventListener(k,f){this[k]=f}},history={},requestAnimationFrame=f=>q.push(f),Option=class{}
document.getElementById('records').textContent=raw
for(const match of html.matchAll(/<script id="(xyz-[^"]+)" type="application\/octet-stream">([^<]+)<\/script>/g))document.getElementById(match[1]).textContent=match[2]
const {createCanvas}=require('@napi-rs/canvas')
document.createElement=t=>t==='canvas'?createCanvas(48,48):make()
document.addEventListener=()=>{}
nodes.film=createCanvas(1024,1024)
eval('(async()=>{'+html.split('<script>')[1].split('</script>')[0]+`
await choose(0)
for(let sec of [29]){
if(sec===29){const tiles=palette.map((_,k)=>{const t=createCanvas(16,16);t.getContext("2d").drawImage(atlas,(k%16)*48,(k>>4)*48,48,48,0,0,16,16);return t});const dr=g.drawImage.bind(g);g.drawImage=(a,x,y,w,h,...args)=>dr(tiles[x/48+y/3],...args)}
time=sec*1000;turn=time*.000056;draw()
const bg=createCanvas(1024,1024),brush=bg.getContext('2d'),grad=brush.createRadialGradient(460,400,0,512,512,730)
grad.addColorStop(0,'#122c3d');grad.addColorStop(1,'#060e16')
brush.fillStyle=grad;brush.fillRect(0,0,1024,1024);brush.drawImage(cv,0,0)
fs.writeFileSync('frame'+sec+'.jpg',bg.toBuffer('image/jpeg',93))
}
})()`)
