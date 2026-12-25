#!/usr/bin/env python3
"""heartbank.ceo's drawings: a shophouse on a morning street (lamp-lit in the dark theme). Upstairs the office, its doors
open and its chair empty; downstairs the shops, where people hand things to each other.
python3 art/shophouse.py  ->  src/art/*.svg (put into the pages by vite.config.ts) and static/art/*.svg (picture files).
NOBODY IS EVER DRAWN IN THE OFFICE: a person there would give the chair an occupant. The people are in the street and shops.
Colors that change with the hour are variables in src/house.css. Each shape is the finished still picture; motion is CSS."""
import math, pathlib, random, re, sys
ROOT=pathlib.Path(__file__).resolve().parent.parent
n=lambda v:f"{v:.1f}".rstrip('0').rstrip('.')
def g(x,y,body,s=1,cls='',flip=False,rot=0,k=None):
    t=f"translate({n(x)} {n(y)})"+(f" rotate({rot})" if rot else '')+(f" scale({'-' if flip else ''}{s} {s})" if s!=1 or flip else '')
    if cls: body=f'<g class="{cls}"'+(f' style="--k:{k}"' if k is not None else '')+f'>{body}</g>'
    return f'<g transform="{t}">{body}</g>'
def P(d,fill='none',**k): return f'<path d="{d}" fill="{fill}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def L(d,c,w,**k): return P(d,'none',stroke=c,stroke_width=w,stroke_linecap='round',stroke_linejoin='round',**k)
def C(x,y,r,f,**k): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def R(x,y,w,h,f,rx=0,**k): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"'+(f' rx="{rx}"' if rx else '')+f' fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
SK,SK2='#b87346','#94552f'
def head(kind,skin=SK,sk2=SK2):
    "profile facing right, neck at 0,0, about 84 high"
    h=(C(-31,-54,13,'#e6dfd6') if kind=='gran' else '')+P("M-12 8L-10 -20H16L15 10C6 16 -6 15 -12 8Z",sk2)
    h+=P("M-24 -44C-26 -72 -8 -84 10 -82C30 -80 36 -66 35 -52C36 -47 41 -42 42 -38C42 -35 37 -35 36 -33C37 -29 36 -27 35 -25C36 -17 30 -11 20 -11C2 -10 -20 -20 -24 -44Z",skin)
    h+=L("M36 -58C35 -52 41 -44 42 -38",'var(--rim)',2.2,opacity='.75')
    ink='#2b1410'
    if kind=='curl':
        h+=P("M-26 -26C-50 -30 -58 -66 -40 -86C-36 -112 2 -122 20 -107C40 -106 50 -84 38 -67C30 -72 18 -72 8 -66C4 -56 -2 -50 -6 -44C-10 -34 -16 -26 -26 -26Z",'#2b1a1c')+''.join(C(x,y,9,'#46303a',opacity='.55') for x,y in ((-34,-74),(-22,-94),(-2,-100),(18,-94),(-36,-52),(-14,-76)))+C(-6,-28,3.4,'#f2b22c')
    elif kind=='scarf':
        h+=P("M-16 20C-40 6 -38 -22 -34 -46C-32 -80 -8 -95 14 -91C32 -88 40 -76 38 -63C30 -71 17 -72 10 -63C3 -52 4 -32 10 -19C15 -9 21 -7 28 -8C32 10 10 26 -16 20Z",'#e9b7a4')+L("M-26 -56C-20 -76 -4 -84 12 -83M-22 -20C-18 -4 -4 8 14 6",'#cf8f7c',2.6)
    elif kind=='mother':
        h+=C(-33,-62,17,'#2a1722')+L("M-42 -70Q-34 -78 -25 -73",'#7b4a63',2.2,opacity='.8')
        h+=P("M-27 -30C-40 -70 -14 -94 14 -89C31 -86 37 -74 35 -61C24 -72 12 -71 4 -63C2 -52 -3 -46 -6 -38C-11 -26 -20 -20 -27 -30Z",'#2a1722')+L("M-18 -64C-12 -78 2 -84 15 -82",'#7b4a63',2.4,opacity='.8')
        h+=C(-6,-29,3,'#f2b22c')
    elif kind=='girl':
        h+=P("M-24 -44C-40 -46 -50 -34 -46 -14C-34 -14 -26 -22 -22 -34Z",'#2a1722')+C(-24,-42,5.5,'#e4572e')
        h+=P("M-26 -36C-36 -70 -14 -94 14 -89C31 -86 38 -72 36 -57C28 -62 18 -64 6 -61C2 -52 -4 -48 -6 -42C-12 -34 -20 -30 -26 -36Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    elif kind=='boy':
        h+=P("M-24 -34C-36 -70 -14 -93 14 -89C31 -86 38 -74 36 -62C28 -68 16 -70 6 -65C3 -56 -3 -52 -6 -46C-9 -38 -16 -34 -24 -34Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    else:
        h+=P("M-26 -34C-34 -68 -12 -92 14 -87C28 -84 34 -76 34 -67C24 -74 12 -72 4 -66C2 -56 -4 -52 -6 -44C-10 -34 -18 -30 -26 -34Z",'#f1ece6')+L("M-20 -62C-14 -74 -2 -80 12 -80",'#fff',2,opacity='.9')+L("M-22 -44C-18 -40 -12 -40 -8 -44",'#cfc4ba',1.6)
        h+=L("M26 -36C29 -34 31 -33 34 -34",sk2,1.3,opacity='.7')
    h+=L("M20 -47Q25.5 -42.5 31 -47",ink,2.4)+L("M18 -56Q25 -60 31.5 -56.5",'#cfc4ba' if kind=='gran' else ink,2.4)
    h+=L("M35 -27C31 -21.5 26 -21.5 21 -26",'#7a2f1c',2.4)+C(22,-34,5.5,'#e4572e',opacity='.22')
    if kind=='scarf': return h
    return h+P("M-7 -48C-13 -50 -14 -36 -6 -34Z",skin)+L("M-8 -45C-11 -44 -10 -39 -7 -38",sk2,1.6)

TOR="M-50 -34C-58 -84 -52 -128 -24 -148C-6 -158 22 -154 34 -134C46 -112 44 -72 40 -40C14 -30 -24 -28 -50 -34Z"
def torso(c,sh): return P(TOR,c)+P("M-50 -34C-58 -84 -52 -128 -24 -148C-34 -118 -34 -70 -18 -31C-30 -30 -42 -31 -50 -34Z",sh,opacity='.5')+L("M30 -139C44 -116 44 -76 40 -44",'var(--rim)',3,opacity='.8')

def cup(x,y,s=1): return g(x,y,P("M-11 -22H11L8 0H-8Z",'#eaf6f4',opacity='.95')+P("M-10 -16H10L8 0H-8Z",'#c9772b')+L("M-7 -18L-5.5 -3",'#fff',2,opacity='.7'),s)
W1,W2,W3='var(--w1)','var(--w2)','var(--w3)'      # timber: lit, plain, shaded
CREAM,OX,OX2='#f6ead2','#8c2f2b','#6d211f'

def palm(x,y,s,t=150):
    "a sugar palm, far off"
    o=L(f"M0 0C4 -{t*.4:.0f} -3 -{t*.7:.0f} 0 -{t}",'var(--far2)',7)
    for a in range(-170,-5,20):
        r=math.radians(a); o+=L(f"M0 -{t}L{n(34*math.cos(r))} {n(-t+30*math.sin(r))}",'var(--far)',5)
    return g(x,y,o+C(0,-t,15,'var(--far)'),s)
def shade(x,y,rx,ry): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="var(--shade)"/>'
def tuft(x,y,s=1): return g(x,y,L("M0 0C-2 -10 -8 -14 -12 -16M2 0C2 -12 4 -18 6 -22M5 0C8 -8 12 -10 17 -11",'var(--h2)',3.4),s)

def krama(x,y): return P(f"M{x-24} {y-6}C{x-8} {y+6} {x+14} {y+4} {x+24} {y-8}L{x+27} {y+4}C{x+12} {y+17} {x-12} {y+18} {x-26} {y+7}Z",'#f7f1e4')+L(f"M{x-16} {y}l3 11M{x-3} {y+3}l1 12M{x+10} {y+1}l3 11M{x-24} {y+3}C{x-8} {y+13} {x+12} {y+11} {x+25} {y}",OX,2.4)
def defs(k): return f'<defs><linearGradient id="sky{k}" x2="0" y2="1"><stop stop-color="var(--k1)"/><stop offset=".8" stop-color="var(--k2)"/></linearGradient><linearGradient id="sh{k}" x2="0" y2="1"><stop stop-color="var(--ray)" stop-opacity=".55"/><stop offset="1" stop-color="var(--ray)" stop-opacity=".08"/></linearGradient><radialGradient id="lg{k}"><stop stop-color="#ffc861" stop-opacity=".7"/><stop offset="1" stop-color="#ffc861" stop-opacity="0"/></radialGradient></defs>'
def stars(W,y0,y1,k):
    r=random.Random(k); return '<g class="stars" fill="#fff">'+''.join(C(r.randint(8,W-8),r.randint(y0,y1),r.uniform(.8,1.7),'#fff') for _ in range(int(W/24)))+'</g>'
def cloud(x,y,w): return g(x,y,P(f"M{-w/2} 0C{n(-w*.4)} -10 {n(-w*.24)} -9 {n(-w*.18)} -15C{n(-w*.06)} -28 {n(w*.1)} -24 {n(w*.15)} -12C{n(w*.27)} -15 {n(w*.42)} -8 {w/2} 0Z",'var(--cloud)'))
def swallow(x,y,s=1): return g(x,y,P("M0 0C-8 -8 -16 -8 -22 -4C-14 -3 -8 2 -2 6C6 2 14 -4 24 -2C16 -8 8 -6 0 0Z",'var(--far2)'),s)

DEEP,DEEP2,FAIR,FAIR2='#7d4a30','#5f3521','#e0a884','#bf8260'
def person(kind,c,sh,low,lowsh,arm,skirt=True,skin=None):
    "standing, facing right, hands where `arm` says"
    o=P("M-34 0C-34 -9 -22 -10 -14 -9C-6 -7 -2 -4 -2 0Z",SK2)+P("M4 0C4 -9 16 -10 24 -9C32 -7 38 -4 38 0Z",SK)
    if skirt: o+=P("M-36 -112C-42 -70 -38 -34 -34 -8H32C38 -40 42 -76 36 -112Z",low)+P("M-36 -112C-42 -70 -38 -34 -34 -8H-16C-24 -44 -24 -80 -18 -112Z",lowsh)+R(-35,-26,68,7,'#f2b22c',2,opacity='.75')
    else: o+=P("M-38 -112C-40 -70 -34 -36 -28 -8H-8C-4 -36 0 -60 2 -76C6 -50 8 -28 10 -8H30C36 -40 40 -76 36 -112Z",low)+P("M-38 -112C-40 -70 -34 -36 -28 -8H-16C-22 -40 -24 -76 -20 -112Z",lowsh)
    o+=g(0,-80,torso(c,sh))+g(4,-230,head(kind),rot=arm.get('nod',3))
    (ex,ey),(hx,hy)=arm['e'],arm['h']
    if 'b' in arm: (bx,by)=arm['b']; o=L(f"M6 -200L{bx} {by}",sh,22)+L(f"M{n(6+(bx-6)*.8)} {n(-200+(by+200)*.8)}L{bx} {by}",SK2,12)+o
    o+=L(f"M-4 -200Q{n(ex*.6)} {n(ey-4)} {ex} {ey}",c,28)+L(f"M{ex} {ey}L{hx} {hy}",SK,13)+C(hx,hy,8.5,SK)
    return o.replace(SK,skin[0]).replace(SK2,skin[1]) if skin else o
def pail(c='#5f8fb4',c2='#3f6b8d'): return L("M-22 -42C-20 -74 20 -74 22 -42",'#6b7480',3)+P("M-25 -44H25L19 0H-19Z",c)+P("M-25 -44H-10L-9 0H-19Z",c2,opacity='.6')+f'<ellipse cx="0" cy="-44" rx="25" ry="5" fill="#a9d4ea"/>'+L("M-22 -16H22",'#dfeaf2',2,opacity='.7')
def bicycle():
    wh=lambda x:C(x,-42,40,'none',stroke='#3a3f4c',stroke_width=6)+''.join(L(f"M{x} -42L{n(x+37*math.cos(a))} {n(-42+37*math.sin(a))}",'#8b919e',1.4) for a in [i*math.pi/5 for i in range(10)])+C(x,-42,5,'#3a3f4c')
    return shade(0,2,120,8)+wh(-72)+wh(72)+L("M-72 -42L-34 -96L36 -98L72 -42M-34 -96L4 -42L36 -98M-72 -42H4M-34 -96L-40 -112M36 -98L30 -120L52 -126",'#2f8f86',7)+R(-60,-120,40,9,'#4b3a33',4)+P("M44 -118H92L84 -84H52Z",'#c9935a')+L("M50 -107H89M52 -96H86",'#8d5f3a',2.4)

HEART=(ROOT/'src/brand/emblem.path.txt').read_text().strip()
GR,GR2,GR3='#1c7f49','#14633a','#47a873'     # the site's green: plain, shaded, lit
def heart(x,y,w,c='#1c7f49'): return g(x,y,P(HEART,c),w/24)
def tag(x,y,s=1,rot=0): return g(x,y,L("M0 -12V0",'#8d5f3a',1.6)+g(-9,-2,heart(0,0,18)),s,rot=rot)
WAVES="M9 48L29.5 21L50 48L70.5 21L91 48M9 79L29.5 52L50 79L70.5 52L91 79"
def waves(x,y,w,c): return g(x,y,L(WAVES,c,10.5),w/94)
def leaf(a,l,c): 
    r=math.radians(a); x,y=l*math.cos(r),l*math.sin(r); px,py=-y*.2,x*.2
    return P(f"M0 0Q{n(x*.5+px)} {n(y*.5+py)} {n(x)} {n(y)}Q{n(x*.5-px)} {n(y*.5-py)} 0 0Z",c)
def pot(x,y,s=1,k=0,c='#c8694a',c2='#a24f35',l=54):
    f=''.join(leaf(a,l*(1 if i%2 else .82),('var(--lf1)','var(--lf2)')[i%2]) for i,a in enumerate((-160,-138,-116,-94,-74,-52,-28)))
    return g(x,y,g(0,-30,f,cls='sway',k=k)+P("M-20 -32H20L15 0H-15Z",c)+P("M-20 -32H-8L-7 0H-15Z",c2,opacity='.6')+R(-22,-36,44,8,c,3),s)
def louver(x,y,w,h,c=GR,c2=GR2):
    return R(x,y,w,h,c,2)+''.join(R(x+4,y+6+i*8,w-8,3.4,c2,1) for i in range(int((h-10)//8)))
def chair():
    "0,0 is the seat; the back stands 96 high. Nobody sits in it."
    return R(-37,-100,74,104,'#7a4b2c',16)+R(-31,-94,62,92,GR,12)+R(-31,-94,20,92,GR2,10,opacity='.55')+''.join(C(x,y,2,GR3) for x,y in ((-14,-70),(0,-70),(14,-70),(-7,-52),(7,-52),(-14,-34),(0,-34),(14,-34)))+R(-50,-32,14,36,'#7a4b2c',6)+R(36,-32,14,36,'#8f5b38',6)+L("M-24 -90Q0 -98 24 -90",GR3,2.4,opacity='.8')
def letters(x,y,s=1): return g(x,y,R(-24,-5,48,5,'#e2d3b8',1)+R(-22,-10,46,5,'#fff6e2',1)+R(-25,-15,47,5,'#efe0c4',1)+R(-21,-20,44,5,'#fff6e2',1)+C(1,-17.5,2,'#b3372f'),s)
def desklamp(x,y,k,s=1): return g(x,y,C(6,-40,66,f'url(#lg{k})',**{'class':'lit'})+R(-13,-4,26,4,'#8a6a1e',2)+L("M0 -4V-32",'#b9892a',4)+P("M-20 -32L-11 -56H11L20 -32Z",'var(--shd)')+L("M-20 -32H20",'#b9892a',2.6),s)
def plate(x,y,s=1): return g(x,y,P("M-27 0L-23 -23H23L27 0Z",'#5b3a26')+R(-20,-20,40,16,'#f4e6c6',2)+waves(-9.5,-22,19,'#46484f'),s)
def desk(w=150,h=62,c='var(--d1)',c2='var(--d2)'): return R(-w/2+6,-h,w-12,h,c2)+R(-w/2+14,-h+14,w/2-22,h-22,c,3)+R(8,-h+14,w/2-22,h-22,c,3)+R(-w/2-6,-h-7,w+12,9,'var(--d3)',3)
def cat(x,y,s=1): return g(x,y,P("M-22 0C-26 -18 -12 -28 2 -26C8 -40 26 -40 30 -28C34 -18 30 -10 24 -6V0Z",'#e8a05a')+P("M9 -34L10 -46L18 -38ZM22 -38L30 -45L31 -32Z",'#e8a05a')+L("M-4 -25l2 8M4 -25l1 8M-12 -21l3 7",'#b97236',2.4)+L("M17 -25q3 2 5 0M25 -25q2 2 4 0",'#5b3a26',1.6)+g(-20,-2,L("M0 0C-14 2 -16 14 -12 24",'#e8a05a',6),cls='tail'),s)
def awning(w=600,h=44,m=12):
    st=w/m; o=''; sc=''
    for i in range(m):
        x0,x1=-w/2+i*st,-w/2+(i+1)*st; c=('#fff6e4',GR)[i%2]
        o+=P(f"M{n(x0*.965)} -{h}H{n(x1*.965)}L{n(x1)} 0H{n(x0)}Z",c); sc+=P(f"M{n(x0)} -1H{n(x1)}V7A{n(st/2)} 11 0 0 1 {n(x0)} 7Z",('#efe2c8',GR2)[i%2])
    return f'<g class="flap" style="--k:1">{sc}</g>'+o+P(f"M{n(-w/2*.965)} -{h}H{n(w/2*.965)}L{w/2} 0H{-w/2}Z",'var(--veil)')+R(-w/2*.975,-h-6,w*.975,8,'var(--trim2)',3)
def rail(w,h=40):
    return R(-w/2,-h,w,7,'var(--trim)',3)+''.join(P(f"M{n(x-2.5)} {-h+7}H{n(x+2.5)}C{n(x+6)} {n(-h*.5)} {n(x+6)} {n(-h*.3)} {n(x+2.5)} -4H{n(x-2.5)}C{n(x-6)} {n(-h*.3)} {n(x-6)} {n(-h*.5)} {n(x-2.5)} {-h+7}Z",'var(--trim)') for x in [-w/2+8+i*(w-16)/(int(w/17)) for i in range(int(w/17)+1)])+R(-w/2,-5,w,6,'var(--trim2)',2)
def mango(x,y,r=1): return g(x,y,P("M-10 2C-12 -8 0 -14 8 -8C15 -2 10 8 0 8C-6 8 -9 7 -10 2Z",'#f4b63a')+P("M-10 2C-11 -4 -6 -10 0 -10C-4 -4 -4 4 0 8C-6 8 -9 7 -10 2Z",'#e08e2b',opacity='.6'),r)
def pineapple(x,y,s=1): return g(x,y,''.join(leaf(a,26,'#4f9a5b') for a in (-130,-110,-90,-70,-50)).replace('M0 0','M0 0')+f'<ellipse cx="0" cy="16" rx="14" ry="18" fill="#e3a033"/>'+L("M-11 8L9 28M-3 1L13 17M11 8L-9 28M3 1L-13 17",'#b9741f',1.8),s)
def basket(x,y,w,s=1): return g(x,y,P(f"M{-w/2} -22H{w/2}L{w/2-7} 0H{-w/2+7}Z",'#d5a060')+L(f"M{-w/2+3} -14H{w/2-3}M{-w/2+6} -6H{w/2-6}",'#a97638',2)+R(-w/2-3,-26,w+6,7,'#e6bb7e',3),s)
def bread(x,y,rot=0): return g(x,y,P("M-20 0C-20 -10 20 -10 20 0C20 7 -20 7 -20 0Z",'#d99a52')+L("M-9 -5l4 6M0 -6l4 6M9 -5l3 5",'#fbe3b8',2),rot=rot)
def kettle(x,y,s=1): return g(x,y,P("M-20 0C-24 -26 -14 -34 0 -34S24 -26 20 0Z",'#8fa3b5')+P("M-20 0C-24 -26 -14 -34 -4 -34C-14 -24 -14 -8 -10 0Z",'#6c8195')+P("M18 -20L36 -32L38 -27L20 -8Z",'#8fa3b5')+R(-7,-40,14,7,'#5b6f82',3)+L("M-14 -32C-12 -52 12 -52 14 -32",'#4b3a33',3.4),s)
def steam(x,y,s=1): return g(x,y,''.join(g(q,0,L("M0 0C-5 -8 5 -14 0 -24",'var(--steam)',3,opacity='.6'),cls='steam',k=i) for i,q in enumerate((-7,3,12))),s)
def bag(x,y,s=1): return g(x,y,L("M-9 -30C-9 -44 9 -44 9 -30",'#8d5f3a',2.6)+P("M-18 -31H18L15 0H-15Z",'#f3dcb0')+P("M-18 -31H-6L-6 0H-15Z",'#d8b985',opacity='.7')+heart(-10,-27,20),s)
def crate(x,y,w,h,fill): return g(x,y,fill+R(-w/2,-h,w,h,'var(--d1)',2)+L(f"M{-w/2+3} {-h/2}H{w/2-3}",'var(--d2)',2.4))
def counter(w,h,c,c2,k):
    return R(-w/2,-h,w,h,c,3)+''.join(R(-w/2+8+i*(w-8)/4,-h+16,(w-8)/4-8,h-26,c2,3) for i in range(4))+R(-w/2-7,-h-8,w+14,11,'var(--d3)',4)
def buyer(kind,c,sh,low,lowsh,skin=None,skirt=True): return shade(2,3,60,8)+person(kind,c,sh,low,lowsh,{'e':(42,-164),'h':(82,-170),'nod':2},skirt=skirt,skin=skin)
def office(k,w=196,h=214):
    "the room seen through the open doors; 0,0 is the middle of its floor"
    o=R(-w/2,-h,w,h,'var(--room)')+R(-w/2,-52,w,52,'var(--room2)')
    o+=R(-w/2+16,-h+34,52,66,'var(--trim)',3)+R(-w/2+21,-h+39,42,56,'var(--k2)')+P(f"M{-w/2+21} {-h+80}q12 -14 22 -6t20 -4V{-h+95}H{-w/2+21}Z",'var(--lf2)')+R(-w/2+40,-h+39,4,56,'var(--trim)')
    o+=R(w/2-62,-h+58,48,4,'var(--d1)')+''.join(R(w/2-60+i*8,-h+36+(i%3)*3,6,22-(i%3)*3,c,1) for i,c in enumerate(('#b3533f','#d9a441','#1c7f49','#6d73b5','#d9a441','#b3533f')))
    o+=g(0,-58,chair())+g(0,-6,desk(150,60))+plate(0,-73,.92)+letters(-50,-73,.9)+desklamp(52,-73,k,.9)
    return o
def curtain(w,h,flip): return g(w/2 if flip else -w/2,-h,P(f"M0 0H34C32 {n(h*.3)} 22 {n(h*.5)} 13 {n(h*.62)}C18 {n(h*.76)} 20 {n(h*.9)} 22 {h-6}H0Z",'var(--cur)')+L(f"M9 4C10 {n(h*.3)} 8 {n(h*.5)} 6 {n(h*.6)}M20 4C20 {n(h*.3)} 14 {n(h*.5)} 9 {n(h*.6)}",'var(--cur2)',2.4)+R(0,h*.6,16,6,'#d9a441',3),flip=flip)
def curtains(w,h): return f'<g class="flap" style="--k:2">{curtain(w,h,False)}</g><g class="flap" style="--k:3">{curtain(w,h,True)}</g>'
def window(x,y,open_=True,k=0):
    o=R(-48,-134,96,140,'var(--trim)',4)+R(-40,-126,80,124,'var(--pane)')+L("M0 -126V-2M-40 -66H40",'var(--trim)',4)
    o+=louver(-88,-128,40,128)+louver(48,-128,40,128) if open_ else louver(-40,-126,39,124)+louver(48,-128,40,128)
    return g(x,y,o+R(-54,4,108,9,'var(--trim2)',3))
def house(k):
    "0,0 is the middle of its doorstep: 600 wide, about 560 high"
    G,U,T=-236,-254,-492; o=shade(0,16,330,16)
    # above the street: wall, posts, cornice
    o+=R(-292,T,584,-T,'var(--wall)')+R(-292,T,60,-T,'var(--wall2)',0,opacity='.5')
    for x in (-292,-120,104,276): o+=R(x,T,16,T*-1+U,'var(--trim)')
    o+=R(-306,T-16,612,18,'var(--trim)',3)+R(-306,T-2,612,6,'var(--trim2)')
    o+=P(f"M-292 {T-16}V{T-40}H-120C-110 {T-40} -104 {T-46} -98 {T-56}C-74 {T-92} 74 {T-92} 98 {T-56}C104 {T-46} 110 {T-40} 120 {T-40}H292V{T-16}Z",'var(--wall)')+L(f"M-296 {T-40}H-120C-110 {T-40} -104 {T-46} -98 {T-56}C-74 {T-92} 74 {T-92} 98 {T-56}C104 {T-46} 110 {T-40} 120 {T-40}H296",'var(--trim)',8)+waves(-22,T-68,44,'var(--mark)')
    o+=window(-200,U-62)+window(196,U-62,False)+g(-200,U-58,''.join(pot(x,0,.5,i,l=44) for i,x in enumerate((-30,0,30))))+cat(182,U-58,.86)
    # the office, its doors folded back; the chair is empty
    o+=P(f"M-106 {U}V{U-206}C-106 {U-232} 106 {U-232} 106 {U-206}V{U}Z",'var(--trim)')
    o+=f'<clipPath id="of{k}"><path d="M-97 {U}V{U-202}C-97 {U-224} 97 {U-224} 97 {U-202}V{U}Z"/></clipPath><g clip-path="url(#of{k})">'+g(0,U,office(k)+curtains(196,214))+'</g>'
    o+=g(0,U,P("M-97 -196L-124 -186V0H-97Z",GR)+P("M97 -196L124 -186V0H97Z",GR2)+''.join(L(f"M-119 {-176+i*15}L-101 {-183+i*15}M101 {-183+i*15}L119 {-176+i*15}",'#0f4c2c',3,opacity='.6') for i in range(12)))
    o+=R(-150,U-2,300,12,'var(--trim2)',3)+g(0,U-2,rail(292,38))+P(f"M-132 {U+10}q0 16 -18 18v-18ZM132 {U+10}q0 16 18 18v-18Z",'var(--trim2)')+pot(-134,U-2,.62,4)+pot(134,U-2,.62,5)
    # the shops
    o+=R(-280,G,560,-G,'var(--shop)')+R(-280,-14,560,14,'var(--shop2)')
    o+=''.join(R(x,y,150,6,'var(--d1)',2) for x in (-200,56) for y in (-150,-108))
    o+=''.join(g(x,-150,R(-9,-24,18,24,c,4)+R(-6,-29,12,6,'#5b3a26',2)) for x,c in ((-120,'#d98f3a'),(-96,'#b3533f'),(-72,'#e8c65a')))+''.join(R(66+i*22,-178,16,28,c,3) for i,c in enumerate(('#6d73b5','#e08fa3','#f0c24a')))
    o+=C(-60,-186,70,f'url(#lg{k})',**{'class':'lit'})+C(60,-186,70,f'url(#lg{k})',**{'class':'lit'})
    o+=g(-172,0,person('mother','#e0a22e','#b97f1c',OX,OX2,{'e':(46,-160),'h':(90,-176),'nod':2}),.54,flip=True)+g(146,0,person('gran','#7f86c8','#5f66a8',OX,OX2,{'e':(46,-160),'h':(92,-178),'nod':4}),.54)
    o+=g(-158,0,counter(208,84,'var(--c1)','var(--c2)',k))+g(158,0,counter(208,84,'var(--c1)','var(--c2)',k))
    for x in (-292,-13,266): o+=R(x,G,26,-G,'var(--trim)')+R(x,G,8,-G,'var(--trim2)',opacity='.7')+R(x-4,-14,34,14,'var(--trim2)',2)
    o+=''.join(mango(*p) for p in ((-126,-100),(-104,-100),(-82,-100),(-115,-114),(-93,-114),(-104,-127)))+pineapple(-62,-126,.86)+tag(-104,-84)+tag(-64,-84)
    o+=kettle(76,-92,.8)+steam(76,-128,.8)+basket(128,-92,56,.9)+bread(120,-117,-12)+bread(136,-120,10)+tag(128,-84)+tag(78,-84)
    o+=g(0,G+44,awning(620,42,14))
    o+=g(-300,22,buyer('scarf','#3f8f6b','#2c6d50','#8a5a86','#6a4268',skin=(FAIR,FAIR2)),.66)+bag(-222,-90,.86)
    o+=g(312,24,buyer('boy','#e9e4d8','#c3baa7','#46587f','#34436a',skirt=False),.64,flip=True)+cup(200,-102,1)+steam(199,-124,.6)
    return o+pot(-26,14,.8,6)+pot(24,18,.62,7,'#5f8fb4','#3f6b8d')
def far(W,y,seed=3,lo=90,hi=190):
    "the rest of the town, pale behind"
    r=random.Random(seed); o=''; x=-20
    while x<W:
        w=r.randint(70,130); h=r.randint(lo,hi); c=('var(--t1)','var(--t2)')[len(o)%2]
        o+=P(f"M{x} {y}V{y-h}L{x+w/2} {y-h-r.randint(14,34)}L{x+w} {y-h}V{y}Z",c)+''.join(R(x+12+j*24,y-h+14+i*30,11,16,'var(--tw)',2) for j in range(int((w-18)//24)) for i in range(int((h-20)//30))); x+=w-6
    return o
def tree(x,y,s=1,k=0):
    fl=''.join(g(a,b,''.join(g(0,0,P("M0 0C-5 -5 -4 -12 0 -14C4 -12 5 -5 0 0Z",'#fff4ea'),rot=q) for q in range(0,360,72))+C(0,0,3,'#f2b22c'),c) for a,b,c in ((-70,-250,1.1),(-22,-292,1.2),(40,-268,1),(76,-228,1.1),(6,-232,1.2),(-46,-206,.9)))
    return g(x,y,L("M0 0C-6 -60 8 -110 0 -170M0 -120C-20 -150 -40 -170 -52 -200M2 -110C22 -150 44 -160 56 -196",'var(--tr)',16)+g(0,-150,g(0,150,''.join(C(a,b,c,('var(--lf1)','var(--lf2)')[i%2]) for i,(a,b,c) in enumerate(((-60,-226,50),(56,-222,52),(0,-262,58),(-24,-212,44),(28,-206,40))))+fl),cls='sway',k=k),s)
def petals(ps): return ''.join(g(x,y,P("M0 0C-5 -5 -4 -12 0 -14C4 -12 5 -5 0 0Z",'#fff4ea'),1,cls='fall',k=i,rot=40*i) for i,(x,y) in enumerate(ps))
def streetlamp(x,y,k,s=1): return g(x,y,C(0,-268,120,f'url(#lg{k})',**{'class':'lit'})+R(-4,-250,8,250,'var(--iron)')+R(-14,-12,28,12,'var(--iron)',3)+P("M-15 -282H15L10 -250H-10Z",'var(--glass)')+P("M-19 -282L0 -298L19 -282Z",'var(--iron)')+R(-11,-251,22,5,'var(--iron)',2),s)
def road(W,H,y): return R(0,y-6,W,H-y+6,'var(--y1)')+P(f"M0 {y+46}H{W}V{H}H0Z",'var(--y2)')+''.join(L(f"M{x} {y+68+(i%2)*18}h{46+(i%3)*14}",'var(--y3)',3) for i,x in enumerate(range(30,W,118)))+R(0,y+40,W,8,'var(--kerb)')
def rider():
    return bicycle()+g(-34,0,person('curl','#c8576b','#a03f52','#2f6f73','#235457',{'e':(44,-150),'h':(82,-128),'nod':0},skin=(DEEP,DEEP2)))
def child(): return shade(8,2,50,7)+person('girl','#f0b83c','#cf9431','#e9e4d8','#c3baa7',{'e':(26,-150),'h':(44,-116),'nod':-6})+bag(46,-78,.95)
def wide():
    k='w'; W,H,y=1280,720,604; o=defs(k)+R(0,0,W,H,f'url(#sky{k})')+g(520,0,stars(760,30,380,3))+stars(470,16,46,4)+cloud(560,96,140)+cloud(1130,60,170)+far(W,y)+road(W,H,y)
    o+=g(0,0,swallow(560,214)+swallow(598,236,.7),cls='bird',k=0)
    o+=tree(1246,y+10,1.02,2)+streetlamp(486,y+18,k,.7)+g(878,y,house(k))+petals(((1196,300),(1226,396),(1168,440),(1240,500)))
    return o+g(330,704,rider(),.7)+g(136,700,child(),.56)
def narrow():
    k='n'; W,H,y=440,580,452; o=defs(k)+R(0,0,W,H,f'url(#sky{k})')+stars(W,8,120,5)+far(W,y,8)+road(W,H,y)
    return o+g(220,y,house(k),.605)+petals(((40,120),(402,96),(420,210)))+g(76,562,child(),.4)+g(236,566,rider(),.44)
def inroom(w,h,k,y):
    "inside the office: floor line at y"
    return R(0,0,w,h,'var(--room)')+R(0,y,w,h-y,'var(--fl1)')+''.join(L(f"M{int(w/2+(x-w/2)*.62)} {y}L{x} {h}",'var(--fl2)',2) for x in range(-200,w+201,100))
def viewwin(x,y,w,h,k): return g(x,y,R(-10,-10,w+20,h+20,'var(--trim)',4)+R(0,0,w,h,f'url(#sky{k})')+f'<svg x="0" y="0" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+stars(w,6,h//2,3)+far(w,h+14,5)+g(w*.78,h+90,tree(0,0,.8,1))+'</svg>'+R(w/2-4,0,8,h,'var(--trim)')+R(0,h*.42,w,7,'var(--trim)')+R(-22,h+8,w+44,12,'var(--trim2)',3))
def strip(b,k='s',W=1200,H=420): return f'<svg class="strip" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">{defs(k)}{b}</svg>'
def st_office():
    k='o'; o=inroom(1200,420,k,330)+viewwin(150,54,250,190,k)+viewwin(800,54,250,190,k)
    o+=R(470,86,4,4,'none')+f'<ellipse cx="600" cy="376" rx="300" ry="26" fill="var(--rug)"/><ellipse cx="600" cy="376" rx="262" ry="19" fill="none" stroke="var(--rug2)" stroke-width="5"/>'
    o+=g(600,232,chair(),1.62)+g(600,368,desk(300,112))+plate(600,249,1.5)+letters(498,249,1.6)+desklamp(706,249,k,1.5)
    return strip(o+pot(96,372,1.5,1,l=70)+pot(1106,374,1.4,3,l=74),k)
def st_shop():
    k='c'; o=R(0,0,1200,420,'var(--shop)')+R(0,168,1200,8,'var(--d1)')+''.join(g(x,168,R(-15,-42,30,42,c,6)+R(-10,-50,20,9,'#5b3a26',3)) for x,c in ((180,'#d98f3a'),(222,'#b3533f'),(264,'#e8c65a'),(920,'#6d73b5'),(962,'#e08fa3'),(1004,'#f0c24a')))
    o+=C(420,110,130,f'url(#lg{k})',**{'class':'lit'})+C(790,110,130,f'url(#lg{k})',**{'class':'lit'})
    o+=g(458,420,person('mother','#e0a22e','#b97f1c',OX,OX2,{'e':(48,-150),'h':(96,-172),'nod':4}),1.06)+g(748,420,person('boy','#6f9ed0','#4f7db0','#46587f','#34436a',{'e':(48,-150),'h':(92,-166),'nod':2},skirt=False),1.04,flip=True)
    o+=g(600,440,counter(1260,132,'var(--c1)','var(--c2)',k))+bag(604,266,1.5)
    o+=''.join(mango(x,y,1.7) for x,y in ((196,284),(232,284),(268,284),(214,262),(250,262),(232,240)))+pineapple(322,232,1.5)+basket(360,300,70,.01)
    o+=kettle(900,298,1.5)+steam(900,232,1.4)+basket(1010,298,110,1.2)+bread(996,266,-12)+bread(1030,262,10)+cup(838,298,1.8)
    o+=''.join(tag(x,318,1.9) for x in (232,322,900,1010))
    return strip(o+g(600,46,awning(1240,46,20)),k)
def shutwin(inner):
    return R(0,0,1200,420,'var(--wall)')+R(0,336,1200,84,'var(--wall2)')+inner
def st_privacy():
    "for the privacy policy: shutters closed, a letter slot beside them"
    o=shutwin(g(600,40,R(-172,-14,344,300,'var(--trim)',6)+louver(-158,0,155,274)+louver(3,0,155,274)+C(-14,140,6,'#d9a441')+C(14,140,6,'#d9a441')+R(-190,284,380,16,'var(--trim2)',4)))
    o+=g(886,170,R(-58,-34,116,92,'#8c2f2b',10)+R(-58,-34,116,26,'#a53d37',10)+R(-38,-8,76,8,'#3b1614',3)+P("M-30 -4L-24 -34H24L30 -4Z",'#fff6e2')+C(0,-20,4,'#b3372f'))
    return strip(o+pot(330,372,1.5,1,l=70)+pot(250,378,1.1,2)+g(600,326,cat(0,0,1.3)),'p')
def st_terms():
    "for the terms: the desk from above the edge, a pen, a rule and the letters"
    o=inroom(1200,420,'t',300)+viewwin(490,30,220,150,'t')+g(600,480,desk(940,206))
    o+=letters(380,266,2.6)+plate(600,266,2)+desklamp(830,266,'t',2)+g(720,262,P("M-4 0L-20 -58L-10 -61L6 -2Z",GR)+P("M-22 -66C-26 -86 -16 -98 -8 -104C-8 -88 -6 -74 -10 -61Z",'#fff6e2')+P("M-16 0H18L14 -26H-12Z",'#46587f'))
    return strip(o,'t')
def st_lost():
    "nothing at this address: a wall between two doors, and a cat"
    return strip(shutwin(''.join(g(x,60,R(-94,-14,188,360,'var(--trim)',6)+louver(-82,0,80,330)+louver(2,0,80,330)) for x in (230,970))+pot(430,380,1.5,1,l=70)+pot(780,384,1.2,2)+cat(610,352,1.9)),'l')
# ---- the four things the title does not carry, 420x280
def spot(k,b): return f'<svg class="spot" viewBox="0 0 420 280" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">{defs(k)}{b}</svg>'
def sill(k): return R(0,0,420,280,f'url(#sky{k})')+stars(420,14,120,6)+far(420,214,{'a':2,'b':6,'d':9,'e':12}[k])+R(0,204,420,76,'var(--d1)')+R(0,204,420,9,'var(--d3)')
def sp_whole():
    "one pomelo, uncut"
    return spot('a',sill('a')+shade(210,240,92,10)+C(210,166,72,'#b9c84a')+P("M210 94C150 96 126 150 146 200C158 226 186 238 210 238C172 214 160 136 210 94Z",'#8fa436',opacity='.7')+C(236,138,16,'#dbe48a',opacity='.8')+L("M210 96V80",'#6b4a2a',6)+g(212,84,leaf(-28,58,'var(--lf1)')+leaf(-160,46,'var(--lf2)')))
def sp_book():
    "a palm-leaf book, open on its stand"
    lv=''.join(R(-124,-10-i*9,248,8,('#e9cf9a','#d9b877')[i%2],3) for i in range(6))
    return spot('b',sill('b')+shade(210,242,120,9)+g(210,236,L("M-70 0L-20 -52M70 0L20 -52M-46 -26H46",'#6d4526',9)+g(0,-52,lv+''.join(L(f"M{-96+i*48} -48h34",'#7a5a2c',2) for i in range(5))+C(-62,-46,4,'#6d4526')+C(62,-46,4,'#6d4526')+L("M62 -46C84 -20 96 0 90 26",OX,3.4))))
def sp_cage():
    "a birdcage with its door open, and the bird gone out"
    bars=''.join(L(f"M{x} -4V{n(-92-46*math.sqrt(max(0,1-(x/60)**2)))}",'#8d5f3a',3) for x in (-60,-45,-30,30,45,60))
    cage=bars+L("M-60 -92A60 46 0 0 1 60 -92",'#8d5f3a',4)+R(-68,-8,136,12,W3,4)+L("M-62 -92H-26M26 -92H62M-62 -48H-26M26 -48H62M-26 -4V-96M26 -4V-96",'#8d5f3a',3)+L("M26 -94L64 -84V-14L26 -6M38 -90V-8M51 -88V-11",'#b47c4a',3)+L("M0 -138V-152",'#8d5f3a',4)+C(0,-156,6,'none',stroke='#8d5f3a',stroke_width=3)
    bird=P("M0 0C-14 -16 -34 -16 -44 -8C-28 -6 -18 2 -8 10C6 14 22 8 30 -2L42 -4L32 -10C26 -18 12 -14 0 0Z",'#5f8fd0')+P("M-6 -2C-20 -30 -10 -44 6 -52C6 -34 12 -20 10 -4Z",'#3f6fb0')+C(27,-6,2.2,'#17233b')
    return spot('d',sill('d')+shade(160,238,84,9)+g(160,232,cage)+g(322,86,g(0,0,bird,cls='lift',k=1)))
def sp_rice():
    "a bowl of rice"
    return spot('e',sill('e')+shade(210,242,96,10)+g(210,238,P("M-62 -58C-50 -96 50 -96 62 -58Z",'#fffaf0')+''.join(L(f"M{x} {y}l5 -3",'#dfd2bb',2.4) for x,y in ((-34,-70),(-16,-80),(4,-72),(18,-82),(34,-70),(-4,-62)))+P("M-76 -58H76C72 -20 44 -4 24 -4V4H-24V-4C-44 -4 -72 -20 -76 -58Z",'#5f8fb4')+P("M-76 -58H-44C-42 -24 -26 -8 -10 -4H-24C-44 -4 -72 -20 -76 -58Z",'#3f6b8d',opacity='.6')+L("M-68 -44Q0 -34 68 -44",'#dfeaf2',3)+L("M52 -62L96 -112M62 -58L108 -104",'#8d5f3a',5))+steam(196,140,1.5))
# ---- the four seats, 72x72
def seat(b,c): return f'<svg class="seat" viewBox="0 0 72 72" aria-hidden="true" focusable="false"><circle cx="36" cy="36" r="36" fill="{c}"/>{b}</svg>'
def se_ceo(): return seat(waves(13,8,46,'var(--ink-w)'),'var(--s1)')
def se_board(): return seat(''.join(f'<ellipse cx="{n(36+21*math.cos(a))}" cy="{n(37+15*math.sin(a))}" rx="7.4" ry="4.6" fill="{("#e0a22e","#c8576b")[i%2]}"/>' for i,a in enumerate([math.pi/2+i*math.pi/3 for i in range(6)]))+f'<ellipse cx="36" cy="37" rx="9" ry="5.4" fill="none" stroke="#8d5f3a" stroke-width="2"/>','var(--s2)')
def se_amb(): return seat(P("M12 36C14 18 26 11 36 11S58 18 60 36C56 31 50 31 48 36C45 31 39 31 36 36C33 31 27 31 24 36C22 31 16 31 12 36Z",'#e08fa3')+P("M24 36C24 22 30 12 36 11C42 12 48 22 48 36C45 31 39 31 36 36C33 31 27 31 24 36Z",'#fff1ea')+L("M36 36V58C36 64 28 64 28 58",'#8d5f3a',3),'var(--s3)')
def basin(s=1): return g(0,0,P("M-36 -30H36C34 -8 20 0 0 0S-34 -8 -36 -30Z",'#b8ad9c')+P("M-36 -30H-16C-16 -10 -8 -2 0 0C-20 0 -34 -8 -36 -30Z",'#96897a',opacity='.7')+f'<ellipse cx="0" cy="-30" rx="36" ry="9" fill="#d8cfc0"/><ellipse cx="0" cy="-29" rx="29" ry="6" fill="#6db3cf"/>'+L("M-14 -29h10M2 -27h14",'#cfeaf4',2),s)
def se_ledger(): return seat(g(36,54,basin(.68))+g(50,24,leaf(-60,14,'var(--lf2)')),'var(--s4)')
# ---- who holds the money, three small ones 180x140
def mon(b): return f'<svg class="mon" viewBox="0 0 180 140" aria-hidden="true" focusable="false">{b}</svg>'
def mo_pool(): return mon(shade(90,122,70,9)+g(90,122,basin(1.7))+g(118,66,P("M-9 0C-12 -8 -4 -14 0 -18C4 -14 12 -8 9 0Z",'#f0a5bd')+P("M-16 1C-16 -6 -8 -8 -4 -8L0 1ZM16 1C16 -6 8 -8 4 -8L0 1Z",'#e08fa3')))
def mo_fund(): return mon(shade(90,122,46,8)+g(90,122,P("M-34 -72C-42 -50 -40 0 -26 0H26C40 0 42 -50 34 -72Z",'var(--glass)')+P("M-38 -40C-40 -18 -36 0 -26 0H26C36 0 40 -18 38 -40Q0 -32 -38 -40Z",'#47a873')+heart(-15,-37,30,'#fff6e4')+R(-36,-84,72,14,W2,5)+L("M-29 -62C-32 -46 -32 -34 -30 -26",'#fff',3,opacity='.7')))
def mo_person(): return mon(f'<clipPath id="mp"><rect width="180" height="138" rx="0"/></clipPath><g clip-path="url(#mp)">'+g(58,196,person('mother','#e0a22e','#b97f1c',OX,OX2,{'e':(48,-154),'h':(82,-168),'nod':4}),.6)+g(140,198,person('elder','#6f8fc4','#4f6da3',OX,OX2,{'e':(38,-150),'h':(50,-166),'nod':2}),.6,flip=True)+heart(98,76,18)+'</g>')
def foot():
    """2560 wide and seen through a window of fixed height, so a wide screen shows more street, never a cropped top.
    The sky above the roofs is there for the lamps' glow: a lamp's light reaches 60 around its head,
    and each pair (p0 to p3, house.css) stands only where the screen is wide enough for all of it."""
    k='f'; W,H,y,c=2560,300,240,1280
    o=''.join(g(0,0,streetlamp(c-x,y+10,k,.5)+streetlamp(c+x,y+10,k,.5),cls=n,k=0) for n,x in (('p0',170),('p1',390),('p2',780),('p3',1170)))+''.join(tree(c+x,y+8,s,i%3) for i,(x,s) in enumerate(((-990,.5),(-560,.44),(530,.5),(960,.44))))
    return f'<svg class="foot" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{defs(k)}'+far(W,y+4,21,50,104)+o+R(0,y,W,H-y,'var(--y1)')+g(c+20,y+24,bicycle(),.42)+R(0,y+34,W,H-y,'var(--footbg)')+R(0,y+28,W,7,'var(--kerb)')+'</svg>'
def look(dark):
    css=(ROOT/'src/house.css').read_text(); b=re.search(r'@media \(prefers-color-scheme: dark\) \{\s*:root \{(.*?)\n    \}' if dark else r'\n:root \{(.*?)\n\}',css,re.S)[1]
    return dict(re.findall(r'(--[\w-]+): ([^;]+);',b))
def still(s,dark):
    "the same drawing with its colors fixed: a picture file cannot read the page's variables"
    v={**look(False),**(look(True) if dark else {})}
    s=re.sub(r'var\((--[\w-]+)\)',lambda m:v[m[1]],s)
    s=s.replace('class="lit"',f'opacity="{v["--lamp"]}"').replace('class="stars"',f'opacity="{v["--star"]}"')
    return re.sub(r' (class|style|aria-hidden|focusable)="[^"]*"','',s).replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"',1)
def svg(k,w,h,b): return f'<svg class="scene {k}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{b}</svg>'
OUT={'scene':lambda:svg('wide',1280,720,wide())+svg('narrow',440,580,narrow()),'office':st_office,'shop':st_shop,'lost':st_lost,'whole':sp_whole,'book':sp_book,'cage':sp_cage,'rice':sp_rice,
     'ceo':se_ceo,'board':se_board,'ambassador':se_amb,'ledger':se_ledger,'pool':mo_pool,'fund':mo_fund,'person':mo_person,'foot':foot}
if __name__=='__main__':
    for d in ('src/art','static/art'): (ROOT/d).mkdir(parents=True,exist_ok=True)
    for k,f in OUT.items(): (ROOT/f'src/art/{k}.svg').write_text(f()+'\n')
    for k,f in (('privacy',st_privacy),('terms',st_terms)):
        for d in (False,True): (ROOT/f'static/art/{k}-{"night" if d else "day"}.svg').write_text(still(f(),d)+'\n')
    print(sum(p.stat().st_size for p in (ROOT/'src/art').glob('*.svg'))//1024,'KB of drawing')
