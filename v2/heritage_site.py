"""Pedestrian and cycle routes around the Old Gate and the Great Lawn."""
from studio import *
from heritage_detail import cap,lathe,speckle,limestone,carving
from qingju import parked
from surfaces import ground,glazing,glow
from grove import prototype
from heritage_road import painted,notice,cycle_sign

@lru_cache(None)
def paved(c1,c2,w,h,joint,offset):
    ma,nt,bs=base('Coursed paving '+c1,c1,.78,0)
    tex=join(nt,node(nt,'TexCoord'),node(nt,'TexBrick',Scale=1,Brick_Width=w,Row_Height=h,
        Mortar_Size=joint,Mortar_Smooth=.37),'Object')
    tex.offset=offset;tex.offset_frequency=2
    tex.inputs[1].default_value=rgb(c1);tex.inputs[2].default_value=rgb(c2)
    tex.inputs[3].default_value=rgb(c1,.51)
    from surfaces import photo,vec,tint
    grime=photo(nt,'concrete_floor_02',vec(nt,None,.24))
    a=tint(nt,tex,ramp(nt,grime,(.34,.33,.31,1),(1.26,1.21,1.20,1),.01,.27),.65)
    b=tint(nt,a,ramp(nt,noise_tex(nt,.49,6),(.73,.72,.68,1),(1.17,1.14,1.08,1),.26,.71))
    join(nt,b,bs)
    bump(nt,bs,noise_tex(nt,117,3),.33,.003)
    n=join(nt,tex,node(nt,'Bump',Strength=.51,Distance=.003),1,'Height');n.invert=True
    join(nt,bs.inputs['Normal'].links[0].from_node,n,0,'Normal');join(nt,n,bs,0,'Normal')
    return ma

@lru_cache(None)
def markings(colour='#e5e1d5'):
    ma,nt,bs=base('Weathered traffic paint '+colour,colour,.84,0)
    a=ramp(nt,noise_tex(nt,54.,4),'#74706a',colour,.28,.42)
    b=ramp(nt,noise_tex(nt,1.28,5),(.45,.42,.37,1),(1.08,1.04,.99,1),.234,.48)
    from surfaces import tint
    join(nt,tint(nt,a,b),bs);bump(nt,bs,noise_tex(nt,77,3),.34,.003)
    return ma

def line(p,q,z,w,m):
    a,b=p;c,d=q
    box(((a+c)/2,(b+d)/2,z),(hypot(a-c,b-d),w,.002),m,atan2(d-b,c-a))

def wall(a,b,h=.41,d=.335,z0=0,n=1):
    x,y=a;u,v=b
    L=hypot(u-x,v-y)
    num=max(1,round(L/1.42))
    m=stone('#aaa698')
    edge=speckle('#b8aca4')
    lintel(a,b,z0-.095,z0+h-.046,d,m)
    for j in range(num):
        t=(j+.5)/num;xx=x+(u-x)*t;yy=y+(v-y)*t
        box((xx,yy,z0+h-.037),(L/num-.006,d+.048,.079),edge,atan2(v-y,u-x))
    for i in range(1,n+1):
        z=z0+(h-.09)*i/(n+1)
        lintel(a,b,z,z+.008,d+.003,'#675d57')

def run(x,y,z,w,n,rise,going,az=0):
    stone=speckle('#b7ac9f')
    seam=mat('#73665c',.78,0,.3)
    u,v=cos(az),sin(az)
    for i in range(n):
        t=(i+.5)*going;h=z+(i+1)*rise
        a=x-t*v;b=y+t*u
        box((a,b,(h-.095)/2),(w,going+.009,h+.095),stone,az)
        box((a+v*(going/2+.003),b-u*(going/2+.003),h-.014),(w+.008,.024,.023),stone,az)
        for j in (-1,0,1):
            k=(j+.365*(i%2))*w/4
            box((a+k*u,b+k*v,h+.001),(.004,going,.002),seam,az)

def natural_bank(x,y):
    return .34+(3.62*exp(-((x-23)/10.)**2-((y-60)/26.)**2)
               +1.23*exp(-((x-38)/9.8)**2-((y-46)/19.)**2))*(1.-exp(-max(0,x-5.9)/3.))

def across(x):
    # Cross-path, several metres south of the First Teaching Building doors.
    return 49.167+.047*(x-5.61)

def passage_z(x):
    return .018+min(1,max(0,(x-5.59)/21.91))*.723

def mound(x,y):
    natural=natural_bank(x,y)
    margin=abs(y-across(x))
    edge=max(0,min(1,(margin-1.031)/1.146))
    return natural*edge+(passage_z(x)-.157)*(1.-edge)

def bank():
    """Piecewise upland east of the gate approach, bounded by low retaining walls."""
    turf=grass()
    x0,x1,y0,y1=5.71,47,22.7,109.
    nx,ny=84,193
    pts=[]
    for j in range(ny):
        y=y0+(y1-y0)*j/(ny-1)
        # The north end follows the rounded kerb out to the crossing.
        start=13.08-sqrt(max(0.,7.4**2-max(0.,y-101.6)**2))
        for i in range(nx):
            x=start+(x1-start)*i/(nx-1);z=mound(x,y)
            z+=.045*sin(x*2.3)*sin(y*.54)+.028*sin(x*.7+y*1.25)
            z-=.126*min(1,max(0,(y-101.6)/7.4))*max(0,1-min(x-start,109.-y)/2.812)
            pts.append((x,y,z))
    mesh(pts,[(q,q+1,q+1+nx,q+nx) for q in range(nx*(ny-1)) if (q+1)%nx],turf)
    for ids in [list(range(nx)),list(range(nx*(ny-1),nx*ny)),list(range(0,nx*ny,nx)),list(range(nx-1,nx*ny,nx))]:
        for i,j in zip(ids[:-1],ids[1:]):
            a,b=pts[i],pts[j]
            quad(a,b,(b[0],b[1],-.12),(a[0],a[1],-.12),turf)

def lamp(x,y,z=0,az=0,h=4.95):
    m=mat('#263431',.55,.37,.35)
    lathe(x,y,[(z,.176),(z+.055,.176),(z+.075,.127),(z+.45,.108),(z+.57,.078),
          (z+.65,.078),(z+.71,.049),(z+h-.015,.036),(z+h,.05)],m,16)
    u,v=cos(az),sin(az)
    path=[(x+u*t,y+v*t,z+h+zz) for t,zz in [(0,-.11),(.088,.005),(.197,.075),(.307,.084),(.418,.068),(.512,.002),(.578,-.105),(.58,-.214)]]
    carving(path,.032,m,9)
    a,b=x+u*.58,y+v*.58
    lathe(a,b,[(z+h-.275,.127),(z+h-.238,.088),(z+h-.206,.042)],m,18)
    ball((a,b,z+h-.429),(.19,.19,.208),glow('#efdec4',.13),20)

def street():
    tarmac=painted('tarmac');paint=markings();yellow=markings('#d2ba72')
    rock=stone('#a69e93')
    block(-177,176,-18.43,-5.94,-.22,.0,tarmac)
    for y in [-17.25,-7.4]:
        for a,b in [(-135,-13.6),(13.6,138)]:line((a,y),(b,y),.003,.117,paint)
    for x in [-10.4,10.4]:
        for i in range(14):
            y=-5.95-i*.91
            box((x,y,.007),(3.35,.42,.003),paint)
        if x<0:continue
    for i in range(-19,20):
        if abs(i)<3:continue
        line((i*5.7,-12.17),(i*5.7+3.26,-12.17),.003,.16,yellow)
    # Old stream and the narrow bridge south of the gate.
    block(-160,160,-90,-34,-.36,.18,grass())
    block(-135,135,-34,-23.,-2.1,-1.21,glass('#495a4b',.23))
    block(-140,140,-23.4,-18.43,-1.93,.10,grass())
    block(-9,9,-38,-18.37,-.55,.018,ground('road'))
    block(-6,6,-72,-37,-.08,.224,ground('road'))
    for s in (-1,1):
        wall((s*8.9,-34),(s*8.9,-21.),.51,.4)
        for i in range(6):
            x=s*8.9;y=-34.+i*2.6
            cap(x,y,.41,.45,.44,.78,.046,rock)
            if i!=5:
                box((x,y+1.30,.88),(.192,2.6,.14),rock)
                box((x,y+1.30,.566),(.321,2.6,.092),rock)
        for j in range(10):
            x=s*(10.6+j*7.63)
            tree(x,-20.36,15.43+sin(j*1.743)*2.2,'ginkgo',.1)
            tree(x+s*1.36,-37.22,13.7+sin(j*.88),'willow',.18)
            tree(s*(15.7+7.23*j),-4.91,16.6+cos(j*1.43),'locust',0.)
            if j%3==0:lamp(x,-18.7,.09,pi/2,5.67)
            bush(x,-22.03,2.9,.74,.1)
        for j in range(9):
            tree(s*(6.88+.55*sin(j*1.69)),-39.-5.91*j,14.+2.66*sin(j*2.58),'poplar',.18)
        for j in range(8):
            x=s*(12.+4.06*j)
            block(x,x+s*4.2,-24.1,-22.72,-1.85,-.013,stone('#a69e8d'))
            cap(x,-23.15,-.017,.36,.38,.975,.031,rock)
            wall((x,-23.15),(x+s*4.06,-23.15),.62,.29)
            box((x+s*2.03,-23.15,.79),(4.09,.17,.12),rock)
        for y in range(3):
            tree(s*35,-42.-y*3.45,17.+y*.76,'pine',0.)
    finish('Qinghua Road, bridge and banks')

def pavement():
    """A shared apron and an asymmetric junction, with bicycle bypasses."""
    paint=markings();paving=ground('road')
    block(-15.,15.,-6.05,23.58,-.18,.003,painted('road'))
    block(-7.48,7.48,-3.1,2.25,-.069,.015,ground('aggregate'))
    block(-5.65,5.65,23.48,111.26,-.16,.001,asphalt())
    block(-17.2,-5.45,46.35,57.5,-.12,.006,paving)
    block(-45.,-15.,-5.91,21.,-.075,.001,paving)
    block(14.95,37.,-5.91,22.74,-.083,.001,paving)
    block(21.6,25.,22.65,28.5,-.23,.43,paving)
    # Worn herringbone stripes and directional arrows in the 2025 walk.
    for s in (-1,1):
        x=s*8.67
        y=7.02
        line((x,y-1.56*s),(x,y+.93*s),.008,.17,paint)
        face([(x-.44,y+.78*s,.01),(x+.44,y+.78*s,.01),(x,y+1.83*s,.01)],paint)
    line((0,23.58),(0,26.4),.007,.124,paint)
    for y in (28.3,31.2,34.1):line((0,y),(0,y+1.7),.009,.104,paint)
    for x in (-11.84,-5.83,5.83,11.84):
        line((x,2.97),(x,20.15),.006,.025,'#605e55')
    for y in (-4.8,3,14.52):
        line((-12.53,y),(12.38,y),.0043,.021,'#6b6960')
    # Separated pavement and grassy ledges below the first teaching building.
    block(-16.,-12.97,22.24,82.53,-.066,.017,paving)
    for y0,y1 in [(22.68,46.34),(57.57,83.3)]:
        block(-12.57,-5.67,y0,y1,-.087,.36,grass())
        block(-16,-12.52,y0,y1,-.098,.027,paving)
        for x in (-12.57,-5.54):wall((x,y0),(x,y1),.424,.331,n=2)
        for y in (y0,y1):wall((-12.57,y),(-5.56,y),.416,.319,n=2)
    block(-52,-5.64,83.31,101.6,-.13,.316,grass())
    for j in range(12):
        a=j*pi/24;b=(j+1)*pi/24
        p=(-13.057+7.4*cos(a),101.6+7.4*sin(a),.316-.122*j/12)
        q=(-13.057+7.4*cos(b),101.6+7.4*sin(b),.316-.122*(j+1)/12)
        quad((-52.,p[1],p[2]),p,q,(-52.,q[1],q[2]),grass())
    for x in [-52.,47.]:
        wall((copysign(12.94,x),109.),(x,109.),.23,.289)
    wall((-5.54,83.3),(-5.54,101.6),.42,.332,n=2)
    wall((5.54,22.8),(5.54,47.96),.42,.332,n=2)
    wall((5.54,50.36),(5.54,101.6),.42,.332,n=2)
    wall((10.41,22.75),(21.71,22.75),.42,.32,n=2)
    wall((25.1,22.75),(46.7,22.75),.42,.32,n=2)
    bank()
    for s in (-1,1):
        x=s*7.09
        lathe(x,23.0,[(.0,1.61),(.157,1.61),(.164,1.58),(.177,1.61),(.316,1.61),
              (.336,1.58),(.345,1.66),(.451,1.66),(.466,1.63),(.466,1.32),(.395,1.32)],speckle('#aea59c'),64)
        cyl((x,23,.381),(x,23,.41),1.326,ground('soil'),48)
        tree(x,23,18.6 if s<0 else 18.1,'locust',.397)
        for i in range(14):
            a=i*tau/14
            line((x+1.324*cos(a),23+1.324*sin(a)),(x+1.638*cos(a),23+1.638*sin(a)),.467,.009,'#685b52')
        # Rounded curb returns where the northbound road meets the lawn's south path.
        last=None
        for j in range(13):
            t=j*pi/24
            p=(s*(12.94-7.4*cos(t)),101.6+7.4*sin(t))
            if last:
                h=.42-.19*j/12
                wall(last,p,h,.29)
                quad((*last,.004),(*p,.004),(s*5.52,p[1],.004),(s*5.52,last[1],.004),asphalt())
            last=p
    # The virtual tour of the east entrance looks straight through to a
    # second opening on the other side of the road. Retain a paved passage
    # in the mound, with low parapets that return at the street.
    walk=ground('road');m=stone('#a69987')
    for i in range(32):
        x0=5.301+i*1.313;x1=x0+1.313
        y0=across(x0);y1=across(x1)
        z0=passage_z(x0);z1=passage_z(x1)
        quad((x0,y0-1.107,z0),(x1,y1-1.107,z1),(x1,y1+1.107,z1),(x0,y0+1.107,z0),walk)
        for s in (-1,1):
            a,b=y0+1.197*s,y1+1.197*s
            lintel((x0,a),(x1,b),z0-.183,z1+.303,.227,m)
            beam((x0,a,z0+.325),(x1,b,z1+.325),.258,.071,speckle('#b4aca1'))
    # Paired steps at the central entrance and an inclined walk to the right.
    run(-13.517,52,.028,5.657,3,.171,.397,pi/2)
    block(-15.52,-14.705,48.81,55.23,0,.541,speckle())
    ramp_pts=[(-14.89,55.2,.541),(-13.59,55.2,.541),(-13.59,62.71,.031),(-14.89,62.71,.031)]
    face(ramp_pts,stone('#baac9a'))
    for x in [-13.59,-14.89]:
        quad((x,55.2,.541),(x,62.71,.031),(x,62.71,.024),(x,55.2,.024),stone('#aba599'))
        for j in range(7):
            y=55.2+7.5*j/6;z=.541-.51*j/6
            cyl((x,y,z),(x,y,z+.827),.021,'#615f5c',8)
        for z in [.433,.818]:cyl((x,55.2,.541+z),(x,62.71,.031+z),.023,'#77757a',8)
    for s in (-1,1):
        cap(-14.111,52+s*3.398,.019,1.826,1.008,.605,.027,speckle('#8e7d69'))
        a=(-12.918,52+s*5.227)
        line((-12.84,52+s*4.811),(-6.497,52+s*4.811),.011,.062,paint)
        line((-12.84,52+s*3.109),(-6.497,52+s*3.109),.011,.062,paint)
        for x in (-12.85,-6.56):line((x,52+s*3.109),(x,52+s*4.811),.01,.074,paint)
    for x in (-9.87,-10.72):
        for y in (47.35,56.6):line((x-.41,y),(x+.4,y),.011,.047,paint)
    finish('Inside the gate · split apron, curbs and paths')

def markers(x,y):
    colour=markings('#f2ba2b')
    lathe(x,y,[(.015,.218),(.058,.215),(.074,.16),(.55,.067),(.595,.062)],'#292928',14)
    for j in range(3):
        z=.119+j*.153;r=.164-(z-.074)*.19
        cyl((x,y,z),(x,y,z+.081),r,colour,14,r-.014)

def furniture():
    random.seed(342)
    # Set back the parked rows from both cycle lines.
    for s in (-1,1):
        for i in range(11 if s>0 else 9):
            if s<0 and i in (3,5,6,8):continue
            x=s*(4.88+i*.725);y=20.22+random.uniform(-.29,.27)
            a=pi/2+s*.3+random.uniform(-.18,.21)
            if i%3==1:parked(x,y,a,.006,i%2==1,-.096)
            else:bike(x,y,a,.008)
        for j in range(2):
            x=s*(7.07+2.03*j)
            y=99.67+j*2.15
            bike(x,y,.8,mound(x,y) if x>0 else .316)
        for i in range(7):
            x=-6.5-.812*i;y=52+s*4.08+random.uniform(-.19,.21)
            a=s*pi/2+random.uniform(-.34,.34)
            if i%2:parked(x,y,a,.009,random.random()>.47,-.091)
            elif i!=4:bike(x,y,a,.009)
        markers(-4.73,52+s*4.72)
        # Campus notices and bins at the shoulders of the opening.
        x=s*12.86
        notice(s)
        for j in range(2):
            xx=x-.235+j*.466
            cap(xx,21.22,.004,.43,.425,.81,.023,mat('#53635f',.57,.2,.53))
            box((xx,21.,.64),(.34,.035,.146),'#211f20')
            box((xx,20.98,.447),(.154,.007,.095),'#6c8b9f' if j else '#788759')
        for k in range(6):
            x=s*(12.71+random.uniform(-.21,.33));y=-1.+k*1.45
            if k in (1,3,4):bike(x,y,.35*s,.009)
        for y in (35.1,66.2,96.3):lamp(s*5.88,y,.39,pi if s>0 else 0)
    for i in range(18):
        for y in (25.996+i*1.078,62.91+i*1.033):
            if i%4==1:parked(-13.729,y,.193*sin(y),.031,i%2,-.076)
            elif i%5:bike(-13.729,y,.199*sin(y),.031)
    cycle_sign(-12.36,55.553)
    for y in (26.73,36.54,44.08,62.9,76.2):bike(-4.84,y,pi*.423,.005)
    finish('Old Gate · parked cycles and notices')

def vegetation():
    rnd=random.Random(887)
    for s in (-1,1):
        for j in range(10):
            y=31.+7.73*j+rnd.uniform(-.95,.95)
            if s<0 and 45<y<59:continue
            if s>0 and 46.45<y<51.72:y=52.73
            x=s*(6.66+.52*sin(j*4.1))+(1.75 if s>0 and 5<=j<=9 else 0.)
            if s>0 and j==8:x=9.83
            h=13.55+rnd.uniform(-2.,3.5)
            if s>0 and j==9:
                # The southern crossing has a last, lower crown before the bend.
                h=10.68;y-=1.26
            kind=rnd.choice(['locust','locust','green'])
            tree(x,y,h,kind,mound(x,y) if s>0 else .35)
        for i in range(7):
            xx=s*(13.78+i%2*1.18);y=-2.45+i*2.18
            h=15.6+rnd.uniform(-2.,3.4)
            if i in (1,4):continue
            tree(xx,y,h*(.91+.08*(i%2)),'cypress',.008 if abs(xx)<15 else -.05)
        for i in range(14):
            x=s*(17.+rnd.random()*28);y=84.+rnd.random()*22
            tree(x,y,rnd.uniform(8,17),rnd.choice(['locust','gold','pine','green','maple']),mound(x,y) if s>0 else .30)
        for x in range(8):
            y=(20.39 if s<0 else 22.72)+rnd.uniform(-.377,.413)
            h=rnd.uniform(10.,18.)
            if s<0 and x<=1:continue
            tree(s*(19.3+3.6*x),y,h,'pine' if x%3==0 else 'cypress',.06)
    # The pair of steps and the junction can be seen between the mature
    # conifer trunks from the road. Keep the west approach clear underneath.
    tree(-19.671,20.318,17.31,'pine',.06)
    for x,y,h,k in [(-11.9,26.87,15.55,'pine'),(-10.35,32.7,16.08,'pine'),
                    (-10.76,44.1,18.3,'pine'),(-10.1,59.62,15.8,'pine'),(-9,77.1,12,'locust')]:
        tree(x,y,h,k,.34)
    for i in range(31):
        x,y=rnd.uniform(10.8,45.),rnd.uniform(25,86)
        if abs(y-across(x))<2.329:y+=4.525
        tree(x,y,rnd.uniform(9,17),rnd.choice(['locust','green','cypress','pine','pine','gold']),mound(x,y))
    for i in range(18):
        x,y=rnd.uniform(12.31,42.6),rnd.uniform(28,96.)
        if abs(y-across(x))<2.75:y+=5.525
        bush(x,y,rnd.uniform(1.2,3.5),rnd.uniform(.48,1.28),mound(x,y))
    for i in range(22):
        tree(rnd.uniform(-66,-31),rnd.uniform(7,109),rnd.uniform(10,17),rnd.choice(['pine','locust','green']),-.065)
    for s in [-1,1]:
        litter(10.6*s,7.25,3.35,24.62,138,.011)
        litter(4.94*s,61.42,.65,70.25,312,.009)
        litter(7.1*s,31.36,2.2,18,90,.405)
    litter(0,10,15,13,131,.01)
    litter(0,-.26,12.43,5,75,.023)
    finish('Gate · fallen leaves')

def site():
    block(-184,186,-23.28,407,-1,-.062,grass())
    street()
    pavement()
    furniture()
    vegetation()
