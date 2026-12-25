'use strict';
const map=document.querySelector('#map');
const data=document.querySelector('#source').textContent.trim().split(/\r?\n\s*\r?\n/).map(group=>{
  const [name,...rows]=group.split(/\r?\n/);
  const topics=rows.map(row=>{
    const [label,details]=row.split(' | ');
    return {label,items:details.split(' / ')};
  });
  return {name,topics};
});

function add(parent,tag,attrs,text){
  const node=document.createElementNS(map.namespaceURI,tag);
  for(const [key,val] of Object.entries(attrs))node.setAttribute(key,val);
  if(text)node.textContent=text;
  parent.append(node);
  return node;
}
function wire(d){add(map,'path',{d});}
function box(kind,x,y,width,height,label,size){
  const g=add(map,'g',{class:kind});
  add(g,'rect',{x,y,width,height,rx:5});
  add(g,'text',{x:x+width/2,y:y+height/2+size*.34,'font-size':size,'font-weight':600,'text-anchor':'middle'},label);
  return g;
}
const measure=document.createElement('canvas').getContext('2d');
measure.font='16px Arial';
function wrap(item,max){
  const lines=[''];
  for(const word of item.split(' ')){
    const next=(lines.at(-1)+' '+word).trim();
    if(measure.measureText(next).width>max)lines.push(word);
    else lines[lines.length-1]=next;
  }
  return lines;
}
let W,H;
const links=new Map(guidePages);
function makeLink(group,label){
  const href=links.get(label);
  if(!href)throw Error('Missing guide page for '+label);
  const a=add(map,'a',{href,'aria-label':label,draggable:'false'});
  a.append(group);
}
// Ten parallel trunks keep every topic and its leaves visible at every scale.
function hierarchy(){
  const pitch=360;
  W=data.length*pitch;
  H=0;
  makeLink(box('root',W/2-250,12,500,78,'Marketing',42),'Marketing');
  wire('M'+W/2+' 90V146M'+pitch/2+' 146H'+(W-pitch/2));
  data.forEach((b,i)=>{
    const x=i*pitch+10;
    const center=x+170;
    wire('M'+center+' 146V190');
    const heading=box('branch',x,190,340,86,'',22);
    const lines=wrap((i+1)+'. '+b.name,210);
    lines.forEach((line,n)=>add(heading,'text',{
      x:center,y:240+26*(n-(lines.length-1)/2),'font-size':22,
      'font-weight':700,'text-anchor':'middle'
    },line));
    makeLink(heading,b.name);
    let y=318;
    wire('M'+center+' 276V295H'+(x+5)+'V'+(y+21));
    b.topics.forEach((t,j)=>{
      const start=y+21;
      wire('M'+(x+5)+' '+start+'h20');
      makeLink(box('topic',x+25,y,315,42,t.label,19),t.label);
      let stem=y+42;
      y=stem+10;
      for(const item of t.items){
        const lines=wrap(item,258);
        const h=lines.length*19+12;
        wire('M'+(x+42)+' '+stem+'V'+(y+h/2)+'h19');
        stem=y+h/2;
        const leaf=add(map,'g',{class:'leaf'});
        add(leaf,'rect',{x:x+61,y,width:279,height:h,rx:5});
        lines.forEach((line,n)=>add(leaf,'text',{x:x+71,y:y+21+n*19,'font-size':16},line));
        makeLink(leaf,item);
        y+=h+6;
      }
      y+=18;
      if(j<b.topics.length-1)wire('M'+(x+5)+' '+start+'V'+(y+21));
    });
    H=Math.max(H,y);
  });
}
hierarchy();
const output=document.querySelector('output');
let width,height,scale,cx=W/2,cy=H/2,zoom=1;
function render(){
  scale=Math.min(width/(W+24),height/(H+24))*zoom;
  const w=width/scale,h=height/scale;
  cx=Math.min(W+w*.4,Math.max(-w*.4,cx));
  cy=Math.min(H+h*.4,Math.max(-h*.4,cy));
  map.setAttribute('viewBox',[cx-w/2,cy-h/2,w,h].join(' '));
  const mini=document.querySelector('#mini');
  mini.hidden=zoom<=1.05;
  if(!mini.hidden){
    const c=mini.getContext('2d');
    c.clearRect(0,0,144,100);
    c.fillStyle='#ccc';
    data.forEach((b,i)=>c.fillRect(144*i/data.length,8,115/data.length,88*b.topics.length/Math.max(...data.map(x=>x.topics.length))));
    c.fillStyle='#ffc52d99';
    c.strokeStyle='#191917';
    const bounds=[144*(cx-w/2)/W,100*(cy-h/2)/H,144*w/W,100*h/H];
    c.fillRect(...bounds);c.strokeRect(...bounds);
  }
  output.value=Math.round(zoom*100)+'%';
}
function resize(){width=map.clientWidth;height=map.clientHeight;if(width&&height)render();}
try {
  const prior=JSON.parse(sessionStorage.getItem('marketingPosition'));
  if(prior && [prior.cx,prior.cy,prior.zoom].every(Number.isFinite))({cx,cy,zoom}=prior);
} catch {}
window.addEventListener('pagehide',()=>{
  try {sessionStorage.setItem('marketingPosition',JSON.stringify({cx,cy,zoom}));} catch {}
});
new ResizeObserver(resize).observe(map);
resize();
function fit(){cx=W/2;cy=H/2;zoom=1;render();}
function change(factor,x=width/2,y=height/2,dx=0,dy=0){
  const next=Math.max(.4,Math.min(32,zoom*factor));
  const delta=(1-zoom/next)/scale;
  cx+=(x-width/2)*delta-dx/scale;
  cy+=(y-height/2)*delta-dy/scale;
  zoom=next;render();
}
document.querySelector('#fit').onclick=fit;
document.querySelector('#in').onclick=()=>change(1.5);
document.querySelector('#out').onclick=()=>change(1/1.5);
map.addEventListener('wheel',e=>{
  e.preventDefault();
  const r=map.getBoundingClientRect();
  const dy=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?height:1);
  change(Math.exp(-Math.max(-.55,Math.min(.55,dy*(e.ctrlKey ? .012 : .0025)))),e.clientX-r.left,e.clientY-r.top);
},{passive:false});
const pointers=new Map();
function gesture(){
  const [a,b=a]=pointers.values();
  const r=map.getBoundingClientRect();
  return {x:(a.clientX+b.clientX)/2-r.left,y:(a.clientY+b.clientY)/2-r.top,
    d:Math.max(1,Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY))};
}
let dragged=false,origin;
map.ondragstart=e=>e.preventDefault();
map.addEventListener('click',e=>{
  if(dragged && e.detail>0)e.preventDefault();
},true);
map.onpointerdown=e=>{
  if(e.button!==0)return;
  if(!pointers.size){origin=e;dragged=false;}
  else dragged=true;
  const target=e.target.closest('a')||map;
  target.setPointerCapture(e.pointerId);
  pointers.set(e.pointerId,e);map.classList.add('drag');
};
map.onpointermove=e=>{
  if(!pointers.has(e.pointerId))return;
  if(!dragged && Math.hypot(e.clientX-origin.clientX,e.clientY-origin.clientY)<5)return;
  dragged=true;
  const a=gesture();pointers.set(e.pointerId,e);
  const b=gesture();
  change(b.d/a.d,b.x,b.y,b.x-a.x,b.y-a.y);
};
map.onlostpointercapture=map.onpointercancel=map.onpointerup=e=>{
  pointers.delete(e.pointerId);if(!pointers.size)map.classList.remove('drag');
};
document.addEventListener('keydown',e=>{
  if(e.ctrlKey||e.metaKey||e.altKey||e.target.matches('input'))return;
  const actions={ArrowLeft:()=>change(1,0,0,80),ArrowRight:()=>change(1,0,0,-80),
    ArrowUp:()=>change(1,0,0,0,80),ArrowDown:()=>change(1,0,0,0,-80),
    '+':()=>change(1.5),'=':()=>change(1.5),'-':()=>change(1/1.5),'0':fit};
  if(Object.hasOwn(actions,e.key)){e.preventDefault();actions[e.key]();}
});

const input=document.querySelector('input');
const results=document.querySelector('#results');
const aliases={seo:'search engine optimization',cac:'acquisition cost',cpc:'cost per click',ltv:'lifetime',clv:'lifetime',cro:'conversion',ppc:'paid search',roas:'return on ad spend',crm:'customer records',pr:'public relations',kpi:'metric',b2b:'business sales',ga4:'google analytics',sem:'paid search'};
const normalize=text=>text.toLowerCase().replace(/[^a-z0-9é]+/g,' ').trim();
const corpus=searchData.map(row=>normalize(row[1]));
function search(){
  results.replaceChildren();
  const query=normalize(input.value);
  const expanded=aliases[query]||query;
  const terms=expanded.split(' ');
  const found=guidePages.map(([name,url],i)=>{
    const title=normalize(name);
    const score=query==='cac'&&searchData[i][0]==='divide-acquisition-spend-by-new-customers'?-1:title===expanded?0:title.includes(expanded)?1:
      terms.every(t=>title.includes(t))?2:
      terms.every(t=>(' '+title+' '+corpus[i]).includes(' '+t))?3:4;
    return [name,url,score];
  }).filter(row=>row[2]<4).sort((a,b)=>a[2]-b[2]);
  for(const [name,url] of found){
    const a=document.createElement('a');
    a.textContent=name;
    a.href=url;
    results.append(a);
  }
  if(!found.length)results.textContent='No matching pages';
  results.hidden=!query;results.scrollTop=0;
}
input.addEventListener('input',search);
input.onfocus=search;
input.onkeydown=e=>{
  if(e.key==='Enter')results.firstElementChild?.click();
  if(e.key==='ArrowDown'){e.preventDefault();results.firstElementChild?.focus();}
};
const finder=document.querySelector('.finder');
finder.onfocusout=e=>{if(!finder.contains(e.relatedTarget))results.hidden=true;};
finder.addEventListener('keydown',e=>{
  if(e.key==='Escape'){input.blur();results.hidden=true;map.focus();}
});
window.addEventListener('pageshow',()=>{results.hidden=true;input.blur();});

const full=document.querySelector('#full');
full.hidden=!document.fullscreenEnabled;
full.onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
document.querySelector('#mini').onclick=e=>{
  const r=e.currentTarget.getBoundingClientRect();
  cx=W*(e.clientX-r.left)/r.width;
  cy=H*(e.clientY-r.top)/r.height;
  render();
};

const reader=document.querySelector('#reader');
const readButton=document.querySelector('#read');
const branch=document.querySelector('#branch');
const owners=new Map();
for(const b of data){
  branch.add(new Option(b.name,b.name));
  owners.set(b.name,b.name);
  for(const t of b.topics)for(const label of [t.label,...t.items])owners.set(label,b.name);
}
function stored(type,id){
  try{return localStorage.getItem(type+':'+id)==='1';}catch{return false;}
}
function listPages(){
  const list=document.querySelector('#entries');
  list.replaceChildren();
  let visited=0,last;
  const level=document.querySelector('#level').value;
  const format=document.querySelector('#format').value;
  const status=document.querySelector('#status').value;
  guidePages.forEach(([name,url],i)=>{
    const [id,,difficulty,media]=searchData[i];
    const owner=owners.get(name)||'Start here';
    const read=stored('read',id),saved=stored('saved',id);
    visited+=Number(read);
    if(branch.value && owner!==branch.value || level && difficulty!==level)return;
    if(format && !media.includes(format) && !(format==='video' && media.includes('youtube')))return;
    if(status==='read'&&!read || status==='new'&&read || status==='saved'&&!saved)return;
    if(last!==owner){
      const h=document.createElement('h2');h.textContent=owner;list.append(h);last=owner;
    }
    const a=document.createElement('a');
    a.href=url;
    a.textContent=(saved?'★ ':'')+(read?'✓ ':'')+name;
    list.append(a);
  });
  document.querySelector('#progress').textContent=list.querySelectorAll('a').length+' matching · '+visited+' of '+guidePages.length+' visited on this device';
}
reader.onchange=listPages;
function setReader(on){
  reader.hidden=!on;
  document.querySelector('#panel').style.display=on?'none':'';
  document.querySelector('nav').style.display=on?'none':'';
  readButton.textContent=on?'Show tree':'Reading list';
  readButton.setAttribute('aria-expanded',String(on));
  if(on)listPages();else resize();
}
readButton.onclick=()=>{location.hash=reader.hidden?'read':'';};
function followHash(){
  const id=location.hash.slice(1);
  setReader(id==='read');
  const i=searchData.findIndex(row=>row[0]===id);
  if(i<0)return;
  const group=map.querySelectorAll('a')[i];
  const r=group.getBBox();
  cx=r.x+r.width/2;cy=r.y+r.height/2;
  zoom=Math.min(32,width*.8/r.width/Math.min(width/(W+24),height/(H+24)),1.6/Math.min(width/(W+24),height/(H+24)));
  render();
}
window.addEventListener('hashchange',followHash);
window.addEventListener('pageshow',()=>{if(!reader.hidden)listPages();});
followHash();
