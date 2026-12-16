"""Xuetang Road. Origin at the Third's north access. Dimensions in metres."""
from studio import *
from qingju import parked
HALF=5.6
def axis(y):
    if y<150:return .7-.065*y
    if y<240:return -9.05+.034*(y-150)
    return -5.99-.025*(y-240)

def strip(p,q,lo,hi,z,m):
    for cut in [150,240]:
        if lo<cut<hi:
            strip(p,q,lo,cut,z,m)
            return strip(p,q,cut,hi,z,m)
    a=axis(lo);b=axis(hi)
    face([(a+p,lo,z),(a+q,lo,z),(b+q,hi,z),(b+p,hi,z)],m)

def road():
    block(-525,860,-758,1030,-10,-8.0,grass())
    block(-525,860,5,1030,-8.01,-.023,grass())
    block(-525,860,-758,-112,-8.01,-.023,grass())
    slab([(-525,-112),(axis(-112)+HALF,-112),(axis(5)+HALF,5),(-525,5)],-8.01,-.023,grass())
    block(231,860,-112,5,-8.01,-.023,grass())
    from surfaces import ground
    matroad=ground('road')
    stonegrey=stone('#aaa9a5')
    for j in range(-94,160):
        y=j*5.
        for i in (-1,0):
            strip(i*HALF+.009,(i+1)*HALF-.009,y+.007,y+4.993,0,matroad)
    strip(-HALF,HALF,-470,800,-.004,'#514f50')
    strip(-10,-5.6,-250,400,.018,stonegrey)
    for s in [-1,1]:
        for i in range(-210,336):
            y=i+.5
            if s==1 and -112<y<5 or 143<=y<156 or -170<y<-164 or s==-1 and -73<y<-59:continue
            box((axis(y)+s*5.72,y,.10),(.24,1,.24),stonegrey,atan(axis(y-.5)-axis(y+.5)))
        for lo,hi in [(-213,-171),(-163,-112),(-112,-74),(-59,-9),(-9,5),(5,68),(68,142),(157,320)]:
            if s==1 and lo>=-112 and hi<=5:continue
            y=lo+2.
            while y<hi-1.6:
                x=axis(y)+s*(7.48+random.uniform(-.42,.36))
                tree(x,y,random.uniform(19,25),'poplar',.12)
                y+=random.uniform(5,7.3)
            strip(5.84,9.3,lo,hi,.128,grass()) if s>0 else strip(-9.3,-5.84,lo,hi,.127,grass())
            if undergrowth():
                from understory import hedge
                hedge((axis(lo)+s*6.85,lo),(axis(hi)+s*6.85,hi),.1,.61,1.8)
            else:
                lintel((axis(lo)+s*6.85,lo),(axis(hi)+s*6.85,hi),.1,.61,1.8,'#686d36')
    # West branch goes obliquely to the river. Its axis does not reach the dormitory road at ninety degrees.
    slab([(-128,50),(-123,42),(-13,143),(-15,154)],-.04,.034,asphalt())
    block(-4.34,240,145,155,-.06,.006,asphalt())
    # Paved radius. The last piece of curbstone is set back from the crossing.
    slab([(axis(136.95)+5.55,136.95),(-.4,136.95),(0.,145.23),(axis(145.23)+5.55,145.23)],-.072,.0031,matroad)
    for j in range(4):
        x0=axis(142.97)+5.72
        a=pi*j/8;b=a+pi/8
        def bend(t):return (x0+.821-.821*cos(t),142.97+.821*sin(t))
        lintel(bend(a),bend(b),.001,.168,.237,stonegrey)
    block(231,242,-205,360,-.05,.003,asphalt())
    for i in range(9):
        block(-2.4,2.3,145.6+i,146.06+i,.008,.013,'#c8c5b9')
    for j in range(5):
        strip(-5.2,5.22,142+j*.7,142.36+j*.7,.009,'#cbc7bc')
    block(-170,244,-172,-163,-.05,.02,asphalt())
    R=random.Random(31415)
    for y in range(332,776,10):
        if min(abs(y-z) for z in (327,474,513,672))<6:continue
        for side in [-1,1]:
            if R.random()<.16:continue
            tree(axis(y)+side*R.uniform(7.5,9.5),y,R.uniform(11.21,21.4),R.choice(['locust','poplar']))
    finish('Concrete panels and shoulders')

def context():
    import neighbours
    neighbours.fourth()
    neighbours.west_laboratories()
    neighbours.dormitories()
    neighbours.arts()
    neighbours.civil()
    import distance
    distance.build()
    for y in range(-196,236,10):
        if abs(y)>6 and abs(y+117)>6 and abs(y-150)>6:tree(246,y,18,'locust')
    for x in range(-113,-28,8):
        tree(x,173+x*.94,13,'green')
    streetscape()
    finish('Beyond the branch roads')

def build():
    road();context()
def views():
    return dict(north=((5,-75,1.6),(-2,47,7),27),south=((-5,82,1.6),(0,-36,8),28),
        opposite=((13,-35,1.73),(-25,-30,6),24),
        fourth=((9.12,-94.62,1.5),(-24,-93.7,8),22),fourthcorner=((4,-115,1.6),(-19,-92.36,7.3),24),
        ford=((-20,-66.5,1.67),(-89,-81.2,4.1),33),
        laboratory=((.8,-6.63,1.72),(-22,19.32,6.8),24),
        art=((23.11,-190.37,1.63),(71,-167.61,12.),24),
        civilout=((136.13,58.62,1.79),(62,63,9.31),27),
        civilin=((119.33,55.12,1.81),(141,65.31,5.93),24),
        civilsouth=((197,6.89,1.72),(177,21.72,4.65),21),
        artnorth=((48.61,-107,1.72),(55,-134,8.7),27),
        dorm=((67.21,140,1.69),(50,181,7.8),26),
        fork=((8,148,1.65),(-30,134,6.0),26),
        grid=((74,46,365),(74,45.99,0),24),long=((0,20,1.63),(-12,160,6.6),35))
def camera(t):
    y=-90.5+28.8*t
    x=axis(y)+2.15+.27*sin(pi*1.48*t-.64)
    z=1.622+.003*sin(t*67)+.011*sin(t*21)+.004*cos(t*16)
    p=max(0,(t-.245)/.755)
    a=radians(-3.2+42.9*p*p*(3-2*p))
    look((x,y,z),(x+cos(a)*0+sin(a)*24,y+24*cos(a),4.1+1.8*t),24,.002*sin(20*t),.06)

def streetscape():
    R=random.Random(3036)
    enamel=mat('#644275',.37,.26,.12)
    grey=mat('#a8a8a2',.498,.57,.24)
    iron=mat('#3b413f',.52,.71,.78)
    ceramic=mat('#dfddd5',.253,.16,.131)
    # The shallow rise and long horizontal return of the white street lights.
    for n,y in enumerate([-195,-158,-123,-89,-56,-21,10,46,79,112,140,175,216,254,291,331]):
        for side in [-1,1]:
            if side==-1 and n%3==1:continue
            y0=y+(5.6 if side<0 else 0)
            x=axis(y0)+side*6.117
            h=8.31
            cyl((x,y0,.01),(x,y0,h),.124,grey,16,.058)
            cyl((x,y0,.114),(x,y0,.48),.177,grey,16,.153)
            for z in (.47,.52,7.94):
                cyl((x,y0,z),(x,y0,z+.042),.148 if z<1 else .071,iron,16)
            p=(x,y0,h-.872)
            for u,v in [(.149,-.64),(.393,-.447),(.805,-.283),(1.307,-.141),(1.964,-.048),(2.24,-.06)]:
                q=(x-side*u,y0,h+v)
                cyl(p,q,.046,grey,8)
                p=q
            ball((x-side*2.412,y0,h-.091),(.398,.165,.082),grey,12)
            ball((x-side*2.448,y0,h-.147),(.31,.138,.056),ceramic,12)
            if n in (4,5,6,7,8,9) and side>0:
                for z in [4.25,5.96]:
                    cyl((x,y0,z),(x-.749,y0,z),.018,grey,8)
                box((x-.396,y0,5.1),(.626,.016,1.693),enamel)
                cyl((x-.396,y0-.012,5.7),(x-.396,y0-.02,5.7),.188,'#b5a2b6',32)
                cyl((x-.396,y0-.022,5.7),(x-.396,y0-.025,5.7),.164,enamel,32)
                for j in range(31):
                    t=j/31*tau
                    ball((x-.396+.132*sin(t),y0-.034,5.7+.132*cos(t)),(.008,.006,.008),'#ead3c1',6)
                for j in range(6):
                    t=j/6*tau
                    cyl((x-.396,y0-.029,5.7),(x-.396+.106*sin(t),y0-.029,5.7+.106*cos(t)),.007,'#ead3c1',6)
                q=sign('Tsinghua University',(x-.504,y0-.034,4.921),.173,'#d1bcce')
                q.rotation_euler=(Quaternion((1,0,0),pi/2)@Quaternion((0,0,1),-pi/2)).to_euler()
                for i,ch in enumerate('清华大学'):
                    label(ch,(x-.34,y0-.031,5.246-.261*i),.247,'#d1bcce')
    for y,s in [(-120,1),(8,1),(138,-1)]:
        x=axis(y)+s*6.34
        cyl((x,y,-.03),(x,y,2.653),.058,grey,16,.046)
        for j in range(4):
            depth=.112-.018*j
            width=1.26-.036*j
            height=.539-.032*j
            radius=.084-.011*j
            m=[iron,ceramic,grey,mat('#565786',.42,.113)][j]
            box((x,y,2.472),(depth,width-2*radius,height),m)
            for k in (-1,1):
                u=y+k*(width*.5-radius)
                box((x,u+k*radius*.5,2.472),(depth,radius,height-2*radius),m)
                for v in (-1,1):
                    z=2.472+v*(height*.5-radius)
                    cyl((x-depth*.5-.0001,u,z),(x+depth*.5+.0001,u,z),radius,m,24)
        for side in [-1,1]:
            rz=side*pi/2
            sign('学 堂 路',(x+side*.033,y,2.53),.529,'#dedde2',rz,.006)
            sign('XUETANG  LU',(x+side*.033,y,2.344),.225,'#d8d6da',rz,.005)
            for k in (-1,1):
                def a(v,z):return (x+side*.033,y+k*(v+.332),z+2.493)
                face([a(0,.051),a(.071,.051),a(.071,.104),a(.172,0),a(.071,-.104),a(.071,-.051),a(0,-.051)],'#e5e5df')
                sign('北' if k>0 else '南',(x+side*.034,y+k*.392,2.495),.151,'#565786',rz,.0026)
    # Grooves of the gullies, repointed cuts, irregular repairs across the panel joins.
    seal=mat('#594e47',.882,0,.64)
    for y in range(-182,214,18):
        for side in [-1,1]:
            y0=y+R.uniform(-.46,.64)
            if abs(y0)<5 or abs(y0-150)<7:continue
            x=axis(y0)+5.307*side
            box((x,y0,.002),(.45,.821,.003),'#292928',.065)
            for k in [-1,1]:
                box((x+k*.222,y0,.005),(.046,.853,.012),iron,.065)
            for j in range(-9,10):
                box((x-j*.00281,y0+j*.043,.004),(.445,.022,.009),iron,.065)
    for j in range(-33,31):
        y=j*5.
        x=axis(y)
        for side in [-1,1]:
            if R.random()<.39:continue
            p=(x+side*5.54,y+.014,.0013)
            for k in range(R.randint(4,11)):
                q=(p[0]-side*R.uniform(.077,.42),p[1]+R.uniform(-.113,.14),p[2])
                beam(p,q,R.uniform(.004,.018),.002,seal)
                p=q
            if R.random()<.3:
                # flush cold patch
                span=R.random()*.51+.18
                strip(side*3.6-span,side*3.6+span,y-.16,y+.27,.0018,stone('#7c7874'))
    for j in range(16):
        y=-128+j*15.37
        x=axis(y)+R.choice([-4.47,-2.8,3.9])
        for rad,z,m in [(.43,.001,stone('#8d8986')),(.344,.003,iron),(.314,.005,mat('#645951',.71,.288,.81))]:
            cyl((x,y,-.003),(x,y,z),rad,m,36)
        for k in range(-5,6):
            a=sqrt(.31**2-(k*.053)**2)
            box((x,y+k*.053,.005),(2*a,.014,.003),iron)
