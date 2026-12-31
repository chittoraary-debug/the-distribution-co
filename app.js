{
const S=window.SITE,$=s=>document.querySelector(s),calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const live=/(^|\.)thedistributionco\.com$/.test(location.hostname);
const el=(t,x,c)=>{const e=document.createElement(t);if(x)e.textContent=x;if(c)e.className=c;return e};
const cl=v=>v<0?0:v>1?1:v,sm=v=>{v=cl(v);return v*v*(3-2*v)},mix=(a,b,t)=>a+(b-a)*t;
const DPR=()=>Math.min(devicePixelRatio||1,2);
// progress of a pinned section, 0 to 1
const prog=s=>cl(-s.getBoundingClientRect().top/Math.max(1,s.offsetHeight-innerHeight));
// run a draw loop only while its section is on screen
const loop=(s,draw)=>{let on=false,id=0;const f=t=>{id=0;if(!on)return;draw(t/1000);if(!calm)id=requestAnimationFrame(f)};
 const io=new IntersectionObserver(e=>{on=e[0].isIntersecting;if(on&&!id)id=requestAnimationFrame(f)});io.observe(s);if(calm)addEventListener('resize',()=>requestAnimationFrame(f))};
$('#yr').textContent=new Date().getFullYear();

// ---- headings: split into words so they can rise ----
if(!calm)document.querySelectorAll('.rv').forEach(h=>{let n=0;[...h.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(!w.trim()){f.append(' ');return}const o=el('span','','w'),i=el('span',w);o.style.setProperty('--w',n++);o.append(i);f.append(o)});c.replaceWith(f)}else if(c.classList?.contains('p'))c.style.setProperty('--w',n++)})});
{const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.35});document.querySelectorAll('.rv').forEach(e=>io.observe(e));
const pg=$('.pg'),f=()=>pg.style.setProperty('--p',cl(scrollY/(document.documentElement.scrollHeight-innerHeight)));addEventListener('scroll',f,{passive:true});f()}

// ---- opening: one orange dot in a crowd that never looks, then the whole world does ----
{const sec=$('#hero'),cv=sec.querySelector('canvas'),g=cv.getContext('2d'),L=window.LAND,T=[...sec.querySelectorAll('.t')],you=sec.querySelector('.you'),OR=[...sec.querySelectorAll('.or')].filter((e,i)=>innerWidth>=760||(i<8||(e.remove(),0))),lb=[...sec.querySelectorAll('.gl b')];
const st=innerWidth<760?3:2,D=[],V='#5f2ee0',LV='#b79af3',O='#ff5a00';for(let i=0;i<L.length/2;i+=st){const a=L[i*2]/10*Math.PI/180,b=L[i*2+1]/10*Math.PI/180;D.push({x:Math.cos(b)*Math.sin(a),y:Math.sin(b),z:Math.cos(b)*Math.cos(a),q:Math.random(),u:Math.random(),v:(Math.random()+Math.random()+Math.random())/3,s:.5+Math.random(),k:Math.random()<.4,X:0,Y:0})}
const N=D.length,curve=x=>.05+.95*(Math.exp(x*2.6)-1)/(Math.exp(2.6)-1);let W=0,H=0,hh=0,cu=8;
const size=()=>{const w=cv.clientWidth,h=cv.clientHeight;if(w===W&&h===H)return;W=w;H=h;cv.width=W*DPR();cv.height=H*DPR();hh=H*(W<760?.5:.6);let a=0;for(let i=0;i<200;i++)a+=curve(i/200)*hh*W/200;cu=Math.sqrt(a/N)*1.01;const c=[];for(let x=cu/2;x<W;x+=cu)for(let y=cu/2,m=curve(x/W)*hh;y<m;y+=cu)c.push([x,y]);for(let i=c.length-1;i>0;i--){const k=Math.random()*(i+1)|0;[c[i],c[k]]=[c[k],c[i]]}D.forEach((p,i)=>{[p.gx,p.gy]=c[i%c.length]})};
const show=(e,a,y=0)=>{e.style.opacity=a;e.style.visibility=a>.01?'visible':'hidden';e.style.transform=`translateY(${(1-a)*(y||34)}px)`},win=(p,a,b)=>sm((p-a)/.04)*(1-sm((p-b)/.04));
let sp=0,mx=-999,my=-999;sec.addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY-sec.querySelector('.pin').getBoundingClientRect().top});sec.addEventListener('pointerleave',()=>mx=-999);
loop(sec,t=>{size();const p=calm?.69:sp+=(prog(sec)-sp)*.18,mob=W<760;g.setTransform(DPR(),0,0,DPR(),0,0);g.clearRect(0,0,W,H);
 show(T[0],1-sm((p-.05)/.04));show(T[1],win(p,.12,.23));show(T[2],win(p,.28,.41));show(T[3],win(p,.455,.74));show(T[4],calm?0:sm((p-.82)/.04));
 const ga=sm((p-.42)/.13),sprd=cl((p-.52)/.13),gr=sm((p-.745)/.1),ris=cl((p-.8)/.15),R=Math.min(H*.62,W*.95),cy=Math.max(H*(mob?.62:.6),mob?500:478)+R,cx=W/2,a=-.75-t*.04,ca=Math.cos(a),sa=Math.sin(a),by=H*(mob?.8:.81),bh=H*(mob?.32:.36),hurry=1+3*win(p,.1,.36);
 if(ga>0&&gr<1){g.globalAlpha=ga*(1-gr);g.fillStyle='#e6d8ff';g.beginPath();g.arc(cx,cy,R*mix(.8,1,ga),0,7);g.fill();if(sprd>0){g.save();g.clip();g.fillStyle='#ffd9c2';g.beginPath();g.arc(cx,cy-R,sprd*R*2.05,0,7);g.fill();g.restore()}g.globalAlpha=1}
 const dx=cx,dy0=by,gone=sm((p-.12)/.1),C={0:[],1:[],2:[]},bs=mob?3:4.2;
 for(const q of D){q.u+=q.s*.00042*hurry*(calm?0:1);if(q.u>1.04)q.u=-.04;let x=q.u*W,y=by+(q.v-.5)*2*bh*.62+Math.sin(t*1.4*q.s+q.q*40)*3,r=bs*(.62+q.q*.5);
  const ex=x-dx,ey=y-dy0,d=Math.hypot(ex,ey)||1,av=(mob?50:74)*(1-gone*.55);if(d<av&&ga<1){x=dx+ex/d*(av-(av-d)*.12);y=dy0+ey/d*(av-(av-d)*.12)}
  const fx=x-mx,fy=y-my,fd=Math.hypot(fx,fy)||1;if(fd<80&&ga<.1){x+=fx/fd*(80-fd)*.5;y+=fy/fd*(80-fd)*.5}
  let col=q.k?1:0,al=1;const e=sm(ga*1.5-q.q*.5);
  if(e>0){const X=q.x*ca+q.z*sa,z1=q.z*ca-q.x*sa,Y=q.y*.6+z1*.8,Z=z1*.6-q.y*.8;x=mix(x,cx+X*R,e);y=mix(y,cy-Y*R,e);if(Z<-.05&&e>.7)al=0;r=mix(r,(mob?2:2.9)*(.7+.4*Math.max(0,Z)),e);if(sprd>0&&Math.hypot(X,1-Y)<sprd*2.1+q.q*.15)col=2}
  if(gr>0){const o=sm(gr*1.5-q.q*.5),up=1-(1-cl((ris*1.25-q.gx/W)/.22))**3;x=mix(x,q.gx,o);y=mix(y,H-q.gy*mix(.06,1,up),o);r=mix(r,cu*.41,o);if(o>.4){al=1;col=2}}
  if(al&&y<H+6&&y>-6)C[col].push(x,y,r)}
 for(const[k,c]of[[0,LV],[1,V],[2,O]]){g.fillStyle=c;g.beginPath();const q=C[k];for(let i=0;i<q.length;i+=3){g.moveTo(q[i]+q[i+2],q[i+1]);g.arc(q[i],q[i+1],q[i+2],0,7)}g.fill()}
 // your product
 const hx=mix(cx,cl(ris)*W*.985,gr),hy=mix(mix(dy0,cy-R,ga),H-curve(cl(ris))*hh-(mob?14:22),gr),rr=(mob?15:22)*(1-gone*.35*(1-ga))*(gr>0?.9:1);
 for(let i=0;i<3;i++){const f=((t*.42+i/3)%1),big=mix(46,ga>0?W*.4*sprd+50:46,ga)*(1-gr*.6);g.globalAlpha=(1-f)*.6*(1-gone*(1-ga)*.7);g.strokeStyle=O;g.lineWidth=2.5;g.beginPath();g.arc(hx,hy,rr+f*big,0,7);g.stroke()}g.globalAlpha=1;g.fillStyle='#f6eee4';g.beginPath();g.arc(hx,hy,rr+5,0,7);g.fill();g.fillStyle=O;g.beginPath();g.arc(hx,hy,rr,0,7);g.fill();
 you.style.opacity=1-sm((p-.42)/.04);you.style.left=hx+'px';you.style.top=hy-rr-14+'px';
 OR.forEach((e,i)=>{const n=OR.length,v=sm((p-.57-i*.008)/.03)*(1-sm((p-.735)/.03)),s=(i+.5)/n*2-1,an=s*(mob?.5:1.02)+Math.sin(t*.25+i*2)*.03,far=i%2&&Math.abs(s)>.36?1.27:1.115,q=R*far+Math.sin(t*.9+i*1.7)*6;e.style.opacity=v;e.style.transform=`translate(${cx+Math.sin(an)*q}px,${cy-Math.cos(an)*q}px) translate(-50%,-50%) scale(${.3+.7*v})`});
 lb.forEach((e,i)=>{const x=[.14,.4,.67,mob?.84:.9][i];e.style.left=x*100+'%';e.style.top=H-curve(x)*hh-16+'px';e.classList.toggle('on',ris>x+.03&&gr>.9)})})}

// ---- the buyer's road ----
{const box=$('.road'),sv=box.querySelector('svg'),[b,f]=box.querySelectorAll('path'),c=sv.querySelector('circle'),li=[...box.querySelectorAll('li')];let len=0,at=[];
const lay=()=>{const o=box.getBoundingClientRect(),P=li.map(e=>{const r=e.querySelector('.ic').getBoundingClientRect(),s=e.classList.contains('on')?1:1;return[r.left+r.width/2-o.left,r.top+r.height/2-o.top]});let d;
 if(innerWidth<=800)d='M'+P.map(p=>p.join(' ')).join('L');else{const r=(P[3][1]-P[2][1])/2,x=Math.max(P[2][0],P[3][0]);d=`M${P[0]}L${x} ${P[2][1]}h${Math.max(20,Math.min(150,o.width-x-r-8))}a${r} ${r} 0 0 1 0 ${2*r}L${P[5]}`}
 b.setAttribute('d',d);f.setAttribute('d',d);len=f.getTotalLength();f.style.strokeDasharray=len;at=P.map(p=>{let m=0,bd=1e9;for(let i=0;i<=200;i++){const q=f.getPointAtLength(len*i/200),e=Math.hypot(q.x-p[0],q.y-p[1]);if(e<bd-.5){bd=e;m=len*i/200}}return m});go()};
const go=()=>{const r=box.getBoundingClientRect(),k=calm?1:cl((innerHeight*.72-r.top)/(r.height+innerHeight*.06)),d=k*len,p=f.getPointAtLength(d);f.style.strokeDashoffset=len-d;c.setAttribute('cx',p.x);c.setAttribute('cy',p.y);li.forEach((e,i)=>e.classList.toggle('on',d>=at[i]-8))};
document.fonts.ready.then(lay);addEventListener('resize',lay);addEventListener('scroll',go,{passive:true})}

// ---- the pipeline: your dot goes in, gets made into something, splits, loops and comes out as revenue ----
{const sec=$('#line'),pin=sec.querySelector('.pin'),cv=sec.querySelector('canvas'),g=cv.getContext('2d'),wd=sec.querySelector('.world'),S5=[...sec.querySelectorAll('.stn')],btn=[...sec.querySelectorAll('.stp5 button')],rows=sec.querySelector('.rows'),cd=[...rows.children],lp=sec.querySelector('.lp'),v=sec.querySelector('video');
const vo=new IntersectionObserver(e=>{if(e[0].isIntersecting&&!calm)v.play().catch(()=>{});else v.pause()},{threshold:.2});vo.observe(v);
const O='#ff5a00',ns='http://www.w3.org/2000/svg';let W=0,H=0,mob,A,B,LN,total=1,world=0,X=[],sw,pY,Tk,xs,xe,fx,R,cam=0,dd=0;
const samp=d=>{const p=document.createElementNS(ns,'path');p.setAttribute('d',d);const L=p.getTotalLength(),n=Math.ceil(L/7),q=[];for(let i=0;i<=n;i++){const a=p.getPointAtLength(L*i/n);q.push([a.x,a.y])}const P=new Path2D(d);return{L,n,q,P}};
const lay=()=>{W=pin.clientWidth;H=pin.clientHeight;if(!W)return;mob=W<=800;const pad=mob?20:Math.max(20,W/2-680);sw=mob?W*.98:W<1100?W*.94:Math.min(W*.68,1000);const x0=mob||W<1100?W*1.02:W*.84,t0=H*(mob?.455:.415),h=H-t0-(mob?78:92);Tk=mob?22:34;pY=t0+h/2;X=S5.map((e,i)=>x0+i*sw+(mob?20:60));world=X[4]+sw*(mob?1:.98)+(mob?0:W*.12);
 S5.forEach((e,i)=>{e.style.left=X[i]+'px';e.style.width=sw+'px';const m=e.querySelector('.mc');if(m){m.style.top=t0+'px';m.style.height=h+'px';m.style.setProperty('--mh',h+'px')}});
 const gap=mob?40:104;xs=X[2]-(mob?6:10);xe=X[2]+sw-(mob?56:120);rows.style.cssText=`top:${t0}px;height:${h}px;left:${gap-(mob?6:10)}px;right:${sw-(xe-X[2])+gap}px`;const y=cd.map((_,i)=>t0+h*(i+.5)/4);
 R=Math.min(h/2-Tk,sw*.3);const lx=X[3]+sw*(mob?.5:.42)-(mob?14:0),yL=pY+R;lp.style.cssText=`left:${lx-X[3]}px;top:${pY}px;width:${R*1.42}px`;fx=mob?W*.5:W<1100?W*.62:Math.max(pad+800,W*.63);const r=mob?26:44,e0=X[4]+(mob?14:30),bend=mob?46:120;
 A=samp(`M${fx} ${pY-(mob?96:130)}V${pY-r}Q${fx} ${pY} ${fx+r} ${pY}H${xs}`);const arc=`A${R} ${R} 0 0 0 ${lx} ${yL-2*R}A${R} ${R} 0 0 0 ${lx} ${yL}`;
 B=samp(`M${xe} ${pY}C${xe+bend} ${pY} ${lx-R*1.1-bend*.3} ${yL} ${lx} ${yL}${arc}C${lx+R*1.1+bend*.3} ${yL} ${e0-bend} ${pY} ${e0} ${pY}`);
 LN=y.map(q=>samp(`M${xs} ${pY}C${xs+gap*.6} ${pY} ${xs+gap*.35} ${q} ${xs+gap} ${q}H${xe-gap}C${xe-gap*.35} ${q} ${xe-gap*.6} ${pY} ${xe} ${pY}`));
 total=A.L+(xe-xs)+B.L+sw*.55;if(!calm)sec.style.height=total*(mob?1.15:.86)+H+'px';cv.width=W*DPR();cv.height=H*DPR()};
if(calm)S5.forEach(e=>e.classList.add('on'));else{document.fonts.ready.then(lay);addEventListener('resize',lay);
const at=(s,d)=>s.q[Math.max(0,Math.min(s.n,Math.round(d/s.L*s.n)))];
const line=(s,d,w,c)=>{if(d<1)return;g.strokeStyle=c;g.lineWidth=w;if(d<s.L)g.setLineDash([d,s.L*2]);g.stroke(s.P);g.setLineDash([])};
const pel=(s,d,t)=>{const k=Math.min(d,s.L),gp=Tk*1.35;g.fillStyle='#fffaf4';g.beginPath();for(let u=(t*Tk*2.6)%gp;u<k;u+=gp){const q=at(s,u);if(q[0]<cam-20||q[0]>cam+W+20)continue;g.moveTo(q[0]+Tk*.13,q[1]);g.arc(q[0],q[1],Tk*.13,0,7)}g.fill()};
const ball=(x,y,r,t)=>{g.strokeStyle=O;g.lineWidth=3;const f=(t*.9)%1;g.globalAlpha=1-f;g.beginPath();g.arc(x,y,r+f*r*1.5,0,7);g.stroke();g.globalAlpha=1;g.fillStyle='#fffaf4';g.beginPath();g.arc(x,y,r+5,0,7);g.fill();g.fillStyle=O;g.beginPath();g.arc(x,y,r,0,7);g.fill()};
const jump=i=>{const tx=[X[0]+sw*.4-fx+130,X[1]+sw*.4-fx+130,A.L+(xe-xs)*.55,A.L+(xe-xs)+B.L*.42,total*.97][i];scrollTo({top:sec.offsetTop+tx/total*(sec.offsetHeight-H),behavior:'smooth'})};btn.forEach((b,i)=>b.onclick=()=>jump(i));
loop(sec,t=>{if(!A)return;const goal=prog(sec)*total;dd+=(goal-dd)*.16;if(Math.abs(goal-dd)>W*2)dd=goal;const d=dd,inL=d>A.L&&d<A.L+xe-xs,dl=cl((d-A.L)/(xe-xs)),db=d-A.L-(xe-xs);
 let P=d<=A.L?at(A,d):inL?[xs+(xe-xs)*dl,pY]:at(B,Math.max(0,db)),cg=(()=>{const c=i=>i<0?0:Math.min(world-W,X[i]-(mob?20:Math.max(20,W/2-680)));let q=0;for(let i=0;i<5;i++)q=mix(q,c(i),sm((P[0]+Math.max(0,db-B.L)-X[i]+sw*.26)/(sw*.4)));return q})();cam+=(cg-cam)*.14;if(Math.abs(cg-cam)>W*2)cam=cg;wd.style.transform=`translateX(${-cam}px)`;
 g.setTransform(DPR(),0,0,DPR(),0,0);g.clearRect(0,0,W,H);g.translate(-cam,0);g.lineCap='butt';g.lineJoin='round';const all=[[A,d],...LN.map(s=>[s,dl*s.L]),[B,db]];
 for(const[w,c]of[[Tk,'#8a6250'],[Tk-7,'#24130c']])for(const[s]of all)line(s,s.L,w,c);
 for(const[s,k]of all)if(k>0){line(s,k,Tk-7,O);pel(s,k,t)}
 // the mouth of the pipe
 const y0=pY-(mob?96:130),k=Tk*1.9;g.fillStyle='#24130c';g.strokeStyle='#8a6250';g.lineWidth=3.5;g.beginPath();g.moveTo(fx-k,y0-Tk*1.5);g.lineTo(fx+k,y0-Tk*1.5);g.lineTo(fx+Tk/2,y0+2);g.lineTo(fx-Tk/2,y0+2);g.closePath();g.fill();g.stroke();
 if(d<8){const f=(t*.75)%1;g.fillStyle=O;g.beginPath();g.arc(fx,y0-Tk*(3.4-2.6*f*f),Tk*.42,0,7);g.fill()}
 else if(inL)LN.forEach(s=>{const q=at(s,dl*s.L);ball(q[0],q[1],Tk*.42,t)});else if(db<B.L-4)ball(P[0],P[1],Tk*.62,t);
 cd.forEach((e,i)=>e.classList.toggle('on',dl>.2));let cur=-1;S5.forEach((e,i)=>{const on=i<3?P[0]>X[i]-W*.06&&d>50||d>A.L+xe-xs:i===3?db>B.L*.1:db>=B.L-6,dn=i<2?P[0]>X[i]+sw*.75||d>A.L:false;e.classList.toggle('on',on||i===4&&db>B.L*.93);e.classList.toggle('dn',dn);if(on||i===4&&db>B.L*.93)cur=i});btn.forEach((b,i)=>b.classList.toggle('on',i<=cur))})}}

// ---- the buyer's eye: it opens a little more with every video ----
{const sec=$('#fourteen'),e=sec.querySelector('.eye'),L=[...e.querySelectorAll('.wh,.ln,clipPath path')],ir=e.querySelector('.ir'),i1=e.querySelector('.i1');let o=0,x=-70;
loop(sec,t=>{const n=calm?14:Math.min(14,1+Math.floor(prog(sec)*15.2)),bl=calm?0:Math.max(0,1-Math.abs(t%3.7-.1)/.1);o+=((.12+.88*((n-1)/13)**.7)-o)*.12;x+=((n<5?-62:n<8?-26:0)-x)*.08;const k=Math.max(.03,o*(1-bl*.95)),d=`M8 100Q150 ${100-k*165} 292 100Q150 ${100+k*165} 8 100Z`;L.forEach(p=>p.setAttribute('d',d));ir.setAttribute('transform',`translate(${150+x} ${100+Math.sin(t*1.1)*2}) scale(${.86+.22*(n/14)})`);i1.setAttribute('fill',n===14?'#ff5a00':'#5f2ee0')})}

// ---- closing: the crowd becomes your customers, in the shape of the D ----
{const sec=$('#contact'),cv=sec.querySelector('canvas'),g=cv.getContext('2d'),im=new Image,C=['#ff5a00','#b79af3','#5f2ee0'];let P=[],W=0,H=0,t0;im.src='data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjQgNCA1NSA1NiIgZmlsbD0iIzAwMCI+PHBhdGggZmlsbC1ydWxlPSJldmVub2RkIiBkPSJNOSA2SDMxQTI2IDI2IDAgMCAxIDMxIDU4SDlBMyAzIDAgMCAxIDYgNTVWOUEzIDMgMCAwIDEgOSA2Wk0xNiAxNlY0OEgzMUExNiAxNiAwIDAgMCAzMSAxNloiLz48Y2lyY2xlIGN4PSIzMCIgY3k9IjMyIiByPSI4LjUiLz48L3N2Zz4K';
const size=()=>{const w=cv.clientWidth,h=cv.clientHeight;if(!im.complete||!im.naturalWidth||w===W&&h===H)return;W=w;H=h;cv.width=W*DPR();cv.height=H*DPR();const z=Math.min(W*.98,H*.96),o=document.createElement('canvas');o.width=o.height=160;const k=o.getContext('2d');k.drawImage(im,0,0,160,160);const d=k.getImageData(0,0,160,160).data;P=[];const s=W<760?4:2.4;
 for(let y=0;y<160;y+=s)for(let x=0;x<160;x+=s)if(d[((y|0)*160+(x|0))*4+3]>120)P.push({x:W/2+(x/160-.5)*z,y:H/2+(y/160-.5)*z,u:Math.random()*W,v:Math.random()*H,q:Math.random(),c:1+(Math.random()*1.5|0)})};
loop(sec,t=>{size();if(!P.length)return;if(sec.getBoundingClientRect().top<innerHeight*.6)t0??=t;const T=calm?9:t0===undefined?0:t-t0,r0=W<760?2.4:4.2;g.setTransform(DPR(),0,0,DPR(),0,0);g.clearRect(0,0,W,H);const B=[[],[],[]];for(const p of P){const e=sm((T-p.q*.8)/1.4),x=mix(p.u,p.x,e),y=mix(p.v,p.y,e),d=Math.hypot(p.x-W/2,p.y-H/2);B[(T-1.6)*420>d?0:p.c].push(x,y,r0*(.8+.32*Math.sin(t*1.8-d*.012)))}B.forEach((q,c)=>{g.fillStyle=C[c];g.globalAlpha=c?.6:.75;g.beginPath();for(let i=0;i<q.length;i+=3){g.moveTo(q[i]+q[i+2],q[i+1]);g.arc(q[i],q[i+1],q[i+2],0,7)}g.fill()});g.globalAlpha=1})}

// ---- after the launch: one loud day, silence, then steady work that builds ----
{const sec=$('#after'),cv=sec.querySelector('canvas'),g=cv.getContext('2d'),[a,b]=sec.querySelectorAll('.say'),h=sec.querySelector('h2'),l=sec.querySelector('.lead');
const show=(e,o)=>{e.style.opacity=o;e.style.transform=`translateY(${(1-o)*24}px)`};
loop(sec,t=>{const W=cv.clientWidth,H=cv.clientHeight,D=DPR(),mob=W<760;if(cv.width!==Math.round(W*D)||cv.height!==Math.round(H*D)){cv.width=Math.round(W*D);cv.height=Math.round(H*D)}g.setTransform(D,0,0,D,0,0);g.clearRect(0,0,W,H);
 const p=calm?1:prog(sec),n=mob?34:72,w=W/n,d=mob?4:7,k1=cl(p/.14),k2=sm((p-.24)/.16),k3=cl((p-.5)/.42);show(a,sm((p+.05)/.05)*(1-sm((p-.2)/.05)));show(b,sm((p-.27)/.05)*(1-sm((p-.44)/.05)));show(h,sm((p-.5)/.06));show(l,sm((p-.56)/.06));
 for(let i=0;i<n;i++){const x=i/(n-1),spike=i===d?1:i>d?Math.exp(-(i-d)*.75):Math.exp(-(d-i)*1.1),u=(i-d-3)/(n-d-4);let v=.012+spike*(mob?.44:.62)*k1*(i>d?k2>0?1:cl((p-.1)/.06):1)*(1-k2*(i===d?.0:.35));
  if(u>0&&k3>0){const e=sm((k3*1.25-u)/.14),beat=i%(mob?3:4)===0?1:.52+.2*Math.sin(i*2.7);v+=e*(.05+u*u*(mob?.42:.6))*beat*(1+.03*Math.sin(t*2+i))}
  const y=v*H,late=u>0&&k3*1.25>u;g.fillStyle=i>=d-1&&i<=d+1&&k2<.5||late?'#ff5a00':'#d8c4b3';g.beginPath();g.roundRect(i*w+w*.17,H-y,w*.66,y+10,w*.33);g.fill()}
 const X=(d+.5)*w,Y=H-(.012+(mob?.44:.62)*k1)*H;if(k1>.5&&p<.48){const f=(t*.7)%1;g.strokeStyle=`rgba(255,90,0,${(1-f)*(1-k2)})`;g.lineWidth=2;g.beginPath();g.arc(X,Y-14,8+f*46,0,7);g.stroke()}
 g.fillStyle='#6b5347';g.font=`600 ${mob?14:17}px "Schibsted Grotesk",sans-serif`;g.textAlign='left';if(p>.24){g.globalAlpha=k2;g.fillText('Launch day',X+w*.8,H-H*(mob?.41:.34));g.globalAlpha=1}})}

// ---- menu and chapter rail ----
{const b=$('.mb'),m=$('#menu'),set=o=>{m.hidden=!o;b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');document.documentElement.style.overflow=o?'hidden':''};b.onclick=()=>set(m.hidden);m.onclick=e=>{if(e.target.closest('a'))set(false)};addEventListener('keydown',e=>{if(e.key==='Escape'&&!m.hidden){set(false);b.focus()}});
const R=[...document.querySelectorAll('header nav a[href^="#"]')],f=()=>{let k=-1;R.forEach((a,i)=>{const e=$(a.getAttribute('href'));if(e&&e.getBoundingClientRect().top<innerHeight*.45)k=i});R.forEach((a,i)=>{a.classList.toggle('on',i===k);i===k?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')})};addEventListener('scroll',f,{passive:true});f()}

// ---- fourteen videos: the number climbs, the viewer changes ----
{const sec=$('#fourteen'),F=sec.dataset.f.split('|'),B=sec.querySelector('.now b'),L=sec.querySelector('.now span'),R=sec.querySelector('.now strong'),E=sec.querySelector('.now em'),h=sec.querySelector('h2'),I=[...sec.querySelectorAll('.fr14 i')];let was=0;
const f=()=>{const n=calm?14:Math.min(14,1+Math.floor(prog(sec)*15.2));if(n===was)return;was=n;B.textContent=n;L.textContent='Video '+n;R.textContent=F[n-1];E.textContent=n===3||n===4?'Most brands stop here.':n===14?'We make sure you’re still there. Your number may be different, but it’s never one.':'';h.innerHTML=n===14?'They buy from the <span class="p k">fourteenth.</span>':'People don’t buy from the <span class="p k">first video.</span>';sec.classList.toggle('win',n===14);I.forEach((e,i)=>e.className=i===n-1?'cu':i<n?'w':'')};addEventListener('scroll',f,{passive:true});f()}

// ---- films ----
{const dlg=$('dialog'),stage=$('#stage');
const io=new IntersectionObserver(es=>{for(const e of es){const v=e.target;if(e.isIntersecting){if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.classList.add('on'),()=>{})}else v.pause()}},{threshold:.45});
const open=v=>{stage.textContent='';$('#dn').textContent=v.name;if(v.youtube){const f=el('iframe');f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(v.youtube)+'?autoplay=1';f.title=v.name;f.allow='autoplay; fullscreen';f.allowFullscreen=true;f.style.cssText='border:0;width:100%;height:100%';stage.append(f)}else{const m=el('video');m.src=`films/${v.file}.mp4`;m.poster=`films/${v.file}.jpg`;m.controls=true;m.playsInline=true;stage.append(m);m.play().catch(()=>{})}
 dlg.showModal();document.documentElement.style.overflow='hidden'};
dlg.addEventListener('close',()=>{stage.textContent='';document.documentElement.style.overflow=''});$('#dx').onclick=()=>dlg.close();
for(const id of['launch','short','long'])for(const v of S[id]||[]){const play=v.file&&!v.still||v.youtube,b=el(play?'button':'div','',play?'':'still'),m=el('span','','m'),c=el('span',v.name,'c'),pic=v.file;if(play){b.type='button';b.setAttribute('aria-label','Play '+v.name)}
 {const i=el('img');i.src=`films/${pic}.jpg`;i.alt='';i.loading='lazy';m.append(i)}
 if(v.file&&!v.still&&!v.youtube&&!calm){const p=el('video');p.dataset.src=`films/${v.file}-loop.mp4`;p.muted=p.loop=p.playsInline=true;p.preload='none';m.append(p);io.observe(p)}
 m.append(el('i'));c.append(el('span',v.about));b.append(m,c);if(play)b.onclick=()=>open(v);$('#'+id).append(b)}}

// ---- credibility: the scene follows the step you are reading ----
{const st=$('.stg'),d=[...document.querySelectorAll('.stp>div')];
const f=()=>{const line=innerWidth<=800?innerHeight*.78:innerHeight*.55;let n=0;d.forEach((e,i)=>{if(e.getBoundingClientRect().top<line)n=i});d.forEach((e,i)=>e.classList.toggle('on',i===n));if(st.dataset.s!=n+1)st.dataset.s=n+1};addEventListener('scroll',f,{passive:true});f()}

// ---- what it could be worth: visitor's own numbers, simple multiplication ----
{const I=[1,2,3,4].map(n=>$('#c'+n)),O=I.map(e=>e.parentElement.querySelector('output')),num=n=>Math.round(n).toLocaleString('en-US');
const nice=n=>{const p=10**Math.max(0,Math.floor(Math.log10(n))-1);return Math.round(n/p)*p};let shown=0,id=0,flow;
const run=()=>{const v=I.map(e=>+e.value),see=nice(1000*1000**(v[0]/100)),a=v[1]/2,b=v[2]/2,w=nice(10*500**(v[3]/100)),vis=see*a/100,cus=vis*b/100,rev=cus*w;
 O[0].textContent=num(see);O[1].textContent=a+'%';O[2].textContent=b+'%';O[3].textContent='$'+num(w);I.forEach(e=>e.style.setProperty('--v',(e.value-e.min)/(e.max-e.min)*100+'%'));
 $('#n1').textContent=num(see);$('#n2').textContent=num(vis);$('#n3').textContent=num(cus);flow={rate:.35+.65*v[0]/100,a:.2+.6*v[1]/20,b:.2+.6*v[2]/20,z:.7+.6*v[3]/100};
 cancelAnimationFrame(id);const go=()=>{shown+=(rev-shown)*.16;if(calm||Math.abs(rev-shown)<1)shown=rev;$('#cr').textContent=shown>=1e6?'$'+(shown/1e6).toFixed(1)+'M':'$'+num(shown);if(shown!==rev)id=requestAnimationFrame(go)};go()};
I.forEach(e=>e.addEventListener('input',run));run();
// people stream in from the left; some visit, some of those buy. Shares are exaggerated so they can be seen.
const cv=$('#flow'),g=cv.getContext('2d'),G1=.36,G2=.7,P=[];const born=(p,x)=>{p.x=x;p.y=Math.random()*2-1;p.s=.07+Math.random()*.05;p.r1=Math.random();p.r2=Math.random();p.k=Math.random();p.w=Math.random()*6;p.out=0;p.f=0;return p};
for(let i=0;i<520;i++){const p=born({},Math.random());if(p.x>G1&&p.r1>.38||p.x>G2&&p.r2>.38)p.x*=G1;P.push(p)}
const hits=[];let last=0;loop($('#worth'),t=>{const dt=Math.min(.05,t-last||.016);last=t;const W=cv.clientWidth,H=cv.clientHeight,D=DPR();if(cv.width!==Math.round(W*D)||cv.height!==Math.round(H*D)){cv.width=Math.round(W*D);cv.height=Math.round(H*D)}g.setTransform(D,0,0,D,0,0);g.clearRect(0,0,W,H);g.globalAlpha=1;
 const m=W<760?.72:1,n=W<760?300:520,wd=x=>x<G1?.94-.3*sm((x-.16)/(G1-.16)):x<G2?.64-.34*sm((x-G1-.06)/(G2-G1-.06)):.3-.16*sm((x-G2)/.2);
 g.strokeStyle='#e4d5c7';g.lineWidth=1;for(const x of[G1,G2]){g.beginPath();g.moveTo(x*W,H*.04);g.lineTo(x*W,H*.96);g.stroke()}
 for(let i=0;i<n;i++){const p=P[i];if(p.k>flow.rate&&p.x<.02){p.k=Math.random();p.x=Math.random()*.01;continue}
  if(!calm)p.x+=p.s*dt*(p.out?.35:1);if(!p.out){if(p.x>=G1&&p.x<G1+.03&&p.r1>flow.a)p.out=1;else if(p.x>=G2&&p.x<G2+.03&&p.r2>flow.b)p.out=2}
  if(p.out){p.f+=dt*.9;if(p.f>=1){born(p,0);continue}}if(p.x>=1){hits.push([W-6,H/2+p.y*wd(1)*H/2,t]);born(p,0);continue}
  const st=p.x<G1||p.out===1?0:p.x<G2||p.out===2?1:2,y=H/2+(p.y*wd(p.x)*H/2)+Math.sin(t*1.3+p.w)*3+p.f*p.f*H*.22*Math.sign(p.y),R=[1.7,3.1,6.2*flow.z][st]*m,c=[.42,.75,1][st]*(1-p.f)*cl(p.x*14);
  if(c>0){g.globalAlpha=c;g.fillStyle=st>1?'#ff5a00':st?'#5f2ee0':'#a98be8';g.beginPath();g.arc(p.x*W,y,R,0,7);g.fill()}}
 for(let i=hits.length;i--;){const[x,y,s]=hits[i],f=(t-s)/.7;if(f>=1){hits.splice(i,1);continue}g.globalAlpha=1-f;g.strokeStyle='#ff5a00';g.lineWidth=2;g.beginPath();g.arc(x,y,6+f*38,0,7);g.stroke()}g.globalAlpha=1})}

// ---- why us: five salaries add up, then fold into one dot ----
{const sec=$('#why'),pin=sec.querySelector('.pin'),L=[...sec.querySelectorAll('.roles li')],V=L.map(e=>+e.querySelector('span').textContent.replace(/\D/g,'')),T=$('#pay'),tb=sec.querySelector('.tot'),dc=sec.querySelector('.disc'),us=sec.querySelector('.us'),h=sec.querySelector('h2');
const f=()=>{const p=calm?.5:prog(sec),k=sm((p-.52)/.16),z=sm((p-.6)/.16),o=sm((p-.74)/.08),H=pin.clientHeight;let sum=0;
 L.forEach((e,i)=>{const a=sm((p-.02-i*.07)/.07);sum+=V[i]*a;const y=(H/2-e.offsetTop-e.offsetHeight/2)*k;e.style.opacity=a*(1-sm((p-.6)/.06));e.style.transform=`translateY(${(1-a)*40+y}px) scale(${1-k*.85})`});
 T.textContent='$'+Math.round(sum).toLocaleString('en-US');h.style.opacity=tb.style.opacity=1-k;tb.style.visibility=k>.95?'hidden':'';
 dc.style.transform=`scale(${sm((p-.55)/.07)*.6+z*Math.hypot(innerWidth,H)/92})`;us.style.opacity=o;us.style.visibility=o>0?'visible':'hidden';us.style.transform=`translateY(${(1-o)*30}px)`};addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f()}

// ---- tools: each panel comes alive when you reach it ----
{const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}}),{threshold:.35});document.querySelectorAll('.tk').forEach(e=>io.observe(e))}

// ---- done for you: the list crosses itself out ----
{const sec=$('#done'),L=[...sec.querySelectorAll('li')],n=L.length-1;const f=()=>{const p=calm?1:cl(prog(sec)*1.12-.04)*n;let k=0;L.forEach((e,i)=>{const x=i<n?cl((p-i)*1.5):0;e.style.setProperty('--x',x);const ok=x>=.9;e.classList.toggle('ok',ok);k+=ok});
 $('#lc').textContent=n+1-k;$('#lt').textContent=k===n?'thing left for you':'things on your list'};addEventListener('scroll',f,{passive:true});f()}

// ---- pricing ----
{// Book a call opens your booking page if content.js has one, otherwise an email that is ready to fill in
document.querySelectorAll('.book').forEach(a=>{if(S.booking){a.href=S.booking;a.target='_blank';a.rel='noopener'}else{a.dataset.m=1;a.href='mailto:'+S.email+'?subject='+encodeURIComponent('Book a call: '+a.dataset.k)+'&body='+encodeURIComponent('Brand:\nWebsite:\nWhat we sell:\nGood times for a call (with time zone):\n')}})}

if(S.email){document.querySelectorAll('.mail').forEach(a=>a.href='mailto:'+S.email+'?subject='+encodeURIComponent('I want to get visible'));const b=el('a',S.email,'btn');b.href='mailto:'+S.email+'?subject='+encodeURIComponent('I want to get visible');b.classList.add('mail');$('#mail').append(b)}
else if(live){$('#contact').remove();document.querySelectorAll('a[href="#contact"]').forEach(a=>a.remove())}
else if(!/onrender\.com$/.test(location.hostname))$('#mail').append(el('p','Your contact email goes here'));
// opens the visitor's mail app; also copies the address for anyone without one
if(S.email){const n=el('p','','toast');n.setAttribute('role','status');document.body.append(n);let h;document.addEventListener('click',e=>{if(!e.target.closest('.mail,.book[data-m]'))return;const say=m=>{n.textContent=m;n.classList.add('on');clearTimeout(h);h=setTimeout(()=>n.classList.remove('on'),5000)};
 navigator.clipboard?.writeText(S.email).then(()=>say('Opening your email. Address copied: '+S.email),()=>say('Email us at '+S.email))})}
}