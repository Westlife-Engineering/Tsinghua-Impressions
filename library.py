"""Humanities library, seen from the lawn. +Y into the rectilinear stack wing."""
from studio import *
R=20.85
H=19.31
pitch=tau/72
def rad(z):
    return 16.6+(z-3.45)*4.25/(H-3.45)
def polar(a,r,z):return (sin(a)*r,-cos(a)*r,z)
def panel(a,b,r,s,z,Z,m):
    face([polar(a,r,z),polar(b,r,z),polar(b,s,Z),polar(a,s,Z)],m)
def buff(m):
    nt=m.node_tree
    b=next(n for n in nt.nodes if n.type=='TEX_BRICK')
    for socket,f in zip([1,2,3],[.874,1.13,.5]):
        b.inputs[socket].default_value=rgb('#ad8c7c',f)
    b.inputs['Mortar Size'].default_value=.011
    return m
def wrap(m):
    # cylindrical coordinates so stone courses follow the arc
    nt=m.node_tree
    comb=next(n for n in nt.nodes if n.type=='COMBXYZ')
    sep=next(n for n in nt.nodes if n.type=='SEPXYZ')
    a=node(nt,'Math');a.operation='ARCTAN2'
    join(nt,sep,a,1,0);join(nt,sep,a,0,1)
    scale=node(nt,'Math');scale.operation='MULTIPLY';scale.inputs[1].default_value=19.0
    join(nt,a,scale);join(nt,scale,comb)
    return buff(m)
def rotunda():
    cladding=wrap(brick('#ae8270',.613,.286))
    lining=buff(brick('#997464',.61,.286))
    sash=mat('#25272a',.37,.45)
    shades=[glass(c,.145) for c in ['#2e383f','#212d35','#344048','#3b454d']]
    for j in range(72):
        a=(j-.5)*pitch;b=a+pitch
        for z,Z in [(3.45,4.51),(7.97,9.12),(12.58,13.74),(17.20,H)]:
            panel(a,b,rad(z),rad(Z),z,Z,cladding)
        for z in (4.51,9.12,13.74):
            Z=z+3.46
            s=rad(z);t=rad(Z);r=rad(z)-1.13
            A=a+pitch*.208;B=b-pitch*.208
            for u,v in ((a,A),(B,b)):panel(u,v,s,t,z,Z,cladding)
            panel(A,B,s,r,z,z,lining);panel(A,B,r,t,Z,Z,lining)
            for u in (A,B):
                face([polar(u,s,z),polar(u,t,Z),polar(u,r,Z),polar(u,r,z)],lining)
            panel(A,B,r,r,z,Z,random.choice(shades))
            for e in (z+.11,z+1.02,z+2.51,Z-.07):panel(A,B,r+.026,r+.026,e-.038,e+.038,sash)
            for e in (A,B):panel(e-.002,e+.002,r+.034,r+.034,z,Z,sash)
        panel(a,b,16.6,13.7,3.45,3.45,sash)
        panel(a,b,rad(H),rad(H),H,H+.065,'#71544b')
        if j%4==0:
            cyl(polar(a,15.75,0),polar(a,15.75,3.48),.344,stone('#646269'),24)
            cyl(polar(a,15.75,0),polar(a,15.75,.22),.356,sash,24)
        # recessed reading floor with purple safety band
        panel(a,b,13.88,13.88,.06,3.52,glass('#445454'))
        for e in (0,.96,2.66,3.26):panel(a,b,13.91,13.91,e,e+.082,sash)
        panel(a,b,13.92,13.92,1.2,1.282,'#611d53')
        panel(a,a+.005,13.94,13.94,.12,3.5,sash)
    for z in (8.32,12.94,17.54):
        cyl((0,0,z),(0,0,z+.3),rad(z)-.18,lining,144)
    cyl((0,0,.017),(0,0,.12),17.95,stone('#585453'),120)
    cyl((0,0,H-.32),(0,0,H),R-.09,stone('#a88c83'),144)
def wing():
    slab=buff(brick('#bb907c',.653,.286))
    # measured in 4 large bays, top opening over paired slots
    x0=21.7;d=9.5
    box((21.,23.2,10),(84.3,10.6,19.56),slab)
    box((.0,16.4,10),(42.8,6,19.56),slab)
    box((42.33,15.2,1.78),(41.3,9.8,3.56),glass())
    box((42.33,13.8,18.29),(41.3,8.6,2.12),slab)
    for i in range(4):
        x=x0+9.7*i
        for y in (3.36,7.98,12.58,17.2):
            box((x+4.85,d+1.38,y),(9.7,2.68,.27),'#25252a')
        for j in range(10):
            box((x+.485+j*.97,d+1.45,10.4),(.94,.13,13.91),glass('#324456'))
            box((x+j*.97,d+1.38,10.4),(.037,.13,13.91),'#1a1b20')
            box((x+j*.97,d+.68,1.7),(.037,.17,3.4),'#202024')
        box((x+4.85,d+1,4.66),(6.43,2,2.46),slab)
        for off,w in [(1.635+1.18,2.36),(4.85,.54),(6.885,2.36)]:
            box((x+off,d+1,9.5),(w,2,7.28),slab)
        box((x+4.85,d+1,14.2),(6.43,2,2.13),slab)
        box((x+4.85,d+1,16.27),(4.32,2,1.97),slab)
        box((x+4.85,d+1,1.15),(9.7,.75,.07),'#561c54')
    box((61.7,d+2,10.5),(3.,4,14.28),slab)
    box((21,d+2,10.5),(1.88,4,14.28),slab)
    for z in (9,13):
        for x in (20.56,21.25):cyl((x,d-.03,z),(x,d+.02,z),.15,'#211b1d')
    for i in range(13):bike(26+i*.75,6.2,1.3+random.uniform(-.1,.1))
def build():
    sun((-.91,-.6,.61))
    rotunda();wing()
    box((0,0,-.18),(240,240,.34),grass())
    for i in range(124):
        for j in range(5):
            box((-28.8+j*.58,-52+.62*i,.013),(.57,.61,.05),stone(random.choice(['#7e7e77','#8f8882','#777677'])))
    box((44,6,.022),(56,6,.086),stone('#a49988'))
    box((35,-5,.32),(13,6,.66),brick('#ab8d7b',.46,.225))
    box((35,-5,.66),(12.6,5.6,.12),grass())
    for i in range(75):bush(random.uniform(29,41),random.uniform(-7,-3),1.28,.57,.69)
    for i in range(18):bush(random.uniform(13,19),random.uniform(-12,1),random.uniform(1.6,3.6),random.uniform(1.,4.6))
    for i in range(24):
        x=random.uniform(-26,-21);y=random.uniform(-18,8)
        bush(x,y,random.uniform(1,3),random.uniform(1,2))
    for i in range(32):
        tree(random.uniform(-58,-32),random.uniform(-29,35),random.uniform(8,19),random.choice(['gold','amber','green','plane']))
    for i in range(14):tree(-28-i*1.34,18+i*2.9,random.uniform(17,22),random.choice(["plane","gold","green"]))
    for i in range(15):
        tree(random.uniform(40,70),random.uniform(-25,3),random.uniform(7,16),random.choice(['gold','green','plane']))
    for i in range(6):tree(22+i*6.1,1.7,random.uniform(7.4,10.2),'green')
    for x,y,h,k in [(-21,-7,9,'green'),(-21,0,10,'gold'),(-20,5,9,'plane'),(-21,10,8,'amber'),(25,-30,16,'gold'),(-23,-33,16,'amber'),(-19,-43,17,'plane'),(24,-41,18,'gold'),(-26,-41,21,'gold')]:
        tree(x,y,h,k)
    for i in range(16):
        bush(18+i*1.3,-1,1.54,random.uniform(.6,1.3))
    litter(0,-27,60,22,5300)
    # Low tufts in the cut lawn, varying with dry patches
    from random import uniform as u
    for _ in range(21000):
        x,y=u(-25,36),u(-41,2)
        if x*x+y*y<331:continue
        m=random.choice(['#757935','#ad9838','#65732e','#9b943e'])
        for k in range(4):
            X=x+u(-.11,.11);Y=y+u(-.14,.14)
            face([(X-.022,Y,-.021),(X+.022,Y,-.021),(X+u(-.032,.035),Y+.032,u(.017,.081))],m)
    for j in range(650):
        x=random.uniform(-25.6,-23.9);y=random.uniform(-45,-6);h=random.uniform(.16,.55)
        cyl((x,y,0),(x+.04,y,h),.009,'#586634',4)
        ball((x+.04,y,h),(.06,.06,.036),random.choice(['#f3be14','#d68c10','#be6720','#723421']),6)
def camera(t):
    u=t/4.5
    a=radians(-12+25*u)
    eye=polar(a,57-u*5,17.6-u*11.3)
    look(eye,(4.6,0,9.45+u*1.7),28.5+.65*u)
