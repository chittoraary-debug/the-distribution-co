"""Builds the industry, use case and service pages and sitemap.xml. Run: python3 .pages/build.py
Edit the text in industries.py, usecases.py, services.py and extras.py.
The fourteen, pipeline, films, credibility, tools, why us, done-for-you and pricing sections are copied from index.html, so change them there and rebuild.
In index.html itself only the link lists between the two footer comments are rewritten."""
import os,re,json,html,shutil,datetime,sys
from urllib.parse import quote
from industries import I;from usecases import U;from services import S;from extras import X;from mainpages import M
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));B='https://thedistributionco.com';MAIL='founder@earlycustomers.com'
E=lambda t:html.escape(t.replace("'","’"),quote=True)
def q(t):
    t=re.sub(r'(^|[\s(])"',r'\1“',t).replace('"','”');return E(t).replace('&#x27;','’')
IN={x[0]:x for x in I};UN={x[0]:x for x in U};SN={x[0]:x for x in S}
land=open(R+'/index.html').read();PATH=open(R+'/.pages/path.svg').read()
# ---- sections shared with the main landing page ----
def one(t,a,b):
    assert t.count(a)==1,(t.count(a),a);return t.replace(a,b)
sec=lambda i:re.search(rf'<section id="{i}".*?</section>',land,re.S)[0]
root=lambda t:re.sub(r'(["`\'])(films|logos|brand)/',r'\1/\2/',t)
L14,LINE,FILMS,CRED,TOOLS,WHY,DONE,PRICE,WORTH=(root(sec(i)) for i in('fourteen','line','films','credibility','tools','why','done','pricing','worth'));DLG=re.search('<dialog.*?</dialog>',land,re.S)[0];HT=re.search('<div class="ht" .*?</div>',land)[0];HF=HT.replace('class="ht"','class="ht f"')
for a,b in {'#films">Watch our films':'/films">Watch our films','#youtube">See the edits':'/service/youtube-editing">About our edits','#films">Watch the clips':'/service/short-form-video">About our clips','#credibility">See why it matters':'/service/reddit-marketing">How we do Reddit','#done">See what we handle':'/service/linkedin-content">About our posts','#worth">See what you could earn':'/outcomes">See what you could earn'}.items(): LINE=one(LINE,'href="'+a,'href="'+b)
up=lambda t:t[0].upper()+t[1:]
def shared(k,study,name,film,ideas=None,low=None,ask=None,pick=None):
    h,fin,out,t1,t2=X[k];bk=lambda t:re.sub(r'<a class="btn book".*?</a>',lambda m:book(name),t)
    a=one(L14,'People don’t buy from the first video.',q(h));a=one(a,'Nearly bought.|Bought.','Nearly said yes.|'+q(fin))
    b=one(LINE,'Customers come out.',q(up(out))+(' comes out.' if out.startswith(('a ','content')) else ' come out.'))
    b=one(b,'Then our team finds the gap, and what you can say that nobody else has.',q(study))
    if out!='customers': b=one(b,'Demos, trials, customers and revenue,',q(up(out))+' and revenue,')
    c=one(FILMS,'All made by our own team.','Pick a style and we’ll make yours.').replace('<section id="films"',f'<section id="films" data-first="{film}"')
    d=one(DONE,'Script the film.',q(t1));d=one(d,'Do it again next month.',q(t2));g=one(CRED,'What’s the best tool for this problem?',q(ask)) if ask else CRED
    if ask: g=one(g,'For this, look at <mark>Your product</mark>. Customers rate it well, and people on Reddit recommend it for exactly this problem.','<mark>Your product</mark> comes up often here. Customers rate it well, and people on Reddit say it does what it promises.')
    e=one(PRICE,'Just the work that moves your product forward.',f'We talk first, then quote for the work that brings you {q(out)}.')
    if low:
        e=one(one(e,'Pricing that fits your SaaS.',f'Pricing that fits {q(low)}.'),'For SaaS and tech',f'For {q(low)}')
        i=re.findall('<li>.*?</li>',e.split('</ul>')[0]);e=one(e,''.join(i),''.join(f'<li>{q(t)}</li>' for t in ideas)+i[0]+''.join(i[3:]))
    if pick: return dict(F14=a,LINE=b,FILMS=c+DLG,CRED=g,TOOLS=TOOLS,WHY=WHY,DONE=d,PRICE=bk(e),WORTH=WORTH)
    return a+HF+b+c+DLG+HT+g+HF+TOOLS+HT+WHY+d+bk(e)
# the matching styles and scripts
css=land.split('<style>');blk=lambda m:next(x.split('</style>')[0] for x in css if m in x)
hero_css=[l for l in blk('#hero{height').splitlines() if l.startswith('.pin')]
open(R+'/sections.css','w').write('/* Made by .pages/build.py from index.html. Edit index.html, not this file. */\n#line h2,#films h2,#credibility>h2,#tools h2,#worth h2,#done h2,#pricing h2{font-size:clamp(42px,8vw,108px);line-height:.96}\n'+'\n'.join(hero_css)+'\n'+'\n'.join(l for l in blk('#fourteen{').splitlines() if not l.startswith(('#after','@media(min-width:761px){#after','@media(max-width:760px){#after')))+blk('#films{padding-bottom')+blk('#credibility{')+blk('#why{padding')+blk('#tools{padding')+blk('#done{padding')+re.sub(r'(^|\})\.big',r'\1#worth .big',blk('#worth{padding'),flags=re.M)+'#worth .big{max-width:none}'+blk('#faq{display')+'\n'.join(l for l in blk('#pricing .lead').splitlines() if l.startswith(('#pricing','.pc','@media(max-width:860px)')))+'\n'+blk('.toast{')+'\n@media(max-width:800px){#done .pin{padding-top:96px}#fourteen .pin,#why .pin{padding-top:max(104px,13svh)}.stg{top:92px}}\n')
js=re.search(r'\n<script>\{\n(.*)\}</script></body>',land,re.S)[1];parts=re.split(r'\n(?=// ---- )',js);part=lambda m:root(next(x for x in parts if x.startswith('// ---- '+m)))
j14=one(part('fourteen'),"'People don’t buy from the first video.'","H0");j14=one(j14,"let was=0;","H0=h.textContent;let was=0;")
jf=one(part('films'),"for(const v of S[id]||[])","for(const v of [...(S[id]||[])].sort((a,b)=>(b.file===$('#films').dataset.first)-(a.file===$('#films').dataset.first)))")
toast=one(root(re.search(r"// opens the visitor's mail app.*",js,re.S)[0]),"'.mail,.book[data-m]'","'a[href^=\"mailto:\"]'")
on=lambda p,i:p.replace('\n{',f"\nif($('{i}')){{",1)  # a page may leave a section out
open(R+'/sections.js','w').write('// Made by .pages/build.py from index.html. Edit index.html, not this file.\n{\n'+parts[0].split("$('#yr')")[0]+'\n'+'\n'.join([on(j14,'#fourteen'),on(part('the line'),'#line'),on(jf,'#films'),on(part('credibility'),'#credibility'),on(part('what it could'),'#worth'),on(part('why us'),'#why'),on(part('tools'),'#tools'),on(part('done for you'),'#done'),toast])+'\n}\n')
NAV=[(x['path'],x['nav']) for x in M[:4]]+[('/service','Services'),('/use-case','Use cases')]+[(x['path'],x['nav']) for x in M[4:]]+[('/seo-playbook','SEO playbook')]
HUB={'industry':'Industries','use-case':'Use cases','service':'Services'}
book=lambda n:f'<a class="btn book" href="mailto:{MAIL}?subject={quote("Get seen: "+n)}&amp;body={quote("Brand:"+chr(10)+"Website:"+chr(10)+"What we sell:"+chr(10)+"Good times for a call (with time zone):"+chr(10))}">Get seen</a>'
GR=[('Launching something',['product-launch','after-launch','product-hunt-launch','feature-launch','app-launch','waitlist','rebrand','funding-announcement']),('Getting found',['found-on-reddit','reddit-reputation','ai-answers','competitor-comparison','new-category','new-market','founder-led-content']),('Winning and keeping customers',['first-100-customers','demo-bookings','free-trial-signups','renewals','customer-education','what-to-post','low-ad-budget','ad-fatigue','one-video-into-many'])]
assert sorted(sum((g for _,g in GR),[]))==sorted(UN)
TR=['reddit-marketing','reviews','aeo-geo','social-tracking','revenue-tracking']
def links_all(company):
    G=lambda n:[f'/use-case/{y}' for y in n]
    col=lambda h,l:f'<div><h2>{h}</h2>'+''.join(f'<a href="{a}">{q(t)}</a>' for a,t in l)+'</div>'
    ind=lambda c:[(f'/industry/{x[0]}',x[1]) for x in I if x[2]==c]
    uc=lambda a:[(f'/use-case/{y}',UN[y][1]) for y in a]
    return '<div class="fa">'+col('Content',[(f'/service/{x[0]}',x[1]) for x in S if x[0] not in TR])+col('Credibility and tracking',[(f'/service/{x}',SN[x][1]) for x in TR])+col('Industries',ind('saas'))+col('Use cases: launches',uc(GR[0][1]))+col('Use cases: growth',uc(GR[1][1]+GR[2][1]))+col('Company',company+[(x['path'],x['nav']) for x in M]+[('/seo-playbook','SEO playbook'),('/industry','All industries'),('/use-case','All use cases'),('/service','All services'),('/sitemap','All pages')])+'</div>'
import playbook
promo=playbook.promo
def page(path,title,desc,body,crumbs,kind):
    if len(title)>65:title=title.replace(', done for you |',' |').replace(': how to plan it |',' |')  # keep titles short enough to show in full
    ld={'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':n+1,'name':a,'item':B+(b if b!='/' else '/')} for n,(a,b) in enumerate(crumbs)]}
    cur=lambda k:' aria-current="page"' if kind==k else ''
    h=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{q(title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{q(desc)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{B}{path}">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="website"><meta property="og:url" content="{B}{path}"><meta property="og:title" content="{q(title)}"><meta property="og:description" content="{q(desc)}"><meta property="og:site_name" content="The Distribution Co."><meta property="og:image" content="{B}/share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="The Distribution Co. People don’t buy from the launch video."><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{q(title)}"><meta name="twitter:description" content="{q(desc)}"><meta name="twitter:image" content="{B}/share.png">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/icon.svg" type="image/svg+xml"><link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/font.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/pages.css"><link rel="stylesheet" href="/sections.css"><link rel="stylesheet" href="/nav.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace('<','\\u003c')}</script>
</head><body>
<header><a class="logo" href="/">The Distribution Co.</a><nav aria-label="Main">{''.join(f'<a href="{a}"{cur(a[1:])}>{t}</a>' for a,t in NAV)}{book(crumbs[-1][0])}<button class="mb" aria-label="Open menu" aria-expanded="false"><i></i></button></nav></header>
<div id="menu" hidden><a href="/">Home</a>{''.join(f'<a href="{a}">{t}</a>' for a,t in NAV+[('/industry','Industries')])}<a href="mailto:{MAIL}?subject=Get%20seen">Get seen</a></div>
<main>
{body}
{promo(path)}<section class="end"><canvas aria-hidden="true"></canvas><h2>Get seen.</h2><p class="lead">See how one idea becomes customers, from first film to fourteenth.</p><div class="act"><a class="btn" href="{"/pricing" if path=="/how-it-works" else "/how-it-works"}">{"See how pricing works" if path=="/how-it-works" else "See how we work"}</a>{book(crumbs[-1][0]).replace('class="btn book"','class="btn o book"')}</div></section>
</main>
{HT}<footer><div class="fh"><p>You built something good. Let’s get it seen.</p><a href="mailto:{MAIL}">{MAIL}</a></div>
{links_all([('/','Home')])}
<p class="ft"><span>© {datetime.date.today().year} The Distribution Co.</span><a class="ec" href="https://earlycustomers.com" target="_blank" rel="noopener"><img src="/brand/early-customers.svg" alt="" width="29" height="30">An Earlycustomers.com product</a></p><p class="fw" aria-hidden="true">The Distribution Co.</p></footer>
<script src="/content.js"></script><script src="/pages.js"></script><script src="/sections.js"></script>
</body></html>
'''
    d=R+path;os.makedirs(d,exist_ok=True);open(d+'/index.html','w').write(h);URLS.append(path)
def bc(c): return '<nav class="bc-n" aria-label="Breadcrumb"><ol class="bc">'+''.join(f'<li><a href="{b}">{q(a)}</a></li>' if n<len(c)-1 else f'<li aria-current="page">{q(a)}</li>' for n,(a,b) in enumerate(c))+'</ol></nav>'
def hero(c,h1,intro,n): return f'<section class="hero"><div>{bc(c)}<h1>{q(h1)}</h1><p class="lead">{q(intro)}</p><div class="act">{book(c[-1][0])}<a class="btn o" href="{"/films" if c[-1][1]=="/how-it-works" else "/how-it-works"}">{"Watch the films" if c[-1][1]=="/how-it-works" else "See how we work"}</a></div></div><canvas data-n="{n}" aria-hidden="true"></canvas></section>'
def links(*g): return '<section><div class="lk">'+''.join(f'<div><h2>{h}</h2>'+''.join(f'<a href="{a}">{q(t)}</a>' for a,t in l)+'</div>' for h,l in g)+'</div></section>'
li=lambda k,D,ids:[(f'/{k}/{x}',D[x][1]) for x in ids]
def near(L,x,n,key=None):
    P=[y for y in L if key is None or y[key]==x[key]];i=P.index(x);return [P[(i+j)%len(P)][0] for j in range(1,n+1)]
URLS=[]
for k in HUB: shutil.rmtree(f'{R}/{k}',ignore_errors=True)
for n,x in enumerate(I):
    s,name,cat,h1,desc,intro,hard,qs,ideas,care,subs,count,us,ss,fm=x;c=[('Home','/'),('Industries','/industry'),(name,f'/industry/{s}')]
    low=name if name in('AI tools','HR tech') else name[0].lower()+name[1:].replace('Web3','Web3')
    pt=("Your buyers take the long way.","They compare, ask an AI assistant and check with other people before they pay. We show up at each stop.")
    b=hero(c,h1,intro,n)+f'<section style="padding-top:0"><p class="big">{q(hard)}</p></section>'
    b+=f'<section class="w"><div class="two"><div><h2>What your buyers are asking.</h2><p>Questions like these get asked in public every day. We help you be the one who answers, openly and as your brand.</p><p class="sub">Places worth reading first: <b>{", ".join(subs)}</b>. Each has its own rules, so we learn those before we post.</p></div><ul class="qs">'+''.join(f'<li>{q(t)}</li>' for t in qs)+'</ul></div></section>'
    b+=f'<section><h2>Three things we’d make first.</h2><ul class="rows">'+''.join(f'<li>{q(t)}</li>' for t in ideas)+'</ul></section>'
    b+=f'<section class="w path"><div class="two"><div><h2>{pt[0]}</h2><p>{pt[1]}</p></div>{PATH.replace("var(--b)","#fff")}</div></section>'
    b+=f'<section class="pair"><div><h2>What we’re careful with.</h2><p>{q(care)}</p></div><div><h2>What we count.</h2><p>{q(count)}</p></div></section>'
    b+=links(('Good places to start',li('use-case',UN,us)),('What we’d use',li('service',SN,ss)),('Similar industries',li('industry',IN,near(I,x,3,2))))+shared(s,f'Your buyers ask things like “{qs[0]}” We start there, and find out what makes them say yes.',name,fm,ideas,low,qs[0])
    page(f'/industry/{s}',f'Marketing for {low}, done for you | The Distribution Co.',desc,b,c,'industry')
for n,x in enumerate(U):
    s,name,h1,desc,intro,signs,plan,miss,count,ins,ss,fm=x;c=[('Home','/'),('Use cases','/use-case'),(name,f'/use-case/{s}')]
    b=hero(c,h1,intro,n+31)
    b+=f'<section class="w"><div class="two"><h2>This is you if…</h2><ul class="rows" style="margin:0">'+''.join(f'<li>{q(t)}</li>' for t in signs)+'</ul></div></section>'
    b+=f'<section><h2>How we’d run it.</h2><ol class="steps">'+''.join(f'<li><h3>{q(a)}</h3><p>{q(d)}</p></li>' for a,d in plan)+'</ol></section>'
    b+=f'<section class="pair"><div><h2>The usual mistake.</h2><p>{q(miss)}</p></div><div><h2>What we count.</h2><p>{q(count)}</p></div></section>'
    b+=links(('Who it suits',li('industry',IN,ins)),('What we’d use',li('service',SN,ss)),('Related use cases',li('use-case',UN,near(U,x,3))))+shared(s,plan[0][1]+' Then we find what makes people care.',name,fm)
    page(f'/use-case/{s}',f'{name}: how to plan it | The Distribution Co.',desc,b,c,'use-case')
for n,x in enumerate(S):
    s,name,h1,desc,intro,get,how,good,notf,note,ins,us,fm=x;c=[('Home','/'),('Services','/service'),(name,f'/service/{s}')]
    b=hero(c,h1,intro,n+58)
    b+=f'<section class="w"><h2>What you get.</h2><ul class="rows">'+''.join(f'<li>{q(t)}</li>' for t in get)+'</ul></section>'
    b+=f'<section><h2>How it works.</h2><ol class="steps">'+''.join(f'<li><h3>{q(a)}</h3><p>{q(d)}</p></li>' for a,d in how)+'</ol></section>'
    b+=f'<section class="pair"><div><h2>Good for.</h2><p>{q(good)}</p></div><div><h2>Not for.</h2><p>{q(notf)}</p></div></section><section><p class="big">{q(note)}</p></section>'
    b+=links(('Industries that use it',li('industry',IN,ins)),('When to use it',li('use-case',UN,us)),('Other services',li('service',SN,near(S,x,3))))+shared(s,how[0][1]+' Then we match it to what your buyers ask.',name,fm)
    page(f'/service/{s}',f'{name} for SaaS and tech | The Distribution Co.',desc,b,c,'service')
idx=lambda k,L:'<div class="idx">'+''.join(f'<a href="/{k}/{x[0]}"><b>{q(x[1])}</b><span>{q(x[3] if k=="industry" else x[2])}</span></a>' for x in L)+'</div>'
def hub(k,h1,intro,desc,title,body,n): c=[('Home','/'),(HUB[k],f'/{k}')];page(f'/{k}',title,desc,hero(c,h1,intro,n)+body,c,k)
hub('industry','Every software market has its own doubts.','Find yours. Each page covers what your buyers ask, what we’d make first and where we’d be careful.',f'Marketing for SaaS and tech companies in {len(I)} markets: what buyers ask in each one, and what we would make first.','SaaS and tech industries we work with | The Distribution Co.','<section class="w"><h2>SaaS and tech</h2>'+idx('industry',I)+'</section>'+shared('industry','We learn your market: what buyers ask, what they doubt and what makes them care.','Industries','skai'),2)
hub('use-case','What are you trying to do?','Start with the job. Each page has a simple plan, the usual mistake and what to measure.','Marketing use cases: launches, Reddit, demo bookings, renewals and more, each with a plan, a common mistake and what to measure.','Marketing use cases and plans | The Distribution Co.',''.join(f'<section{" class=w" if n%2==0 else ""}><h2>{a}</h2>{idx("use-case",[UN[y] for y in g])}</section>' for n,(a,g) in enumerate(GR))+shared('use-case','Then we find the gap, and choose what to make for the job you picked.','Use cases','create'),4)
hub('service','One team for all of it.','From knowing what to post to showing you the revenue, all on tools we built in-house. Take one, or run them together.','Services for SaaS and tech: films, content, Reddit, reviews, AEO and GEO, social tracking and revenue tracking, all done for you.','Services: content, credibility, tracking | The Distribution Co.','<section class="w"><h2>What we make</h2>'+idx('service',[x for x in S if x[0] not in TR])+'</section><section><h2>How we make it count</h2>'+idx('service',[SN[x] for x in TR])+'</section>'+shared('service','Then we choose the formats that fit what we found.','Services','flowly'),0)
# the pages in the top menu: their own text first, then sections shared with the home page
NM={p:t for p,t in NAV};NM.update({f'/{k}/{x[0]}':x[1] for k,L in(('industry',I),('use-case',U),('service',S)) for x in L})
TONE=dict(F14='bb',LINE='bb',FILMS='bb',CRED='ww',TOOLS='bb',WORTH='bb',WHY='wb',DONE='bb',PRICE='bb',rows='ww',two='ww',steps='bb',pair='bb',table='ww',faq='bb')
def part_html(x):
    k=x[0];li_=lambda L:''.join(f'<li>{q(t)}</li>' for t in L)
    if k=='rows': return f'<section class="w"><h2>{q(x[1])}</h2><ul class="rows">{li_(x[2])}</ul></section>'
    if k=='two': return f'<section class="w"><div class="two"><div><h2>{q(x[1])}</h2><p class="lead">{q(x[2])}</p></div><ul class="rows" style="margin:0">{li_(x[3])}</ul></div></section>'
    if k=='steps': return f'<section><h2>{q(x[1])}</h2><ol class="steps">'+''.join(f'<li><h3>{q(a)}</h3><p>{q(d)}</p></li>' for a,d in x[2])+'</ol></section>'
    if k=='pair': return f'<section class="pair"><div><h2>{q(x[1])}</h2><p>{q(x[2])}</p></div><div><h2>{q(x[3])}</h2><p>{q(x[4])}</p></div></section>'
    if k=='table': return f'<section class="w"><h2>{q(x[1])}</h2><div class="cmp" role="region" aria-label="{q(x[1])}" tabindex="0"><table><thead><tr>'+''.join(f'<th scope="col">{q(t)}</th>' if t else '<td></td>' for t in x[2])+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+q(r[0])+'</th>'+''.join(f'<td data-h="{q(h)}">{q(t)}</td>' for h,t in zip(x[2][1:],r[1:]))+'</tr>' for r in x[3])+'</tbody></table></div></section>'
    if k=='faq': return '<section id="faq"><h2>Fair questions.</h2><div>'+''.join(f'<details{" open" if n==0 else ""}><summary>{q(a)}</summary><p>{q(d)}</p></details>' for n,(a,d) in enumerate(x[1]))+'</div></section>'
for m in M:
    X[m['path']]=m['x'];D=shared(m['path'],'Then our team finds the gap, and what you can say that nobody else has.',m['nav'],m['film'],pick=1)
    h='';t='b'
    for x in m['body']:
        k=x if isinstance(x,str) else x[0];a=TONE[k]
        if a[0]!=t: h+=HT if t=='b' else HF
        h+=D[x] if isinstance(x,str) else part_html(x);t=a[1]
    if t=='w': h+=HF
    c=[('Home','/'),(m['nav'],m['path'])]
    page(m['path'],m['title'],m['desc'],hero(c,m['h1'],m['intro'],m['n'])+h+links(*[(g,[(u,NM[u]) for u in L]) for g,L in m['links']]),c,m['path'][1:])
playbook.build(globals())
# every page of the site on one page, in the same order as the site itself
c=[('Home','/'),('All pages','/sitemap')]
page('/sitemap','All pages on our site | The Distribution Co.','Every page on The Distribution Co. in one place: how we work, services, industries, use cases and the full SEO playbook.',f'<section style="padding-bottom:0">{bc(c)}<h1>All pages.</h1><p class="lead" style="margin-top:24px">Everything on this site, in one list.</p></section>'+links(('Start here',[('/','Home')]+[(x['path'],x['nav']) for x in M]),('Services',[('/service','All services')]+[(f'/service/{x[0]}',x[1]) for x in S]),('Industries',[('/industry','All industries')]+[(f'/industry/{x[0]}',x[1]) for x in I]))+links(('Use cases',[('/use-case','All use cases')]+[(f'/use-case/{x[0]}',x[1]) for x in U]),('SEO playbook',[('/seo-playbook','Start here')]+[(f'/seo-playbook/{x[0]}',x[1]) for x in playbook.CH[:10]]),('SEO playbook, continued',[(f'/seo-playbook/{x[0]}',x[1]) for x in playbook.CH[10:]]+[('/seo-playbook/sources','Sources')])),c,'sitemap')
# old consumer-brand pages are 301 redirects now: see routes in render.yaml
t=datetime.date.today().isoformat()
# lastmod only moves when that page's HTML really changed
import hashlib
LM=os.path.join(R,'.pages/lastmod.json');old=json.load(open(LM)) if os.path.exists(LM) else {}
P=['/']+sorted(URLS,key=lambda u:(u.split('/')[1],u))
new={}
for u in P:
    h=hashlib.sha256(open(R+(u if u!='/' else '')+'/index.html','rb').read()).hexdigest()[:16];o=old.get(u);new[u]=o if o and o[0]==h else [h,t]
json.dump(new,open(LM,'w'),indent=0)
img=lambda u:f'<image:image><image:loc>{B}/playbook-art/{u.split("/")[-1] if u!="/seo-playbook" else "start"}.png</image:loc></image:image>' if u.startswith('/seo-playbook') and not u.endswith('/sources') else ''
open(R+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+''.join(f'  <url><loc>{B}{u}</loc><lastmod>{new[u][1]}</lastmod>{img(u)}</url>\n' for u in P)+'</urlset>\n')
print(len(URLS),'pages,',len(P),'sitemap addresses')
new=re.sub(r'<!-- all pages -->.*?<!-- /all pages -->',lambda m:'<!-- all pages -->'+links_all([('/','Home')])+'<!-- /all pages -->',land,flags=re.S)
open(R+'/index.html','w').write(new)
