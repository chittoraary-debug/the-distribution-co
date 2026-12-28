"""Builds the industry, use case and service pages and sitemap.xml. Run: python3 .pages/build.py
Edit the text in industries.py, usecases.py and services.py. The main landing page is never touched."""
import os,re,json,html,shutil,datetime,sys
from urllib.parse import quote
from industries import I;from usecases import U;from services import S
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));B='https://thedistributionco.com';MAIL='founder@earlycustomers.com'
E=lambda t:html.escape(t.replace("'","’"),quote=True)
def q(t):
    t=re.sub(r'(^|[\s(])"',r'\1“',t).replace('"','”');return E(t).replace('&#x27;','’')
IN={x[0]:x for x in I};UN={x[0]:x for x in U};SN={x[0]:x for x in S}
FILM={'skai':('Skai.trade','launch film',0),'create':('Create','launch film',0),'skedul':('Skedul','launch film',0),'carpool':('Carpool','launch film',0),'flowly':('Flowly','launch film',0),'muji':('Muji','vertical explainer',1),'starwars':('Star Wars','vertical explainer',1),'yt-creator':('Creator edit','YouTube edit',0),'yt-finance':('Finance edit','YouTube edit',0)}
land=open(R+'/index.html').read();svgs=re.findall(r'<svg viewBox="0 0 520 300".*?</svg>',land,re.S);assert len(svgs)==2
HUB={'industry':'Industries','use-case':'Use cases','service':'Services'}
book=lambda n:f'<a class="btn book" href="mailto:{MAIL}?subject={quote("Book a call: "+n)}&amp;body={quote("Brand:"+chr(10)+"Website:"+chr(10)+"What we sell:"+chr(10)+"Good times for a call (with time zone):"+chr(10))}">Book a call</a>'
def page(path,title,desc,body,crumbs,kind):
    ld={'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':n+1,'name':a,'item':B+(b if b!='/' else '/')} for n,(a,b) in enumerate(crumbs)]}
    cur=lambda k:' aria-current="page"' if kind==k else ''
    h=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{q(title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{q(desc)}">
<link rel="canonical" href="{B}{path}">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="website"><meta property="og:url" content="{B}{path}"><meta property="og:title" content="{q(title)}"><meta property="og:description" content="{q(desc)}"><meta property="og:image" content="{B}/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32'/%3E%3Ccircle cx='16' cy='16' r='8' fill='white'/%3E%3C/svg%3E">
<link rel="preload" href="/font.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/pages.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace('<','\\u003c')}</script>
</head><body>
<header><a class="logo" href="/">The Distribution Co.</a><nav aria-label="Main"><a href="/">Home</a><a href="/industry"{cur('industry')}>Industries</a><a href="/use-case"{cur('use-case')}>Use cases</a><a href="/service"{cur('service')}>Services</a></nav>{book(crumbs[-1][0])}</header>
<main>
{body}
<section class="end"><canvas aria-hidden="true"></canvas><h2>Get seen.</h2><p class="lead">See how one idea becomes customers, from first film to fourteenth.</p><div class="act"><a class="btn" href="/">See how we work</a>{book(crumbs[-1][0]).replace('class="btn book"','class="btn o book"')}</div></section>
</main>
<footer><div class="fc"><p>You built something good. Let’s get it seen.</p>
<div><h2>Services</h2><a href="/service/launch-films">Launch films</a><a href="/service/reddit-marketing">Reddit marketing</a><a href="/service/youtube-editing">YouTube editing</a><a href="/service">All services</a></div>
<div><h2>Who it’s for</h2><a href="/industry/ai-tools">AI tools</a><a href="/industry/fintech">Fintech</a><a href="/industry/skincare">Skincare</a><a href="/industry">All industries</a></div>
<div><h2>Company</h2><a href="/">Home</a><a href="/use-case">Use cases</a><a href="mailto:{MAIL}">Email us</a></div></div>
<p class="ft">© {datetime.date.today().year} The Distribution Co.</p><p class="fw" aria-hidden="true">The Distribution Co.</p></footer>
<script src="/content.js"></script><script src="/pages.js"></script>
</body></html>
'''
    d=R+path;os.makedirs(d,exist_ok=True);open(d+'/index.html','w').write(h);URLS.append(path)
def bc(c): return '<nav class="bc-n" aria-label="Breadcrumb"><ol class="bc">'+''.join(f'<li><a href="{b}">{q(a)}</a></li>' if n<len(c)-1 else f'<li aria-current="page">{q(a)}</li>' for n,(a,b) in enumerate(c))+'</ol></nav>'
def hero(c,h1,intro,n): return f'<section class="hero"><div>{bc(c)}<h1>{q(h1)}</h1><p class="lead">{q(intro)}</p><div class="act">{book(c[-1][0])}<a class="btn o" href="/">See how we work</a></div></div><canvas data-n="{n}" aria-hidden="true"></canvas></section>'
def film(k,h,p):
    n,kind,t=FILM[k];return f'<section><div class="film{" t" if t else ""}"><video data-loop="/films/{k}-loop.mp4" data-full="/films/{k}.mp4" poster="/films/{k}.jpg" muted loop playsinline preload="none" aria-label="{n}, {kind}"></video><div><h2>{q(h)}</h2><p>{q(p)} This one is {n}, a {kind}.</p><button class="btn o" type="button">Play with sound</button></div></div></section>'
def links(*g): return '<section><div class="lk">'+''.join(f'<div><h2>{h}</h2>'+''.join(f'<a href="{a}">{q(t)}</a>' for a,t in l)+'</div>' for h,l in g)+'</div></section>'
li=lambda k,D,ids:[(f'/{k}/{x}',D[x][1]) for x in ids]
def near(L,x,n,key=None):
    P=[y for y in L if key is None or y[key]==x[key]];i=P.index(x);return [P[(i+j)%len(P)][0] for j in range(1,n+1)]
URLS=[]
for k in HUB: shutil.rmtree(f'{R}/{k}',ignore_errors=True)
F14='<div class="f14" aria-hidden="true">'+'<i></i>'*14+'</div>'
FH={0:("What it can look like.","Here’s some of our work."),1:("The kind of film we make.","A small piece of our work."),2:("See the standard.","Play one with the sound on.")}
for n,x in enumerate(I):
    s,name,cat,h1,desc,intro,hard,qs,ideas,care,subs,count,us,ss,fm=x;c=[('Home','/'),('Industries','/industry'),(name,f'/industry/{s}')]
    low=name if name in('AI tools','HR tech') else name[0].lower()+name[1:].replace('Web3','Web3')
    path=svgs[0 if cat=='saas' else 1];pt=("Your buyers take the long way.","They compare, ask around and check with other people before they pay. We show up at each stop.") if cat=='saas' else ("Your buyers decide fast, then double-check.","They see it, want it, then go looking for proof. We make sure they find it.")
    b=hero(c,h1,intro,n)+f'<section style="padding-top:0"><p class="big">{q(hard)}</p></section>'
    b+=f'<section class="w"><div class="two"><div><h2>What your buyers are asking.</h2><p>Questions like these get asked in public every day. We help you be the one who answers, openly and as your brand.</p><p class="sub">Places worth reading first: <b>{", ".join(subs)}</b>. Each has its own rules, so we learn those before we post.</p></div><ul class="qs">'+''.join(f'<li>{q(t)}</li>' for t in qs)+'</ul></div></section>'
    b+=f'<section><h2>Three things we’d make first.</h2><ul class="rows">'+''.join(f'<li>{q(t)}</li>' for t in ideas)+'</ul></section>'
    b+=f'<section class="w path"><div class="two"><div><h2>{pt[0]}</h2><p>{pt[1]}</p></div>{path.replace("var(--b)","#fff")}</div></section>'
    b+=film(fm,*FH[n%3])+f'<section class="pair"><div><h2>What we’re careful with.</h2><p>{q(care)}</p></div><div><h2>What we count.</h2><p>{q(count)}</p></div></section>'
    b+=links(('Good places to start',li('use-case',UN,us)),('What we’d use',li('service',SN,ss)),('Similar industries',li('industry',IN,near(I,x,3,2))))
    page(f'/industry/{s}',f'Marketing for {low}: film, Reddit, content | The Distribution Co.',desc,b,c,'industry')
for n,x in enumerate(U):
    s,name,h1,desc,intro,signs,plan,miss,count,ins,ss,fm=x;c=[('Home','/'),('Use cases','/use-case'),(name,f'/use-case/{s}')]
    b=hero(c,h1,intro,n+31)
    b+=f'<section class="w"><div class="two"><h2>This is you if…</h2><ul class="rows" style="margin:0">'+''.join(f'<li>{q(t)}</li>' for t in signs)+'</ul></div></section>'
    b+=f'<section><h2>How we’d run it.</h2><ol class="steps">'+''.join(f'<li><h3>{q(a)}</h3><p>{q(d)}</p></li>' for a,d in plan)+'</ol></section>'
    b+=f'<section class="pair"><div><h2>The usual mistake.</h2><p>{q(miss)}</p></div><div><h2>What we count.</h2><p>{q(count)}</p></div></section>'
    b+=film(fm,*FH[(n+1)%3])
    b+=f'<section class="w"><h2>Nobody buys on the first video.</h2><p style="margin-top:18px">Plan for the ones after it. We keep going past the point where most brands stop.</p>{F14}</section>'
    b+=links(('Who it suits',li('industry',IN,ins)),('What we’d use',li('service',SN,ss)),('Related use cases',li('use-case',UN,near(U,x,3))))
    page(f'/use-case/{s}',f'{name}: how to plan it | The Distribution Co.',desc,b,c,'use-case')
for n,x in enumerate(S):
    s,name,h1,desc,intro,get,how,good,notf,note,ins,us,fm=x;c=[('Home','/'),('Services','/service'),(name,f'/service/{s}')]
    b=hero(c,h1,intro,n+58)+film(fm,*FH[(n+2)%3])
    b+=f'<section class="w"><h2>What you get.</h2><ul class="rows">'+''.join(f'<li>{q(t)}</li>' for t in get)+'</ul></section>'
    b+=f'<section><h2>How it works.</h2><ol class="steps">'+''.join(f'<li><h3>{q(a)}</h3><p>{q(d)}</p></li>' for a,d in how)+'</ol></section>'
    b+=f'<section class="pair"><div><h2>Good for.</h2><p>{q(good)}</p></div><div><h2>Not for.</h2><p>{q(notf)}</p></div></section><section><p class="big">{q(note)}</p></section>'
    b+=links(('Industries that use it',li('industry',IN,ins)),('When to use it',li('use-case',UN,us)),('Other services',li('service',SN,near(S,x,3))))
    page(f'/service/{s}',f'{name} for SaaS and D2C brands | The Distribution Co.',desc,b,c,'service')
idx=lambda k,L:'<div class="idx">'+''.join(f'<a href="/{k}/{x[0]}"><b>{q(x[1])}</b><span>{q(x[3] if k=="industry" else x[2])}</span></a>' for x in L)+'</div>'
def hub(k,h1,intro,desc,title,body,n): c=[('Home','/'),(HUB[k],f'/{k}')];page(f'/{k}',title,desc,hero(c,h1,intro,n)+body,c,k)
hub('industry','Every market has its own doubts.','Find yours. Each page covers what your buyers ask, what we’d make first and where we’d be careful.','Marketing by industry: 30 SaaS and D2C markets, what buyers ask in each one and what we would make first.','Industries we work with: SaaS and D2C | The Distribution Co.','<section class="w"><h2>SaaS</h2>'+idx('industry',[x for x in I if x[2]=='saas'])+'</section><section><h2>D2C and e-commerce</h2>'+idx('industry',[x for x in I if x[2]=='d2c'])+'</section>',2)
G=[('Launching something',['product-launch','after-launch','product-hunt-launch','feature-launch','app-launch','waitlist','rebrand','funding-announcement','new-drop']),('Getting found',['found-on-reddit','reddit-reputation','ai-answers','competitor-comparison','new-category','new-market','founder-led-content']),('Winning and keeping customers',['first-100-customers','demo-bookings','free-trial-signups','repeat-orders','customer-education','seasonal-sale','low-ad-budget','ad-fatigue','one-video-into-many'])]
assert sorted(sum((g for _,g in G),[]))==sorted(UN)
hub('use-case','What are you trying to do?','Start with the job. Each page has a simple plan, the usual mistake and what to measure.','Marketing use cases: launches, Reddit, demo bookings, repeat orders and more, each with a plan, a common mistake and what to measure.','Marketing use cases and plans | The Distribution Co.',''.join(f'<section{" class=w" if n%2==0 else ""}><h2>{a}</h2>{idx("use-case",[UN[y] for y in g])}</section>' for n,(a,g) in enumerate(G)),4)
hub('service','One team for all of it.','Film, Reddit and content, made and published for you. Take one, or run them together.','Services: launch films, explainers, YouTube editing, short-form video, Reddit marketing, LinkedIn and X content for SaaS and D2C brands.','Services: film, Reddit and content | The Distribution Co.','<section class="w"><h2>What we make</h2>'+idx('service',S)+'</section>',0)
t=datetime.date.today().isoformat();P=['/']+sorted(URLS,key=lambda u:(u.split('/')[1],u))
open(R+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{B}{u}</loc><lastmod>{t}</lastmod></url>\n' for u in P)+'</urlset>\n')
print(len(URLS),'pages,',len(P),'sitemap addresses')
