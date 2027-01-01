"""Builds a copy of the SEO playbook that works as a private preview page, in the folder given as the first argument."""
import re,os,sys,glob,shutil
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=sys.argv[1];W='https://thedistributionco.com'
def link(m):
    u=m[1];k=re.match(r'^/seo-playbook(?:/([\w-]+))?/?(#.*)?$',u)
    if k:return f'href="{k[1] or "index"}.html{k[2] or ""}"'
    return f'href="{W}{u}" target="_blank" rel="noopener"'
def page(src,out):
    s=open(src).read();h,b=s.split('</head>',1)
    h=re.sub(r'<script type="application/ld\+json">.*?</script>|<meta (?:property|name)="(?:og|twitter|article):[^>]*>|<link rel="(?:icon|apple-touch-icon)"[^>]*>','',h,flags=re.S)
    if out=='index.html':h=h.replace('<meta name="viewport"','<meta name="claude:search" content="A preview of an SEO playbook laid out like software documentation, in black and white. It has 19 chapters with diagrams, a chapter list, search, copy buttons and checklists you can tick. Also a handbook, guide or docs site about keywords, technical SEO, links, schema and AI answers.">\n<meta name="viewport"',1)
    h=h.replace('content="index, follow"','content="noindex"')
    h=re.sub(r'((?:href|src)=")/(?!/)',r'\1',h);b=re.sub(r'(?<![\w-])href="(/[^"]*)"',link,b)
    b=re.sub(r'(src=")/(?!/)',r'\1',b).replace('<script src="content.js"></script>','<script src="preview.js"></script>')
    open(f'{O}/{out}','w').write(h+'</head>'+b)
page(f'{R}/seo-playbook/index.html','index.html')
for f in glob.glob(f'{R}/seo-playbook/*/index.html'):page(f,f.split('/')[-2]+'.html')
for f in('nav.css','pages.css','playbook.css','pages.js','playbook.js','playbook-search.json','font.woff2'):shutil.copy(f'{R}/{f}',O)
for f in('pages.css','nav.css','playbook.css'):
    t=open(f'{O}/{f}').read();open(f'{O}/{f}','w').write(t.replace('url(/','url('))
os.makedirs(f'{O}/brand',exist_ok=True);os.makedirs(f'{O}/playbook-art',exist_ok=True)
for f in('early-customers.svg','mark-white.svg'):shutil.copy(f'{R}/brand/{f}',f'{O}/brand')
for f in glob.glob(f'{R}/playbook-art/*.svg'):shutil.copy(f,f'{O}/playbook-art')
