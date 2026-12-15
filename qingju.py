"""Parked step-through campus bicycles. Dimensions estimated from photographs."""
from studio import *
from grove import prototype

@lru_cache(None)
def paint(purple):
    # White upper part of the frame. Closely spaced dots soften the colour transition.
    coat='#aa83d0' if purple else '#00bea4'
    ma,nt,bs=base('Lilac and porcelain' if purple else 'Jade and porcelain',coat,.35,.19)
    tc=node(nt,'TexCoord')
    xyz=join(nt,tc,node(nt,'SeparateXYZ'),'Object')
    z=node(nt,'Math');z.operation='MULTIPLY'
    z.inputs[1].default_value=1.00;join(nt,xyz,z,2)
    grain=join(nt,tc,node(nt,'TexVoronoi',Scale=108,Randomness=0),'Object')
    k=node(nt,'Math');k.operation='MULTIPLY';k.inputs[1].default_value=.135
    join(nt,grain,k)
    t=node(nt,'Math');t.operation='ADD';join(nt,k,t);join(nt,z,t,0,1)
    join(nt,ramp(nt,t,coat,'#f7f5f9',.472,.696),bs)
    return ma

def hoop(x,z,radius,tube,m,angle0=0,angle1=tau,width=None):
    """Continuous rim or mudguard, elliptical cross section."""
    n=56
    vertices=[]
    faces=[]
    p=12
    for i in range(n+1):
        a=angle0+(angle1-angle0)*i/n
        for j in range(p):
            b=tau*j/p
            d=radius+tube*cos(b)
            vertices.append((x+d*cos(a),(width or tube)*sin(b),z+d*sin(a)))
            if i:
                k=(i-1)*p+j
                q=(i-1)*p+(j+1)%p
                faces.append((k,q,q+p,k+p))
    mesh(vertices,faces,m)

def curved(points,r,m,n=9):
    for p,q in zip(points,points[1:]):cyl(p,q,r,m,n)
    for p in points[1:-1]:ball(p,(r,r,r),m,n)

def crate(color,dark,steel):
    # A tapered wire basket with rounded corners, two rail courses and a bottom grid.
    center=.556
    def corner(x,y,z):
        t=(z-.692)/.177
        return center+x*(.148+.018*t),y*(.169+.018*t),z
    for z in (.692,.761,.851,.869):
        for s in (-1,1):
            cyl(corner(-.91,s,z),corner(.91,s,z),.0063,color,8)
            cyl(corner(s,-.92,z),corner(s,.92,z),.0063,color,8)
            for t in (-1,1):
                cyl(corner(s*.905,t,z),corner(s,.919*t,z),.0063,color,8)
    for sign in (-1,1):
        for i in range(7):
            j=(i-3)*.295
            cyl(corner(j,sign,.693),corner(j,sign,.868),.004,color,8)
            cyl(corner(sign,j,.693),corner(sign,j,.868),.0043,color,8)
        cyl(corner(-1,sign*.53,.693),(.355,sign*.028,.769),.011,color,8)
        cyl(corner(-.29,sign*.72,.692),(.391,sign*.037,.699),.009,color,8)
        for j in range(5):
            y=sign*(j+.5)/5
            cyl(corner(-.99,y,.69),corner(.99,y,.69),.004,color,6)
            cyl(corner(y,-1,.69),corner(y,1,.69),.003,color,6)
    box((.398,0,.76),(.043,.167,.107),color)
    box((.399,0,.827),(.036,.106,.041),dark)
    box((.692,0,.703),(.029,.092,.042),steel)

def cockpit(color,accent,black,chrome):
    # Swept bars, grips, levers, crossed cables and a compact instrument case.
    curved([(.335,0,.785),(.306,0,.86),(.322,0,.902)],.032,accent)
    box((.336,0,.875),(.061,.089,.068),black)
    for s in (-1,1):
        curved([(.322,0,.902),(.31,s*.072,.916),(.301,s*.101,.961),
                (.292,s*.116,1.012),(.283,s*.14,1.032),(.273,s*.215,1.034)],.012,black)
        p=(.282,s*.164,1.031)
        cyl(p,(.269,s*.207,1.032),.021,color,12)
        cyl((.27,s*.2,1.032),(.244,s*.31,1.031),.0205,black,12)
        cyl((.247,s*.307,1.031),(.244,s*.316,1.031),.0215,accent,12)
        curved([p,(.328,s*.183,1.015),(.326,s*.224,1.013),(.317,s*.279,1.018)],.006,black)
        cable=[]
        for i in range(16):
            t=i/15
            cable.append((.321+.046*sin(t*pi),s*(.18-.25*t),1.013-.246*t-.061*sin(t*pi)))
        curved(cable,.0029,black,6)
    ball((.29,.138,1.047),(.023,.023,.016),chrome)

@prototype
def campus_cycle(purple):
    color=mat('#ab83d4' if purple else '#0ac8ad',.33,.18)
    accent=mat('#715388' if purple else '#008873',.43,.24)
    rim=mat('#78669f' if purple else '#21b9a7',.34,.26)
    white=mat('#efeff3',.39,.17)
    black=mat('#1d1b23',.55,.12)
    rubber=mat('#23212c',.75,.04)
    chrome=mat('#b7bec2',.33,.71)
    hub=mat('#82929e',.34,.44)
    main=paint(purple)
    R=.318
    for x in (-.539,.539):
        hoop(x,R,.2985,.0195,rubber,width=.023)
        hoop(x,R,.273,.0125,rim,width=.017)
        cyl((x,-.067,R),(x,.067,R),.021,chrome,12)
        cyl((x,-.036,R),(x,.036,R),.0485,hub,15)
        for i in range(32):
            a=i*tau/32
            s=1 if i%2 else -1
            b=a+.34*s
            cyl((x+.042*cos(b),s*.029,R+.042*sin(b)),(x+.27*cos(a),0,R+.27*sin(a)),.0014,chrome,5)
        for s in (-1,1):
            cyl((x,s*.049,R),(x,s*.069,R),.028,accent,10)
    hoop(-.539,R,.344,.012,color,.072,pi-.13,.044)
    hoop(.539,R,.345,.008,main,1.61,pi+.21,.037)
    box((-.863,0,.425),(.031,.067,.054),mat('#be372b',.33))
    # Step-through frame with a low curved down tube.
    crank=(-.078,0,.309)
    saddle_joint=(-.191,0,.706)
    curved([crank,(-.004,0,.309),(.063,0,.316),(.106,0,.33),(.138,0,.356),
            (.179,0,.414),(.225,0,.491),(.342,0,.718)],.042,main,14)
    cyl(crank,saddle_joint,.035,main,14)
    ball((.352,0,.713),(.043,.038,.047),white,14)
    cyl((.371,0,.69),(.329,0,.811),.036,white,14)
    cyl((-.186,0,.677),(-.198,0,.732),.032,accent,12)
    for s in (-1,1):
        rear=(-.539,.051*s,R)
        front=(.539,.05*s,R)
        cyl(rear,(-.086,s*.043,.311),.016,color,9)
        cyl(rear,(-.185,s*.02,.689),.0125,white,8)
        cyl(rear,(-.811,s*.038,.517),.012,color,8)
        curved([front,(.483,s*.052,.448),(.397,s*.055,.647),(.367,s*.029,.698)],.0185,main)
        cyl(front,(.193,s*.031,.32),.0105,color,8)
    # Enclosed drivetrain, chain cover, pedals, stand and rear lock.
    cyl((-.078,-.063,.309),(-.078,.067,.309),.097,accent,18)
    cyl((-.078,-.076,.309),(-.078,-.063,.309),.086,black,18)
    beam((-.078,-.055,.314),(-.538,-.055,.318),.036,.102,color)
    cyl((-.533,-.078,.316),(-.533,-.031,.316),.053,color,16)
    for s in [-1,1]:
        end=(-.078+.169*s,s*.093,.309-.037*s)
        cyl((-.078,s*.093,.309),end,.015,black,8)
        cyl((-.078,s*.053,.309),(-.078,s*.093,.309),.024,black,8)
        box((end[0],s*.133,end[2]),(.087,.103,.029),black)
        box((end[0]+.043,s*.133,end[2]),(.004,.06,.015),mat('#d59538'))
    curved([(-.218,-.043,.315),(-.405,-.17,.021),(-.478,-.185,.021)],.011,black)
    box((-.307,0,.553),(.084,.147,.065),white)
    for s in (-1,1):
        box((-.309,s*.055,.519),(.074,.04,.117),white)
    # Dark padded saddle with a coloured lower shell and twin sprung supports.
    cyl((-.191,0,.687),(-.244,0,.852),.022,black,10)
    for s in (-1,1):
        cyl((-.289,.054*s,.812),(-.289,.054*s,.847),.017,black,9)
        cyl((-.24,0,.813),(-.29,.056*s,.816),.009,chrome,7)
    ball((-.256,0,.853),(.122,.091,.029),accent,18)
    ball((-.251,0,.876),(.122,.094,.042),rubber,18)
    ball((-.169,0,.87),(.087,.047,.03),rubber,14)
    cockpit(color,accent,black,chrome)
    crate(color,black,chrome)

def parked(x,y,angle,z,purple,lean):
    cycle=place(campus_cycle(purple),(x,y,z+.0016),angle)
    cycle.rotation_euler.x=lean
