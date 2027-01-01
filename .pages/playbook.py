# Builds /seo-playbook from .pages/playbook/source.md (the Notion document) and .pages/playbook/svg (its diagrams).
import re,json,os,html,shutil,math
from playbook_art import art,small,keys,ALT
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'playbook')
PUB='2027-01-01'
# slug, short name, part, menu question, page title, description, icon
CH=[
('what-is-seo-aeo-geo','SEO, AEO and GEO',0,'What do SEO, AEO and GEO mean?','What SEO, AEO and GEO mean, in plain words','SEO, AEO and GEO explained simply: what each one means, how a page gets onto Google, and which parts are only new names for old work.','M3 8l2-4h10l2 4M4 8v8h12V8M8 16v-5h4v5'),
('how-google-works','How Google works',0,'How does Google find and rank pages?','How Google works: crawling, indexing, ranking','How Google finds, reads, stores and ranks pages, ten ways it discovers URLs, and how to rescue a page that nothing links to.','M9 3a6 6 0 1 0 0 12A6 6 0 0 0 9 3zM13.5 13.5L17 17'),
('how-ai-answers-work','ChatGPT and AI answers',0,'How do ChatGPT and Perplexity answer?','How ChatGPT and Perplexity find answers','What a language model does, why it needs to search first, and how your pages can be cited by ChatGPT, Perplexity and other AI tools.','M4 6h12v9H4zM10 6V3M7.5 10.5h.01M12.5 10.5h.01'),
('how-google-ranks-pages','How pages are ranked',0,'How does Google choose the order?','How Google ranks pages: the main systems','The ranking systems Google names, what the leaked documents do and don’t tell us, and how to move a page that is stuck on page one.','M4 16v-5M10 16V4M16 16V8'),
('keyword-research','Keyword research',1,'How do I find good keywords?','Keyword research: a nine-step guide','A full keyword research process with free tools: starting words, intent, difficulty, trends, filtering, and grouping keywords into pages.','M3 7l7-4 7 4-7 4zM3 11l7 4 7-4'),
('content-planning','Content planning',1,'How do I plan which pages to make?','Content planning for SEO, step by step','Turn a keyword list into a plan: what to create, improve or merge, the page type, topic clusters, writer briefs and a calendar.','M3 5h14v12H3zM3 9h14M7 3v4M13 3v4'),
('writing-with-ai','Writing with AI',2,'How do I write with AI properly?','How to write SEO content with AI','Seven steps for writing with AI without thin or made-up content, plus 15 kinds of content and how to build each one.','M4 16l1-4 8-8 3 3-8 8zM11 6l3 3'),
('publishing-a-page','Publishing a page',2,'How do I publish a page the right way?','How to publish a web page the right way','Headings, links, buttons, images and forms: how to publish a page that is easy to read, easy to use and easy for Google to understand.','M10 13V3M6 7l4-4 4 4M3 13v4h14v-4'),
('titles-and-meta-tags','Titles and meta tags',2,'How do I write titles and descriptions?','Title tags, descriptions and robots tags','How to write title tags and meta descriptions, when to use noindex and the snippet tags, and how to make pages easy for AI agents.','M3 4h14v12H3zM6 8h8M6 12h5'),
('robots-txt','robots.txt',3,'What does robots.txt do?','robots.txt explained, with examples','How to read, write, test and change robots.txt safely, which AI bots to allow, and the one character that can hide a whole site.','M5 17V3h10v14M3 17h14M12 10h.01'),
('crawl-budget','Crawl budget',3,'What is crawl budget?','Crawl budget: when it matters and what to do','Who needs to care about crawl budget, how to read Crawl stats, and how to stop Google wasting visits on filters and redirects.','M10 3a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM10 6v4l3 2'),
('htaccess','The .htaccess file',3,'How do I set up redirects in .htaccess?','.htaccess for SEO: redirects and safe rules','Copy-paste .htaccess rules for redirects, clean URLs, noindex on PDFs and error pages, with a safe way to change the file.','M6 6l-4 4 4 4M14 6l4 4-4 4'),
('internal-links','Internal links: the basics',4,'Why do internal links matter?','Internal links: how they work and what to fix','How internal links help Google find pages and share importance, how to write anchor text, and how to fix an existing site.','M8 12l4-4M7 9l-2 2a3 3 0 0 0 4 4l2-2M13 11l2-2a3 3 0 0 0-4-4L9 7'),
('building-internal-links','Internal links: building them',4,'How do I build internal links?','How to build internal links in WordPress','Build one connected topic in a week: the link sheet, a handbook page, links to the service page, and the homepage and menu.','M3 5h5v4H3zM12 11h5v4h-5zM8 7h4a2 2 0 0 1 2 2v2'),
('schema-basics','Schema: the basics',4,'What is schema, and how do I start?','Schema markup basics, with code examples','What schema really does for search, which type goes on which page, and complete article and organization examples to copy.','M7 3C4 3 6 9 3 10c3 1 1 7 4 7M13 3c3 0 1 6 4 7-3 1-1 7-4 7'),
('breadcrumb-and-local-schema','Breadcrumb and local schema',4,'How do I add breadcrumb and local business schema?','Breadcrumb and local business schema','Complete JSON-LD for breadcrumbs, local businesses and people, with every field explained and a two-branch example.','M10 3a5 5 0 0 1 5 5c0 4-5 9-5 9S5 12 5 8a5 5 0 0 1 5-5zM10 8h.01'),
('content-pruning','Content pruning',5,'What do I do with old, weak pages?','Content pruning: keep, update, merge, delete','How to check old and weak pages in ten steps, when to redirect or delete, and how to measure the change fairly.','M6 6a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM6 18a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM8 5l9 10M8 15l9-10'),
('backlinks','Backlinks',5,'What makes a good backlink?','Backlinks: what makes a good one','Whether backlinks still matter, which kinds help, what Google calls link spam, and what to say when someone wants 100 links a month.','M8 5h7v7M15 5l-9 9'),
('outreach','Outreach',5,'Who do I contact for links, and how?','Link building outreach that gets replies','Find the right articles, score them, reach the right person and write short, honest emails. Includes five templates and a scoring sheet.','M3 5h14v10H3zM3 6l7 5 7-5')]
PARTS=['Understand the basics','Choose what to write','Write and publish','Fix the technical side','Connect and label pages','Clean up and grow']
U='/seo-playbook'
# where each chapter helps on the rest of the site
REL={'what-is-seo-aeo-geo':['/service/aeo-geo','/ai-answers','/how-it-works'],'how-google-works':['/service/aeo-geo','/use-case/new-category','/outcomes'],'how-ai-answers-work':['/ai-answers','/service/aeo-geo','/use-case/ai-answers'],'how-google-ranks-pages':['/use-case/competitor-comparison','/service/reviews','/industry/marketing-software'],'keyword-research':['/service/social-tracking','/use-case/what-to-post','/use-case/new-market'],'content-planning':['/use-case/what-to-post','/service/content-repurposing','/how-it-works'],'writing-with-ai':['/service/linkedin-content','/use-case/founder-led-content','/whyus'],'publishing-a-page':['/service/explainer-videos','/use-case/customer-education','/films'],'titles-and-meta-tags':['/service/aeo-geo','/use-case/feature-launch','/industry/ecommerce-software'],'robots-txt':['/ai-answers','/industry/developer-tools','/industry/cybersecurity'],'crawl-budget':['/industry/ecommerce-software','/industry/analytics','/service/revenue-tracking'],'htaccess':['/use-case/rebrand','/industry/developer-tools','/industry/project-management'],'internal-links':['/use-case/free-trial-signups','/use-case/demo-bookings','/industry/hr-tech'],'building-internal-links':['/use-case/demo-bookings','/use-case/customer-education','/industry/sales-software'],'schema-basics':['/service/aeo-geo','/service/reviews','/industry/legaltech'],'breadcrumb-and-local-schema':['/service/reviews','/industry/proptech','/industry/healthtech'],'content-pruning':['/use-case/one-video-into-many','/service/content-repurposing','/use-case/renewals'],'backlinks':['/service/reddit-marketing','/use-case/found-on-reddit','/service/reviews'],'outreach':['/service/reddit-marketing','/use-case/funding-announcement','/use-case/first-100-customers']}
# and which chapters fit each page of the site
FIT={'/service/reddit-marketing':'backlinks outreach how-ai-answers-work','/service/reviews':'breadcrumb-and-local-schema backlinks how-google-ranks-pages','/service/aeo-geo':'what-is-seo-aeo-geo how-ai-answers-work schema-basics','/service/social-tracking':'keyword-research content-planning how-ai-answers-work','/service/revenue-tracking':'content-planning building-internal-links crawl-budget','/service/linkedin-content':'writing-with-ai content-planning keyword-research','/service/x-content':'writing-with-ai content-planning outreach','/service/content-repurposing':'content-pruning content-planning writing-with-ai',
'/use-case/ai-answers':'how-ai-answers-work what-is-seo-aeo-geo robots-txt','/use-case/found-on-reddit':'backlinks outreach how-ai-answers-work','/use-case/reddit-reputation':'how-google-ranks-pages backlinks content-pruning','/use-case/competitor-comparison':'keyword-research how-google-ranks-pages writing-with-ai','/use-case/rebrand':'htaccess titles-and-meta-tags content-pruning','/use-case/what-to-post':'keyword-research content-planning writing-with-ai','/use-case/new-category':'keyword-research what-is-seo-aeo-geo content-planning','/use-case/new-market':'keyword-research breadcrumb-and-local-schema content-planning','/use-case/renewals':'content-pruning internal-links publishing-a-page','/use-case/one-video-into-many':'content-planning publishing-a-page content-pruning','/use-case/demo-bookings':'building-internal-links publishing-a-page keyword-research','/use-case/free-trial-signups':'internal-links publishing-a-page titles-and-meta-tags','/use-case/funding-announcement':'outreach backlinks publishing-a-page','/use-case/product-hunt-launch':'outreach backlinks titles-and-meta-tags',
'/industry/developer-tools':'robots-txt htaccess schema-basics','/industry/cybersecurity':'robots-txt how-google-ranks-pages outreach','/industry/ecommerce-software':'crawl-budget titles-and-meta-tags internal-links','/industry/proptech':'breadcrumb-and-local-schema crawl-budget keyword-research','/industry/healthtech':'how-google-ranks-pages breadcrumb-and-local-schema writing-with-ai','/industry/legaltech':'schema-basics how-google-ranks-pages content-pruning','/industry/fintech':'how-google-ranks-pages titles-and-meta-tags backlinks','/industry/ai-tools':'how-ai-answers-work what-is-seo-aeo-geo keyword-research','/industry/analytics':'crawl-budget internal-links content-planning','/industry/crypto':'how-google-ranks-pages backlinks outreach','/industry/marketing-software':'keyword-research content-planning backlinks','/industry/hr-tech':'internal-links content-planning titles-and-meta-tags','/industry/edtech':'content-planning publishing-a-page schema-basics','/industry/logistics':'keyword-research building-internal-links how-google-works','/industry/project-management':'content-planning internal-links content-pruning','/industry/sales-software':'outreach building-internal-links keyword-research',
'/how-it-works':'content-planning keyword-research what-is-seo-aeo-geo','/films':'publishing-a-page content-planning titles-and-meta-tags','/ai-answers':'how-ai-answers-work what-is-seo-aeo-geo schema-basics','/outcomes':'content-planning crawl-budget content-pruning','/whyus':'writing-with-ai content-planning outreach','/pricing':'what-is-seo-aeo-geo keyword-research backlinks','/service':'what-is-seo-aeo-geo keyword-research how-ai-answers-work','/use-case':'content-planning keyword-research backlinks','/industry':'how-google-works keyword-research content-planning'}
REST=['publishing-a-page writing-with-ai content-planning','titles-and-meta-tags how-google-works publishing-a-page','keyword-research building-internal-links backlinks','content-planning titles-and-meta-tags outreach']
def promo(path):
    if path=='/sitemap': return ''
    by={c[0]:c for c in CH};L=(FIT.get(path) or REST[sum(map(ord,path))%4]).split()
    return '<section class="pbx"><div class="pbh"><h2>Learn to do it yourself.</h2><p>Free chapters from our <a href="/seo-playbook">SEO playbook</a>.</p></div><div class="pbc">'+''.join(f'<a href="{U}/{x}"><img src="/playbook-art/{x}.svg" alt="" width="700" height="440" loading="lazy"><b>{by[x][3]}</b></a>' for x in L)+'</div></section>'
e=lambda s:html.escape(s,quote=False)
ids={}
# ---------- text to HTML ----------
def inline(s):
    keep=[]
    def k(x): keep.append(x);return f'\x01{len(keep)-1}\x02'
    s=re.sub(r'<code>(.*?)</code>',lambda m:k('<code>'+e(m[1].replace('\\|','|').replace('\\_','_'))+'</code>'),s)
    s=re.sub(r'\\([\\|_*\[\]$`~<>{}])',lambda m:k(e(m[1])),s)
    s=re.sub(r'</?(b|i)>|<br ?/>',lambda m:k(m[0].replace('<b>','<strong>').replace('</b>','</strong>').replace('<i>','<em>').replace('</i>','</em>').replace('<br />','<br>')),s)
    s=e(s)
    def link(m):
        t,u=m[1],html.unescape(m[2])
        n=re.search(r'4486da869e088186a8beeaba5af1cfe2[^#]*#(\w+)',u)
        if n: return f'<a href="{U}/{ids[n[1]]}">{t}</a>' if n[1] in ids else t
        if re.match(r'https?://(www\.)?(example\.com|best-office-chairs\.com)',u): return t   # Notion turned example names into links
        return f'<a href="{html.escape(u)}" target="_blank" rel="noopener">{t}</a>'
    s=re.sub(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\((https?://[^)\s]+)\)',link,s)
    s=re.sub(r'(<a href="([^"]+)"[^>]*>)(.*?)</a>(?=<a href="\2")',lambda m:m[1]+m[3]+'\x03',s)
    while '\x03' in s: s=re.sub(r'\x03<a [^>]*>','',s,count=1)
    while '\x01' in s: s=re.sub('\x01(\\d+)\x02',lambda m:keep[int(m[1])],s)
    s=s.replace('<strong></strong>','').replace('</strong><strong>','')
    return s.strip()
plain=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h))).strip().replace(' ,',',').replace(' .','.')
def slug(t,used):
    s=re.sub(r'[^a-z0-9]+','-',plain(t).lower().replace('’','')).strip('-')[:60].strip('-') or 'part';b=s;n=2
    while s in used: s=f'{b}-{n}';n+=1
    used.add(s);return s
def cells(l):
    return [c.strip() for c in re.split(r'(?<!\\)\|',l.strip()[1:-1])]
def lst(L):
    root=[];st=[(-1,root)]
    for l in L:
        m=re.match(r'(\s*)(- \[[ x]\]|-|\d+\.) (.*)',l);d=len(m[1].expandtabs(4));it=[m[2],m[3],[]]
        while st[-1][0]>=d: st.pop()
        st[-1][1].append(it);st.append((d,it[2]))
    def out(I):
        if not I: return ''
        k=I[0][0]
        if '[' in k: return '<ul class="ck">'+''.join(f'<li><label><input type="checkbox"><span>{inline(t)}</span></label></li>' for _,t,_ in I)+'</ul>'
        t='ol' if k[0].isdigit() else 'ul';n=f' start="{int(k[:-1])}"' if t=='ol' and k!='1.' else ''
        return f'<{t}{n}>'+''.join(f'<li>{inline(x)}{out(c)}</li>' for _,x,c in I)+f'</{t}>'
    return out(root)
ICON={'💡':('idea','The idea','M10 2a6 6 0 0 0-3.5 10.9V15h7v-2.1A6 6 0 0 0 10 2zM7.5 18h5'),'⚠️':('warn','Common mistakes','M10 3l8 14H2zM10 8v4M10 14.5h.01'),'✅':('done','Checklist','M3 10l5 5L17 5')}
ic=lambda d,c='':f'<svg class="ic {c}" viewBox="0 0 20 20" aria-hidden="true"><path d="{d}"/></svg>'
def blocks(L,used,toc,figs,top=True):
    o='';i=0
    while i<len(L):
        l=L[i];s=l.strip()
        if not s or s=='---': i+=1;continue
        if s.startswith('```'):
            j=i+1;B=[]
            while L[j].strip()!='```': B.append(L[j]);j+=1
            lang={'html':'HTML','javascript':'.htaccess'}.get(s[3:],'Copy and use')
            o+=f'<div class="code"><div class="cb"><span>{lang}</span><button type="button" class="cp">{ic("M7 7h9v9H7zM4 13V4h9")}<span>Copy</span></button></div><pre tabindex="0"><code>{e(chr(10).join(B))}</code></pre></div>';i=j+1;continue
        if s.startswith(('<callout','<toggle')):
            tag=s[1:8].strip().split()[0];tag='callout' if 'callout' in s else 'toggle';j=i+1;B=[]
            while L[j].strip()!=f'</{tag}>': B.append(L[j]);j+=1
            if tag=='toggle':
                while not B[0].strip(): B.pop(0)
                t=inline(re.sub(r'^<b>[^\w]*',r'<b>',B[0].strip()));t=re.sub('</?strong>','',t)
                o+=f'<details class="tg"><summary>{t}</summary><div>{blocks(B[1:],used,toc,figs,0)}</div></details>'
            else:
                k=ICON[re.search('icon="([^"]+)"',s)[1]];body=blocks(B,used,toc,figs,0)
                if k[0]!='idea':
                    body=re.sub(rf'^<p><strong>{k[1]}</strong></p>','',body);h=slug(k[1],used);toc.append((2,k[1],h))
                    extra='<p class="pg" aria-live="polite"></p>' if k[0]=='done' else ''
                    o+=f'<section class="co {k[0]}"><h2 id="{h}">{ic(k[2])}{k[1]}</h2>{extra}{body}</section>'
                else: o+=f'<aside class="co idea">{ic(k[2])}<div>{body}</div></aside>'
            i=j+1;continue
        m=re.match(r'(#{3,4}) ?(.*)',s)
        if m:
            i+=1
            if not m[2].strip(): continue
            t=inline(m[2]);n=len(m[1])-1;h=slug(t,used);toc.append((n,plain(t),h))
            o+=f'<h{n} id="{h}">{t}<a class="an" href="#{h}" aria-label="Link to this section"></a></h{n}>';continue
        if s.startswith('<image'):
            n=len(figs)+1;cap=''  # svg files are numbered in page order
            j=i+1
            if not s.endswith('/>'):
                while L[j].strip()!='</image>': cap+=L[j].strip();j+=1
                j+=1
            else:
                while not L[j].strip(): j+=1
                if re.match(r'<i>.*</i>$',L[j].strip()): cap=L[j].strip()[3:-4];j+=1
                else: j=i+1
            cap=inline(re.sub('</?i>','',cap)).replace(' · 4 stages',' in four stages').replace('A page\'s','A page’s').replace("doesn't",'doesn’t').replace("we'll",'we’ll').replace("Google's",'Google’s').replace("it's",'it’s').replace('”best','“best')
            figs.append(n);o+=f'<figure class="fig"><div class="fs" tabindex="0" role="group" aria-label="Diagram">{diagram(n)}</div><figcaption>{cap}</figcaption></figure>';i=j;continue
        if s.startswith('|'):
            B=[]
            while i<len(L) and L[i].strip().startswith('|'): B.append(cells(L[i]));i+=1
            hd,rows=B[0],B[2:]
            o+='<div class="tb" tabindex="0" role="group" aria-label="Table"><table><thead><tr>'+''.join(f'<th scope="col">{inline(c)}</th>' if c else '<td></td>' for c in hd)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td data-l="{html.escape(plain(inline(hd[n])) if n<len(hd) else "")}">{inline(c)}</td>' for n,c in enumerate(r))+'</tr>' for r in rows)+'</tbody></table></div>';continue
        if re.match(r'(- |\d+\. )',s):
            B=[]
            while i<len(L) and re.match(r'\s*(- |\d+\. )',L[i]): B.append(L[i]);i+=1
            o+=lst(B);continue
        if s.startswith('>'):
            o+=f'<blockquote><p>{inline(s[1:].strip())}</p></blockquote>';i+=1;continue
        if s=='⚠️' or s.startswith(('⚠️ ','💡 ')):
            k='warn' if s[0]=='⚠' else 'idea';o+=f'<div class="nt">{ic(ICON["⚠️" if k=="warn" else "💡"][2])}<p>{inline(s.split(" ",1)[1])}</p></div>';i+=1;continue
        o+=f'<p>{inline(s)}</p>';i+=1
    return o
# ---------- diagrams: same drawing and words, redrawn in the site's black and white ----------
def diagram(n):
    s=open(f'{H}/svg/seo-{n:03}.svg').read();s=re.sub(r'<desc>.*?</desc>','',s,flags=re.S)
    s=re.sub(r'(<rect width="760" height="\d+" fill="#ffffff"\s*/>)','',s,count=1)
    vb=re.search(r'viewBox="([^"]+)"',s)[1];al=re.search(r'aria-label="([^"]*)"',s)[1]
    seen=[]   # painted boxes, so that words on a black box turn white
    num=lambda t,a,d=0.:float(m[1]) if (m:=re.search(rf'\b{a}="(-?[\d.]+)"',t)) else d
    def dark(x,y):
        d=False
        for a,b,w,h,k in seen:
            if a-1<=x<=a+w+1 and b-1<=y<=b+h+1: d=k
        return d
    def fix(m):
        t=m[0];tag=m[1]
        f=(re.search(r'\bfill="([^"]+)"',t) or [0,''])[1];st=(re.search(r'\bstroke="([^"]+)"',t) or [0,''])[1];op=num(t,'fill-opacity',1)
        sett=lambda t,a,v:re.sub(rf'\s{a}="[^"]*"','',t) if v is None else (re.sub(rf'(\s){a}="[^"]*"',rf'\1{a}="{v}"',t,count=1) if re.search(rf'\s{a}="',t) else re.sub(r'^<(\w+)',rf'<\1 {a}="{v}"',t))
        if tag=='text':
            d=dark(num(t,'x'),num(t,'y')-4);soft=f=='#515151'
            t=sett(t,'fill',('#c9c9c9' if soft else '#fff') if d else ('#555' if soft else '#000'));return sett(t,'fill-opacity',None)
        if tag in('rect','circle','ellipse'):
            if tag=='rect': x,y,w,h=num(t,'x'),num(t,'y'),num(t,'width'),num(t,'height')
            else:
                rx=num(t,'r') or num(t,'rx');ry=num(t,'r') or num(t,'ry');x,y,w,h=num(t,'cx')-rx,num(t,'cy')-ry,2*rx,2*ry
            inb=dark(x+w/2,y+h/2);c={'#2a78d6':'b','#d03b3b':'r','#0ca30c':'g','#fab219':'a'}.get(f) or {'#2a78d6':'b','#d03b3b':'r','#0ca30c':'g','#fab219':'a'}.get(st,'');k=False
            small=w*h<700
            t=sett(t,'fill-opacity',None)
            if c=='b':
                if inb: t=sett(sett(t,'fill','#fff'),'stroke','#fff')
                elif f=='none': t=sett(sett(t,'fill','#fff'),'stroke','#000')
                else: t=sett(sett(t,'fill','#000'),'stroke','#000');k=True
            elif c=='r': t=sett(sett(sett(sett(t,'fill',f'url(#h{n})'),'stroke','#000'),'stroke-width','1.25'),'stroke-dasharray','5 4')
            elif c=='g': t=sett(sett(sett(t,'fill','#000' if small or op==1 and f!='none' else '#fff'),'stroke','#000'),'stroke-width','2.5');k=(op==1 and f!='none')
            elif c=='a': t=sett(sett(t,'fill','#dcdcdc'),'stroke','#000')
            elif f=='none': t=sett(t,'fill','#fff') if st and not inb else t;t=sett(t,'stroke','#a8a8a8');k=inb
            elif f=='#ffffff': t=sett(t,'stroke','#a8a8a8') if st else t
            elif f=='#f0efec': t=sett(t,'fill','#e9e9e9');t=sett(t,'stroke','#a8a8a8') if st else t
            elif f=='#c3c2b7': t=sett(t,'fill','#bdbdbd');t=sett(t,'stroke','#a8a8a8') if st else t
            elif f in('#191919','#515151'): t=sett(t,'fill','#000');k=True
            if f!='none' or not inb: seen.append((x,y,w,h,k))
            if tag=='rect' and num(t,'rx')>=6: t=sett(t,'rx','12' if min(w,h)>=40 else t and str(min(num(t,'rx'),8)))
            return t
        if tag=='path':
            p=re.search(r'd="M\s*(-?[\d.]+)[ ,](-?[\d.]+)',t);d=dark(float(p[1]),float(p[2])) if p else False;t=sett(t,'fill-opacity',None)
            col=lambda c:(('#fff' if d else '#000') if c in('#2a78d6','#0ca30c','#d03b3b','#fab219','#191919') else '#8a8a8a' if c in('#c3c2b7','#515151') else c)
            if f and f!='none':
                t=sett(t,'fill',col(f) if f!='#ffffff' else f);dd=re.search(r' d="([^"]+)"',t)[1]
                if f in('#2a78d6','#191919'):   # a filled shape, such as the funnel
                    x0=y0=0;Q=[]
                    for c_,v in re.findall(r'([MLHVmlhv])([^A-Za-z]*)',dd):
                        v=[float(z) for z in re.findall(r'-?\d+\.?\d*',v)]
                        if c_ in 'Hh': x0=v[0]+(x0 if c_=='h' else 0);Q.append((x0,y0))
                        elif c_ in 'Vv': y0=v[0]+(y0 if c_=='v' else 0);Q.append((x0,y0))
                        else:
                            for a_,b_ in zip(v[::2],v[1::2]): x0,y0=(a_+x0,b_+y0) if c_.islower() else (a_,b_);Q.append((x0,y0))
                    X_,Y_=[z[0] for z in Q],[z[1] for z in Q]
                    if Q and (max(X_)-min(X_))*(max(Y_)-min(Y_))>900: seen.append((min(X_),min(Y_),max(X_)-min(X_),max(Y_)-min(Y_),col(f)=='#000'))
            if st: t=sett(t,'stroke',col(st))
            if 'stroke-dasharray' in t: t=sett(t,'class','mv')
            return t
        if tag=='g': return re.sub(r'#(2a78d6|0ca30c|d03b3b|fab219|191919)','#000',t).replace('#c3c2b7','#8a8a8a').replace('#515151','#555')
        return t
    s=s.replace('Blue marks the address','Black marks the address')
    body=s[s.index('>',s.index('<svg'))+1:s.rindex('</svg>')]
    mk=re.findall(r'<defs>.*?</defs>',body,flags=re.S);body=re.sub(r'<defs>.*?</defs>','',body,flags=re.S)
    defs=''.join(mk).replace('#c3c2b7','#8a8a8a');defs=re.sub(r'#(2a78d6|0ca30c|d03b3b|fab219|191919)','#000',defs)
    body=re.sub(r'<(text|rect|circle|ellipse|path|g)\b[^>]*>',fix,body)
    for i in re.findall(r'id="([^"]+)"',defs): defs=defs.replace(f'id="{i}"',f'id="{i}{n}"');body=body.replace(f'url(#{i})',f'url(#{i}{n})')
    body=body.replace("<text ","<text ").replace('</rect>','').replace('</path>','').replace('</circle>','').replace('</ellipse>','')
    body=re.sub(r'<(rect|circle|ellipse|path)\b([^>]*?)/?>',r'<\1\2/>',body)
    return f'<svg viewBox="{vb}" role="img" aria-label="{al}" font-size="11.5"><defs><pattern id="h{n}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#fff"/><path d="M0 0V7" stroke="#000" stroke-opacity=".17" stroke-width="2"/></pattern>{defs}</defs>{body}</svg>'
# ---------- pages ----------
def parse():
    x=open(f'{H}/source.md').read()
    x=x[:x.index('# 🧰 Pick the right tools')]+'\n<<SRC>>\n'+x[x.index('## Sources'):]   # the tools section is left out on purpose
    body,src=x.split('<<SRC>>')
    for a,b in[('Other AI Agents works','other AI agents work'),('even inside the green','even inside the good bands'),('click <b>Request indexing</b> in Search Console.','click <b>Request indexing</b>.'),('This section has four sections:','This chapter has four parts:')]:
        assert body.count(a)==1,(a,body.count(a));body=body.replace(a,b)
    heads=list(re.finditer(r'<synced-block url="[^"#]*#(\w+)">\n\[↑ Back.*\n</synced-block>\s*\n## (.*)\n',body))
    assert len(heads)==len(CH),len(heads)
    out=[]
    for n,m in enumerate(heads):
        ids[m[1]]=CH[n][0];end=heads[n+1].start() if n+1<len(heads) else len(body)
        t=re.sub(r'\n# [🌱🎯✍🔧🔗📈].*','',body[m.end():end]);out.append((m[2].strip(),t.split('\n')))
    S=[l for l in src.split('\n') if l.startswith('- [')]
    cut=next(i for i,l in enumerate(S) if 'Ryan Doser' in l);return out,S[:cut]     # the last sources only back up the tools section
def build(g):
    R_,B,q,NAV,MAIL,book,links_all,HT,URLS,NM=(g[k] for k in('R','B','q','NAV','MAIL','book','links_all','HT','URLS','NM'))
    import datetime
    shutil.rmtree(R_+U,ignore_errors=True);doc,S=parse();index=[]
    os.makedirs(R_+'/playbook-art',exist_ok=True)
    for c in CH: open(f'{R_}/playbook-art/{c[0]}.svg','w').write(small(c[0]))
    pic=lambda k:f'<img src="/playbook-art/{k}.svg" alt="" width="700" height="440" loading="lazy">'
    kp=lambda k:'<ul class="kp">'+''.join(f'<li><b>{a}</b>{" "+b if b else ""}</li>' for a,b in keys(k))+'</ul>'
    side=lambda cur:f'<a class="si" href="{U}"{" aria-current=page" if cur=="" else ""}>{ic("M3 10l7-7 7 7M5 9v8h10V9")}Start here</a><a class="si" href="{U}/sources"{" aria-current=page" if cur=="sources" else ""}>{ic("M5 3h10v14l-5-3-5 3z")}Sources</a>'+''.join(f'<div class="sg"><p>{p}</p>'+''.join(f'<a class="si" href="{U}/{c[0]}"{" aria-current=page" if c[0]==cur else ""}>{ic(c[6])}{c[1]}</a>' for c in CH if c[2]==n)+'</div>' for n,p in enumerate(PARTS))
    def shell(sl,title,desc,h1,sub,body,toc,mins,part,hero=''):
        path=U+('/'+sl if sl else '');cr=[('Home','/'),('SEO playbook',U)]+([(h1,path)] if sl else [])
        ld=[{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':n+1,'name':a,'item':B+b} for n,(a,b) in enumerate(cr)]}]
        org={'@type':'Organization','@id':B+'/#organization','name':'The Distribution Co.','url':B+'/','logo':B+'/brand/icon-1024.png'}
        ld.append({'@type':'Article' if sl else 'CollectionPage',('headline' if sl else 'name'):h1,'description':desc,'url':B+path,'inLanguage':'en','publisher':org,**({'mainEntityOfPage':B+path,'image':f'{B}/playbook-art/{sl}.png' if sl!='sources' else B+'/share.png','datePublished':PUB,'author':org,'isPartOf':{'@type':'CollectionPage','name':'SEO playbook','url':B+U}} if sl else {})})
        oi='share.png' if sl=='sources' else f'playbook-art/{sl or "start"}.png'
        ft=f'{title} | The Distribution Co.' if len(title)<=42 else title
        i=next((n for n,c in enumerate(CH) if c[0]==sl),None);nx=''
        if i is not None:
            a=CH[i-1] if i else None;b=CH[i+1] if i+1<len(CH) else None
            nx='<nav class="pn" aria-label="Chapters">'+(f'<a href="{U}/{a[0]}"><span>Previous</span>{a[1]}</a>' if a else f'<a href="{U}"><span>Previous</span>Start here</a>')+(f'<a class="n" href="{U}/{b[0]}"><span>Next</span>{b[1]}</a>' if b else f'<a class="n" href="{U}/sources"><span>Next</span>Sources</a>')+'</nav>'
        bk=book('SEO playbook')
        tocx=''.join(f'<a class="l{n}" href="#{h}">{q(t)}</a>' for n,t,h in toc)
        ca=f'<div class="cta"><b>Want this done for you?</b><p>We do this work for SaaS and tech companies, and show you what it brought.</p>{bk}<a class="btn o" href="/how-it-works">See how we work</a></div>'
        tabs=''.join(f'<a href="{U}/{next(c[0] for c in CH if c[2]==n)}"{" aria-current=true" if n==part else ""}>{p}</a>' for n,p in enumerate(PARTS))
        cu=lambda a:' aria-current="page"' if a==U else ''
        h=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{q(ft)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{q(desc)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{B}{path}">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="article"><meta property="og:url" content="{B}{path}"><meta property="og:title" content="{q(ft)}"><meta property="og:description" content="{q(desc)}"><meta property="og:site_name" content="The Distribution Co."><meta property="og:image" content="{B}/{oi}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{q(ft)}"><meta name="twitter:description" content="{q(desc)}"><meta name="twitter:image" content="{B}/{oi}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/icon.svg" type="image/svg+xml"><link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/font.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/pages.css"><link rel="stylesheet" href="/nav.css"><link rel="stylesheet" href="/playbook.css">
<script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':ld},ensure_ascii=False).replace('<',chr(92)+'u003c')}</script>
</head><body class="pb{" start" if hero else ""}">
<a class="skip" href="#top">Skip to the chapter</a>
<header><a class="logo" href="/">The Distribution Co.</a><nav aria-label="Main">{''.join(f'<a href="{a}"{cu(a)}>{t}</a>' for a,t in NAV)}{bk}<button class="mb" aria-label="Open menu" aria-expanded="false"><i></i></button></nav></header>
<div id="menu" hidden><a href="/">Home</a>{''.join(f'<a href="{a}">{t}</a>' for a,t in NAV+[('/industry','Industries')])}<a href="mailto:{MAIL}?subject=Get%20seen">Get seen</a></div>
<div class="bar"><button type="button" class="ch" aria-expanded="false" aria-controls="side">{ic("M3 5h14M3 10h14M3 15h14")}Chapters</button><nav class="tabs" aria-label="Parts of the playbook">{tabs}</nav><button type="button" class="sb">{ic("M9 3a6 6 0 1 0 0 12A6 6 0 0 0 9 3zM13.5 13.5L17 17")}<span>Search the playbook</span><kbd>Ctrl K</kbd></button></div>
{hero}<div class="doc"><aside class="side" id="side"><button type="button" class="cl" aria-label="Hide the chapter list" aria-expanded="true">{ic("M3 4h14v12H3zM8 4v12")}</button><nav aria-label="Chapters list">{side(sl)}</nav></aside>
<main id="top"><p class="ey"><a href="{U}">SEO playbook</a>{f"<span>{PARTS[part]}</span>" if part is not None else ""}{f"<span>{mins} min read</span>" if mins else ""}</p>
<div class="hd">{"" if hero else f"<h1>{h1}</h1>"}<div class="cy"><button type="button" class="cpg">{ic("M7 7h9v9H7zM4 13V4h9")}<span>Copy page</span></button><button type="button" class="cm" aria-label="More ways to use this page" aria-expanded="false">{ic("M5 8l5 5 5-5")}</button><div class="mn" hidden><button type="button" class="cpl">Copy the link</button><a data-ai="https://chatgpt.com/?q=" target="_blank" rel="noopener">Ask ChatGPT about it</a><a data-ai="https://claude.ai/new?q=" target="_blank" rel="noopener">Ask Claude about it</a></div></div></div>
{f'<p class="sub">{sub}</p>' if sub else ''}
{body}
{nx}</main>
<aside class="toc">{f'<p>{ic("M3 5h14M3 10h10M3 15h6")}On this page</p><nav aria-label="On this page">{tocx}</nav>' if toc else ''}{ca}</aside></div>
<dialog id="find" aria-label="Search the playbook"><form method="dialog"><label>{ic("M9 3a6 6 0 1 0 0 12A6 6 0 0 0 9 3zM13.5 13.5L17 17")}<input id="q" type="search" placeholder="Try noindex, backlinks or cost" autocomplete="off" aria-label="Search"></label><button aria-label="Close">Close</button></form><div class="rs" aria-live="polite"></div></dialog>
<footer><div class="fh"><p>You built something good. Let’s get it seen.</p><a href="mailto:{MAIL}">{MAIL}</a></div>
{links_all([('/','Home')])}
<p class="ft"><span>© {datetime.date.today().year} The Distribution Co.</span><a class="ec" href="https://earlycustomers.com" target="_blank" rel="noopener"><img src="/brand/early-customers.svg" alt="" width="29" height="30">An Earlycustomers.com product</a></p><p class="fw" aria-hidden="true">The Distribution Co.</p></footer>
<script src="/content.js"></script><script src="/pages.js"></script><script src="/playbook.js"></script>
</body></html>
'''
        d=R_+path;os.makedirs(d,exist_ok=True);open(d+'/index.html','w').write(h);URLS.append(path)
    figs=[]
    for c,(h1,L) in zip(CH,doc):
        used={'top','find','q','side','menu'};toc=[];b=blocks(L,used,toc,figs)
        mins=max(2,round(len(plain(re.sub(r'<svg.*?</svg>|<pre.*?</pre>','',b,flags=re.S)).split())/220))
        for m in re.finditer(r'<h([23]) id="([^"]+)">(.*?)</h\1>(.*?)(?=<h[23] id=|$)',b,re.S): index.append([c[1],c[0]+'#'+m[2],plain(m[3]),plain(re.sub(r'<svg.*?</svg>|<div class="cb">.*?</div>|<thead>.*?</thead>','',m[4],flags=re.S).replace('</li>','. </li>').replace('..','.'))[:240]])
        index.append([c[1],c[0],c[3],c[5]])
        cov=f'<div class="cv">{art(c[0])}{kp(c[0])}</div>';rel='<section class="rel"><h2 id="where-this-helps">Where this helps</h2><p>The same idea, applied to real work.</p><div>'+''.join(f'<a href="{u}">{NM[u]}<span>{dict(service="Service",industry="Industry").get(u.split("/")[1],"Use case" if "use-case" in u else "Our work")}</span></a>' for u in REL[c[0]])+'</div></section>'
        shell(c[0],c[4],c[5],inline(h1),c[5],cov+b+rel,toc,mins,c[2])
    assert sorted(figs)==list(range(1,123)),len(figs)
    # start page
    it={c[0]:c for c in CH}
    roles=[('Writer','You turn ideas into pages.',['keyword-research','content-planning','writing-with-ai','publishing-a-page']),('SEO executive','You look after the whole job.',['what-is-seo-aeo-geo','how-google-works','keyword-research','internal-links']),('Developer','You keep the site fast and readable.',['robots-txt','crawl-budget','htaccess','schema-basics']),('Outreach','You earn links from other people.',['backlinks','outreach']),('Manager','You decide what gets done.',['what-is-seo-aeo-geo','content-planning'])]
    hero=f'<section class="ph"><div><h1>SEO playbook</h1><p class="lead">Everything we know about getting a page found, in plain words. 19 chapters, 122 diagrams, and a checklist at the end of each one.</p><div class="act"><a class="btn" href="{U}/{CH[0][0]}">Start with chapter one</a><a class="btn o" href="#what-do-you-want-to-learn">Pick a question</a></div></div>{art("")}{kp("")}</section>'
    b=f'<p class="fst"><strong>This is our team’s SEO handbook.</strong> Each section explains one job in plain words and ends with a checklist. You don’t have to read it in one go. Click what you need.</p><h2 id="what-do-you-want-to-learn">What do you want to learn?</h2>'
    toc=[(2,'What do you want to learn?','what-do-you-want-to-learn')]
    for n,p in enumerate(PARTS):
        h=slug(p,set());toc.append((3,p,h))
        b+=f'<h3 id="{h}">{p}</h3><div class="cards c{sum(c[2]==n for c in CH)}">'+''.join(f'<a href="{U}/{c[0]}"><div>{pic(c[0])}</div><b>{c[3]}</b><span>{c[1]}</span></a>' for c in CH if c[2]==n)+'</div>'
    toc.append((2,'Where each person should start','where-each-person-should-start'))
    b+='<h2 id="where-each-person-should-start">Where each person should start</h2><div class="roles">'+''.join(f'<div><b>{r}</b><p>{d}</p><ol>'+''.join(f'<li><a href="{U}/{x}">{it[x][1]}</a></li>' for x in X)+'</ol></div>' for r,d,X in roles)+'</div>'
    shell('','SEO playbook: a free guide in plain words','A free SEO playbook in 19 chapters: keywords, content, technical SEO, links, schema and AI answers, in plain words with checklists.','SEO playbook','',b,toc,0,None,hero)
    shell('sources','Sources for the SEO playbook','Every source behind the SEO playbook: Google’s own documents, studies and reports, each with a link so you can check it yourself.','Sources','Every claim in the playbook should be easy to check. These are the pages we used.','<ul class="src">'+''.join(f'<li>{inline(l[2:])}</li>' for l in S)+'</ul>',[],0,None)
    json.dump(index,open(R_+'/playbook-search.json','w'),ensure_ascii=False,separators=(',',':'))
    print('playbook:',len(CH),'chapters,',len(figs),'diagrams,',len(S),'sources,',len(index),'search entries')
