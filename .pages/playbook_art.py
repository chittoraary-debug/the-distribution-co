# Chapter illustrations. White on black, 960 x 380. Each one draws the story its chapter opens with.
import math,random
W='#fff'
def R(x,y,w,h,r=0,f='none',s=W,sw=2.5,c='',e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"{f" class={chr(34)}{c}{chr(34)}" if c else ""} {e}/>'
def F(x,y,w,h,r=0,f=W,c=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}/>'
def C(x,y,r,f=W,s='none',sw=2.5,c=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}/>'
def P(d,f='none',s=W,sw=2.5,c='',dash=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{f" class={chr(34)}{c}{chr(34)}" if c else ""}{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def T(x,y,t,z=18,f=W,a='middle',w=700): return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" fill="{f}" text-anchor="{a}">{t}</text>'
def G(b,c='',t=''): return f'<g{f" class={chr(34)}{c}{chr(34)}" if c else ""}{f" transform={chr(34)}{t}{chr(34)}" if t else ""}>{b}</g>'
def dots(x,y,w,h,gap,fn): # halftone: fn(u,v) gives the dot radius
    o='';j=0
    yy=y
    while yy<=y+h:
        xx=x+(gap/2 if j%2 else 0)
        while xx<=x+w:
            r=fn((xx-x)/w,(yy-y)/h)
            if r>.35:o+=f'M{xx-r:.1f} {yy:.1f}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0'
            xx+=gap
        yy+=gap*.87;j+=1
    return f'<path d="{o}" fill="#fff"/>'
def man(x,y,f=W,h=1,c=''): return G(C(0,-62,15,f)+f'<path d="M-24 0v-18a24 24 0 0 1 48 0v18z" fill="{f}"/>',c,f'translate({x} {y}) scale({h})')
def bot(x,y,k=1,c=''): return G(P('M0 -66v-16')+C(0,-86,5,c='bl')+F(-30,-66,60,42,13)+C(-12,-45,5,'#000')+C(12,-45,5,'#000')+F(-22,-18,44,30,9)+P('M-22 -6h-12M22 -6h12',sw=5),c,f'translate({x} {y}) scale({k})')
floor=P('M40 332H920',sw=2.5)
def bub(x,y,w,h,inner='',f=W,c='fl'): return G(f'<path d="M{x+18} {y}h{w-36}a18 18 0 0 1 18 18v{h-36}a18 18 0 0 1 -18 18h{-(w-64)}l-20 20v-20h-8a18 18 0 0 1 -18 -18v{-(h-36)}a18 18 0 0 1 18 -18z" fill="{f}"/>'+inner,c)
def shop():
    a=''.join(f'<path d="M{300+i*45} 116h45v34a22.5 22.5 0 0 1 -45 0z" fill="{W if i%2==0 else "#000"}" stroke="#fff" stroke-width="2.5"/>' for i in range(8))
    return floor+R(312,172,336,160)+a+R(330,58,300,46,10,W)+T(480,90,'Open for questions',23,'#000')+R(430,196,100,136)+C(514,266,5)+R(336,196,76,82)+R(548,196,76,82)+dots(340,200,68,74,11,lambda u,v:1+3*v)+dots(552,200,68,74,11,lambda u,v:1+3*v)+man(212,332)+man(140,332,'#777',.86)+bot(762,320,1.15)+bub(716,120,176,70,T(804,163,'Is it any good?',19,'#000'))
def library():
    random.seed(4);o=''
    for r in range(3):
        y=46+r*94;x=70;o+=P(f'M60 {y+84}H590',sw=4)
        while x<572:
            w=random.choice([12,16,20,26]);h=random.randint(46,76);f=random.choice([W,'none','none','#8a8a8a']);o+=R(x,y+82-h,w,h,2,f);x+=w+6
    d=''.join(R(660+c*72,90+r*52,64,44,5)+F(684+c*72,110+r*52,16,5,2) for r in range(4) for c in range(3))
    return o+floor+d+G(R(724,186,80,60,6,'#000')+F(734,138,60,62,4)+P('M744 154h40M744 168h40M744 182h24',s='#000',sw=3)+F(744,222,40,6,3),'fl')+R(650,80,228,222,8)
def exam():
    desk=lambda x:P(f'M{x-110} 262H{x+110}M{x-92} 262V332M{x+92} 262V332',sw=4)
    books=''.join(R(636+i*5,250-k*18,104-i*8,16,3,W if k%2 else '#000') for k,i in enumerate([0,1,2,0]))
    cl=dots(190,36,170,104,13,lambda u,v:5.4*max(0,1-((u-.5)**2*3.6+(v-.5)**2*4)))
    return floor+desk(270)+desk(690)+man(270,258)+man(790,258)+cl+C(292,158,5)+C(284,172,3)+books+G(f'<path d="M588 150q44 -18 80 4q36 -22 80 -4v66q-44 -16 -80 4q-36 -20 -80 -4z" fill="#fff"/>'+P('M668 154v66M602 168q28 -8 52 2M602 184q28 -8 52 2M682 170q24 -10 52 -2M682 186q24 -10 52 -2',s='#000'),'fl')+bub(764,60,112,54,T(820,94,'Source 1',18,'#000'))+T(270,312,'From memory',17)+T(690,312,'Open book',17)
def judges():
    def j(x,n,h): return G(R(x-38,112-h,76,72,14,W)+T(x,164-h,n,42,'#000')+P(f'M{x} {184-h}V234',sw=6),'sw')+man(x+54,258,'#8a8a8a',.95)
    return P('M90 258H640',sw=4)+R(90,258,550,74,8,'#000')+dots(100,266,530,60,15,lambda u,v:1+3.6*v)+j(170,'9',0)+j(350,'4',20)+j(530,'8',0)+floor+P('M700 268H900',sw=6)+f'<path d="M716 256a84 84 0 0 1 168 0z" fill="#fff"/>'+C(800,164,10)+P('M742 236a58 58 0 0 1 44 -46',s='#000',sw=4)+P('M760 148q-12 -16 0 -30M800 140q-12 -16 0 -30M840 148q-12 -16 0 -30',c='st')
def desert():
    u=lambda x,y,k,c='':G(f'<path d="M-50 0a50 50 0 0 1 100 0q-12 -12 -25 0q-12 -12 -25 0q-12 -12 -25 0q-12 -12 -25 0z" fill="#fff"/>'+P('M0 -50v-10M0 -6v64a10 10 0 0 0 20 0',sw=4),c,f'translate({x} {y}) scale({k})')
    return dots(40,210,880,130,15,lambda a,v:6.4*max(0,v-.28-.2*math.sin(a*7)))+C(790,92,44)+C(790,92,62,'none',W,2,'pu')+P('M150 262V160M150 226h-28v-34M150 206h28v-30',sw=15)+R(330,96,300,164,10,'#000')+R(330,64,300,42,10,W)+T(480,93,'Umbrellas only',23,'#000')+u(395,180,.8,'fl')+u(480,180,.8)+u(565,180,.8,'fl')+P('M700 262q30 -14 50 0',sw=3)
def fridge():
    veg=C(300,120,20)+P('M300 100v-12',sw=5)+f'<path d="M352 144l18 -50 18 50z" fill="#fff"/>'+P('M370 94l-8 -14M370 94l8 -14')+C(300,206,17,'#8a8a8a')+C(338,206,17)+F(370,182,20,42,8)+P('M284 268q22 -30 52 0M350 274q20 -28 44 0',sw=10)
    rc=''.join(R(600+c*50,120+r*46,42,38,6,W if (c,r) in((0,0),(2,1),(4,2)) else 'none') for r in range(4) for c in range(6))
    return floor+R(260,40,160,292,16)+P('M260 150H420M260 232H420')+R(420,40,120,292,16,'#000')+P('M438 120H522M438 200H522')+F(446,78,20,40,5)+F(474,86,20,32,5,'#8a8a8a')+F(452,160,24,38,5,'#8a8a8a')+F(486,150,18,48,5)+veg+R(580,58,320,250,14)+T(740,94,'Cook one each week',20)+rc+P('M612 138l8 8 16 -18',s='#000',sw=4)+man(150,332)
def intern():
    return floor+P('M250 262H760M280 262V332M730 262V332',sw=4)+R(390,170,230,92,14,W)+''.join(C(420+i*28+(r*12),206+r*24,7,'#000') for r in range(2) for i in range(6))+R(424,46,162,126,4,'#000')+P('M446 74H560M446 96H540M446 118H556M446 140H500',sw=4,c='ty')+bot(220,322,1.5)+G(P('M690 250l60 -96 24 16 -60 94 -28 10z',W)+P('M750 154l10 -16 24 16 -10 16',W,'#000'),'fl')+man(840,332,'#8a8a8a',1.1)+P('M640 110l14 16 30 -36',sw=8)
def plate():
    heap=''.join(C(x,y,r,f) for x,y,r,f in[(180,216,22,W),(214,196,26,'#8a8a8a'),(250,214,24,W),(224,236,24,W),(196,244,18,'#8a8a8a'),(262,240,18,'#8a8a8a')])
    return P('M90 268H352M130 268q20 30 92 30t92 -30',sw=4)+heap+P('M128 150q10 -14 0 -28M330 158q10 -14 0 -28',c='st')+T(222,92,'Dropped',20)+P('M420 200h74m-16 -14l16 14-16 14',sw=5,c='fl')+C(718,198,126,'none',W,4)+C(718,198,98,'none','#8a8a8a',2)+C(718,182,38)+dots(640,212,80,60,11,lambda u,v:4.4*max(0,1-((u-.5)**2+(v-.5)**2)*4))+P('M744 232q34 -6 40 -44M752 246q44 -8 48 -52',sw=5)+P('M560 110v176M548 110v40q12 14 24 0v-40M876 286v-90q-18 -40 0 -88z',sw=4)
def book():
    return floor+G(R(220,60,210,260,8,W)+F(220,60,24,260,8,'#8a8a8a')+T(337,140,'A clear',28,'#000')+T(337,172,'title',28,'#000')+P('M284 198H390',s='#000',sw=4),'')+R(470,60,210,260,8,'#000')+P('M500 110H650M500 134H636M500 158H650M500 182H590',sw=4)+T(575,290,'The back cover',18)+P('M430 90Q700 20 760 130',dash='2 8',c='da')+G(f'<path d="M712 132h130a10 10 0 0 1 10 10v72a10 10 0 0 1 -10 10h-130l-26 -46z" fill="#fff"/>'+C(716,178,6,'#000')+T(788,172,'Don’t lend',18,'#000')+T(788,196,'this one',18,'#000'),'sw')
def door():
    return floor+R(400,36,180,296,6)+R(424,62,58,92,4)+R(498,62,58,92,4)+R(424,222,132,90,4)+C(558,196,8)+G(f'<path d="M440 108h100v104h-76l-24 -22z" fill="#fff"/>'+P('M456 132h66M456 150h66M456 168h40',s='#000',sw=4)+F(478,98,24,18,3,'#8a8a8a'),'sw')+bot(276,322,1.35)+bot(150,322,.95)+P('M640 332q-2 -30 22 -30q20 10 48 12q12 4 12 18zM742 332q-2 -30 22 -30q20 10 48 12q12 4 12 18z',W)+P('M376 332H604',sw=10)+bub(200,96,148,58,T(274,132,'Shoes off?',20,'#000'))
def inspector():
    o=''
    for i in range(8):
        for r in range(2): o+=R(70+i*62,60+r*138,46,100,4)+C(108+i*62,114+r*138,3)
    return o+P('M52 166H566M52 304H566',sw=3)+R(620,60,270,244,10,W)+F(640,80,104,70,6,'#000')+C(668,116,14)+C(712,116,14,'none',W,4)+T(818,120,'Kitchen',24,'#000')+P('M640 190H870M640 246H870',s='#000',sw=4)+''.join(F(652+i*36,206,22,38,5,'#000' if i%2 else '#8a8a8a') for i in range(6))+P('M84 334H600',dash='2 12',c='da',sw=5)+G(C(0,0,24,'#000',W,4)+P('M0 -14V0l10 7',sw=4),'',f'translate(586 334)')
def desk():
    return floor+R(250,214,400,118,10,W)+dots(262,226,376,96,16,lambda u,v:0)+P('M250 244H650',s='#000',sw=3)+T(450,296,'Reception',28,'#000')+man(450,210,W,1.2)+G(f'<path d="M560 200a26 26 0 0 1 52 0z" fill="#fff"/>'+F(552,202,68,8,4)+C(586,170,5),'sw')+G(R(286,110,92,96,8,'#000')+P('M300 134h64M300 152h64M300 170h40',sw=4),'fl')+P('M720 332V70',sw=6)+f'<path d="M720 84h120l24 24-24 24h-120z" fill="#fff"/>'+T(786,116,'Room 5',20,'#000')+f'<path d="M720 152h-0h110v48h-110z" fill="#000" stroke="#fff" stroke-width="2.5"/>'+T(775,183,'Gone',20)+man(140,332,'#8a8a8a')+P('M180 300h46m-12 -10l12 10-12 10',sw=4,c='fl')
def corridor():
    s=lambda x,y,w,t,k:G(P(f'M{x+20} {y-26}v26M{x+w-20} {y-26}v26')+F(x,y,w,48,8,W if k else '#000')+(R(x,y,w,48,8) if not k else '')+T(x+w/2-10,y+32,t,20,'#000' if k else W)+P(f'M{x+w-34} {y+24}h16m-7 -7l7 7-7 7',s='#000' if k else W,sw=3.5),'sw')
    return P('M40 30L360 130V250L40 350M920 30L600 130V250L920 350M360 130H600M360 250H600')+R(440,160,80,90,3,W)+C(506,208,4,'#000')+R(120,110,84,190,3)+R(244,140,56,126,3)+R(756,110,84,190,3)+R(660,140,56,126,3)+s(360,44,240,'Root canal',1)+P('M480 340V262',dash='2 12',sw=6,c='da')+man(424,346,'#8a8a8a',.8)
def night():
    return dots(40,30,880,310,22,lambda u,v:1.5*abs(math.sin(u*37+v*53))**6*2)+f'<path d="M170 60a62 62 0 1 0 62 92a50 50 0 0 1 -62 -92z" fill="#fff"/>'+R(400,24,170,330,26,'#000',W,5)+F(418,60,134,34,8)+P('M432 77h70',s='#000',sw=4)+''.join(R(418,110+i*50,134,38,8)+P(f'M432 {129+i*50}h{[80,60,92][i]}',sw=4) for i in range(3))+F(418,268,134,44,22,c='pu')+T(485,297,'Book',20,'#000')+T(485,50,'2:00',15)+P('M572 290C660 290 640 180 730 180',dash='2 11',sw=5,c='da')+f'<path d="M760 130q30 -24 56 0q28 -24 56 0q24 30 0 74q-10 74 -30 74q-14 0 -18 -46q-4 -12 -14 0q-6 46 -20 46q-20 0 -30 -74q-22 -44 0 -74z" fill="#fff"/>'+P('M784 148q10 -8 20 -4',s='#000',sw=4)
def jars():
    def j(x,t,k): return R(x,126,128,166,20)+R(x+14,98,100,28,6,W)+dots(x+10,210 if k%2 else 180,108,76 if k%2 else 104,12,lambda u,v:4.6)+(F(x+18,164,92,46,6)+T(x+64,194,t,20,'#000') if t else G(C(x+64,186,26,'#000',W,3)+T(x+64,197,'?',32),'pu'))
    return P('M60 296H900',sw=8)+P('M120 300v32M840 300v32',sw=5)+j(96,'Name',0)+j(256,'Date',1)+j(416,'Price',2)+j(576,'Place',3)+j(736,'',4)
def suitcase():
    return floor+R(250,196,440,136,18,W)+P('M250 236H690',s='#000',sw=4)+F(440,222,60,30,6,'#000')+P('M264 196L300 60H640L676 196',sw=4)+G(R(312,112,70,84,8,'#000')+P('M326 136h42M326 154h42'),'fl')+R(398,128,92,68,8,'#8a8a8a')+G(R(506,98,58,98,8,'#000')+C(535,132,12),'fl')+R(578,140,64,56,8,'#000')+P('M590 168h40',sw=4)+G(f'<path d="M810 60a52 52 0 0 1 52 52c0 40 -52 92 -52 92s-52 -52 -52 -92a52 52 0 0 1 52 -52z" fill="#fff"/>'+C(810,112,20,'#000'),'fl')+f'<ellipse cx="810" cy="232" rx="44" ry="10" fill="none" stroke="#fff" stroke-width="2.5"/>'+T(140,200,'Only what',20)+T(140,226,'this trip needs',20)
def tree():
    return floor+P('M480 332V196M480 236L390 160M480 214L580 140M480 250L560 210',sw=14)+dots(290,20,390,190,17,lambda u,v:8.2*max(0,1-((u-.5)**2*4.4+(v-.5)**2*4.6)))+C(372,206,13,c='sg')+C(606,196,13,c='sg')+C(548,222,11,c='sg')+P('M480 280L350 262M350 262l-34 -22M350 262l-38 12',s='#8a8a8a',sw=7,dash='3 12')+G(P('M0 0L70 -34M0 -34L70 0',sw=8)+C(-14,8,14,'none',W,6)+C(-14,-42,14,'none',W,6),'sw','translate(212 282)')+man(790,332)+R(834,278,70,54,6)+C(852,272,10)+C(874,268,11)+C(892,274,8)
def recommend():
    return floor+R(400,150,170,182,6,W)+f'<path d="M380 156l105 -76 105 76z" fill="#fff" stroke="#000" stroke-width="3"/>'+F(460,244,50,88,4,'#000')+F(420,184,40,36,4,'#000')+F(510,184,40,36,4,'#000')+''.join(man(x,332,f,h) for x,f,h in[(120,W,1),(210,'#8a8a8a',.9),(760,W,1),(850,'#8a8a8a',.9)])+bub(70,150,150,58,T(145,186,'Go there',20,'#000'))+bub(736,150,160,58,T(816,186,'They’re good',20,'#000'))+P('M236 180C300 150 330 160 384 190',dash='2 11',sw=5,c='da')+P('M720 180C660 150 640 160 590 190',dash='2 11',sw=5,c='da')+C(485,40,8,c='pu')
def gate():
    return floor+R(560,110,44,222,4,W)+R(800,110,44,222,4,W)+''.join(P(f'M{626+i*25} 332V{170-12*math.sin(i/6*3.14):.0f}',sw=5) for i in range(7))+P('M604 200H800M604 300H800',sw=5)+R(566,66,32,40,6)+P('M574 76l16 20M590 76l-16 20',sw=3)+R(806,66,32,40,6,W)+dots(740,10,164,150,14,lambda u,v:4.6*max(0,1-((u-.5)**2+(v-.5)**2)*4.4))+man(330,332,W,1.35)+G(C(430,196,24)+F(419,216,22,20,4)+P('M430 156v-16M466 172l12 -10M394 172l-12 -10',sw=4,c='st'),'fl')+P('M362 282L424 240',sw=12)+man(140,332,'#8a8a8a')+bub(56,140,168,58,T(140,176,'Buy my thing!',19,'#000'),c='')
def atlas():
    pts=[(110,250),(260,130),(410,230),(560,110),(710,220),(850,100)];nm=['Basics','Choose','Write','Fix','Connect','Grow']
    d='M110 250C160 250 200 130 260 130S350 230 410 230S500 110 560 110S650 220 710 220S800 100 850 100'
    return dots(0,0,960,380,19,lambda u,v:.5+3.1*max(0,math.sin(u*9+v*4)*math.cos(v*6-u*3))**2)+P(d,s='#000',sw=34)+P(d,sw=5,dash='2 13',c='da')+''.join(C(x,y,30,'#000',W,4)+C(x,y,13,c='pu' if i==5 else '')+F(x-50,y+42,100,32,16)+T(x,y+64,nm[i],17,'#000') for i,(x,y) in enumerate(pts))
ART={'what-is-seo-aeo-geo':shop,'how-google-works':library,'how-ai-answers-work':exam,'how-google-ranks-pages':judges,'keyword-research':desert,'content-planning':fridge,'writing-with-ai':intern,'publishing-a-page':plate,'titles-and-meta-tags':book,'robots-txt':door,'crawl-budget':inspector,'htaccess':desk,'internal-links':corridor,'building-internal-links':night,'schema-basics':jars,'breadcrumb-and-local-schema':suitcase,'content-pruning':tree,'backlinks':recommend,'outreach':gate,'':atlas}
ALT={'what-is-seo-aeo-geo':'A shop with an open sign, two people at the door and a small robot asking “Is it any good?”','how-google-works':'A library with full shelves and a cabinet of index cards, one drawer open','how-ai-answers-work':'Two students in an exam: one answers from memory, the other has the book open','how-google-ranks-pages':'Three judges holding up the scores 9, 4 and 8 in front of a covered dish','keyword-research':'A shop in the desert that only sells umbrellas','content-planning':'An open fridge full of vegetables beside a weekly cooking calendar','writing-with-ai':'A small robot at a typewriter while a person checks the page','publishing-a-page':'The same food dropped in a heap, then served neatly on a plate','titles-and-meta-tags':'A book with a clear title, its back cover, and a tag that says don’t lend this one','robots-txt':'A robot at a front door with a note on it, asking “Shoes off?”','crawl-budget':'A long row of empty rooms and, at the end, the kitchen that matters','htaccess':'A receptionist with an instruction card beside signs for Room 5 and Gone','internal-links':'A hospital corridor with a sign pointing to Root canal','building-internal-links':'A phone at 2:00 at night with a path of dots leading to a tooth','schema-basics':'Five jars on a shelf, four with labels and one with a question mark','breadcrumb-and-local-schema':'A suitcase packed with only a few things, and a map pin','content-pruning':'A fruit tree being pruned: the dead branch goes, the fruit stays','backlinks':'People pointing others to the same house','outreach':'One stranger shouts “Buy my thing!” while another brings a spare bulb for a broken gate light','':'A dotted path through six stops: Basics, Choose, Write, Fix, Connect, Grow'}
def art(k): return f'<svg class="art" viewBox="0 0 960 380" role="img" aria-label="{ALT[k]}">{ART[k]()}</svg>'
