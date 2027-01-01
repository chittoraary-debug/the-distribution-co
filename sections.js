// Made by .pages/build.py from index.html. Edit index.html, not this file.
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

// ---- fourteen videos: the number climbs, the viewer changes ----
if($('#fourteen')){const sec=$('#fourteen'),F=sec.dataset.f.split('|'),B=sec.querySelector('.now b'),L=sec.querySelector('.now span'),R=sec.querySelector('.now strong'),E=sec.querySelector('.now em'),h=sec.querySelector('h2'),I=[...sec.querySelectorAll('.fr14 i')];H0=h.textContent;let was=0;
const f=()=>{const n=calm?14:Math.min(14,1+Math.floor(prog(sec)*15.2));if(n===was)return;was=n;B.textContent=n;L.textContent='Video '+n;R.textContent=F[n-1];E.textContent=n===3||n===4?'Most brands stop here.':n===14?'We make sure you’re still there. Your number may be different, but it’s never one.':'';h.textContent=n===14?'They buy from the fourteenth.':H0;sec.classList.toggle('win',n===14);I.forEach((e,i)=>e.className=i===n-1?'cu':i<n?'w':'')};addEventListener('scroll',f,{passive:true});f()}

// ---- the line: a tube that fills as you scroll, splits across channels and joins again ----
if($('#line')){const sec=$('#line'),cv=sec.querySelector('canvas'),g=cv.getContext('2d'),q=s=>[...sec.querySelectorAll(s)],nd=q('.nd'),il=q('.il'),cd=q('.cd'),st=sec.querySelector('.st'),cds=sec.querySelector('.cds'),le=sec.querySelector('.le'),v=sec.querySelector('video');
const io=new IntersectionObserver(e=>{if(e[0].isIntersecting&&!calm)v.play().catch(()=>{});else v.pause()},{threshold:.2});io.observe(v);
loop(sec,t=>{const W=cv.clientWidth,H=cv.clientHeight,D=DPR(),o=sec.getBoundingClientRect(),c=cv.getBoundingClientRect(),mob=W<=800;if(cv.width!==Math.round(W*D)||cv.height!==Math.round(H*D)){cv.width=Math.round(W*D);cv.height=Math.round(H*D)}g.setTransform(D,0,0,D,0,0);g.clearRect(0,0,W,H);g.translate(0,o.top-c.top);
 const box=e=>{const r=e.getBoundingClientRect();return{l:r.left-o.left,r:r.right-o.left,t:r.top-o.top,b:r.bottom-o.top,x:(r.left+r.right)/2-o.left,y:(r.top+r.bottom)/2-o.top}},x=mob?40:W/2,T=mob?16:26,y0=box(st).t+(mob?20:34),yE=box(le).b,N=nd.map(box),A=il.map(box),K=cd.map(box),fill=calm?1e6:-o.top+H*.62,P=[],r=mob?14:28;
 if(mob){P.push([[x,y0],[x,yE]]);A.forEach(a=>P.push([[x,a.y],[a.l-8,a.y]]));K.forEach(k=>P.push([[x,k.y],[k.l,k.y]]))}
 else{const m1=K[0].t-64,m2=K[0].b+70;P.push([[x,y0],[x,m1]],[[x,m2],[x,yE]]);K.forEach(k=>{P.push([[x,m1],[k.x,m1],[k.x,k.t]],[[k.x,k.b],[k.x,m2],[x,m2]])});A.forEach(a=>P.push([[x,a.y],[a.x>x?a.l-14:a.r+14,a.y]]))}
 const trace=()=>{g.beginPath();for(const p of P){g.moveTo(...p[0]);for(let i=1;i<p.length-1;i++)g.arcTo(...p[i],...p[i+1],r);g.lineTo(...p[p.length-1])}};
 g.lineJoin='round';g.lineCap='butt';trace();g.strokeStyle='#8a8a8a';g.lineWidth=T;g.stroke();g.strokeStyle='#000';g.lineWidth=T-4;g.stroke();
 g.save();g.beginPath();g.rect(0,0,W,fill);g.clip();trace();g.strokeStyle='#fff';g.lineWidth=T;g.stroke();g.strokeStyle='#000';g.lineWidth=T-5;g.stroke();g.lineCap='round';g.strokeStyle='#fff';g.lineWidth=T*.42;g.setLineDash([.1,T*.92]);g.lineDashOffset=-t*46;g.stroke();g.setLineDash([]);g.restore();
 const node=(X,Y)=>{const on=fill>Y;g.fillStyle='#000';g.strokeStyle=on?'#fff':'#8a8a8a';g.lineWidth=on?5:3;g.beginPath();g.arc(X,Y,T*.98,0,7);g.fill();g.stroke();if(on){const k=cl((fill-Y)/90);g.fillStyle='#fff';g.beginPath();g.arc(X,Y,T*.55*k,0,7);g.fill();const f=(t*.6)%1;if(fill-Y<H*.5){g.strokeStyle=`rgba(255,255,255,${(1-f)*.7})`;g.lineWidth=1.5;g.beginPath();g.arc(X,Y,T+f*30,0,7);g.stroke()}}};
 A.forEach((a,i)=>{node(x,a.y);il[i].classList.toggle('on',fill>a.t+(a.b-a.t)*(mob?.08:.42))});K.forEach((k,i)=>cd[i].classList.toggle('on',fill>(mob?k.y-20:k.t)));
 // the opening, and the dot dropping in
 g.fillStyle='#000';g.strokeStyle='#fff';g.lineWidth=2.5;g.beginPath();g.moveTo(x-T*1.7,y0-T*1.1);g.lineTo(x+T*1.7,y0-T*1.1);g.lineTo(x+T/2,y0+2);g.lineTo(x-T/2,y0+2);g.closePath();g.fill();g.stroke();const f=(t*.7)%1;g.fillStyle='#fff';g.beginPath();g.arc(x,y0-T*1.4-46*(1-f*f),T*.3,0,7);g.fill()})}

// ---- films ----
if($('#films')){const dlg=$('dialog'),stage=$('#stage');
const io=new IntersectionObserver(es=>{for(const e of es){const v=e.target;if(e.isIntersecting){if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.classList.add('on'),()=>{})}else v.pause()}},{threshold:.45});
const open=v=>{stage.textContent='';$('#dn').textContent=v.name;if(v.youtube){const f=el('iframe');f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(v.youtube)+'?autoplay=1';f.title=v.name;f.allow='autoplay; fullscreen';f.allowFullscreen=true;f.style.cssText='border:0;width:100%;height:100%';stage.append(f)}else{const m=el('video');m.src=`/films/${v.file}.mp4`;m.poster=`/films/${v.file}.jpg`;m.controls=true;m.playsInline=true;stage.append(m);m.play().catch(()=>{})}
 dlg.showModal();document.documentElement.style.overflow='hidden'};
dlg.addEventListener('close',()=>{stage.textContent='';document.documentElement.style.overflow=''});$('#dx').onclick=()=>dlg.close();
for(const id of['launch','short','long'])for(const v of [...(S[id]||[])].sort((a,b)=>(b.file===$('#films').dataset.first)-(a.file===$('#films').dataset.first))){const play=v.file&&!v.still||v.youtube,b=el(play?'button':'div','',play?'':'still'),m=el('span','','m'),c=el('span',v.name,'c'),pic=v.file;if(play){b.type='button';b.setAttribute('aria-label','Play '+v.name)}
 {const i=el('img');i.src=`/films/${pic}.jpg`;i.alt='';i.loading='lazy';m.append(i)}
 if(v.file&&!v.still&&!v.youtube&&!calm){const p=el('video');p.dataset.src=`/films/${v.file}-loop.mp4`;p.muted=p.loop=p.playsInline=true;p.preload='none';m.append(p);io.observe(p)}
 m.append(el('i'));c.append(el('span',v.about));b.append(m,c);if(play)b.onclick=()=>open(v);$('#'+id).append(b)}}

// ---- credibility: the scene follows the step you are reading ----
if($('#credibility')){const st=$('.stg'),d=[...document.querySelectorAll('.stp>div')];
const f=()=>{const line=innerWidth<=800?innerHeight*.78:innerHeight*.55;let n=0;d.forEach((e,i)=>{if(e.getBoundingClientRect().top<line)n=i});d.forEach((e,i)=>e.classList.toggle('on',i===n));if(st.dataset.s!=n+1)st.dataset.s=n+1};addEventListener('scroll',f,{passive:true});f()}

// ---- what it could be worth: visitor's own numbers, simple multiplication ----
if($('#worth')){const I=[1,2,3,4].map(n=>$('#c'+n)),O=I.map(e=>e.parentElement.querySelector('output')),num=n=>Math.round(n).toLocaleString('en-US');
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
 g.strokeStyle='#3d3d3d';g.lineWidth=1;for(const x of[G1,G2]){g.beginPath();g.moveTo(x*W,H*.04);g.lineTo(x*W,H*.96);g.stroke()}
 for(let i=0;i<n;i++){const p=P[i];if(p.k>flow.rate&&p.x<.02){p.k=Math.random();p.x=Math.random()*.01;continue}
  if(!calm)p.x+=p.s*dt*(p.out?.35:1);if(!p.out){if(p.x>=G1&&p.x<G1+.03&&p.r1>flow.a)p.out=1;else if(p.x>=G2&&p.x<G2+.03&&p.r2>flow.b)p.out=2}
  if(p.out){p.f+=dt*.9;if(p.f>=1){born(p,0);continue}}if(p.x>=1){hits.push([W-6,H/2+p.y*wd(1)*H/2,t]);born(p,0);continue}
  const st=p.x<G1||p.out===1?0:p.x<G2||p.out===2?1:2,y=H/2+(p.y*wd(p.x)*H/2)+Math.sin(t*1.3+p.w)*3+p.f*p.f*H*.22*Math.sign(p.y),R=[1.7,3.1,6.2*flow.z][st]*m,c=[.42,.75,1][st]*(1-p.f)*cl(p.x*14);
  if(c>0){g.globalAlpha=c;g.fillStyle='#fff';g.beginPath();g.arc(p.x*W,y,R,0,7);g.fill()}}
 for(let i=hits.length;i--;){const[x,y,s]=hits[i],f=(t-s)/.7;if(f>=1){hits.splice(i,1);continue}g.globalAlpha=1-f;g.strokeStyle='#fff';g.lineWidth=2;g.beginPath();g.arc(x,y,6+f*38,0,7);g.stroke()}g.globalAlpha=1})}

// ---- why us: five salaries add up, then fold into one dot ----
if($('#why')){const sec=$('#why'),pin=sec.querySelector('.pin'),L=[...sec.querySelectorAll('.roles li')],V=L.map(e=>+e.querySelector('span').textContent.replace(/\D/g,'')),T=$('#pay'),tb=sec.querySelector('.tot'),dc=sec.querySelector('.disc'),us=sec.querySelector('.us'),h=sec.querySelector('h2');
const f=()=>{const p=calm?.5:prog(sec),k=sm((p-.52)/.16),z=sm((p-.6)/.16),o=sm((p-.74)/.08),H=pin.clientHeight;let sum=0;
 L.forEach((e,i)=>{const a=sm((p-.02-i*.07)/.07);sum+=V[i]*a;const y=(H/2-e.offsetTop-e.offsetHeight/2)*k;e.style.opacity=a*(1-sm((p-.6)/.06));e.style.transform=`translateY(${(1-a)*40+y}px) scale(${1-k*.85})`});
 T.textContent='$'+Math.round(sum).toLocaleString('en-US');h.style.opacity=tb.style.opacity=1-k;tb.style.visibility=k>.95?'hidden':'';
 dc.style.transform=`scale(${sm((p-.55)/.07)*.6+z*Math.hypot(innerWidth,H)/92})`;us.style.opacity=o;us.style.visibility=o>0?'visible':'hidden';us.style.transform=`translateY(${(1-o)*30}px)`};addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f()}

// ---- tools: each panel comes alive when you reach it ----
if($('#tools')){const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}}),{threshold:.35});document.querySelectorAll('.tk').forEach(e=>io.observe(e))}

// ---- done for you: the list crosses itself out ----
if($('#done')){const sec=$('#done'),L=[...sec.querySelectorAll('li')],n=L.length-1;const f=()=>{const p=calm?1:cl(prog(sec)*1.12-.04)*n;let k=0;L.forEach((e,i)=>{const x=i<n?cl((p-i)*1.5):0;e.style.setProperty('--x',x);const ok=x>=.9;e.classList.toggle('ok',ok);k+=ok});
 $('#lc').textContent=n+1-k;$('#lt').textContent=k===n?'thing left for you':'things on your list'};addEventListener('scroll',f,{passive:true});f()}

// opens the visitor's mail app; also copies the address for anyone without one
if(S.email){const n=el('p','','toast');n.setAttribute('role','status');document.body.append(n);let h;document.addEventListener('click',e=>{if(!e.target.closest('a[href^="mailto:"]'))return;const say=m=>{n.textContent=m;n.classList.add('on');clearTimeout(h);h=setTimeout(()=>n.classList.remove('on'),5000)};
 navigator.clipboard?.writeText(S.email).then(()=>say('Opening your email. Address copied: '+S.email),()=>say('Email us at '+S.email))})}

}
