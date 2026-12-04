/* EKASA Flower sample report: 3D flip-book (Three.js r128) + full-size reader.
   Pages are report/p-01.jpg ... p-24.jpg, exported from the Canva PDF. To update the report, replace those images. */
{
const REPORT_IMAGES = Array.from({length:24},(_,i)=>`report/p-${String(i+1).padStart(2,'0')}.jpg`);

/* ---------------- shared drawing kit ---------------- */
const PW=1240, PH=1754, MAROON='#6B1E24', MD='#4A1217', GOLD='#C9A227', GD='#9A7A14', INK='#1F1A17', MUTED='#6E655C';
const F={serif:"'Cormorant Garamond',Georgia,serif",sans:"Lato,'Helvetica Neue',Arial,sans-serif",cin:"Cinzel,'Cormorant Garamond',Georgia,serif",hand:"Caveat,'Segoe Script',cursive",hi:"'Tiro Devanagari Hindi','Noto Serif Devanagari',serif"};
const font=(c,s,f='sans',w=400,it='')=>{c.font=`${it} ${w} ${s}px ${F[f]}`};
function txt(c,s,x,y,size,f='sans',w=400,col=INK,al='center',it=''){font(c,size,f,w,it);c.fillStyle=col;c.textAlign=al;c.textBaseline='alphabetic';c.fillText(s,x,y)}
function para(c,s,x,y,w,size,lh,o={}){font(c,size,o.f||'serif',o.w||500,o.it||'');c.fillStyle=o.col||INK;c.textAlign=o.al||'left';c.textBaseline='alphabetic';
 const ax=o.al==='center'?x+w/2:o.al==='right'?x+w:x;
 for(const p of String(s).split('\n')){let line='';for(const word of p.split(' ')){const t=line?line+' '+word:word;if(c.measureText(t).width>w&&line){c.fillText(line,ax,y);y+=lh;line=word}else line=t}c.fillText(line,ax,y);y+=lh}
 return y}
function rr(c,x,y,w,h,r,fill,stroke,lw=2){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=lw;c.stroke()}}
function circ(c,x,y,r,fill,stroke,lw=2){c.beginPath();c.arc(x,y,r,0,Math.PI*2);if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=lw;c.stroke()}}
function goldGrad(c,y0,y1){const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,'#FBEBA0');g.addColorStop(.45,'#D9B23A');g.addColorStop(.55,'#C9A227');g.addColorStop(1,'#8A6A12');return g}
function orn(c,x,y,sx,sy){c.save();c.translate(x,y);c.scale(sx,sy);c.strokeStyle=GOLD;c.fillStyle=GOLD;c.lineCap='round';
 c.lineWidth=3;c.beginPath();c.moveTo(96,36);c.lineTo(330,36);c.moveTo(36,96);c.lineTo(36,330);c.stroke();
 c.lineWidth=1.6;c.beginPath();c.moveTo(110,52);c.lineTo(250,52);c.moveTo(52,110);c.lineTo(52,250);c.stroke();
 c.lineWidth=3;c.beginPath();c.arc(72,72,30,Math.PI*.5,Math.PI*2.05);c.stroke();c.beginPath();c.arc(80,80,13,Math.PI*1.1,Math.PI*2.7);c.stroke();
 for(const [px,py,rot] of [[150,36,0],[220,36,0],[36,150,1],[36,220,1]]){c.save();c.translate(px,py);c.rotate(rot*Math.PI/2);c.beginPath();c.moveTo(0,0);c.bezierCurveTo(8,14,26,16,30,6);c.bezierCurveTo(26,0,18,2,18,8);c.stroke();c.beginPath();c.moveTo(0,0);c.bezierCurveTo(-8,14,-26,16,-30,6);c.bezierCurveTo(-26,0,-18,2,-18,8);c.stroke();c.restore()}
 circ(c,340,36,5,GOLD);circ(c,36,340,5,GOLD);circ(c,72,72,6,GOLD);c.restore()}
function paper(c){const g=c.createLinearGradient(0,0,PW,PH);g.addColorStop(0,'#FDF8EE');g.addColorStop(1,'#F7EEDC');c.fillStyle=g;c.fillRect(0,0,PW,PH);orn(c,0,0,1,1);orn(c,PW,0,-1,1);orn(c,0,PH,1,-1);orn(c,PW,PH,-1,-1)}
function pno(c,n){txt(c,String(n+1),PW/2,PH-62,28,'serif',600,MUTED)}
function divider(c,y,w=420){c.strokeStyle=GOLD;c.lineWidth=2;c.beginPath();c.moveTo(PW/2-w/2,y);c.lineTo(PW/2-24,y);c.moveTo(PW/2+24,y);c.lineTo(PW/2+w/2,y);c.stroke();c.save();c.translate(PW/2,y);c.rotate(Math.PI/4);c.fillStyle=GOLD;c.fillRect(-9,-9,18,18);c.restore();circ(c,PW/2-w/2-8,y,4,GOLD);circ(c,PW/2+w/2+8,y,4,GOLD)}
function title(c,main,y=210,sub='Riya'){if(sub)txt(c,sub,PW/2,y,54,'serif',700,MAROON);txt(c,main,PW/2,y+(sub?70:0),sub?62:72,'serif',700,MAROON);divider(c,y+(sub?112:42))}
function petal(c,r0,l,w){c.beginPath();c.moveTo(0,-r0);c.quadraticCurveTo(w,-(r0+l*.55),0,-(r0+l));c.quadraticCurveTo(-w,-(r0+l*.55),0,-r0);c.closePath()}
function mandala(c,x,y,R,fill,stroke,alpha=1){c.save();c.translate(x,y);c.globalAlpha=alpha;
 const rings=[[16,.34,.62,.14],[24,.5,.42,.08],[32,.08,.3,.05]];
 for(const [n,r0,l,w] of rings){for(let i=0;i<n;i++){c.save();c.rotate(i*2*Math.PI/n+(n===24?Math.PI/24:0));petal(c,R*r0,R*l,R*w);if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=Math.max(1.2,R/120);c.stroke()}c.restore()}}
 for(const k of [.33,.96,1]){c.beginPath();c.arc(0,0,R*k,0,Math.PI*2);c.strokeStyle=stroke||fill;c.lineWidth=Math.max(1.5,R/90);c.stroke()}
 for(let i=0;i<48;i++){const a=i*Math.PI/24;circ(c,Math.cos(a)*R*1.06,Math.sin(a)*R*1.06,R/90,stroke||fill)}
 c.restore()}
function bar(c,x,y,w,h,pct,col,bg='#EFE6D3'){rr(c,x,y,w,h,h/2,bg);rr(c,x,y,Math.max(h,w*pct),h,h/2,col)}
function chip(c,s,x,y,w,h,bg,col=INK,size=30){rr(c,x,y,w,h,h/2,bg);txt(c,s,x+w/2,y+h/2+size*.36,size,'serif',700,col)}
function bird(c,x,y,s,body,wing,head,beak,outline){c.save();c.translate(x,y);c.scale(s,s);c.lineWidth=2.5/s;c.strokeStyle=outline;
 c.fillStyle=body;c.beginPath();c.ellipse(0,0,70,42,-.15,0,7);c.fill();c.stroke();
 c.beginPath();c.moveTo(-60,10);c.lineTo(-120,30);c.lineTo(-112,-4);c.closePath();c.fill();c.stroke();
 c.fillStyle=wing;c.beginPath();c.moveTo(-30,-10);c.bezierCurveTo(-10,-70,40,-80,50,-20);c.bezierCurveTo(20,-30,-10,-10,-30,-10);c.fill();c.stroke();
 c.fillStyle=head;c.beginPath();c.arc(62,-34,28,0,7);c.fill();c.stroke();
 c.fillStyle=beak;c.beginPath();c.moveTo(86,-40);c.quadraticCurveTo(112,-34,92,-22);c.closePath();c.fill();c.stroke();
 circ(c,68,-40,4.5,'#1A1A1A');c.strokeStyle='#C27A2C';c.lineWidth=4/s;c.beginPath();c.moveTo(-6,38);c.lineTo(-10,66);c.moveTo(14,38);c.lineTo(12,66);c.stroke();c.restore()}
const QR="1111111000111100001111111,1000001010111100101000001,1011101011101100101011101,1011101001001111001011101,1011101000101111101011101,1000001000100100001000001,1111111010101010101111111,0000000000000001000000000,0111011000111010000000110,1101010100010100110100010,1110011110011100100100000,1111010010000100111001100,0100111010101001011110111,0110100100101011101110001,0100111001000110010010110,1001000011000100010110001,0000111011101011111111111,0000000011000010100010101,1111111001001000101010111,1000001011111101100010010,1011101000100110111111010,1011101010001100001011111,1011101011001011011010110,1000001011100110011010100,1111111001110110000111111".split(',');
function maroonBg(c){const g=c.createRadialGradient(PW/2,PH*.38,80,PW/2,PH*.45,PH*.75);g.addColorStop(0,'#8E2A31');g.addColorStop(.6,'#5E161C');g.addColorStop(1,'#3A0C10');c.fillStyle=g;c.fillRect(0,0,PW,PH);
 let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;c.fillStyle='rgba(255,255,255,.035)';for(let i=0;i<5000;i++)c.fillRect(rnd()*PW,rnd()*PH,2,2);c.fillStyle='rgba(0,0,0,.05)';for(let i=0;i<5000;i++)c.fillRect(rnd()*PW,rnd()*PH,2,2);
 c.strokeStyle=GOLD;c.lineWidth=4;c.strokeRect(44,44,PW-88,PH-88);c.lineWidth=1.5;c.strokeRect(60,60,PW-120,PH-120);c.setLineDash([2,10]);c.lineWidth=3;c.strokeRect(52,52,PW-104,PH-104);c.setLineDash([])}
function wordmark(c,x,y,size,al='center'){font(c,size,'cin',700);c.textAlign=al;c.fillStyle=goldGrad(c,y-size*.8,y);c.fillText('EKASA',x,y);c.strokeStyle='rgba(90,60,10,.5)';c.lineWidth=size/90;c.strokeText('EKASA',x,y)}

/* ---------------- report pages ---------------- */
const PAGE_TITLES=["Cover","Welcome to EKASA","A note for you","Founder's message","Assessment details and vision","Personality type","Personality traits","Brain dominance","Learning type","Knowledge acquiring method","Leadership style","Hobby skills","Subjective skills","IEACQ score","Handwriting awareness","7 chakras assessment","Astrological awareness","Psychic and life path number","EKASA growth message","Career and work direction","Word picture and life story","Notes","Notes","Back cover"];
const PAGES=PAGE_TITLES.map((t,i)=>({t,d(c){if(i===0||i===23){maroonBg(c)}else{paper(c)}}}));

const imgCache={};
function loadImg(i){if(!REPORT_IMAGES[i])return Promise.resolve(null);if(imgCache[i])return imgCache[i];return imgCache[i]=new Promise(r=>{const im=new Image();im.onload=()=>r(im);im.onerror=()=>r(null);im.src=REPORT_IMAGES[i]})}
function drawPage(i,cv,w){cv.width=w;cv.height=Math.round(w*PH/PW);const c=cv.getContext('2d');c.save();c.scale(w/PW,w/PW);PAGES[i].d(c);c.restore();
 loadImg(i).then(im=>{if(im){c.drawImage(im,0,0,cv.width,cv.height);cv.dispatchEvent(new Event('redraw'))}});return cv}

const prog=document.getElementById('prog');const setP=p=>prog&&prog.style.setProperty('--p',p+'%');
const fontsReady=Promise.race([Promise.all(["700 40px Cinzel","600 40px 'Cormorant Garamond'","italic 600 40px 'Cormorant Garamond'","700 40px 'Cormorant Garamond'","400 40px Lato","700 40px Lato","500 40px Caveat","400 40px 'Tiro Devanagari Hindi'"].map(f=>document.fonts.load(f,'Aaॐ'))),new Promise(r=>setTimeout(r,3500))]).catch(()=>{});
fontsReady.then(()=>setP(40));

/* ---------------- 2D reader ---------------- */
const reader=document.getElementById('reader'),rs=document.getElementById('rs'),rTitle=document.getElementById('rTitle');let rIdx=0,lastFocus=null;
function renderReader(){rs.innerHTML='';const wide=innerWidth>1100&&!reader.classList.contains('zoom');const idx=wide&&rIdx>0&&rIdx<PAGES.length-1?(rIdx%2?[rIdx,rIdx+1]:[rIdx-1,rIdx]):[rIdx];
 idx.filter(i=>i>=0&&i<PAGES.length).forEach(i=>{const cv=document.createElement('canvas');cv.setAttribute('role','img');cv.setAttribute('aria-label',PAGES[i].t);rs.appendChild(drawPage(i,cv,1240))});
 rTitle.textContent=idx.map(i=>PAGES[i].t).join('  ·  ')+`  (${idx.map(i=>i+1).join('–')} of ${PAGES.length})`;rs.scrollTop=0}
function openReader(i){rIdx=Math.max(0,Math.min(PAGES.length-1,i));lastFocus=document.activeElement;reader.classList.add('on');document.body.style.overflow='hidden';renderReader();document.getElementById('rClose').focus()}
function closeReader(){reader.classList.remove('on','zoom');document.body.style.overflow='';rs.innerHTML='';lastFocus&&lastFocus.focus()}
function stepReader(d){const wide=innerWidth>1100&&!reader.classList.contains('zoom');let n=rIdx+d*(wide&&rIdx>0?2:1);if(wide&&d>0&&rIdx===0)n=1;if(wide&&d<0&&n<1)n=0;if(n<0||n>=PAGES.length)return;rIdx=n;renderReader()}
document.getElementById('rClose').onclick=closeReader;document.getElementById('rPrev').onclick=()=>stepReader(-1);document.getElementById('rNext').onclick=()=>stepReader(1);
document.getElementById('rZoom').onclick=()=>{reader.classList.toggle('zoom');renderReader()};
addEventListener('keydown',e=>{if(!reader.classList.contains('on'))return;if(e.key==='Escape')closeReader();if(e.key==='ArrowRight')stepReader(1);if(e.key==='ArrowLeft')stepReader(-1)});

/* ---------------- 3D flip-book (Three.js) ---------------- */
const host=document.getElementById('book'),pg=document.getElementById('pg'),toc=document.getElementById('toc'),hint=document.getElementById('hint'),loading=document.getElementById('loading');
const N=PAGES.length/2;let flipped=0,side=0,single=false;
toc.innerHTML='<option value="">Jump to a section…</option>'+PAGES.map((p,i)=>`<option value="${i}">${i+1}. ${p.t}</option>`).join('');
function visibleSides(){if(single)return[side];if(flipped===0)return[0];if(flipped===N)return[PAGES.length-1];return[flipped*2-1,flipped*2]}
function label(){const v=visibleSides();pg.textContent=v.length>1?`Pages ${v[0]+1}–${v[1]+1} of ${PAGES.length}`:v[0]===0?'Cover':`Page ${v[0]+1} of ${PAGES.length}`;
 document.getElementById('prev').disabled=single?side===0:flipped===0;document.getElementById('next').disabled=single?side===PAGES.length-1:flipped===N}
let api=null;
function go(d){if(single){const n=side+d;if(n<0||n>=PAGES.length)return;side=n;flipped=Math.floor((side+1)/2)}else{const n=flipped+d;if(n<0||n>N)return;flipped=n;side=flipped*2-(flipped?1:0)}
 hint.style.opacity=0;label();api&&api.update()}
function jump(i){side=i;flipped=Math.floor((i+1)/2);hint.style.opacity=0;label();api&&api.update()}
document.getElementById('prev').onclick=()=>go(-1);document.getElementById('next').onclick=()=>go(1);
toc.onchange=()=>{if(toc.value!=='')jump(+toc.value);toc.value=''};
document.getElementById('readBtn').onclick=()=>{const v=visibleSides();openReader(v[v.length>1&&!single?0:0])};
host.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){go(1);e.preventDefault()}if(e.key==='ArrowLeft'){go(-1);e.preventDefault()}if(e.key==='Enter')openReader(visibleSides()[0])});
document.getElementById('fsBtn').onclick=()=>{const el=document.querySelector('.bookwrap');try{if(document.fullscreenElement)document.exitFullscreen();else el.requestFullscreen&&el.requestFullscreen().catch(()=>{})}catch(e){}};

function fallback(msg){loading.innerHTML=`<div style="max-width:420px;padding:20px">${msg}<br><button class="btn" style="margin-top:16px" id="fbRead">Read the report</button></div>`;document.getElementById('fbRead').onclick=()=>openReader(0)}

function init3D(){
 if(!window.THREE){fallback('The 3D book could not load on this connection.');return}
 let renderer;try{renderer=new THREE.WebGLRenderer({antialias:true,alpha:true})}catch(e){fallback('Your browser does not support 3D view.');return}
 renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.outputEncoding=THREE.sRGBEncoding;host.insertBefore(renderer.domElement,host.firstChild);
 const maxAniso=renderer.capabilities.getMaxAnisotropy();
 const scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(30,1,.1,50);
 scene.add(new THREE.AmbientLight(0xffffff,.6));const dl=new THREE.DirectionalLight(0xfff6ea,.36);dl.position.set(-1.5,2,3.5);scene.add(dl);
 const book=new THREE.Group();scene.add(book);const W=1,H=PH/PW,SEG=40,EPS=.0018;
 const sc=document.createElement('canvas');sc.width=sc.height=256;const sx=sc.getContext('2d'),sg=sx.createRadialGradient(128,128,8,128,128,128);sg.addColorStop(0,'rgba(74,18,23,.38)');sg.addColorStop(1,'rgba(74,18,23,0)');sx.fillStyle=sg;sx.fillRect(0,0,256,256);
 const shadow=new THREE.Mesh(new THREE.PlaneGeometry(2.8,H*1.45),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sc),transparent:true,depthWrite:false}));shadow.position.z=-.04;book.add(shadow);
 const leaves=[];
 for(let i=0;i<N;i++){const geo=new THREE.PlaneGeometry(W,H,SEG,1);geo.translate(W/2,0,0);const base=Float32Array.from(geo.attributes.position.array);
  const mf=new THREE.MeshStandardMaterial({color:0xf6eedd,roughness:.86,metalness:0,side:THREE.FrontSide}),mbk=new THREE.MeshStandardMaterial({color:0xf6eedd,roughness:.86,metalness:0,side:THREE.BackSide});
  const g=new THREE.Group();g.add(new THREE.Mesh(geo,mf),new THREE.Mesh(geo,mbk));book.add(g);leaves.push({i,geo,base,mf,mbk,p:0,shown:-1,dir:1,delay:0,tex:[null,null]})}
 const TW=()=>single?Math.min(1100,Math.round(host.clientWidth*Math.min(devicePixelRatio,2)*1.1)):1240;
 function texture(sideIdx,back){const cv=drawPage(sideIdx,document.createElement('canvas'),TW());const t=new THREE.CanvasTexture(cv);t.encoding=THREE.sRGBEncoding;t.anisotropy=maxAniso;t.minFilter=THREE.LinearMipmapLinearFilter;
  if(back){t.wrapS=THREE.RepeatWrapping;t.repeat.x=-1;t.offset.x=1}cv.addEventListener('redraw',()=>t.needsUpdate=true);return t}
 function ensure(){leaves.forEach(L=>{const need=L.i>=flipped-2&&L.i<=flipped+1;[[0,L.mf,L.i*2],[1,L.mbk,L.i*2+1]].forEach(([k,m,s])=>{if(need&&!L.tex[k]){L.tex[k]=texture(s,k===1);m.map=L.tex[k];m.color.set(0xffffff);m.needsUpdate=true}
  else if(!need&&L.tex[k]){L.tex[k].dispose();L.tex[k]=null;m.map=null;m.color.set(0xf6eedd);m.needsUpdate=true}})})}
 const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
 function bend(L){const pe=ease(L.p),th=pe*Math.PI,c=Math.sin(pe*Math.PI)*.7*L.dir,k=-c/W,zb=(N-L.i)*EPS*(1-pe)+(L.i+1)*EPS*pe,pos=L.geo.attributes.position.array,b=L.base,st=Math.sin(th),ct=Math.cos(th);
  for(let j=0;j<pos.length;j+=3){const s=b[j];let x,z;if(Math.abs(k)<1e-4){x=s*ct;z=s*st}else{x=(Math.sin(th+k*s)-st)/k;z=(ct-Math.cos(th+k*s))/k}pos[j]=x;pos[j+1]=b[j+1];pos[j+2]=z+zb}
  L.geo.attributes.position.needsUpdate=true;L.geo.computeVertexNormals();L.shown=L.p}
 let dist=3,camX=0,targetX=W/2,mx=0,my=0,rx=0,ry=0,last=performance.now(),visible=true;
 function fit(){const w=host.clientWidth,h=host.clientHeight;if(!w||!h)return;const was=single;single=w<640;renderer.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();
  const vf=Math.tan(cam.fov*Math.PI/360),needW=(single?W:2*W)*1.1,needH=H*1.12;dist=Math.max(needH/2/vf,needW/2/(vf*cam.aspect))+.15;
  if(was!==single){if(single)side=flipped===0?0:flipped===N?PAGES.length-1:flipped*2-1;label();leaves.forEach(L=>L.tex.forEach((t,k)=>{if(t){t.dispose();L.tex[k]=null}}));ensure()}}
 function update(){leaves.forEach((L,idx)=>{const tgt=L.i<flipped?1:0;if(tgt!==L.target){L.dir=tgt>L.p?1:-1;L.target=tgt;L.delay=0}});
  const moving=leaves.filter(L=>L.target!==L.p&&L.target!==undefined);moving.sort((a,b)=>a.dir>0?a.i-b.i:b.i-a.i).forEach((L,j)=>L.delay=j*.07);ensure()}
 api={update};
 function frame(now){const dt=Math.min(.05,(now-last)/1000);last=now;requestAnimationFrame(frame);if(!visible)return;
  leaves.forEach(L=>{if(L.target===undefined)L.target=0;if(L.p!==L.target){if(L.delay>0){L.delay-=dt}else{L.p+=(L.target>L.p?1:-1)*dt/.95;if((L.dir>0&&L.p>=L.target)||(L.dir<0&&L.p<=L.target))L.p=L.target}}if(L.shown!==L.p)bend(L)});
  targetX=single?(side%2?-W/2:W/2):(flipped===0?W/2:flipped===N?-W/2:0);camX+=(targetX-camX)*Math.min(1,dt*5);
  rx+=((-.2+my*.07)-rx)*Math.min(1,dt*4);ry+=((mx*.12)-ry)*Math.min(1,dt*4);book.rotation.set(rx,ry,0);
  cam.position.set(camX,-.12,dist);cam.lookAt(camX,-.02,0);renderer.render(scene,cam)}
 new ResizeObserver(fit).observe(host);fit();update();leaves.forEach(L=>bend(L));label();
 new IntersectionObserver(es=>{visible=es[0].isIntersecting},{threshold:0}).observe(host);
 if(matchMedia('(hover:hover) and (pointer:fine)').matches&&!matchMedia('(prefers-reduced-motion:reduce)').matches)host.addEventListener('pointermove',e=>{const r=host.getBoundingClientRect();mx=(e.clientX-r.left)/r.width*2-1;my=(e.clientY-r.top)/r.height*2-1});
 host.addEventListener('pointerleave',()=>{mx=0;my=0});
 let sx0=null,sy0=0,moved=false;
 host.addEventListener('pointerdown',e=>{sx0=e.clientX;sy0=e.clientY;moved=false;host.classList.add('drag')});
 host.addEventListener('pointermove',e=>{if(sx0!==null&&Math.abs(e.clientX-sx0)>12)moved=true});
 const end=e=>{host.classList.remove('drag');if(sx0===null)return;const dx=e.clientX-sx0,dy=e.clientY-sy0;sx0=null;
  if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)){go(dx<0?1:-1);return}if(moved)return;const r=host.getBoundingClientRect();go(e.clientX-r.left>r.width/2?1:-1)};
 host.addEventListener('pointerup',end);host.addEventListener('pointercancel',()=>{sx0=null;host.classList.remove('drag')});
 requestAnimationFrame(frame);setP(100);loading.style.opacity=0;setTimeout(()=>loading.remove(),450)}

fontsReady.then(()=>{setP(70);const start=()=>{try{init3D()}catch(e){console.error(e);fallback('The 3D book could not start here.')}};
 const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){o.disconnect();start()}},{rootMargin:'600px'});o.observe(host)});
label();
}
