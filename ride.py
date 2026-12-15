"""Autumn commute. Metres, +X east. X=0 Xuetang Road, Y=106 north lane."""
from studio import *
from qingju import parked
from grove import sapling, prototype, bark, tuft, palettes, foliage, offset

rng = random.Random(1549)
U, C = rng.uniform, rng.choice
H = pi / 2
CUT = 7.5

class Wall:
    """Coordinates along an elevation, inwards, upwards."""
    def __init__(self,x,y,az=0,z=0):
        self.x,self.y,self.z,self.az = x,y,z,az
        self.u,self.v = cos(az),sin(az)
    def p(self,x,d,z):
        return self.x+x*self.u-d*self.v, self.y+x*self.v+d*self.u, self.z+z
    def b(self,x,d,z,w,t,h,m):
        box(self.p(x,d,z),(w,t,h),m,self.az)
    def txt(self,s,x,d,z,h,m,depth=.04):
        label(s,self.p(x,d,z),h,m,self.az,depth)
    def line(self,x,d,z,X,D,Z,r,m,n=8):
        cyl(self.p(x,d,z),self.p(X,D,Z),r,m,n)

def window(f,x,d,z,w,h,n=3,transom=True,open_sash=False):
    b=f.b
    b(x,d,z,w,.12,h,reveal)
    off=rng.randrange(n) if open_sash else -1
    tone=C(pane)
    for i in range(n):
        q=x+w*((i+.5)/n-.5)
        b(q,d-.066,z,w/n-.075,.018,h-.16,tone if rng.random()<.79 else C(pane))
        if i==off:
            delta=H*.44
            width=w/n-.08
            for j in range(2):
                box(f.p(q-width*.5*(1-cos(delta)),-width*.5*sin(delta)+d-.13,z-h*.14),
                    (width-.08*j,.05+.025*j,h*.67-.09*j),iron if not j else pane[0],f.az-delta)
    if transom: b(x,d-.105,z+h*.20,w,.08,.078,iron)
    b(x,d-.037,z-h/2,w+.1,.30,.065,edge)

def ac(f,x,z,d=-.25):
    b=f.b
    b(x,d,z,.85,.43,.55,alum)
    for j in range(5):
        b(x,d-.221,z+(j-2)*.079,.55,.015,.042,rail)
    for i in [-1,1]:
        b(x+.32*i,d-.01,z-.3,.038,.54,.065,iron)

def third_entrance():
    # Main elevation on the west side of the classroom wings.
    f=Wall(35,36,-H,.93)
    b=f.b
    b(0,8.4,7.05,45,15.9,14.1,buff)
    b(0,.11,13.68,33.65,1.96,1.75,stoneA)
    b(0,.14,1.05,33.65,1.4,2.1,stoneA)
    for j in range(10):
        x=(j-4.5)*3.66
        b(x,-.109,6.61,.565,1.54,12.49,stoneA)
        for k in range(1,10): b(x,-.878,k*1.374,.56,.018,.018,joint)
        b(x,-.875,13.69,.015,.013,1.688,joint)
    for j in range(9):
        x=(j-4)*3.66
        b(x,.33,6.64,3.18,.4,12.43,rust)
        for k in range(3):
            z=2.372+4.07*k
            window(f,x,.056,z,3.04,2.52,3,True,(j+k)%4==0 and k>0)
        for k in (4.4,8.47):
            for l in range(1,10):
                b(x+(l-5)*.308,.118,k,.012,.028,1.40,rust_dark)
    for side in [-1,1]:
        x=side*19.50
        b(x,.38,6.91,5.89,.46,13.82,buff)
        for j in range(1,10):
            b(x,.141,j*1.395,5.89,.015,.015,joint)
        for l in range(2):b(x-1+l*2,.142,6.91,.02,.02,13.8,joint)
    for x,line in [(20.28,'严谨勤奋'),(18.40,'求实创新')]:
        for i,ch in enumerate(line):
            f.txt(ch,x,.103,11.40-2.07*i-(.81 if x<19 else 0),1.46,brass,.077)
    b(0,-2.36,4.64,19.9,5.30,.90,stoneA)
    b(0,-2.28,4.196,19.85,5.28,.1,'#d6d2c4')
    b(0,-1.21,2.2,16.1,2.9,4.2,buff)
    for j in range(6):
        f.line(-8.25+3.30*j,-4.19,4.119,-8.25+3.30*j,-4.19,4.15,.159,alum,16)
    for i in (-1,0,1):
        x=i*3.28
        window(f,x,-2.71,2.39,3.04,3.52,4)
        b(x,-2.85,1.83,3.04,.045,.157,'#734183')
        for s in [-1,1]:
            b(x+s*.12,-2.922,1.79,.032,.085,.6,alum)
    for i in range(5):
        b(0,-4.18+i*.38,.068+i*.13,15,.44,.132,granite)
    for s in [-1,1]:
        b(8.1*s,-3.69,.52,1.12,2.80,1.04,granite)
        for j in range(2):
            y=-3.1-j*1.15
            f.line(7.24*s,y,.60-j*.418,7.24*s,y,1.56-j*.418,.022,alum)
        f.line(7.24*s,-3.10,1.56,7.24*s,-4.25,1.142,.031,alum)
    # The southern elevation, with windows set back behind broad lintels.
    side=Wall(35,13.5,0,.93)
    for i in range(3):
        z=i*4.05+2.48
        for j in range(4):
            window(side,2.22+3.89*j,.33,z,3.44,2.43)
        side.b(8.0,.17,z+2.04,16.0,.63,1.46,buff)
    for x in (0,15.8):side.b(x,.21,7,.35,.75,14,buff)
    for y in [13.7,44.5]:box((71,y+6.9,7.70),(44,13.8,13.75),buff)
    for y in (20.6,53.3):
        for j in range(4):bush(30.8,y-2+j*1.26,2.13,1.52,.93)
        tree(30.3,y,3.25,'green',.93)
    for y in (5.8,8.63,59.85,63.2): tree(33.43,y,U(8.2,12.5),'pine',.23)

def north_wing():
    box((56,83.5,10.78),(76,29,19.8),buff)
    for f,count in [(Wall(18,69),20),(Wall(18,98,-H),8),(Wall(94,98,pi),20),(Wall(94,69,H),8)]:
        w=(76 if count==20 else 29)/count
        for j in range(count):
            for i in range(5):
                z=3.04+i*3.655
                x=w*(j+.5)
                window(f,x,-.117,z,w-.39,2.30 if i==4 else 1.99,3,i==4)
                if i in [2,3,4] and rng.random()<.24:ac(f,x-1.07,z-1.34,-.35)
            if j%3==0:
                f.b(j*w+.02,-.088,10.87,.49,.43,17.54,stoneA)
        f.b(w*count*.5,-.136,19.6,w*count+.23,.59,2.06,buff)
        for i in range(1,14):f.b(w*count*.5,-.025,i*1.48,w*count,.02,.015,joint)
    f=Wall(35,69)
    f.b(0,-1.92,5.06,16.9,4.89,.8,buff)
    for i in [-1,1]:f.b(i*5.8,-2.89,3.04,.79,.79,3.45,stoneA)
    for i in range(5):f.b(.0,-4.21+i*.38,1.0+i*.13,13,.4,.13,granite)
    for i in (-1,0,1):window(f,i*2.62,-.33,3.06,2.58,3.24,4)
    box((45.5,63.5,7.9),(13.0,11.5,13.92),buff)
    for i in range(3):window(Wall(39,69,-H),5.1,-.11,3.1+i*3.93,9,2.32,9)

def forecourt():
    # Platform, hollow brick parapets and the flight of steps down to bike parking.
    box((26.50,41.5,.42),(19.0,55.0,.99),granite)
    for j in range(18):
        for k in range(54):
            box((17.5+j,14.5+k,.913),(.996,.996,.034),C(pavers))
    for j in range(6):
        box((14.93+j*.373,36,.118+j*.066),(.39,10.6,.302+j*.132),granite)
        box((24,13.82-j*.36,.421-j*.066),(6.4,.38,.996-j*.132),granite)
    for y in (22.3,52.80):
        box((16.82,y,.56),(.36,16.3 if y<30 else 22.74,1.035),redbrick)
    for y0,L in [(14,16.45),(41.53,22.67)]:
        for i in range(3):box((16.82,y0+L*.5,1.00+i*.285),(.31,L,.106),redbrick)
        for j in range(int(L/.28)):
            p=1 if j%2 else -1
            beam((16.81,y0+(j+.5)*.28,1.27-.255*p),(16.81,y0+(j+1.5)*.28,1.27+.255*p),.16,.072,rust)
    for y in [18.1,26.25,44.5,58.1]:lamp(18.11,y,3.61,.929,True)
    for y in [19,48,60]:
        for j in range(6):bush(16.25,y-4+j*1.39,1.45,1.01,.12)

def course(f,x,w,h,d=0):
    # Shadow joints of the long terracotta rainscreen courses.
    for k in range(1,int(h/.68)):
        f.b(x,d,k*.68,w,.025,.015,red_dark)

def six_b():
    # Northern elevation. Two high red blades linked above a lower silver block.
    f=Wall(133,84,pi)
    b=f.b
    b(-6.6,.24,18.63,13.2,.48,37.26,terra)
    b(-12.9,1.83,18.25,4.11,3.1,36.5,terra)
    b(-47.45,5.8,18.41,17.1,11.6,36.82,terra)
    course(f,-6.6,13.2,37.26)
    course(f,-47.45,17.1,36.82)
    for i in range(9):
        z=3.79+i*3.645
        window(f,-5.37,-.086,z,.92,1.28,1,False)
        b(-5.37,-.23,z,.93,.18,.116,terra)
        if i>=5:
            window(f,-10.23,-.078,z,4.53,2.22,5,True)
            window(f,-42.1,-.079,z,5.86,2.12,5,True)
        if i>=6 and i%2==0: ac(f,-11.77,z-1.48,-.29)
    b(-27.8,8.2,16.61,24,8.8,33.22,terra)
    b(-27.44,1.33,36.23,25.1,1.2,1.12,terra)
    b(-27.55,1.35,30.0,.73,1.29,12.8,terra)
    for j in range(4):
        z=21.39+j*3.6
        window(f,-27.6,3.6,z,21.3,2.22,17,True)
        if j<3:b(-27.4,1.93,z+1.54,24.1,4.11,.51,terra)
    # Side of the blade returns into the atrium at 45°.
    g=Wall(133,84,-pi*.25)
    g.b(21.54,1.43,10.56,36.92,2.86,21.12,terra)
    course(g,21.54,36.92,21.12)
    for j in range(5):
        window(g,21.0,-.11,3.13+3.55*j,22,2.1,18)
    b(-34.57,-1.18,13.8,51.36,2.45,20.48,terra)
    b(-34.57,-2.49,13.85,51.40,.35,20.45,blue_metal)
    for j in range(23):
        b(-8.93-j*2.31,-2.671,13.88,.024,.02,20.34,rail)
    for j in range(17):
        b(-34.57,-2.671,4.25+j*1.175,51.40,.021,.026,rail)
    for i in range(5):
        for j in range(9):
            x=-12.18-j*5.61
            z=5.85+i*3.777
            for k in (-1,0,1):window(f,x+1.375*k,-2.72,z,1.16,2.37,1,True)
            if rng.random()<.28:ac(f,x-.34,z-1.59,-2.91)
    b(-34.67,-.79,1.93,49.24,1.72,3.74,iron)
    for j in range(9):
        window(f,-12.51-j*5.30,-1.73,1.97,4.19,2.42,5)
        b(-13.34-j*5.30,-2.24,1.92,.59,.58,3.76,rail)
    for j in range(14):
        b(-9.85+j*.282,-2.77,1.06-j*.075,.325,4.52,2.12-j*.15,granite)
    for d in [-.58,-2.9,-4.98]:
        f.line(-10,d,3.04,-6.24,d,.95,.043,rail)
        for j in range(4):f.line(-9.89+j*1.15,d,2.08-j*.64,-9.89+j*1.15,d,2.97-j*.64,.026,rail)
    b(-10.29,-2.031,6.02,7.34,4.27,.19,alum)
    # C/B link, glazed landings and terracotta beams.
    bridge=Wall(148,76,-H)
    bridge.b(11.5,2.65,8.60,23,5.28,17.2,terra)
    for j in range(4):
        window(bridge,11,-.13,2.99+3.65*j,18.7,2.73,15,True)
    for k in range(14):
        box((138-.32*k,74,1.25-.085*k),(.35,7.65,2.51-.17*k),granite)

def six_c():
    # The quarter-circle lecture halls. Radial mullions wrap around the ancient pines.
    seg=36
    radius=28.32
    cx,cy=146,45
    t0=radians(124)
    arc=H/seg
    w=2*radius*sin(arc/2)
    for j in range(seg):
        a=t0+(j+.5)*arc
        x,y=cx+radius*cos(a)*cos(arc/2),cy+radius*sin(a)*cos(arc/2)
        f=Wall(x,y,a+H)
        b=f.b
        b(0,.42,9.35,w+.02,.84,18.70,terra)
        b(0,.27,17.21,w+.028,.78,3.19,terra)
        b(0,.22,2.01,w+.03,.64,4.02,terra)
        for k in range(5):
            b(0,-.127,15.82+k*.65,w,.024,.022,red_dark)
        if j%6 in (1,2,3,4,5):
            for i in range(3):
                z=5.96+3.763*i
                window(f,0,-.13,z,w-.012,3.573,1,i!=0)
                b(0,-.06,z-1.89,w+.03,.53,.21,rust_dark)
        else:
            b(0,.0,9.81,w+.04,.66,11.62,terra)
        if j%6 in (2,4):
            for z in (16.95,17.72):window(f,0,-.215,z,1.07,.53,1,False)
    vs=[(cx,cy,18.71)]+[(cx+radius*cos(t0+i*arc),cy+radius*sin(t0+i*arc),18.71) for i in range(seg+1)]
    face(vs,edge)
    for a in [t0,t0+H]:
        f=Wall(cx,cy,a)
        f.b(radius*.5,.13,9.36,radius,.28,18.72,terra)
        for i in range(3):
            window(f,15,-.10,5.9+i*3.88,22,2.79,17)
    # A block far behind the trees, on the opposite side of the diagonal axis.
    g=Wall(111.8,12.9,radians(30.6))
    g.b(51,-4.5,10.68,102,9.0,21.36,terra)
    for i in range(4):
        for j in range(8):
            window(g,9+j*11.7,.078,5.53+4*i,10,2.29,8)
    for x,y,h in [(110.7,40,14.6),(113.42,47.25,12),(118.7,56,14.5),(122.3,65,15),(126.7,67,11.8)]:
        place(sapling('pine',rng.randrange(2)),(x,y,.14),U(0,tau),(.52,.52,h/12.9))

def lamp(x,y,h=7.6,z=.115,short=False,angle=0):
    f=Wall(x,y,angle,z)
    m=iron if short else alum
    cyl(f.p(0,0,0),f.p(0,0,h),.106,m,12,.041 if not short else .078)
    cyl(f.p(0,0,0),f.p(0,0,.61),.163,m,12,.113)
    if short:
        cyl(f.p(0,0,h-.32),f.p(0,0,h),.086,'#dedac5',10,.25)
        cyl(f.p(0,0,h),f.p(0,0,h+.1),.30,m,10,.16)
        cyl(f.p(0,0,h+.1),f.p(0,0,h+.26),.16,m,10,.01)
        for i in range(4):f.line(0,0,h-.4,.24*cos(i*H),.24*sin(i*H),h,.021,m)
    else:
        f.line(0,0,h-.12,.34,0,h+.54,.049,m)
        f.line(.34,0,h+.54,1.34,0,h+1.02,.041,m)
        beam(f.p(1.16,0,h+.9),f.p(2.1,0,h+1.17),.31,.145,rail)
        beam(f.p(1.26,0,h+.84),f.p(2.0,0,h+1.06),.264,.077,alum)

def row(x,y,n,axis=0,z=.12):
    # Long lines of commuter bikes facing the kerb, with a few empty bays.
    rentals = x in (8.94,9.19,9.05,9.34,-8.92,117.70,139.2)
    for i in range(n):
        gap=rng.random()<.18
        if not rentals and gap:continue
        if rentals:
            u=i*.781+U(-.021,.021)
            d=U(-.107,.107)
            purple=((i//5+int(y))%2==0)
            # A group stands almost parallel, several single bicycles face away.
            a=axis-.563+U(-.102,.099)+(pi if i in (6,12,19) else 0)
            parked(x+d*cos(axis)-u*sin(axis),y+u*cos(axis)+d*sin(axis),a,z,purple,U(.055,.095))
        else:
            u=i*.785+U(-.055,.055)
            d=U(-.17,.17)
            bike(x+d*cos(axis)-u*sin(axis),y+u*cos(axis)+d*sin(axis),
                 axis+U(-.31,.12)+(0 if rng.random()<.73 else pi),z)

def drain(x,y):
    box((x,y,.0003),(.43,.86,.005),rail)
    for j in range(10):box((x,y+(j-4.5)*.078,.003),(.35,.039,.003),iron)

@prototype
def poplar(variant):
    # Slender crowns raised over the road, with a single continuous limewashed trunk.
    r=random.Random(107+variant)
    u=r.uniform
    wood=bark()
    shades=['#e1a62a #e59517 #ffca49 #bdd135 #d69b41',
            '#c09f32 #f4c946 #bf7320 #a5b432 #ffe04b',
            '#d0be47 #ac9c38 #c49221 #eb9e23 #e6be3f']
    colors=[foliage(x) for x in shades[variant%3].split()]
    width=u(.20,.278)
    height=u(14.4,17.1)
    lean=Vector((u(-.87,.87),u(-.71,.73),0))
    def path(z):
        return lean*(z/height)+Vector((.016*z*sin(.78*z),.023*z*cos(1.13*z),z))
    pts=[(-.06,1.56),(.117,1.42),(.341,1.24),(.63,1.13),(.934,1.1),(1.25,1.03),(2.77,1.),(4.02,.93)]
    for j in range(15):
        pts.append((4.54+(height-4.54)*j/14,.91*(1-j/15)))
    nr=15
    biases=[u(.96,1.07) for i in range(nr)]
    rings=[]
    for k,(z,radius) in enumerate(pts):
        ringv=[]
        for j in range(nr):
            a=j*tau/nr
            d=radius*width*biases[j]*u(.97,1.03)
            ringv.append(path(z)+Vector((cos(a)*d,sin(a)*d,u(-.03,.03))))
        if k:
            mesh(rings[-1]+ringv,[(j,(j+1)%nr,(j+1)%nr+nr,j+nr) for j in range(nr)],white if k<=4 else wood)
        rings.append(ringv)
    for i in range(17):
        z=4.4+(height-4.68)*i/16
        for j in range(2 if i<13 and u(0,1)>.12 else 1):
            a=2.401*i+j*pi+u(-.78,.78)
            e=Vector((cos(a),sin(a),0))
            l=Vector((-sin(a),cos(a),0))
            o=path(z)
            prev=o
            reach=(.84+.22*sin(i*.43))*u(2.06,3.61)
            lift=min(height+1.17-z,u(1.85,5.03))
            reach=min(reach,1.25*lift)
            w=u(.052,.113)*(1-i*.037)
            drift=u(-.67,.67)
            for k in range(1,6):
                t=k*.2
                p=o+e*(reach*(1-(1-t)**1.53))+l*drift*t+Vector((0,0,lift*t**1.21))+offset(.09,.12)
                cyl(prev,p,w*(1.17-t),wood,7,w*(1.04-t))
                prev=p
                if k==1:continue
                for sign in [-1,1]:
                    q=p+l*sign*u(.46,1.19)+e*u(-.13,.55)+Vector((0,0,u(.28,1.09)))
                    cyl(p,q,.019,wood,5,.004)
                    for m in range(4):
                        c=p.lerp(q,u(.45,.9))
                        end=c+offset(.56,.36)+Vector((0,0,.23))
                        cyl(c,end,.008,wood,4,.002)
                        tuft(end,.366,.31,colors,21,.078)

def roadside_tree(x,y,h):
    q=U(.81,1.23)
    place(poplar(rng.randrange(4)),(x,y,.125),U(0,tau),(q,q,h/16.2))

def horizon():
    # The avenue continues in perspective. Overlapping distant crowns close
    # the vanishing points without fabricating facades beyond the references.
    for i in range(30):
        for sign in [-1,1]:
            x=sign*U(8.33,13.56)
            y=129+i*7.3
            tree(x,y,U(14.8,23.4),C(['green','gold','plane','pine']))
            tree(196+i*7.4,107+x,U(12,22.4),C(['green','plane','pine']))
    for i in range(22):
        tree(-U(25,34),-32+i*8,U(12.6,19.61),C(['pine','plane','green']))
        tree(46+i*8,124+U(0,8),U(16.6,24.7),C(['gold','amber','green']))
    for i in range(14):
        tree(325+U(0,11),80+i*3.4,U(16.5,22.34),C(['green','plane','pine']))
        tree(-34+i*4,274+U(0,9),U(17.3,24.2),C(['green','amber','pine']))

def avenue():
    # The tall regularly spaced trunks and transverse pavement seams in BV1L4421D7q1.
    box((66,40,-.14),(435,438,.237),grass())
    box((0,20,-.066),(11.8,322,.132),asphalt())
    box((92,0,-.069),(243,10.87,.13),asphalt())
    for j in range(-12,23):
        box((0,j*5.64+.81,.0002),(11.76,U(.009,.019),.0015),seam)
    for s in (-1,1):
        for y,l in [(-75,139.7),(53.9,97)]:
            box((s*10.39,y,.034),(9.0,l,.163),granite)
            for j in range(int(l)):
                box((6*s,y-l/2+.5+j,.023),(.23,.992,.202),C(pavers))
            for j in range(int(l*1.6)):
                box((10.2*s,y-l/2+.629*j,.115),(8.18,.013,.003),joint)
        for j in range(-9,19):
            y=7.85*j+1.6*s+U(-.38,.38)
            if abs(y)<5 or 28<y<40 and s==1 or 100<y<112:continue
            if s>0 and 22<y<28:y-=2.78
            x=6.99*s+U(-.14,.14)
            box((x,y,.122),(1.6,1.72,.039),soil)
            h=U(14.25,20.38)
            roadside_tree(x,y,h)
            if j%3==0:drain(5.59*s,y-1.56)
            litter(x,y,2.9,3.22,88,.137)
        for j in range(13):
            y=-40+j*13.65
            if not (s==1 and 10<y<66):tree(s*U(18.76,23.83),y,U(7.4,12.66),C(['gold','pine','amber','plane']),.1)
        for i in range(55):
            y=i*2.45-38.
            if s==1 and y>3: continue
            bush(s*14.9,y,U(2.09,3.58),U(.5,1.73),.089)
        for y in (-27.4,13.66,47.8,76.9):lamp(s*6.55,y,7.7,.121,angle=pi if s>0 else 0)
        litter(s*5.53,34,.78,92,930)
        litter(s*3.83,26,2.9,63,443)
        litter(s*9.45,32.5,6.45,82,1156,.129)
    litter(0,31.7,6.25,82,662)
    for x,y,n in [
            (8.94,-21,18),(9.19,6.71,15),(9.05,20.6,12),(12.78,11.18,24),
            (9.34,42.29,29),(13.17,44,20),(-8.92,7.3,35),(-8.64,47,26)]:
        row(x,y,n)
    for y in (7.4,24.5,37.42,63.8):
        x=U(-2.,2.)
        cyl((x,y,-.002),(x,y,.004),.385,seam,28)
        cyl((x,y,.004),(x,y,.008),.342,rail,28)
        for j in range(9):
            box((x,y+(j-4)*.071,.0095),(.38*sqrt(1.8-((j-4)/3.28)**2),.027,.004),seam)
    for j in range(20):
        x,y=U(-29,-15),U(0,107)
        tree(x,y,U(6.6,12.7),C(['gold','amber','green','pine','plane']))
    for x in [-1,1]:
        for j in range(6):
            tree(U(11,20)*x,127+j*8,U(10,18),C(['pine','amber','plane']))
    # campus trees behind the entrance and the intersection
    for x,y in [(23.8,8.74),(19.45,6.1),(24.34,62.73),(15,71),(16,82)]:
        tree(x,y,U(10,13.8),C(['green','amber','gold']),.14)

def lane():
    # Lane immediately north of the two buildings, stone retaining wall, junipers.
    box((121.0,106.7,-.066),(238,8.59,.13),asphalt())
    box((104,57,-.063),(8.65,104,.125),asphalt())
    box((54.49,100.50,.649),(81.83,3.79,1.36),granite)
    for i in range(100):
        for j in range(3):
            box((14.1+i*.812+(j%2)*.35,102.39,.21+j*.43),(.789,U(.10,.20),.396),C(rock))
    box((54.63,102.23,1.36),(81.96,.54,.112),granite)
    for i in range(14):
        x=18.32+5.79*i
        tree(x,100+U(-.24,.49),U(10.37,16.42),'pine',1.32)
        bush(x+U(-2,2),101.2,U(1.6,2.65),U(.45,.98),1.34)
    for j in range(8):
        tree(97.22,94-j*7.47,U(9.6,16.32),'pine',.15)
    box((96.82,79.3,.03),(5.92,46,.152),granite)
    for x in (96.24,98.44,99.32):
        for j in range(4):
            cyl((x,101.34,.11+j*.138),(x,101.34,.249+j*.138),.20-.021*j,red if j%2 else white,12,.177-.021*j)
    row(97,85.2,17,0,.112)
    bike(93.7,102.94,.05,.003)
    box((123,114.11,.047),(174.8,6.14,.15),granite)
    for j in range(20):
        x=65.3+j*7.99
        tree(x,112.56,U(11.21,16.69),C(['gold','green','plane','amber']),.117)
        tree(x+3,119,U(10.2,15.3),C(['pine','amber','green']),.117)
        for k in range(3):bush(x+2.57*k,115.54,2.93,1.08,.12)
    row(95,114,23,H)
    box((163.28,94.28,.024),(108.96,16.27,.18),granite)
    box((114.5,57.7,.024),(11.28,56.91,.18),granite)
    for x in [123.04,152.6,181.47]:lamp(x,100.86,6.61,.124,angle=H)
    lamp(85.63,101.76,7.21,1.33,angle=H)
    for x in [94.25,121,142.6]:lamp(x,111.35,6.60,.12,angle=-H)
    for y in (84.41,80.26,75.89):row(117.70,y,12,H)
    for x,y in [(109.82,73.1),(115.62,71.53),(119.84,72.85)]:tree(x,y,U(8.7,11.0),'pine',.14)
    for x in [120.1,126.3,133.02,143.17]:bush(x,86.81,2,.71,.122)
    row(147.36,95.72,22,H)
    for x in (143.4,149.2,156.4,161.,168.94,174.2,181.35,188.54):
        tree(x,99.18,U(6.67,11.61),C(['green','gold','plane']),.131)
    for j in range(11):
        tree(194+U(0,6),122-j*5.41,U(11.7,19),C(['plane','pine','green','gold']))
        tree(97+j*9,31+U(-6,7),U(9.5,15.22),C(['amber','pine','green']))
    for x in (113,119.8):
        for i in range(4):bush(x+1.44*i,91-1.09*i,1.67,1,.115)
    for y in [102.87,110.49]:
        litter(110,y,.94,1.51,53,.008)
        litter(108,y,82,.78,774,.012)
    litter(108,106.55,94,7.68,990)
    litter(116,96.51,14.7,10.4,318,.128)

def hedgerow():
    # Low shrub beds and scattered trees in the distance, well below the crown line.
    for i in range(42):
        x=82+5.3*i
        bush(x,121+U(-.8,.8),5.5,U(1.83,3.8))
        y=64+5.17*i
        bush(-12.32,y,7.4,U(1.57,3.7))
        if i>12:bush(12.54,y,7.2,U(1.65,2.67))
        if i>19:bush(x,97.48,7.36,U(1.62,2.66))
    for i in range(17):
        bush(-37.27+i*1.93,203,8.4,U(2.57,5.62))
        bush(-24.25+i*3.01,211,5.8,U(3.65,6.77))
        bush(241,87+i*2.4,6.98,U(2.89,5.76))
    for i in range(21):
        bush(-19.14,-7.22+i*5.77,6.4,U(1.55,3.18))
    for x,y in [(15.6,6.),(18.2,11.41),(19.6,7.33),(25.4,9.67),(29.,9.81),(26.61,12.66)]:
        bush(x,y,U(2.17,3.19),U(.53,1.35),0)
    box((24.72,8.66,.013),(6.04,6,.117),granite)
    for i in range(21):
        bush(63+i*4.4,131.32,6.6,U(1.76,4.16))

def parking_sign(x,y,a):
    f=Wall(x,y,a)
    f.line(0,0,.1,0,0,2.34,.038,alum)
    f.b(0,0,1.984,.55,.11,.73,white)
    f.b(0,-.063,1.984,.513,.021,.688,mat('#195590',.41))
    f.txt('P',0,-.082,2.05,.507,white)
    f.b(0,-.086,1.73,.36,.018,.043,white)

def details():
    f=Wall(35,36,-H,.93)
    b=f.b
    # Continuous base under the raised terrace and paving beyond its steps.
    box((15.82,43.0,.038),(1.94,54,.151),granite)
    box((16.91,36,.403),(.44,10.64,.846),granite)
    box((16.82,23.4,.28),(.48,13.92,.55),redbrick)
    # Shallow-faceted ashlar jambs and three recessed tinted doors.
    for sign in [-1,1]:
        for i in range(8):
            x=sign*(4.935+i*.395)
            for j in range(8):
                z=.45+.47*j+.148*(i%2)
                b(x,-2.677,z,.391,.045,.461,C(pavers))
        b(6.42*sign,-2.764,2.39,1.14,.06,.63,mat('#945338',.56,.24))
        f.txt('第三教室楼',6.42*sign,-2.81,2.436,.19,iron)
    for i in [-1,0,1]:
        for k in range(5):
            b(3.28*i+(k-2)*.747,-2.831,2.4,.061,.093,3.45,rail)
        b(3.28*i,-2.815,3.186,3.05,.081,.066,rail)
        b(3.28*i,-2.838,.798,3.05,.076,.16,rail)
    for z in range(5):
        b(0,-4.414+.38*z,.122+z*.13,14.96,.113,.033,stoneA)
    b(0,-2.979,.685,9.96,.46,.059,mat('#782a25'))
    for x in (-6.5,6.5):
        f.line(x,-3.94,4.133,x,-3.94,4.193,.207,rail)
    # Planted beds flanking the canopy.
    for sign in [-1,1]:
        b(13.3*sign,-2.43,1.04,8.6,2.48,.334,granite)
        b(13.3*sign,-2.43,1.246,8.65,2.53,.12,edge)
        for j in range(7):
            x,y,z=f.p((9.37+j*1.26)*sign,-2.34,1.24)
            bush(x,y,1.87,U(.53,.95),z)
    # Textured dark anodised casements cast fine shadow lines.
    for j in range(9):
        x=(j-4)*3.66
        for i in range(3):
            if i==0 and 1<j<7:continue
            z=2.372+4.07*i
            for k in (-1,1):
                b(x+k*.50,-.057,z,.073,.081,2.53,reveal)
            b(x,-.029,z+1.277,3.077,.167,.096,iron)
            b(x,-.037,z-1.29,3.077,.244,.051,rail)
            if (i+j)%3==0:
                b(x,-.029,z+.96,2.91,.022,.379,glass('#655f5b',.166))
    # Upper-level windows on the curved lecture block have light metal spandrels.
    for j in range(36):
        if j%6==0: continue
        a=radians(124)+(j+.5)*H/36
        f=Wall(146+28.32*cos(a),45+28.32*sin(a),a+H)
        for i in range(3):
            z=5.96+3.763*i
            if j%6 in (2,3,4,5):
                f.b(0,-.235,z-.961,1.159,.069,1.32,mat('#98a7b2',.48,.3,.22))
            f.b(0,-.263,z+1.481,1.199,.126,.085,alum)
            f.b(.602,-.219,z,.076,.108,3.61,iron)
    # Thin vertical mullions at the atrium, parapet cap and entrance stairs.
    f=Wall(133,84,pi)
    for x in (-11.8,-7.8,-4.0,-.3):
        f.b(x,-.021,18.55,.019,.025,36.9,red_dark)
    f.b(-6.6,0,37.27,13.24,.23,.066,rust_dark)
    f.b(-2.33,-.073,5.56,1.7,.066,1.13,terra)
    f.txt('B区',-2.31,-.161,5.59,1.12,mat('#deded9',.35,.45))
    for i in range(4):
        z=2.99+3.65*i
        atrium=Wall(148,76,-H)
        for j in range(15):atrium.b(j*1.242+2.35,-.35,z,.079,.075,2.63,alum)
        atrium.b(11,-.285,z-.46,18.66,.16,.089,alum)
    for i in range(14):
        box((137.86-.32*i,74,2.528-.17*i),(.173,7.65,.041),stoneA)
    for y in [70.58,74,77.42]:
        cyl((138.04,y,3.61),(133.76,y,1.277),.041,rail)
        for j in range(5):
            cyl((138-j*1.03,y,2.56-.561*j),(138-j*1.03,y,3.56-.561*j),.036,rail)
    # Intersection markings, granite curbs, and cycle parking.
    for i in range(10):box((112.32,102.90+i*.831,.003),(3.73,.391,.005),white)
    for i in range(5):ball((116.32,102.76+i*2.014,.287),(.294,.294,.294),granite,32)
    for i in range(86):
        box((109.43+i,102.33,.038),(.99,.18,.17),C(pavers))
        box((106.88+i,111.09,.058),(.989,.17,.167),C(pavers))
    for j in range(18):box((108.87,84.61+j,.033),(.156,.99,.16),C(pavers))
    box((115.63,97.32,.147),(12.13,4.83,.125),grass())
    for i in range(10):bush(110.22+i*1.19,95.95,1.51,U(.47,.84),.21)
    for i in range(4):bush(110.66+2.82*i,98.15,1.35,.98,.21)
    for x in (112.,119.12):parking_sign(x,82,-2.22)
    parking_sign(137.63,93.13,-2.22)
    for i in range(3):
        y=76.52+4.26*i
        for s in [-1,1]:
            box((114.72,y+1.08*s,.125),(10.41,.079,.004),white)
            box((114.72+5.211*s,y,.125),(.082,2.151,.004),white)
    row(139.2,92.09,12,H)
    row(144.81,89.71,14,H)
    row(137.21,80.36,8,H,.021)
    for i in range(6):
        x=142.53+i*4.93
        bush(x,97.88,1.76,.65,.12)
        f=Wall(x,97.4,0)
        f.b(0,0,.27,3.26,1.86,.263,edge)
    for i in range(8):
        x,y=U(127.2,132.13),U(81.25,86)
        bush(x,y,1.89,U(.58,1.17),.07)
    # Bushes and low conifers overlap the road's vanishing points.
    for j in range(13):
        tree(204+U(0,8),65+j*3.9,U(12.56,22.73),C(['plane','green','pine']))
        bush(193+U(0,9),75+j*2.6,5.58,U(2.9,5))
        bush(10+U(1,8),60+j*5,4.33,U(2.69,4.16))
        bush(21+U(1,8),89+j*4,4.33,U(2.69,4.16))
    for i in range(20):
        bush(64+4.26*i,118+U(-1,1),5.55,U(1.96,3.42))
    # Metal caps, downpipes and joint lines along the tower and its return.
    f=Wall(133,84,pi)
    for j in range(12):
        x=-1.17*j
        f.b(x,-.026,18.5,.019,.023,36.96,red_dark)
    for j in range(48):
        f.b(-6.6,-.035,.754*j+.324,13.2,.024,.022,red_dark)
    for z in [5.42,9.12,12.81,16.51,20.16]:
        f.b(-34.62,-2.681,z+1.982,51.24,.034,.03,rail)
        for j in range(9):
            for x in [-13.48-j*5.61,-12.13-j*5.61,-10.77-j*5.61]:
                f.b(x,-2.83,z-.818,1.12,.161,.045,rail)
    # Roof louvres below the blade, a landing return and a few routed risers.
    # Framed glazing behind the north-facing entry landing.
    for j in range(5):
        x=-8.81+j*.86
        f.b(x,-1.04,3.86,.844,.085,3.34,glass('#445261',.115))
        f.b(x-.423,-1.13,3.86,.063,.127,3.43,alum)
        f.b(x,-1.14,5.01,.858,.08,.063,alum)
        f.b(x,-1.14,3.32,.862,.047,.088,mat('#69415f'))
    f.b(-7.06,-.72,1.052,3.64,1.49,2.087,terra)
    f.b(-8.54,-1.49,2.085,3.86,2.32,.129,granite)
    f.b(-8.54,-1.44,5.73,4.23,3.14,.161,edge)
    for x in (-9.29,-4.89):
        f.b(x,-.55,3.86,.25,1.18,3.71,terra)
    for i in range(13):
        f.b(-9.61+.282*i,-2.77,2.107-.15*i,.091,4.51,.055,stoneA)
    for x in [-15.24,-25.04,-43.13]:
        f.line(x,-2.79,4.19,x,-2.79,23.47,.032,alum)
    for j in range(17):
        f.b(-34.57,-2.71,4.25+j*1.174,51.4,.044,.026,edge)
    f=Wall(148,76,-H)
    for j in range(5):
        f.b(11,-.43,1.45+j*3.56,18.94,.41,.21,terra)
    # Narrow, lightly planted garden to the right of the western entrance.
    tree(43.65,6.11,12.65,'pine')
    tree(38.5,8.91,11.83,'pine')
    tree(40.3,6.87,13.28,'green')
    for y in (14.26,52.47):
        for i in range(12):bush(30.47+U(-.69,1.05),y+i*.37,1.24,U(.55,1.34),.93)

def road_finish():
    # Fine accumulated leaf drifts at the kerb, irregular repairs and tree grates.
    flecks=['#bf7131','#eebc36','#ecbe39','#894326','#af6434','#bc8030','#f8c249']
    for i in range(1040):
        x=5.706-U(0,1)**2*1.94
        y=U(-12,53)
        a=U(0,tau);w=U(.024,.055);L=U(.038,.082)
        col=C(flecks)
        u=Vector((cos(a),sin(a),0));v=Vector((-sin(a),cos(a),0))
        p=Vector((x,y,U(.006,.014)))
        tip=p+u*L+Vector((0,0,.013))
        basep=p-u*L
        face([basep,p-v*w-u*(.24*L),p-v*w*.57+u*L*.71,tip],col)
        face([tip,p+v*w*.73+u*L*.38+Vector((0,0,.019)),p+v*w-u*(.53*L),basep],col)
    for i in range(43):
        x,y=U(-4.3,5.46),U(-12,59)
        for j in range(rng.randrange(2,8)):
            X,Y=x+U(.04,.22),y+U(-.11,.10)
            beam((x,y,.0015),(X,Y,.0017),U(.003,.016),.0015,seam)
            x,y=X,Y
    for i in range(18):
        y=-14.62+i*4.3
        for side in [-1,1]:
            if -7.25<y<7.55:continue
            for k in range(3):
                x=side*(6.253+k*.575)
                box((x,y,.121),(.012,3.75,.007),joint)
    # Set the roadside grate flush with the surrounding pavers.
    for y in (9.83,23.54,59.14):drain(5.52,y)
    for y in [5.61,11.54,24.71,27.58,43.51,58.32]:
        for x in (8.1,11.46):
            box((x,y,.1165),(.73,.34,.007),seam)
            for k in range(11):
                box((x+(k-5)*.06,y,.122),(.029,.316,.009),rail)

def build():
    global reveal,pane,iron,edge,alum,rail,buff,stoneA,joint,rust,rust_dark,brass,granite,redbrick
    global pavers,terra,red_dark,blue_metal,red,soil,white,seam,rock
    rng.seed(1549)
    sun((-.561,-.826,.677))
    reveal=mat('#342e2d',.54,.24)
    pane=[glass(c) for c in ['#35454e','#415668','#293746','#36404a','#3f4854']]
    iron=mat('#302e30',.46,.49)
    edge=mat('#878988',.56,.24)
    alum=mat('#d5d6d2',.34,.53)
    rail=mat('#727a7b',.42,.54)
    buff=mat('#d0c4b2',.77,.018,.25)
    stoneA=mat('#d2c7b6',.73,.032,.18)
    joint=mat('#786b62')
    rust=mat('#985344',.69,.18,.33)
    rust_dark=mat('#74382c',.52,.17)
    brass=mat('#504434',.39,.7)
    granite=stone('#aaa398')
    redbrick=brick('#8c473a')
    pavers=[stone(c) for c in ['#bdb3a0','#b2a998','#b6ab99','#aea596']]
    terra=mat('#b8614b',.76,.011,.12)
    red_dark=mat('#72372b')
    blue_metal=mat('#c5d2de',.50,.34,.12)
    red=mat('#ad4140',.58,0,.39)
    soil=stone('#655549')
    white=stone('#e5e0cd')
    seam=mat('#44403d',.8,0,.43)
    rock=[stone(c) for c in ['#7d7972','#696462','#8d8785','#57504c']]
    bpy.context.scene.view_settings.exposure=-.14
    third_entrance()
    north_wing()
    forecourt()
    six_b()
    six_c()
    avenue()
    lane()
    horizon()
    hedgerow()
    details()
    road_finish()

def smooth(x):
    x=max(0,min(x,1))
    return x*x*(3-2*x)

def camera(t):
    phase=t*tau*.83
    z=1.602+.012*sin(phase*2)+.004*sin(phase*5)+.015*sin(t*1.84)
    roll=.0057*sin(phase)+.0031*sin(2.05*t)
    if t<CUT:
        u=smooth((t-1.57)/6.21)
        x=3.18+.74*(1-u)+.26*sin(.74*t)+.037*sin(phase)
        y=-13.46+t*6.04-.068*t*t
        yaw=radians(3.25+75.53*u+.34*sin(t*1.87))
        el=radians(1.2+7.37*u+.21*sin(phase))
        lens=23.3+.42*u
        roll-=.012*sin(u*pi)
    else:
        dt=t-CUT
        x=84.92+5.48*dt-.081*dt*dt
        y=105.58+2.84*smooth(dt/4.96)+.23*sin(.91*dt)+.048*sin(phase)
        u=smooth(dt/5.63)
        yaw=radians(102.61+35.24*u+.26*sin(t*1.66))
        el=radians(11.23+11.22*u+.15*sin(phase))
        lens=19.5-1.51*u
        roll+=.009*sin(u*pi)
    # A small off-axis shift preserves the vertical edges of the tall tower.
    shift = .024*u if t<CUT else .077*u
    bpy.context.scene.camera.data.shift_y=shift
    el-=atan(shift*36/lens)
    look((x,y,z),(x+sin(yaw)*10,y+cos(yaw)*10,z+10*tan(el)),lens,roll)
