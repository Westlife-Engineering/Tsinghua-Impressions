"""The three teaching bars, their shared terrace and two courtyards."""
from acad_parts import *
from third_front import west,shell,framecoat,room_plate
from third_court import court,paving,bowl_lamp

def window(w,x,z,width,height,key,depth=.0):
    m=framecoat()
    # Per-pane colour and partly drawn shades break up the long reflected bands.
    panes=[glazing(i) for i in range(6)]
    w.b(x,depth-.019,z,width,.04,height,panes[key%5])
    if key%11 in (3,5):
        w.b(x+.114*width,depth-.045,z+.159*height,.65*width,.011,.571*height,panes[5])
    for k in [-.5,-.161,.161,.5]:
        w.b(x+k*width,depth-.112,z-.101,.073,.111,height-.131,m)
    for h in [-.5,.312,.483]:
        w.b(x,depth-.136,z+h*height,width+.075,.134,.075,m)
    w.b(x,depth-.193,z-height*.5-.093,width+.18,.42,.123,granite('#b4a588',.24))
    if key%19==8:
        ajar=tilt_leaf(w,x-.49*width,depth-.172,width*.293,-.336)
        frame(ajar,.5*ajar.w,0,z-.088*height,ajar.w,.788*height,1,m,0,
              clearpane('#677884',.311,.186,.052,.014),.052)

def first_two():
    for b,(lo,hi) in enumerate([(-97.35,-79.92),(-66.35,-51.25)]):
        block(64.19,111.118,lo+.312,hi-.319,.013,16.143,shell('x'))
        block(55.724,111.575,lo-.032,hi+.028,15.373,16.191,shell('x'))
        block(55.691,111.621,lo-.074,hi+.071,16.185,16.265,granite('#a29e93'))
        if b:
            block(55.701,56.419,hi-.292,hi+.063,WEST+.012,15.491,shell('x'))
        else:
            block(55.701,56.419,lo-.067,lo+.291,WEST+.013,15.501,shell('x'))
        # Facade returns at the ends of I and II.
        for w in (Bay((111.55,hi),(55.733,hi)),Bay((55.733,lo),(111.55,lo))):
            outer=(b==0 and w.c>0) or (b==1 and w.c<0)
            front=shell('x')
            # Wrap the edge of the west colonnade, including its base.
            w.q(0,w.w,.331,.984,.041,15.631,front)
            w.q(0,w.w,-.021,.373,.121,WEST+.625,front)
            n=14;unit=w.w/n
            for i in range(n):
                u=unit*(i+.5)
                width=unit-(.784 if i%4!=2 else 1.186)
                if i in (0,n-1):width=unit-1.301
                for k in (-1,1):
                    w.q(u+k*unit*.5,u+k*width*.5,-.035,.34,WEST+.615,15.551,front)
                for j in range(3):
                    z=WEST+2.061+4.01*j
                    h=2.183
                    if not j and i==11 and not outer:
                        frame(w,u,.255,WEST+1.342,width,2.67,3,framecoat(),.801,glazing(1))
                    else:
                        window(w,u,z,width-.071,h,i+j*21,.314)
                    w.q(u-width*.5,u+width*.5,.004,.351,z+h*.5, min(z+h*.5+1.92,15.592),front)
                    if not j:w.q(u-.5*unit,u+.5*unit,.003,.35,WEST+.614,z-h*.5,front)
                    if (j,i) in {(2,4),(2,10),(1,8)}:
                        w.b(u+.829,-.197,z-h*.5-.426,.754,.421,.525,'#ccccc1')
                        for q in range(6):w.b(u+.834,-.414,z-h*.5-.58+.06*q,.572,.02,.023,'#75726e')
                if i%4==0:w.b(u+.5*unit,.002,8.914,.041,.072,14.389,mat('#6f6554',.47,.408))
        w=Bay((111.55,lo),(111.55,hi))
        w.q(0,w.w,.01,.684,.048,15.575,shell())
        for j in range(3):
            for u in (.181,.411,.763):
                window(w,w.w*u,WEST+2.055+j*4.01,2.518,2.149,j+int(u*12),-.052)
    # The narrow courtyard between I and II is open above and paved below.
    block(64.12,111.68,-79.93,-66.349,DECK-.017,WEST-.453,paving('#aba295'))
    for x in range(67,109,6):
        block(x-1.753,x+1.753,-79.87,-77.235,DECK+.108,DECK+.49,grass())
        bush(x,-78.45,1.746,.941,DECK+.512)
        for s in [-1,1]:
            hand(x+s*.863,-70.417,DECK+.115,.656,.416,.46,granite('#a99986'))
    finish('Third · parallel wings I and II')

def high_entrance(x,west_end):
    m=framecoat()
    s=shell('x')
    w=Bay((x-7.,-31.773),(x+7.,-31.773))
    w.q(-.476,14.476,-3.361,.813,6.241,7.518,s)
    w.q(-.369,14.369,-3.343,.771,6.209,6.258,'#d4cab5')
    w.q(2.22,11.78,-2.232,.683,DECK-.036,WEST-.014,granite('#beb8ac'))
    for u in (2.665,11.335):
        w.b(u,-2.201,.5*(WEST+6.233),.585,.794,6.233-WEST,s)
    for i in range(5):
        u=1.416+i*2.795
        w.pipe((u,-2.786,6.179),(u,-2.786,6.221),.184,'#69655e',20)
        w.pipe((u,-2.786,6.176),(u,-2.786,6.193),.138,glow('#f8eedb',.37),18)
    for a,b in [(2.045,4.339),(9.661,11.949)]:w.q(a,b,.013,.663,WEST-.039,6.291,s)
    w.q(4.32,9.68,.024,.715,WEST+2.655,6.24,s)
    w.q(2.24,11.76,-2.726,.113,DECK-.037,WEST,paving('#c1b6a4'))
    entry(w,7.,.077,WEST,5.344,2.704,6,m,'#814181',clearpane('#8d9a9f',.34,.165,.054,.009))
    w.b(7.,.344,WEST+1.33,5.599,.154,2.735,glazing(1))
    room_plate(w,3.753,.006,WEST+1.763,'三段 3101—3513')
    stair=Bay((x,-35.786),(x,-34.476))
    for j in range(4):
        z=DECK+.14*(j+1);u=j*.328
        tread(stair,u,u+.328,-4.772,4.772,z,.14,granite('#c1bcad'),9,.003,.011)
        if j in (0,3):stair.b(u+.032,0,z+.001,.022,9.446,.002,'#b29c68')
    # A gently rising side ramp links the two levels.
    d=1 if west_end else -1
    r=Bay((x-12.93*d,-33.34),(x-4.733*d,-33.34))
    profile(r,[(0,DECK-.05),(r.w,DECK-.05),(r.w,WEST),(0,DECK+.002)],-1.131,1.131,granite('#afa594'))
    for v in (-1.043,1.043):
        rail(r.p(.02,v,DECK+.036),r.p(r.w,v,WEST),.947,.047,mat('#a59e91',.27,.819),1.51,2)
    w.q(7+d*4.766,7+d*5.071,-4.041,-.005,DECK-.021,WEST+.048,granite('#b3ac9d'))

def third_bar():
    block(32.2,97.,-30.864,-14.734,.033,23.3,shell())
    block(32.13,97.063,-31.477,-14.18,22.262,23.334,shell('x'))
    block(32.096,97.095,-31.51,-14.15,23.321,23.412,granite('#9e988e'))
    for w in [Bay((32.2,-31.41),(97.,-31.41)),Bay((97.,-14.25),(32.2,-14.25))]:
        n=7;unit=w.w/n
        w.q(.004,w.w-.004,.409,.681,.117,22.399,shell('x'))
        w.q(0,w.w,0,.436,.12,WEST+.446,shell('x'))
        for i in range(n):
            x=unit*(i+.5)
            for k in (-1,1):
                w.b(x+k*(unit*.5-.231),.016,12.971,.461,.834,19.29,shell('x'))
            for j in range(5):
                z=WEST+1.729+3.823*j;h=2.317
                w.q(x-.5*unit+.46,x+.5*unit-.46,.02,.413,z+h*.5,z+h*.5+1.511,shell('x'))
                for k in [-1,0,1]:
                    u=x+k*2.722
                    if not (j==0 and w.c>0 and (abs(w.x+u-45.)<3.988 or abs(w.x+u-84.7)<3.988)):
                        window(w,u,z,2.312,h,7*i+j+k,.37)
                    for d in [-1,1]:
                        w.b(u+d*1.267,.21,z,.196,.433,h+.01,shell('x'))
                    if j==0:w.q(u-1.365,u+1.365,.02,.426,WEST+.433,z-h*.5,shell('x'))
            if w.c<0:
                for j in range(2):
                    z=11.57+((i+j*3)%3)*3.818
                    w.b(x+(j-.5)*3.04,-.256,z,.807,.418,.592,'#cbc8b9')
                    for t in range(5):w.b(x+(j-.5)*3.04,-.48,z-.181+t*.082,.638,.02,.024,'#6d6e64')
    for x in [32.2,97.]:
        w=Bay((x,-14.25),(x,-31.41)) if x<70 else Bay((x,-31.41),(x,-14.25))
        w.q(.01,w.w-.01,.014,.238,.098,22.493,shell())
        for j in range(5):
            for u in (4.115,11.383):
                frame(w,u,-.071,WEST+2.592+3.822*j,4.268,.605,4,framecoat(),0,glazing(1))
        for u in (.23,w.w-.23):w.b(u,-.024,12.65,.452,.34,20.32,shell())
    # Eastern annex with separate corner stairwell.
    block(96.895,111.15,-29.45,-16.4,.093,15.531,shell('x'))
    for w in [Bay((96.92,-29.45),(111.15,-29.45)),Bay((111.15,-16.4),(96.92,-16.4)),
              Bay((111.15,-29.45),(111.15,-16.4))]:
        for j in range(3):
            for u in (.19,.454,.763):
                window(w,w.w*u,WEST+2.225+4.041*j,2.712,2.154,j+int(u*19),-.012)
    high_entrance(45.,True)
    high_entrance(84.7,False)
    finish('Third · III and its two south entrances')

def pine_clearance(x,y,z,angle,scale,stem,outer):
    """Train the wall-facing limbs of the six cedars beside the upper walk.

    Alter copies only. Keep the same continuous displacement field for branch
    bases, twigs and sprays, leaving the central leader and outward limbs free.
    """
    import numpy as np
    c,s=cos(angle),sin(angle)
    def ease(d,span):
        start=.37*span
        return np.minimum(d,start)+(.63*span)*np.tanh(np.maximum(d-start,0)/(.63*span))
    def train(me):
        if me is None:return
        xyz=np.empty(len(me.vertices)*3,np.float32)
        me.vertices.foreach_get('co',xyz)
        u,v,w=xyz.reshape(-1,3).T
        dx=c*scale[0]*u-s*scale[1]*v
        dy=s*scale[0]*u+c*scale[1]*v
        # Window reveals, mouldings and a margin for wind.
        if y<-40:dy=-ease(-dy,51.00+y)
        else:dy=ease(dy,(-31.99 if x<97 else -29.82)-y)
        # The bridge and projecting canopy constrain the lower whorls only.
        if x<70:
            lift=np.clip((w*scale[2]+z-7.96)/4.1,0,1)
            extra=6.15*lift*lift*(3.-2.*lift)
            if x<59:dx=ease(dx,58.27-x+extra)
            else:dx=-ease(-dx,x-61.52+extra)
            if y>-40 and x<59:dx=-ease(-dx,x-52.69+extra)
        elif x<97:dx=-ease(-dx,x-92.47)
        u[:]=(c*dx+s*dy)/scale[0]
        v[:]=(c*dy-s*dx)/scale[1]
        out=me.copy()
        out.vertices.foreach_set('co',xyz)
        out.update()
        return out
    return train(stem),[(train(wood),train(leaves)) for wood,leaves in outer]

def courtyard():
    # The strip on the first-floor plan crosses the courtyard at x = 59–61.
    gx=59.89
    block(gx-1.368,gx+1.368,-51.705,-30.89,5.942,6.273,shell())
    for x in [gx-1.31,gx+1.31]:
        block(x-.097,x+.097,-51.706,-30.855,6.245,7.208,shell())
        for y in (-36.19,-46.739):
            hand(x,y,DECK,.385,.396,3.512,shell('x'))
    block(gx-1.43,gx+1.43,-51.66,-30.91,5.88,5.957,granite('#d4c8b5'))
    for i,y in enumerate([-49.0,-33.814]):
        for lo,hi in ([(56.,108.63)] if i==0 else [(50.962,71.388),(91.034,109.668)]):
            block(lo,hi,y-2.02,y+2.02,DECK-.043,DECK+.054,grass())
            for k in [-1,1]:
                block(lo,hi,y+k*1.986-.066,y+k*1.986+.066,DECK-.046,DECK+.12,granite('#b8ad99'))
        for x in (55.85,72.04,94.431):
            if i==1 or x!=55.85:place(bowl_lamp(1),(x,y+(1.71 if not i else -1.71),DECK+.041))
    for x,y,h in [(56.863,-47.855,14.048),(65.566,-47.555,14.053),(55.23,-35.416,15.88),
                  (63.563,-35.511,15.333),(94.411,-35.394,14.641),(104.162,-34.934,14.436)]:
        tree(x,y,h,'pine',DECK+.052)
    for i in range(8):
        tree(71.68+4.718*i,-48.376,RNG.uniform(3.816,4.922),'pagoda',DECK+.05)
    # One mature deciduous tree between the memorial and the row of clipped trees.
    block(50.163,55.394,-58.58,-52.941,DECK-.037,DECK+.105,grass())
    block(50.121,50.248,-58.676,-52.961,DECK-.036,DECK+.151,granite('#baa993'))
    tree(51.812,-55.523,13.158,'locust',DECK+.09)
    for i in range(3):
        bush(53.025+i*.673,-57.55,1.037,.486,DECK+.101)
    for y in (-35.461,-47.349):
        for x in [53.238,55.091,56.774,62.572,64.171,65.866,67.386]:
            if y>-40 or x>56.:bush(x,y,1.522,.423,DECK+.059)
    finish('Third · open bridge, tree courts and lower paths')

def build():
    court();first_two();third_bar();courtyard();west()
