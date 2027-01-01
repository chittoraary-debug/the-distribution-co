# Chapter illustrations: isometric scenes in black, white and grey, 960 x 470, with labels that explain the chapter.
# Coordinates are in blocks: x goes right and down, y goes left and down, z goes up. Draw from back to front.
import random
S=38;CX=.866;OX,OY=455,92
W=('#fff','#c9c9c9','#8b8b8b');K=('#3d3d3d','#262626','#161616');M=('#a8a8a8','#7d7d7d','#555')
def at(x,y,z=0): return OX+(x-y)*CX*S,OY+(x+y)*.5*S-z*S
def pl(pts,f,st='#000',w=1.2,c=''): return f'<path d="M{"L".join(f"{a:.1f} {b:.1f}" for a,b in pts)}Z" fill="{f}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round"{c}/>'
def box(x,y,z,w,d,h,t=W,e=None):
    e=e or ('#777' if t is K else '#000');a=at
    return pl([a(x,y+d,z+h),a(x+w,y+d,z+h),a(x+w,y+d,z),a(x,y+d,z)],t[1],e)+pl([a(x+w,y+d,z+h),a(x+w,y,z+h),a(x+w,y,z),a(x+w,y+d,z)],t[2],e)+pl([a(x,y,z+h),a(x+w,y,z+h),a(x+w,y+d,z+h),a(x,y+d,z+h)],t[0],e)
def L(x,y,z,b): X,Y=at(x,y,z);return f'<g transform="matrix(.866 .5 0 1 {X:.1f} {Y:.1f})">{b}</g>'      # on the face that looks left
def Rr(x,y,z,b): X,Y=at(x,y,z);return f'<g transform="matrix(.866 -.5 0 1 {X:.1f} {Y:.1f})">{b}</g>'   # on the face that looks right
def Tp(x,y,z,b): X,Y=at(x,y,z);return f'<g transform="matrix(.866 .5 -.866 .5 {X:.1f} {Y:.1f})">{b}</g>' # on the top
def tx(x,y,t,z=16,f='#000',a='start',w=700): return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" fill="{f}" text-anchor="{a}">{t}</text>'
def rc(x,y,w,h,r=0,f='#000',e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def G(b,c): return f'<g class="{c}">{b}</g>'
def ground(w=11,d=8,x=0,y=0,h=.35):
    o='';o2=''
    for i in range(1,int(w*2)):
        for j in range(1,int(d*2)):
            a,b=at(x+i/2,y+j/2);o+=f'M{a-1.1:.1f} {b:.1f}a1.1 1.1 0 1 0 2.2 0a1.1 1.1 0 1 0 -2.2 0'
    return box(x,y,-h,w,d,h,('#1b1b1b','#2e2e2e','#101010'),'#4a4a4a')+f'<path d="{o}" fill="#555"/>'
def shade(x,y,r=.5,z=0):
    a,b=at(x,y,z);return f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{r*S:.1f}" ry="{r*S*.5:.1f}" fill="#000" opacity=".55"/>'
def man(x,y,z=0,k=1,hair='#444',coat='#fff',arm='',c=''):
    a,b=at(x,y,z);d='#b4b4b4' if coat=='#fff' else '#3f3f3f'
    s=f'<path d="M-9 0v-15h7.500v15zM1.500 0v-15h7.500v15z" fill="#8a8a8a" stroke="#000"/><path d="M-13 -13v-21a13 12 0 0 1 26 0v21z" fill="{coat}" stroke="#000" stroke-width="1.2"/><path d="M1 -46a13 12 0 0 1 12 12v21h-9q3 -18 -3 -33z" fill="{d}"/><circle cx="0" cy="-54" r="10.500" fill="#f2f2f2" stroke="#000" stroke-width="1.2"/><path d="M-10.500 -55a10.500 10.500 0 0 1 21 0q-5 2 -9 -4q-5 5 -12 4z" fill="{hair}"/>'.replace('.500','.5')
    arms={'up':'<path d="M-11 -34L-24 -52" stroke="%s" stroke-width="7" stroke-linecap="round"/>'%coat,'out':'<path d="M10 -32L27 -36" stroke="%s" stroke-width="7" stroke-linecap="round"/>'%d,'left':'<path d="M-10 -32L-27 -34" stroke="%s" stroke-width="7" stroke-linecap="round"/>'%coat}.get(arm,'')
    return shade(x,y,.42*k,z)+f'<g transform="translate({a:.1f} {b:.1f}) scale({k})"><g{f" class={chr(34)}{c}{chr(34)}" if c else ""}>{s}{arms}</g></g>'
def bot(x,y,z=0,c='fl',t=W,say=''):
    b=shade(x+.35,y+.35,.6,z)+G(box(x+.1,y+.1,z+.12,.55,.5,.5,t)+box(x-.05,y,z+.72,.85,.7,.62,t)+L(x-.05,y+.7,z+1.34,rc(5,6,22,12,5)+f'<circle cx="11" cy="12" r="2.600" fill="#fff" class="bl"/><circle cx="21" cy="12" r="2.600" fill="#fff" class="bl"/>'.replace('.600','.6'))+(lambda p:f'<path d="M{p[0]:.1f} {p[1]:.1f}v-11" stroke="#fff" stroke-width="2"/><circle cx="{p[0]:.1f}" cy="{p[1]-13:.1f}" r="3.5" fill="#fff"/>')(at(x+.37,y+.35,z+1.34)),c)
    return b
def page(x,y,w=1.5,h=2,z=0,t=W,title='',n=4,pic=0,mark=''):   # a web page standing up like a board
    W_=w*S;H=h*S;ink='#000' if t is not K else '#fff';g='#8f8f8f' if t is not K else '#777'
    b=rc(0,0,W_,8,0,ink)+''.join(f'<circle cx="{5+i*6}" cy="4" r="1.6" fill="{"#fff" if ink=="#000" else "#000"}"/>' for i in range(3))
    yy=15
    if title: b+=tx(6,yy+9,title,min(12,int(W_/max(3,len(title))*1.75)),ink);yy+=17
    else: b+=rc(6,yy,W_*.6,6,1,ink);yy+=12
    if pic: b+=rc(6,yy,W_-12,H*.26,2,g)+f'<path d="M8 {yy+H*.26-2:.0f}l{W_*.25:.0f} -{H*.16:.0f} {W_*.2:.0f} {H*.1:.0f} {W_*.1:.0f} -{H*.05:.0f} {W_*.16:.0f} {H*.11:.0f}z" fill="{ink}"/>';yy+=H*.26+6
    for i in range(n):
        if yy+4>H-5: break
        b+=rc(6,yy,(W_-12)*(1,.86,.94,.6)[i%4],3.4,1,g);yy+=8
    if mark: b+=f'<circle cx="{W_-13}" cy="{H-14}" r="9" fill="{ink}"/>'+(f'<path d="M{W_-17} {H-14}l3 3 6 -6" stroke="{"#fff" if ink=="#000" else "#000"}" stroke-width="2.4" fill="none"/>' if mark=='ok' else tx(W_-13,H-10,mark,11,'#fff' if ink=='#000' else '#000','middle'))
    return shade(x+w/2,y+.1,w*.55,z)+box(x,y,z,w,.16,h,t)+L(x,y+.16,z+h,b)
def tower(x,y,w=1.2,d=1.2,h=2.5,t=W,name='',door=1):
    ink='#000' if t is W else '#fff';r=int(h*2.1);b=''.join(rc(6+i*(w*S-8)/3,8+j*17,(w*S-20)/3,9,1,ink if (i*7+j*5)%4 else '#9a9a9a') for j in range(r-1 if door else r) for i in range(3) if 8+j*17<h*S-22)
    o=box(x,y,0,w,d,h,t)+L(x,y+d,h,b+(rc(w*S/2-5,h*S-17,10,17,1,ink) if door else ''))+Rr(x+w,y+d,h,b)
    return shade(x+w/2+.2,y+d/2+.2,w*.95)+o+(Tp(x,y,h,tx(w*S/2,d*S/2+4,name,11,ink,'middle')) if name else '')
def road(pts,c='da',col='#fff',w=4): return f'<path d="M{"L".join("%.1f %.1f"%at(*p) for p in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 12" class="{c}"/>'
def arc(a,b,lift=60,c='da',col='#fff',w=4,dash='2 12'):
    p,q=at(*a),at(*b);return f'<path d="M{p[0]:.1f} {p[1]:.1f}Q{(p[0]+q[0])/2:.1f} {min(p[1],q[1])-lift:.1f} {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{dash}" class="{c}"/>'
def call(x,y,t,to,sub='',a='l'):   # a label with a line to the thing it names
    p=at(*to);w=max(len(t)*9.3,len(sub)*7.3)+30;h=50 if sub else 34;x0=min(x,942-w)
    ex=x0+w if p[0]>x0+w else x0 if p[0]<x0 else min(max(p[0],x0+16),x0+w-16);ey=y+h/2 if ex in(x0,x0+w) else (y if p[1]<y else y+h)
    return f'<g class="lb"><path d="M{ex:.1f} {ey:.1f}L{p[0]:.1f} {p[1]:.1f}" stroke="#fff" stroke-width="1.6"/><circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4.5" fill="#fff" stroke="#000" stroke-width="1.5"/>'+rc(round(x0,1),y,round(w,1),h,17,'#fff')+tx(round(x0+w/2,1),y+(21 if sub else 22.5),t,16.5,'#000','middle')+(tx(round(x0+w/2,1),y+39,sub,13.5,'#555','middle',500) if sub else '')+'</g>'
def tree(x,y,k=1,f='#fff',dead=0):
    a,b=at(x,y);r=random.Random(int(x*10+y*100))
    if dead: return shade(x,y,.4)+f'<g transform="translate({a:.1f} {b:.1f}) scale({k})"><path d="M0 0V-44M0 -22L-16 -40M0 -30L14 -50M-10 -33l-10 -2" stroke="#8a8a8a" stroke-width="6" stroke-linecap="round" fill="none"/></g>'
    fr=''.join(f'<circle cx="{r.randint(-20,20)}" cy="{r.randint(-78,-44)}" r="4" fill="#000"/>' for _ in range(5))
    return shade(x,y,.55*k)+f'<g transform="translate({a:.1f} {b:.1f}) scale({k})"><path d="M0 0V-34" stroke="#8a8a8a" stroke-width="8" stroke-linecap="round"/><g class="sw"><circle cx="0" cy="-60" r="30" fill="{f}" stroke="#000"/><path d="M12 -88a30 30 0 0 1 -6 57q22 -26 6 -57z" fill="#a8a8a8"/>{fr}</g></g>'
def belt(x,y,w,d=1): return box(x,y,0,w,d,.45,K)+L(x,y+d,.45,''.join(f'<circle cx="{10+i*22}" cy="9" r="5" fill="#000" stroke="#999"/>' for i in range(int(w*S/22))))
# ---------- scenes ----------
def s_what():
    roof=''.join(pl([at(5+i*.5,4.5,2.1),at(5.5+i*.5,4.5,2.1),at(5.5+i*.5,5.3,1.6),at(5+i*.5,5.3,1.6)],'#fff' if i%2==0 else '#222') for i in range(6))
    shop=shade(6.6,3.4,2.4)+box(5,1.8,0,3,2.7,2.7,W)+L(5,4.5,2.7,rc(10,6,94,17,4)+tx(57,19,'Your site',13,'#fff','middle')+rc(10,48,30,40,2,'#333')+rc(74,48,30,40,2,'#333')+rc(46,46,22,57,2))+Rr(8,4.5,2.7,rc(14,20,30,34,2,'#333')+rc(58,20,30,34,2,'#333')+rc(14,66,74,8,2,'#333'))+roof
    return ground()+tree(9.8,1)+shop+road([(1,6.6),(5,6.6),(6.3,5.4)])+road([(9.9,5),(8.7,5.6),(6.8,5.4)])+road([(4.2,7.6),(6,7),(6.5,5.5)])+man(1,6.5,arm='out')+man(4,7.5,coat='#9a9a9a',arm='up')+bot(9.5,4.7)+call(20,250,'SEO',(.9,6.5,.75),'found in search')+call(400,410,'AEO',(4,7.5,.1),'used in an answer')+call(780,330,'GEO',(9.9,5,1.4),'cited by AI')+call(20,60,'One good site serves all three',(5,1.8,2.7))
def s_google():
    cab=box(6.2,1,0,1.5,1.5,2.6,W)+L(6.2,2.5,2.6,''.join(rc(5+c*24,6+r*18,21,14,2,'#000' if (r,c)!=(2,1) else '#999')+rc(12+c*24,12+r*18,7,2.5,1,'#fff') for r in range(5) for c in range(2)))+Rr(7.7,2.5,2.6,''.join(rc(6,7+r*23,44,18,2,'#333') for r in range(4)))
    pod=box(8.6,4.6,0,.9,.9,.8,M)+box(9.3,3.6,0,1,1,1.4,W)+Rr(10.3,4.6,1.4,tx(19,32,'1',24,'#000','middle'))+box(10.3,2.7,0,.9,.9,.6,M)
    scan=box(3.5,2.7,.45,.3,1.6,1.8,K)+box(3.5,2.7,2.25,1.1,1.6,.35,W)+L(3.5,4.3,2.6,tx(21,11,'READ',10,'#000','middle'))+box(4.3,2.7,.45,.3,1.6,1.8,K)
    return ground()+cab+belt(.6,3,5)+page(1.1,3.4,1,1.3,.45)+scan+page(4.9,3.4,.9,1.2,.45)+bot(.5,5)+road([(6,3.6),(6.9,3.4),(6.9,2.8)])+road([(7.9,1.9),(9,2.4),(9.5,3.3)])+pod+page(9.45,3.95,.75,1.05,1.4,n=2)+man(8,6.6,arm='up')+call(20,290,'1 Collect',(.9,5.35,1.34),'Googlebot visits')+call(150,62,'2 Understand',(3.9,3.4,2.6),'reads each page')+call(560,18,'3 Store',(6.9,1.6,2.6),'saves a copy')+call(780,290,'4 Rank',(10.3,4,.9),'puts them in order')
def s_ai():
    brain=box(1.2,1.2,0,2.4,2.4,2.4,K)+L(1.2,3.6,2.4,''.join(f'<circle cx="{10+i*14.5:.0f}" cy="{12+j*14:.0f}" r="{2+((i*j+i)%4)*1.1:.1f}" fill="#fff"/>' for i in range(6) for j in range(6)))+Rr(3.6,3.6,2.4,''.join(f'<circle cx="{10+i*14.5:.0f}" cy="{12+j*14:.0f}" r="{1.5+((i+j*2)%4)*.9:.1f}" fill="#8a8a8a"/>' for i in range(6) for j in range(6)))
    sh=box(6.6,.6,0,3.6,.7,2.7,K)+''.join(L(6.6,1.3,2.7-i*.88,rc(4,4,128,27,2,'#000')+''.join(rc(8+j*12.2,6+((j*5+i*3)%4)*2,9,25-((j*5+i*3)%4)*2,1,('#fff','#a8a8a8','#fff','#777')[(j+i)%4]) for j in range(10))) for i in range(3))
    ans=page(7.6,5.6,2.1,2.1,0,title='Answer',n=3)
    return ground()+brain+sh+bot(3.7,4.4)+bot(7,2.7)+road([(7.4,1.6),(7.6,3.6),(8.4,5.3)])+page(8.6,2,.8,1,.9,n=2)+ans+L(7.6,5.76,.62,''.join(rc(7+i*23,0,19,15,7,'#000')+tx(16.5+i*23,11.5,str(i+1),10,'#fff','middle') for i in range(3)))+page(3.2,6.6,1.4,1.2,0,K,n=2)+call(20,92,'From memory',(1.2,2.6,2),'quick, can be old')+call(740,60,'From a live search',(9.4,1,2.6),'looks things up first')+call(760,330,'Sources',(9,5.7,.5),'your page can be here')
def s_rank():
    def gate(x,i): return box(x,2.6,0,.35,.35,2.3,K)+box(x,5,0,.35,.35,2.3,K)+box(x,2.6,2.3,.35,2.75,.5,W)+Rr(x+.35,5.35,2.8,tx(52,14,i,12.5,'#000','middle'))
    return ground()+box(8.3,2.9,0,2.2,2.2,.5,M)+box(8.6,3.2,.5,1.6,1.6,.5,W)+road([(.4,4.1),(8,4.1)])+page(.5,3.7,.9,1.2,n=2)+gate(1.9,'Meaning')+page(2.8,3.7,.9,1.2,n=2)+gate(4,'Quality')+page(4.7,3.7,.9,1.2,n=2)+gate(5.9,'Moment')+gate(7.5,'Clean')+G(page(8.95,3.9,1.1,1.55,1,title='Best',n=3),'fl')+man(9.8,6.6,arm='up')+man(8.7,7,coat='#9a9a9a',k=.95)+page(2.6,6.7,.9,1,0,K,n=2)+page(5.3,6.7,.9,1,0,K,n=2)+call(20,290,'Every page that matches',(.9,3.9,.9))+call(300,402,'Left behind',(5.7,6.8,.6),'thin, copied or spam')+call(740,92,'First result',(9.6,3.9,2.3),'passed every check')
def s_kw():
    r=random.Random(7);pile=''
    P=sorted([(r.uniform(.3,2.6),r.uniform(1.6,4.8),0) for _ in range(15)]+[(r.uniform(.8,2.1),r.uniform(2.3,3.9),.5) for _ in range(6)]+[(1.2,2.8,1),(1.7,3.3,1)],key=lambda p:p[0]+p[1]+p[2]*3)
    for i,(x,y,z) in enumerate(P): t=(W,M,K)[i%3];pile+=box(x,y,z,.55,.55,.5,t)
    def sieve(x,t): return box(x,2,0,.25,2.9,.5,K)+box(x,2,.5,.25,.3,1.5,W)+box(x,4.6,.5,.25,.3,1.5,W)+box(x,2,2,.25,2.9,.5,W)+Rr(x+.25,4.9,2.5,tx(55,14,t,12.5,'#000','middle'))+''.join(Rr(x+.25,4.6-i*.4,2,rc(0,0,2.5,57,0,'#fff')) for i in range(1,6))
    out=''.join(box(x,y,0,.8,.8,.75,W)+Tp(x,y,.75,tx(15,20,str(i+1),16,'#000','middle')) for i,(x,y) in enumerate([(8.6,1.9),(8.6,3.1),(8.6,4.3)]))
    return ground()+pile+sieve(3.6,'Fits us?')+box(4.3,3,0,.55,.55,.5,W)+box(4.5,4,0,.55,.55,.5,M)+sieve(5.4,'Can rank?')+box(6.1,3.3,0,.55,.55,.5,W)+sieve(7.1,'Ready to buy?')+out+man(10.2,5,arm='left')+road([(.9,6.6),(8.6,6.6)])+G(box(2.6,6.2,0,.5,.5,.45,W)+box(5,6.2,0,.5,.5,.45,M),'fl')+call(20,240,'200 ideas',(1,4,.9),'everything people type')+call(560,24,'Three checks',(5.5,2.2,2.5),'most ideas drop out')+call(790,300,'12 pages',(9.4,4.6,.7),'made in this order')
def s_plan():
    cal=box(1,1,0,5.4,.25,3.5,W)+L(1,1.25,3.5,rc(0,0,205,20,0,'#000')+tx(10,15,'January',13,'#fff')+''.join(rc(8+c*38.5,27+r*26,34,22,3,'#000' if (r,c) in((0,1),(1,3),(2,0),(3,2)) else '#ededed') for r in range(4) for c in range(5)))
    hub=tower(8,3.3,1.3,1.3,1.5,W,'Main',0)
    hs=[(7,1.5),(9.7,2),(9.7,5),(7.2,5.7)]
    return ground()+cal+''.join(road([(8.65,3.95),(x+.4,y+.3)]) for x,y in hs)+page(7,1.3,.9,1.1,n=2)+page(9.7,1.9,.9,1.1,n=2)+hub+page(9.7,4.9,.9,1.1,n=2)+page(7.1,5.7,.9,1.1,n=2)+man(3.2,2.7,arm='up')+box(1.1,4.4,0,2.6,1.4,.8,K)+Tp(1.1,4.4,.8,rc(12,8,32,38,2,'#fff')+rc(17,14,20,4,1)+rc(17,22,22,3,1,'#999')+rc(17,29,18,3,1,'#999')+rc(56,10,30,32,2,'#c9c9c9'))+man(1.9,6.6,coat='#9a9a9a')+call(20,120,'A date for every page',(1.4,1.25,2.6))+call(20,360,'A brief for the writer',(1.6,5,.8))+call(765,96,'One main page',(9.2,3.5,1.5),'with helpers linked')
def s_write():
    desk=lambda x,y:box(x,y,0,.25,1.5,.9,K)+box(x+2.4,y,0,.25,1.5,.9,K)+box(x,y,.9,2.65,1.5,.16,W)
    return ground()+bot(1.6,1.2,.0,'')+desk(.9,2)+box(1.5,2.4,1.06,1.5,.12,1.05,K)+L(1.5,2.52,2.11,''.join(rc(6,7+i*7,(44,36,40,22)[i],3.5,1,'#fff',"class='ty'") for i in range(4)))+Tp(1.3,2.8,1.06,rc(0,0,60,16,2,'#777'))+belt(4,2.9,3)+page(4.3,3.3,.9,1.25,.45,n=3)+page(5.7,3.3,.9,1.25,.45,n=3)+desk(7.3,2)+page(7.7,2.6,1.2,1.5,1.06,title='Draft',n=3,mark='ok')+man(10.3,3.1,arm='left')+box(7.6,5.4,0,2.3,1.5,.2,W)+Tp(7.6,5.4,.2,tx(44,34,'Publish',17,'#000','middle'))+road([(8.7,4),(8.7,5.2)])+page(1.2,5.9,1.3,1.1,0,K,title='Facts',n=2)+man(3.4,6.7,coat='#9a9a9a',arm='out')+call(20,60,'AI writes the draft',(1.5,1.9,1.4))+call(20,372,'Collect facts first',(1.5,6,.7))+call(770,110,'A person checks it',(10.4,3,.8),'and adds what’s ours')
def s_pub():
    b=box(2.6,1.2,0,6,.3,4.3,W)+L(2.6,1.5,4.3,rc(0,0,228,16,0,'#000')+''.join(f'<circle cx="{9+i*10}" cy="8" r="3" fill="#fff"/>' for i in range(3))+tx(14,42,'How to choose a clinic',17)+''.join(rc(14,52+i*8,(98,88,94,60)[i],4,1,'#9a9a9a') for i in range(4))+rc(122,52,92,54,4,'#d9d9d9')+'<path d="M126 102l24 -30 18 18 10 -10 30 22z" fill="#555"/>'+rc(14,92,70,20,10)+tx(49,106,'Book',12,'#fff','middle')+rc(14,122,96,14,3,'#fff','stroke="#000"')+rc(118,122,96,14,3,'#fff','stroke="#000"'))
    crane=box(9.3,2.4,0,.35,.35,5,M)+box(5.6,2.45,5,4.4,.25,.25,W)
    a=at(6.2,2.6,5);hook=f'<path d="M{a[0]:.0f} {a[1]:.0f}v34" stroke="#fff" stroke-width="2"/>'
    return ground()+b+G(hook+box(5.8,2.3,3.1,.9,.6,.8,K)+L(5.8,2.9,3.9,'<path d="M4 26l9 -12 7 7 5 -4 7 9z" fill="#fff"/>'),'sw')+crane+man(4,3.4,arm='up')+box(2.2,4.6,0,1.3,.8,.5,W)+L(2.2,5.4,.5,tx(25,14,'H1',13,'#000','middle'))+box(4.4,5.2,0,1.5,.7,.45,K)+L(4.4,5.9,.45,tx(28,13,'Button',12,'#fff','middle'))+man(7.2,5.6,coat='#9a9a9a')+call(20,120,'One clear heading',(2.8,1.5,3.4))+call(20,300,'One main button',(3.3,1.5,1.6))+call(770,40,'Pictures with a job',(6.5,2.7,3.6))+call(770,330,'A short form',(8,1.5,.9))
def s_titles():
    card=box(2.3,1.6,.9,6.2,.3,2.9,W)+box(2.8,1.6,0,.3,.3,.9,M)+box(7.6,1.6,0,.3,.3,.9,M)+L(2.3,1.9,3.8,f'<circle cx="20" cy="18" r="8" fill="#000"/>'+rc(34,12,80,5,2,'#9a9a9a')+rc(34,20,56,4,2,'#c4c4c4')+tx(12,50,'How to choose a clinic',19.5)+rc(12,62,208,5,2,'#8a8a8a')+rc(12,72,190,5,2,'#8a8a8a')+rc(12,82,120,5,2,'#8a8a8a'))
    tag=G(box(8.9,3,0,1.4,.25,1.3,K)+L(8.9,3.25,1.3,tx(26,20,'noindex',11.5,'#fff','middle')+rc(10,28,33,4,1,'#777')),'sw')
    return ground()+card+tag+man(3.2,4.7,arm='up')+man(4.4,5.3,coat='#9a9a9a')+bot(6.3,4.6)+bot(8.5,5.6,0,'fl',M)+page(1.2,6.2,1.1,1.1,0,K,n=2)+call(20,80,'Title',(2.6,1.9,2.9),'makes them look')+call(20,250,'Description',(2.5,1.9,1.9),'helps them click')+call(780,270,'Robots tag',(10.2,3.2,.9),'a note for Google')
def s_robots():
    arm=at(4.6,4.1,1)
    return ground()+box(3.6,1.6,0,1.3,1.3,2,W)+L(3.6,2.9,2,rc(8,10,33,26,3)+rc(14,44,20,32,2,'#333'))+Rr(4.9,2.9,2,rc(9,10,31,26,3))+box(3.4,1.4,2,1.7,1.7,.25,K)+box(4.5,3.9,0,.3,.3,1.1,M)+G(box(4.55,4.1,.95,.2,2.9,.2,W),'')+page(1.7,1.7,1.5,2,0,title='robots.txt',n=3)+road([(.2,5.6),(4.2,5.6)])+bot(.5,5.2)+bot(2.3,5.2,0,'fl',M)+road([(5.2,5),(7,3.2),(7.7,2.5)])+road([(5.2,6.2),(8,6.2)],'', '#666')+tower(7.8,1,1.5,1.3,2.4,W,'Guides')+tower(9.5,2.2,1,1,1.6,W)+box(8.2,5.2,0,1.7,1.5,1.2,K)+L(8.2,6.7,1.2,tx(32,26,'/cart',14,'#fff','middle'))+Rr(9.9,6.7,1.2,'<path d="M14 10l28 24M42 10l-28 24" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')+call(20,70,'The rules',(1.8,1.86,1.5),'read before entering')+call(780,40,'Allowed',(8.6,1.3,2.4),'pages people need')+call(790,350,'Blocked',(9.9,6,1),'no use in search')
def s_crawl():
    junk=''.join(box(x,y,0,.62,.62,.6,K)+L(x,y+.62,.6,tx(11.7,16,'?',14,'#9a9a9a','middle')) for y in(.7,1.7,2.7) for x in[i*.95+.6 for i in range(6)])
    clock=box(.9,5.3,0,.9,.9,2.2,W)+L(.9,6.2,2.2,'<circle cx="17" cy="19" r="12.500" fill="#000"/><path d="M17 11v8l6 4" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/>'.replace('.500','.5'))
    return ground()+junk+tower(7.5,.8,1.3,1.3,2.5,W,'Best')+tower(9.3,1.6,1.1,1.1,1.7)+tower(7.8,3.3,1.2,1.2,1.9)+clock+road([(3,5.3),(6.4,5.3),(8.2,4.9)])+road([(3,5),(3,3.7),(5.6,3.7)],'', '#666')+bot(2.7,4.8)+man(9.6,5.6,arm='up')+call(20,60,'Junk addresses',(1,1.5,.6),'filters and copies')+call(20,330,'Limited time',(1,6.2,1.7),'for each website')+call(790,60,'Pages that matter',(8.8,1.3,2.5),'get seen sooner')
def s_hta():
    srv=box(3.9,2.4,0,1.7,1.7,2.9,K)+L(3.9,4.1,2.9,''.join(rc(7,8+i*24,51,18,3,'#000','stroke="#888"')+f'<circle cx="16" cy="{17+i*24}" r="3" fill="#fff" class="bl"/>'+rc(26,15+i*24,26,4,2,'#888') for i in range(4)))+Rr(5.6,4.1,2.9,''.join(rc(8,8+i*12,48,5,2,'#333') for i in range(8)))
    return ground()+srv+page(.7,2.9,1.2,1.5,0,M,title='Old',n=2)+road([(1.8,3.6),(3.7,3.4)])+road([(5.8,3),(8,2)])+road([(5.8,3.8),(8.2,5.3)],'','#777')+page(8.1,1.2,1.6,2.1,0,title='New',n=3,mark='ok')+box(8,4.9,0,1.7,1.3,.3,K)+L(8,6.2,.3,'')+page(8.3,5.3,1.2,1.3,.3,K,title='Gone',n=1)+page(4,5.5,1.9,1.3,0,title='.htaccess',n=3)+man(2.6,6.5,coat='#fff',arm='out')+man(.8,5.2,coat='#9a9a9a')+call(20,92,'Someone asks',(1.2,3,1.4),'for an old address')+call(330,20,'The server reads the card',(4.6,3,2.9))+call(790,70,'301',(9.6,1.3,1.8),'moved for good')+call(790,330,'410',(9.5,5.5,1.2),'gone for good')
def s_links():
    T=[(1.3,1.2),(4.2,.8),(7.6,.9),(9.4,3.3),(1.6,4.6),(4.5,6.1),(8.2,6)]
    o=ground()+''.join(road([(x+.5,y+.5),(5.6,3.6)]) for x,y in T[:6])
    for i,(x,y) in enumerate(T[:3]): o+=tower(x,y,1,1,(1.3,1.6,1.1)[i],M)
    o+=tower(4.9,2.9,1.5,1.5,3.3,W,'Service')+tower(9.4,3.3,1,1,1.4,M)+tower(1.6,4.6,1,1,1.2,M)+tower(4.5,6.1,1,1,1,M)
    return o+box(8.3,6.1,0,1,1,1.1,K)+L(8.3,7.1,1.1,rc(5,6,28,10,2,'#555')+rc(5,22,28,10,2,'#555'))+man(3.4,5.3,arm='out')+call(20,110,'Articles point in',(1.8,1.7,1.3))+call(590,14,'The page that matters',(5.6,3,3.3),'gets the most links')+call(790,350,'Orphan page',(9.3,6.6,.9),'nothing links to it')
def s_build():
    st=[(.5,3.6,.5,'Home'),(3.2,3,1.1,'Handbook'),(6,2.4,1.7,'Article'),(8.7,1.7,2.4,'Service')];o=ground()
    for i,(x,y,h,t) in enumerate(st[::1]):
        o+=box(x,y,0,1.9,1.9,h,(M,M,M,W)[i]);o+=page(x+.3,y+.7,1.3,1.35,h,title=t,n=2,mark='ok' if i==3 else '')
        if i<3: n=st[i+1];o+=arc((x+1.9,y+.9,h+.1),(n[0]+.1,n[1]+1.2,n[2]),16)
    return o+man(1.2,6.6,arm='out')+box(3.2,6.2,0,1.3,.35,.25,W)+man(5.6,6.5,coat='#9a9a9a',arm='left')+call(20,120,'A visitor arrives',(.6,4.4,1.6))+call(380,408,'One link at a time',(3.9,6.5,.2))+call(470,16,'Each step leads to the next',(6.7,3.1,3))+call(800,300,'Ready to book',(10.6,2.6,1.6))
def s_schema():
    def jar(x,y,t,f=W): return box(x,y,.95,1.25,1.1,1.5,f)+box(x+.15,y+.15,2.45,.95,.8,.25,K)+L(x,y+1.1,2.45,rc(5,13,37,28,3,'#000')+tx(23.5,32,t,12.5 if len(t)<6 else 11,'#fff','middle'))
    sh=box(.9,2.4,0,8.9,1.5,.8,K)+box(.8,2.3,.8,9.1,1.7,.15,W)
    return ground()+sh+jar(1.2,2.6,'Name')+jar(2.9,2.6,'Date')+jar(4.6,2.6,'Price')+jar(6.3,2.6,'Author')+box(8,2.6,.95,1.25,1.1,1.5,M)+box(8.15,2.75,2.45,.95,.8,.25,K)+L(8,3.7,2.45,tx(23.5,40,'?',34,'#000','middle'))+bot(3.3,5.4)+f'<path d="M{at(3.9,5.7,1.2)[0]:.0f} {at(3.9,5.7,1.2)[1]:.0f}L{at(3,3.7,2.1)[0]:.0f} {at(3,3.7,2.1)[1]:.0f}L{at(4.1,3.7,1.3)[0]:.0f} {at(4.1,3.7,1.3)[1]:.0f}Z" fill="#fff" opacity=".28" class="st"/>'+man(8.6,5.7,arm='up')+call(20,70,'Labelled facts',(1.6,3.7,2),'no guessing')+call(20,340,'Search engines read labels',(3.5,6,.9))+call(790,330,'No label',(9.2,3.5,1.4),'so it has to guess')
def s_local():
    map_=Tp(5.4,.6,.02,rc(0,0,200,260,4,'#2b2b2b')+'<path d="M0 84H200M0 180H200M62 0V260M140 0V260" stroke="#777" stroke-width="9"/><path d="M0 84H200M0 180H200M62 0V260M140 0V260" stroke="#fff" stroke-width="1.5" stroke-dasharray="6 7"/>')
    p=at(8.4,3.1,2.2);pin=f'<g class="fl"><path d="M{p[0]:.0f} {p[1]:.0f}c-30 -36 -33 -50 -33 -60a33 33 0 0 1 66 0c0 10 -3 24 -33 60z" fill="#fff" stroke="#000" stroke-width="2"/><circle cx="{p[0]:.0f}" cy="{p[1]-60:.0f}" r="13" fill="#000"/></g>'
    tr=''
    for i,(x,t) in enumerate([(.3,'Home'),(2.1,'Treatments'),(3.9,'Root canal')]): tr+=box(x,5.4+0*i,0,1.6,1.5,.3+.25*i,(M,M,W)[i])+Tp(x,5.4,.3+.25*i,tx(30,32,t,11.5 if i else 14,'#000','middle'))
    cl=box(7.4,2.2,0,1.9,1.8,1.7,W)+L(7.4,4,1.7,rc(6,6,60,16,3)+tx(36,18,'Clinic',12,'#fff','middle')+rc(10,30,18,18,2,'#333')+rc(44,30,18,34,2,'#333'))+Rr(9.3,4,1.7,rc(10,14,20,20,2,'#333')+rc(40,14,20,20,2,'#333'))
    return ground()+map_+page(1.6,1.2,2.3,2.6,0,title='Open 10 to 8',n=3,pic=1)+cl+pin+tr+man(1,4.7,arm='out',c='')+man(6.6,6.5,coat='#9a9a9a',arm='up')+call(20,92,'Hours, phone, prices',(1.8,1.36,2))+call(20,372,'Breadcrumbs show the path',(2.9,6.6,.5))+call(790,92,'The exact place',(8.8,3,3))
def s_prune():
    plot=lambda x,y,t:box(x,y,0,4.5,3.1,.3,('#2c2c2c','#3c3c3c','#1b1b1b'),'#777')+L(x,y+3.1,.3,'')
    can=box(8.8,2.4,.3,.6,.5,.6,W)
    return ground()+plot(.6,.5,0)+tree(2,1.8,1.05)+tree(3.9,1.9,.9)+plot(5.9,.5,0)+tree(7.4,2,.85,'#b9b9b9')+can+man(9.4,2.1,.3,arm='left')+arc((9,2.5,1),(7.7,2,.9),20)+plot(.6,4.2,0)+tree(1.3,5,.5)+tree(1.5,6.3,.5)+arc((1.7,5.4,.8),(3.5,5.7,.6),30)+tree(3.8,5.8,1.05)+plot(5.9,4.2,0)+tree(7,5.5,.9,dead=1)+man(8.6,5.9,.3,coat='#9a9a9a',arm='left')+tree(9.5,5.2,.7,dead=1)+call(20,110,'Keep',(1.4,1.8,1.4),'still gives fruit')+call(790,80,'Update',(9.7,1.6,.6),'good topic, old facts')+call(20,350,'Merge',(1.5,6.3,.5),'two weak into one strong')+call(790,350,'Delete',(9.5,5.6,.6),'last choice')
def s_back():
    return ground()+tower(.7,1,1.4,1.3,2,M,'News')+tower(4.4,.5,1.3,1.2,1.6,M,'Blog')+tower(1,5,1.3,1.3,1.5,M,'Local')+arc((2.1,1.8,2),(7.4,2.9,2.8),34)+arc((5.7,1.2,1.6),(7.6,2.7,2.5),20)+arc((2.3,5.6,1.5),(7.3,3.9,1.6),30)+tower(7.3,2.4,1.8,1.8,3.2,W,'Your site')+man(3,3.1,arm='out')+man(3,6.9,coat='#9a9a9a',arm='out')+''.join(box(x,y,0,.5,.5,.45,K) for x,y in((6,6.3),(6.7,6.5),(6.3,7),(7.1,7.1),(7.5,6.4)))+road([(7.6,6.3),(8.1,4.6)],'','#666')+call(20,70,'They chose to link',(1.3,2.3,1.7),'like a recommendation')+call(790,50,'You earn trust',(8.6,2.6,3.2))+call(790,370,'Bought links',(7.9,6.9,.3),'ignored, or worse')
def s_out():
    pg=box(5.9,1.3,0,3.6,.3,3.4,W)+L(5.9,1.6,3.4,rc(0,0,137,11,0,'#000')+tx(10,31,'Their article',15)+''.join(rc(10,40+i*8,(116,104,110)[i],4,1,'#9a9a9a') for i in range(3))+rc(10,68,54,46,3,'#fff','stroke="#000" stroke-width="2" stroke-dasharray="5 4"')+''.join(rc(72,70+i*9,(54,46,52,38)[i],4,1,'#9a9a9a') for i in range(4)))
    piece=G(box(4,3.5,1.1,1.4,.25,1.2,W)+L(4,3.75,2.3,'<path d="M6 38l9 -15 9 8 7 -14 12 21z" fill="#000"/>'+rc(6,6,24,4,1)),'fl')
    env=G(box(1,5.5,.3,1.9,.15,1.15,W)+L(1,5.65,1.45,'<path d="M2 2L36 25L70 2" stroke="#000" stroke-width="2.5" fill="none"/>'),'fl')
    return ground()+page(.8,1.2,1,1.2,0,K,n=2)+page(2.1,1,1,1.2,0,K,n=2)+page(1.5,2.4,1,1.2,0,K,n=2)+page(2.9,2.1,1,1.2,0,K,n=2)+pg+arc((4.9,3.6,2.5),(6.6,1.7,1.4),26)+arc((2.9,5.5,1),(8.2,5,1.4),30)+man(3.8,4.5,arm='out')+piece+env+man(8.6,5,arm='left')+box(9,5.6,0,1.4,1,.75,K)+call(20,70,'Skip most articles',(1.3,1.5,1.2))+call(20,372,'One short, honest email',(1.6,5.65,.9))+call(560,14,'Find the gap',(6.8,1.6,1.5))+call(790,340,'The right person',(8.8,5,.8),'can edit that page')
def s_index():
    st=[(.4,5,.3,'Basics'),(2.1,3.4,.7,'Choose'),(3.9,4.9,1.1,'Write'),(5.3,2.6,1.6,'Fix'),(7.2,3.8,2.1,'Connect'),(8.7,1.5,2.8,'Grow')]
    o=ground();D={}
    top=[lambda x,y,z:box(x+.45,y+.4,z,.35,.35,.5,K)+box(x+.8,y+.55,z,.35,.35,.8,W),lambda x,y,z:box(x+.5,y+.5,z,.6,.6,.5,W)+box(x+.65,y+.65,z+.5,.3,.3,.3,K),lambda x,y,z:page(x+.35,y+.7,.95,1.1,z,n=3),lambda x,y,z:box(x+.45,y+.45,z,.7,.7,1.1,K)+L(x+.45,y+1.15,z+1.1,''.join(rc(4,5+i*12,19,7,1,'#fff') for i in range(3))),lambda x,y,z:box(x+.25,y+.3,z,.45,.45,.45,W)+box(x+1,y+.9,z,.45,.45,.45,W)+box(x+.25,y+.95,z,.45,.45,.45,K),lambda x,y,z:'']
    for i in sorted(range(6),key=lambda i:st[i][0]+st[i][1]):
        x,y,h,t=st[i];o+=shade(x+.9,y+.9,1.3)+box(x,y,0,1.6,1.6,h,W if i==5 else M)+L(x,y+1.6,h,tx(5,min(h*S-3,18) if h>.5 else 11,str(i+1),17 if h>.5 else 11))+top[i](x,y,h)
        if i==5: a=at(x+.8,y+.8,h);o+=f'<g class="sw"><path d="M{a[0]:.0f} {a[1]:.0f}v-58" stroke="#fff" stroke-width="4"/><path d="M{a[0]:.0f} {a[1]-58:.0f}h46l-11 13 11 13h-46z" fill="#fff"/></g>'+man(x+1.05,y+1.15,h,arm='up')
    for i in range(5):
        a,b=st[i],st[i+1];o+=arc((a[0]+1.2,a[1]+.5,a[2]+.1),(b[0]+.2,b[1]+1.3,b[2]+.1),26)
    return o+call(20,330,'1 Understand the basics',(.9,6.1,.3))+call(20,110,'2 Choose what to write',(2.6,3.9,1.3))+call(330,425,'3 Write and publish',(4.7,6,1.1))+call(300,22,'4 Fix the technical side',(5.9,3.1,2.7))+call(760,330,'5 Connect your pages',(8.5,5,2.2))+call(790,60,'6 Grow',(10,2.1,2.8),'get found, keep growing')
ART={'what-is-seo-aeo-geo':s_what,'how-google-works':s_google,'how-ai-answers-work':s_ai,'how-google-ranks-pages':s_rank,'keyword-research':s_kw,'content-planning':s_plan,'writing-with-ai':s_write,'publishing-a-page':s_pub,'titles-and-meta-tags':s_titles,'robots-txt':s_robots,'crawl-budget':s_crawl,'htaccess':s_hta,'internal-links':s_links,'building-internal-links':s_build,'schema-basics':s_schema,'breadcrumb-and-local-schema':s_local,'content-pruning':s_prune,'backlinks':s_back,'outreach':s_out,'':s_index}
ALT={'what-is-seo-aeo-geo':'A shop called Your site. A searcher, a person asking a question and an AI robot all walk to the same door: SEO, AEO and GEO','how-google-works':'A production line: Googlebot collects pages, a scanner reads them, a cabinet stores them and a podium ranks them','how-ai-answers-work':'One robot answers from a block of memory. Another takes a page from a shelf and writes an answer with sources','how-google-ranks-pages':'Pages pass through four gates called Meaning, Quality, Moment and Clean before one reaches the top','keyword-research':'A heap of 200 ideas passes three checks and becomes 12 numbered pages','content-planning':'A wall calendar with planned pages, a brief on a desk, and one main page linked to four helper pages','writing-with-ai':'A robot writes drafts at a desk. A person checks each one before it is published','publishing-a-page':'A web page built like a house: a crane adds the picture, and the heading, button and form are labelled','titles-and-meta-tags':'People and robots stand in front of a giant search result with a title, a description and a noindex sign','robots-txt':'Robots wait at a barrier beside a robots.txt sign. Guides are open, the cart is blocked','crawl-budget':'Googlebot chooses between rows of junk addresses and the few pages that matter, next to a clock','htaccess':'A server reads the .htaccess card and sends visitors from an old page to the new one, or tells them it is gone','internal-links':'A small city where every building has a road to the main tower, and one orphan building has none','building-internal-links':'Four platforms joined by links: Home, Handbook, Article and Service','schema-basics':'Jars on a shelf labelled Name, Date, Price and Author, and one with only a question mark. A robot reads the labels','breadcrumb-and-local-schema':'A clinic on a map with a pin, a page with opening hours, and three steps: Home, Treatments, Root canal','content-pruning':'Four garden plots: keep the healthy trees, update a tired one, merge two small ones, delete the dead one','backlinks':'A news site, a blog and a local site each send a link to your site, while bought links lie in a heap','outreach':'A person offers the missing piece of someone else’s article and sends one short email to the editor','':'Six steps up to a flag: Basics, Choose, Write, Fix, Connect and Grow'}
def art(k,small=0): return f'<svg class="art{" sm" if small else ""}" viewBox="{"150 24 700 440" if small else "0 -14 960 490"}" role="img" aria-label="{ALT[k]}">{ART[k]()}</svg>'

import re
def keys(k): # the labels as plain words, for phones
    return [(m[0],m[1]) for m in re.findall(r'<g class="lb">.*?<text[^>]*>(.*?)</text>(?:<text[^>]*>(.*?)</text>)?</g>',ART[k]())]
def small(k): # a picture file without labels, for cards and links
    b=re.sub(r'<g class="lb">.*?</g>','',ART[k]());b=re.sub(r' class="[^"]*"','',b)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="150 24 700 440" width="700" height="440" font-family="Schibsted Grotesk,Helvetica,Arial,sans-serif" letter-spacing="-.3"><rect x="150" y="24" width="700" height="440" fill="#000"/>{b}</svg>'
