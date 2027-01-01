// The SEO playbook: search, copy buttons, chapter list, "on this page" and checklists that remember.
{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const mem={get(k){try{return localStorage.getItem(k)}catch{return null}},set(k,v){try{localStorage.setItem(k,v)}catch{}}};
const copy=async(t,b)=>{const s=$('span',b)||b,w=s.textContent;let ok=true;try{await navigator.clipboard.writeText(t)}catch{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();ok=document.execCommand('copy');a.remove()}s.textContent=ok?'Copied':'Press Ctrl C';setTimeout(()=>s.textContent=w,1600)};
// page as Markdown, for notes or an AI tool
const md=()=>{const il=n=>[...n.childNodes].map(c=>c.nodeType===3?c.data:c.matches?.('svg,.an,button')?'':c.matches('strong,b')?`**${il(c)}**`:c.matches('em')?`*${il(c)}*`:c.matches('code')?'`'+c.textContent+'`':c.matches('a')?`[${il(c)}](${c.href})`:c.matches('br')?'\n':il(c)).join('');
  const bl=(n,d=0)=>[...n.children].map(c=>{const t=c.tagName;if(c.matches('.ey,.cy,.pn,.cv,.pg,.cb,svg'))return'';if(/^H\d$/.test(t))return'\n'+'#'.repeat(+t[1])+' '+il(c).trim()+'\n';if(t==='P'||t==='SUMMARY')return il(c).trim()+'\n';if(t==='PRE')return'```\n'+c.textContent+'\n```\n';if(t==='UL'||t==='OL')return[...c.children].map((l,i)=>'  '.repeat(d)+(t==='OL'?`${(c.start||1)+i}. `:$('input',l)?'- [ ] ':'- ')+il(l).trim()).join('\n')+'\n';if(t==='TABLE'||c.matches('.tb'))return $$('tr',c).map((r,i)=>'| '+[...r.cells].map(x=>il(x).trim().replace(/\|/g,'\\|')).join(' | ')+' |'+(i?'':'\n|'+' --- |'.repeat(r.cells.length))).join('\n')+'\n';if(t==='FIGURE')return`Diagram: ${$('svg',c)?.getAttribute('aria-label')}\n`;return bl(c,d)}).join('\n');
  return bl($('main')).replace(/\n{3,}/g,'\n\n').trim()+'\n\nSource: '+location.href.split('#')[0]};
let data=null,sel=-1;
const esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const find=async()=>{const d=$('#find'),b=$('.rs',d);if(!d.open)d.showModal();$('#q').select();if(!data){b.innerHTML='<p>Loading…</p>';try{data=await(await fetch(window.PB_INDEX||'/playbook-search.json')).json()}catch{b.innerHTML='<p>Search didn’t load. Check your connection and try again.</p>';return}}show()};
const show=()=>{const v=$('#q').value.trim().toLowerCase(),b=$('.rs'),W=v.split(/\s+/).filter(Boolean);sel=-1;
  const R=!W.length?data.filter(r=>!r[1].includes('#')):data.map(r=>{const h=r[2].toLowerCase(),t=r[3].toLowerCase(),c=r[0].toLowerCase();let s=0;for(const w of W){const a=h.includes(w)?6:0,e=c.includes(w)?4:0,f=t.includes(w)?1:0;if(!(a+e+f))return 0;s+=a+e+f}if(h.startsWith(v))s+=6;if(!r[1].includes('#'))s+=3;return[s,r]}).filter(Boolean).sort((a,b)=>b[0]-a[0]).slice(0,24).map(x=>x[1]);
  const mk=t=>{let o=esc(t);for(const w of W)if(w.length>1)o=o.replace(new RegExp('('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')(?![^<]*>)','ig'),'<mark>$1</mark>');return o};
  b.innerHTML=R.length?R.map(r=>`<a href="/seo-playbook/${r[1]}"><b>${mk(r[2])}</b><span>${W.length?esc(r[0])+': '+mk(r[3].slice(0,110))+(r[3].length>110?'…':''):esc(r[3].slice(0,110))}</span></a>`).join(''):`<p>Nothing found for “${esc($('#q').value)}”. Try one simple word, such as links or schema.</p>`};
let io;
const boot=()=>{
  const key='pb:'+($('link[rel=canonical]')?.href||location.pathname).split('/').pop();
  // checklists
  const K=$$('.ck input'),saved=(mem.get(key)||'').split(',');K.forEach((c,i)=>{c.checked=saved.includes(String(i))});
  const pr=()=>{const p=$('.pg');if(!p)return;const n=K.filter(c=>c.checked).length;p.style.setProperty('--p',n/K.length*100+'%');p.textContent=n===K.length?'All done':`${n} of ${K.length} done`};pr();
  K.forEach(c=>c.onchange=()=>{mem.set(key,K.map((c,i)=>c.checked?i:'').filter(x=>x!=='').join(','));pr()});
  // copy
  $$('.cp').forEach(b=>b.onclick=()=>copy($('code',b.closest('.code')).textContent,b));
  const m=$('.mn'),cm=$('.cm'),tg=o=>{m.hidden=!o;cm.setAttribute('aria-expanded',o)};
  $('.cpg').onclick=e=>copy(md(),e.currentTarget);cm.onclick=e=>{e.stopPropagation();tg(m.hidden)};$('.cpl').onclick=e=>copy($('link[rel=canonical]')?.href||location.href,e.currentTarget);
  $$('[data-ai]').forEach(a=>a.href=a.dataset.ai+encodeURIComponent(`Read ${$('link[rel=canonical]')?.href||location.href} and help me understand it. Ask me what I want to know first.`));
  document.onclick=e=>{if(!e.target.closest('.cy'))tg(false)};
  // chapter list
  const B=document.body,cl=$('.cl'),hide=o=>{B.classList.toggle('nos',o);cl.setAttribute('aria-expanded',!o);cl.setAttribute('aria-label',o?'Show the chapter list':'Hide the chapter list')};hide(mem.get('pb-side')==='0');cl.onclick=()=>{const o=!B.classList.contains('nos');hide(o);mem.set('pb-side',o?'0':'1')};
  const ch=$('.ch'),op=o=>{B.classList.toggle('op',o);ch.setAttribute('aria-expanded',o);document.documentElement.style.overflow=o?'hidden':''};op(false);ch.onclick=()=>op(!B.classList.contains('op'));$('.side').onclick=e=>{if(e.target.closest('a'))op(false)};
  const on=$('.side [aria-current]'),sd=$('.side');if(on)sd.scrollTop=on.offsetTop-sd.clientHeight/2;
  // search
  $('.sb').onclick=find;$('#q').oninput=()=>data&&show();$('#find').onclick=e=>{if(e.target.id==='find'||e.target.closest('.rs a'))$('#find').close()};
  $('#find form').onsubmit=e=>{const a=$('.rs a.on')||$('.rs a');if(e.submitter!==$('#find form button')&&a&&$('#q').value){e.preventDefault();a.click()}};
  $('#q').onkeydown=e=>{const A=$$('.rs a');if(e.key==='Enter'){e.preventDefault();(A[sel]||A[0])?.click();return}if(!/^Arrow(Up|Down)$/.test(e.key)||!A.length)return;e.preventDefault();A[sel]?.classList.remove('on');sel=(sel+(e.key==='ArrowDown'?1:-1)+A.length)%A.length;A[sel].classList.add('on');A[sel].scrollIntoView({block:'nearest'})};
  // on this page
  io&&removeEventListener('scroll',io);const T=$$('.toc nav a'),Hs=T.map(a=>document.getElementById(a.getAttribute('href').slice(1)));let tick=0;
  io=()=>{if(tick)return;tick=requestAnimationFrame(()=>{tick=0;let n=0;Hs.forEach((h,i)=>{if(h&&h.getBoundingClientRect().top<180)n=i});if(innerHeight+scrollY>document.querySelector('.doc').offsetHeight+120)n=Math.max(n,0);T.forEach((a,i)=>a.classList.toggle('on',i===n));const a=T[n],v=a?.parentElement;if(a&&v&&(a.offsetTop-v.offsetTop<v.scrollTop||a.offsetTop-v.offsetTop+a.offsetHeight>v.scrollTop+v.clientHeight))v.scrollTop=a.offsetTop-v.offsetTop-v.clientHeight/2})};
  const rd=()=>{const d=$('.doc'),m=d.offsetTop+d.offsetHeight-innerHeight;$('.bar').style.setProperty('--rd',T.length?Math.min(1,Math.max(0,scrollY/Math.max(1,m))):0)};const io0=io;io=()=>{rd();io0()};
  addEventListener('scroll',io,{passive:true});io();
  // diagrams build themselves as you reach them
  if('IntersectionObserver'in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){const seen=new IntersectionObserver(E=>E.forEach(e=>{if(e.isIntersecting){e.target.classList.replace('wait','go');seen.unobserve(e.target)}}),{threshold:.12});$$('.fs').forEach(f=>{[...$('svg',f).children].forEach((c,i)=>c.style.setProperty('--i',Math.min(i,40)));f.classList.remove('go');f.classList.add('wait');seen.observe(f)});addEventListener('beforeprint',()=>$$('.fs.wait').forEach(f=>f.classList.remove('wait')))}};
addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();find()}if(e.key==='Escape'){document.body.classList.remove('op');document.documentElement.style.overflow=''}});
window.PB_BOOT=boot;boot();
}
