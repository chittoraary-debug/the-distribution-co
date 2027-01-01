# Sharing pictures for the playbook: run after changing an illustration. Needs playwright.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playbook_art import art;from playbook import CH
from playwright.sync_api import sync_playwright
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1200,'height':630})
    import base64;f=base64.b64encode(open(R+'/font.woff2','rb').read()).decode()
    for k in['']+[c[0] for c in CH]:
        t='SEO playbook' if not k else next(c[3] for c in CH if c[0]==k)
        g.set_content(f'<style>@font-face{{font-family:S;src:url(data:font/woff2;base64,{f});font-weight:400 900}}body{{margin:0;background:#000;color:#fff;font-family:S;height:630px;overflow:hidden}}h1{{margin:34px 48px 0;font-size:{52 if len(t)>34 else 60}px;letter-spacing:-.045em;line-height:1}}svg{{position:absolute;left:110px;bottom:-4px;width:980px}}p{{position:absolute;left:48px;bottom:18px;margin:0;font-size:22px;color:#bbb}}</style><h1>{t}</h1>{art(k)}<p>The Distribution Co.</p>')
        g.wait_for_timeout(150);o=f'{R}/playbook-art/{k or "start"}.png';g.screenshot(path=o);Image.open(o).convert('L').quantize(32).save(o,optimize=True)
