"""Parking and path furniture inside the teaching precinct."""
from acad_parts import *
from grove import prototype,bicycle
from qingju import parked,hoop,curved
from lecture_site import curb

@lru_cache(None)
def steel():return mat('#939797',.332,.624,.263)

@prototype
def scooter(paint):
    # A small step-through electric bike. Local +x is the front.
    c=mat(paint,.356,.332,.159)
    rubber=mat('#242328',.76,.038,.238)
    dark=mat('#312e31',.41,.566,.222)
    sil=steel()
    glass=mat('#d7dcca',.274,.54)
    for side in (-1,1):
        x=side*.583;z=.243
        hoop(x,z,.2045,.038,rubber,width=.048)
        hoop(x,z,.162,.016,sil,width=.042)
        hoop(x,z,.274,.018,c,.35,2.91,.084)
        cyl((x,-.063,z),(x,.063,z),.072,dark,16)
        for i in range(6):
            u=i*tau/6
            beam((x,0,z),(x+.16*cos(u),0,z+.16*sin(u)),.053,.026,sil)
        for k in (-1,1):
            if side==1:cyl((x,k*.061,z),(.378,k*.061,.796),.026,dark,9)
            else:cyl((x,k*.087,z),(-.162,k*.087,.345),.034,dark,9)
    box((-.082,0,.205),(.827,.384,.103),dark)
    box((-.073,0,.266),(.816,.388,.078),c)
    for j in range(6):box((.102,-.126+j*.05,.316),(.373,.034,.011),rubber)
    for k in (-1,1):
        curved([(-.089,k*.172,.197),(.224,k*.172,.197),(.398,k*.172,.27),
                (.49,k*.172,.612),(.412,k*.172,.706)],.041,c)
        beam((-.154,k*.084,.206),(-.26,k*.163,.012),.031,.031,dark)
    def body(parts,m):
        pts=[];faces=[];n=16
        for j,(z,x,a,b) in enumerate(parts):
            for i,(u,v) in enumerate(ring(n)):
                pts.append((x+a*u,b*v,z))
                if j:
                    p0=n*(j-1)+i;p1=n*(j-1)+(i+1)%n
                    faces.append((p0,p1,p1+n,p0+n))
        mesh(pts,faces+[tuple(range(n-1,-1,-1)),tuple(range(len(pts)-n,len(pts)))],m)
    near=os.getenv('PARK_DETAIL')=='1'
    if near:
        from scooters import coachwork
        coachwork(c,rubber,dark,sil)
    else:
        body([(.294,.296,.114,.209),(.347,.336,.153,.247),(.623,.492,.082,.228),(.767,.441,.118,.179),(.799,.421,.103,.137)],c)
        body([(.302,.206,.029,.194),(.502,.327,.038,.204),(.73,.314,.048,.197),(.767,.304,.022,.128)],dark)
        body([(.31,-.214,.14,.168),(.548,-.347,.379,.211),(.618,-.421,.409,.206),(.713,-.403,.39,.177)],c)
        body([(.696,-.413,.386,.169),(.761,-.415,.378,.192),(.803,-.413,.318,.162)],rubber)
    box((-.808,0,.645),(.065,.22,.08),mat('#9e342c',.347,.34))
    box((-.803,0,.451),(.033,.197,.123),mat('#d9d6c5'))
    cyl((.387,0,.679),(.318,0,.953),.054,dark,10)
    cyl((.33,-.365,.965),(.33,.365,.965),.022,dark,10)
    if not near:
        ball((.366,0,.946),(.116,.152,.079),c,14)
        ball((.431,0,.936),(.072,.12,.067),glass,14)
    for k in (-1,1):
        cyl((.331,.239*k,.967),(.331,.368*k,.967),.028,rubber,9)
        curved([(.333,.186*k,.971),(.361,.248*k,1.121),(.321,.341*k,1.206)],.009,dark)
        ball((.321,.356*k,1.217),(.034,.079,.054),dark,26 if near else 12)
        ball((.305,.356*k,1.219),(.024,.069,.043),mat('#a3988d',.172,.875),12)

@prototype
def looprack(count):
    # Open-ended helical stands. A continuous tubular helix follows the parked wheels.
    m=steel()
    strong=mat('#7b8382',.446,.483,.12)
    step=.157;length=count*step
    p=None
    for i in range(count*16+1):
        u=tau*i/16;x=step*i/16
        q=(x,.176*sin(u),.211+.173*cos(u))
        if p:cyl(p,q,.0125,m,6)
        p=q
    for y in (-.174,.174):
        cyl((-.116,y,.036),(length+.116,y,.036),.024,strong,8)
    for x in (.009,length-.009):
        box((x,0,.019),(.106,.496,.038),strong)
        for y in (-.209,.209):
            cyl((x,y,.033),(x,y,.054),.019,m,6)

def parkline(a,b,n,side,*,z=PAVE,stands=False,fill=.842,shared=.71,cycles=True):
    w=Bay(a,b)
    if stands:
        segments=max(1,round(w.w/2.42))
        for j in range(segments):
            length=w.w/segments
            place(looprack(round(length/.157)-1),w.p(j*length+.063,side*.527,z+.004),w.r)
    if not cycles:return
    for i in range(n):
        if RNG.random()>fill:continue
        u=w.w*(i+RNG.uniform(.416,.583))/n
        v=RNG.uniform(-.111,.111)
        x,y,_=w.p(u,v,z)
        a=w.r+side*pi*.5+RNG.uniform(-.135,.135)
        if RNG.random()<(.086 if stands else .214):a+=pi
        lean=RNG.uniform(-.186,-.048)
        if RNG.random()<shared:
            parked(x,y,a,z,RNG.random()<.54,lean)
        elif RNG.random()<.37:
            place(scooter(RNG.choice(['#323539','#dee3d7','#474546','#9bb7b2'])),(x,y,z+.004),a)
        else:
            ob=place(bicycle(RNG.choice([2,4,7,9])),(x,y,z+.004),a)
            ob.rotation_euler.x=lean

def signboard(x,y,rz,kind=0):
    m=steel()
    blue=mat('#185096',.394,.117,.228)
    w=Bay((x,y),(x+cos(rz),y+sin(rz)))
    w.pipe((0,0,PAVE),(0,0,2.206),.036,m)
    cyl((x,y,PAVE),(x,y,PAVE+.097),.112,granite('#999689'),12,.09)
    w.b(0,-.069,1.923,.579,.062,.761,m)
    w.b(0,-.106,1.923,.568,.019,.752,'#e5e0d5')
    w.b(0,-.118,1.923,.542,.012,.725,blue)
    mandarin(w,'P',-.063,-.134,2.037,.423,'#f1efe7',.004)
    mandarin(w,'自行车',0,-.134,1.707,.093,'#eceee8',.003)
    # Small cycle pictogram on the lower right of the P.
    for u in (.091,.199):
        for j in range(10):
            a=tau*j/10;b=a+tau/10
            w.pipe((u+.042*cos(a),-.136,1.901+.042*sin(a)),(u+.042*cos(b),-.136,1.901+.042*sin(b)),.0048,'#f1f1e9',6)
    w.pipe((.091,-.137,1.901),(.173,-.137,1.979),.007,'#f1f1e9',6)
    w.pipe((.199,-.137,1.901),(.171,-.137,1.988),.007,'#f1f1e9',6)
    for h in (1.723,2.124):w.b(0,-.032,h,.52,.071,.034,m)

@prototype
def lamp(kind):
    a=steel();edge=mat('#717775',.381,.488,.157)
    cyl((0,0,0),(0,0,.112),.207,edge,14,.183)
    cyl((0,0,.093),(0,0,.326),.153,a,16,.112)
    cyl((0,0,.241),(0,0,6.121),.099,a,14,.055)
    p=(0,0,6.1)
    for i in range(1,10):
        t=i*pi/20
        q=(1.525*(1-cos(t)),0,6.12+1.53*sin(t))
        cyl(p,q,.057,a,10,.053);p=q
    q=(1.724,0,7.703)
    cyl(p,q,.053,a,10)
    ball(q,(.489,.162,.102),edge,16)
    ball((1.736,0,7.666),(.426,.146,.109),glow('#c4cdc6',.104),16)
    for i in range(5):box((1.556+i*.066,0,7.797),(.023,.153,.024),edge)
    for x,y in ring(4):
        cyl((x*.148,y*.148,.073),(x*.148,y*.148,.147),.026,a,6)

def corner_furniture():
    for x,y,t in [(125.745,-4.683,pi*.5),(164.55,-5.077,pi*.5),(203.337,-4.868,pi*.5),
                  (104.164,-4.793,pi*.5),(73.66,-4.806,pi*.5),(33.84,-4.799,pi*.5),
                  (123.485,-35.469,pi),(125.061,-81.374,pi),(96.116,-101.993,-pi*.5)]:
        z=PAVE if x>110 or y<-10 else 1.58
        place(lamp(0),(x,y,z-.015),t)
    for x,y,ang in [(121.963,-8.631,-2.412),(159.526,-6.344,pi),(129.394,-23.592,-2.565),
                    (124.693,-88.971,-.655),(19.274,-64.416,-pi*.5),(20.527,-86.827,-pi*.5)]:
        signboard(x,y,ang)
    # Slender wayfinding post by the forecourt and a small black-and-yellow end stop.
    for x,y in [(134.37,-17.891),(120.833,-38.955),(121.977,-59.774),(122.115,-60.831),
                (134.331,-93.317),(150.44,-11.04)]:
        r=PAVE if x>=123 else .001
        for i in range(7):
            cyl((x,y,r+i*.118),(x,y,r+(i+1)*.118),.065,'#d5b855' if i%2 else '#3b3934',10)
        cyl((x,y,r),(x,y,r+.045),.129,'#484543',12)
    finish('Teaching precinct · cycle parking signs, lights and edge markers')

def build():
    # Shared, lilac and jade bicycles are concentrated along Xuetang Road.
    for a,b in [(-100.54,-94.31),(-91.466,-79.137),(-77.21,-65.326),(-63.184,-52.03),(-35.113,-23.196),(-21.662,-10.71)]:
        parkline((curb(a)+4.845,a),(curb(b)+4.845,b),round((b-a)/.817),-1,fill=.824,shared=.928)
    for a,b in [(-93.628,-87.919),(-85.626,-77.949),(-67.642,-58.451),(-34.782,-29.404),(-26.669,-17.414)]:
        parkline((20.484,a),(20.484,b),round((b-a)/.758),1,fill=.707,shared=.788)
    # The bright paving at the foot of the B stair stays clear.
    parkline((140.651,-10.621),(145.324,-10.621),6,-1,fill=1.,shared=.297)
    parkline((147.298,-10.521),(154.13,-10.521),9,-1,shared=.271)
    parkline((157.162,-10.296),(167.411,-10.296),13,-1,shared=.49)
    parkline((177.111,-10.339),(186.87,-10.339),12,-1,shared=.487)
    parkline((191.324,-10.442),(199.739,-10.442),10,-1,shared=.398)
    # Low white loops are visible through gaps in the parked rows near C.
    parkline((123.131,-11.527),(123.282,-19.463),9,-1,stands=True,shared=.477)
    parkline((124.841,-12.612),(124.953,-15.913),4,1,stands=True,shared=.351)
    parkline((126.789,-14.625),(133.112,-14.549),8,-1,stands=True,fill=.669,shared=.431)
    parkline((124.37,-20.056),(137.246,-20.191),16,-1,stands=True,fill=.432,shared=.546)
    parkline((132.46,-23.421),(132.48,-26.838),4,1,shared=.617)
    parkline((135.52,-23.438),(135.59,-29.121),7,-1,shared=.515)
    parkline((139.474,-22.557),(143.544,-26.641),7,1,shared=.446)
    parkline((131.869,-46.644),(131.197,-58.042),11,-1,fill=.531)
    parkline((132.41,-67.342),(135.973,-75.276),9,1,fill=.501)
    parkline((123.568,-87.73),(137.693,-87.829),17,1,stands=True,fill=.91)
    parkline((125.429,-90.521),(137.341,-90.681),14,-1,fill=.568)
    # A smaller scattering inside III's raised terrace, away from the stair heads.
    parkline((71.64,-35.937),(76.838,-35.939),6,1,z=DECK,fill=.673,shared=.464)
    parkline((91.928,-37.117),(97.94,-37.111),7,1,z=DECK,fill=.481,shared=.379)
    corner_furniture()
