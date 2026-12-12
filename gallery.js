(()=>{
const $=s=>document.querySelector(s),items=[...document.querySelectorAll('.thumb')],viewer=$('#viewer'),cv=$('canvas'),ctx=cv.getContext('2d'),info=$('#info')
let list=items.slice(),current=0,playing=true,auto=false,elapsed=0,clock=1,last=0,raf,origin
function resize(){
 if(!viewer.open)return
 cv.width=cv.height=Math.min(1350,Math.round(cv.getBoundingClientRect().width*devicePixelRatio))
 render(ctx,Number(items[current].dataset.index),clock)
}
function update(){
 $('#pause').textContent=playing?'Ⅱ':'▶';$('#pause').setAttribute('aria-label',playing?'Pause':'Play')
 $('#auto').setAttribute('aria-pressed',auto);$('progress').hidden=!auto
}
function loop(now){
 if(!viewer.open)return
 raf=requestAnimationFrame(loop)
 if(!playing||now-last<31)return
 let dt=Math.min(.16,(now-last)/1000);last=now
 clock+=dt;elapsed+=dt
 if(auto&&elapsed>=15){step(1);return}
 $('progress').value=elapsed
 render(ctx,Number(items[current].dataset.index),clock)
}
function openWork(item){
 current=items.indexOf(item);elapsed=0;clock=1
 for(const id of ['#prev','#next','#auto'])$(id).hidden=list.length===1
 if(list.length===1)auto=false
 $('#pos').textContent=(list.indexOf(item)+1)+' / '+list.length+'　·　'+item.dataset.kind
 $('aside h2').textContent=item.querySelector('h2').textContent
 $('aside strong').textContent=item.querySelector('p').textContent
 $('aside p').textContent=item.querySelector('div').textContent
 const [name,equation,key]=mathNotes[item.dataset.index]
 $('#math h3').textContent=name
 $('.equation').textContent=equation
 $('.key').textContent=key
 if(!viewer.open){viewer.showModal();playing=auto||!matchMedia('(prefers-reduced-motion:reduce)').matches}
 viewer.scrollTop=0;update();resize();cancelAnimationFrame(raf);last=performance.now();raf=requestAnimationFrame(loop)
 history.replaceState(null,'','#work-'+(+item.dataset.index+1))
}
function step(n){openWork(list[(list.indexOf(items[current])+n+list.length)%list.length])}
function toggle(){playing=!playing;last=performance.now();update()}
function solo(){viewer.classList.toggle('solo');resize()}
function close(){if(viewer.classList.contains('solo'))solo();else viewer.close()}
viewer.oncancel=e=>{e.preventDefault();close()}
viewer.onclose=()=>{cancelAnimationFrame(raf);auto=false;viewer.classList.remove('solo');history.replaceState(null,'',location.pathname+location.search)}
$('#viewer .close').onclick=close;$('#info .close').onclick=()=>info.close()
$('#about').onclick=()=>info.showModal()
$('#tour').onclick=()=>{auto=true;openWork(list[0])}
$('#expand').onclick=solo;$('#auto').onclick=()=>{auto=!auto;if(auto){playing=true;elapsed=0}update()}
$('#prev').onclick=()=>step(-1);$('#next').onclick=()=>step(1)
$('#pause').onclick=cv.onclick=toggle
addEventListener('resize',resize)
document.addEventListener('keydown',e=>{
 if(!viewer.open)return
 if(e.key==='ArrowRight')step(1)
 if(e.key==='ArrowLeft')step(-1)
 if(e.code==='Space'||(e.key==='Enter'&&e.target===cv)){e.preventDefault();if(!e.repeat)toggle()}
})
viewer.addEventListener('touchstart',e=>origin=e.touches[0],{passive:true})
viewer.addEventListener('touchend',e=>{
 if(!origin)return
 let dx=e.changedTouches[0].clientX-origin.clientX,dy=e.changedTouches[0].clientY-origin.clientY
 if(Math.abs(dx)>Math.max(50,Math.abs(dy)*1.4))step(dx<0?1:-1)
 origin=null
})
items.forEach(a=>a.onclick=e=>{e.preventDefault();openWork(a)})
const n=Number(location.hash.slice(6));const linked=items.find(el=>+el.dataset.index===n-1);if(location.hash.startsWith('#work-')&&linked)openWork(linked)
})()
