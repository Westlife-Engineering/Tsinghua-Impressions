"""Great Lawn, east and west pedestrian routes and the raised forecourt."""
from studio import *
from qingju import parked
from heritage import A,D,L,R,S,N,H
from heritage_site import line,lamp,paved
from heritage_detail import cap,lathe
from surfaces import ground,sett,granite

def clipped(a,b,z,h,w):
    if undergrowth():
        import understory
        length=hypot(b[1]-a[1],b[0]-a[0])
        az=atan2(b[1]-a[1],b[0]-a[0])
        n=ceil(length/1.756)
        for j in range(n):
            t=(j+.5)/n
            p=a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]),z
            understory._clip(p,az,length/n*1.056,w,h,'hedge',3,j%2)
    else:
        n=ceil(hypot(b[0]-a[0],b[1]-a[1])/w)
        for j in range(n):
            t=(j+.5)/n
            bush(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]),w*1.28,h,z)

def roadways():
    stone=granite('#a5998c',.38)
    paving=ground('road')
    tarmac=asphalt()
    block(-139,188,109,119.82,-.2,.006,paving)
    block(-16.23,L,S,333,-.22,.002,tarmac)
    block(R,59.68,S,333,-.22,.002,tarmac)
    block(L,R,S,N,-.18,.087,grass())
    block(L-10.85,60.6,N,272.7,-.19,.01,paved('#8a847c','#948f87',.993,.551,.005,.5))
    block(-18.66,L-10.62,N-5.75,268.86,-.12,.009,paving)
    block(-16.81,L-10.395,172.11,239.35,-.197,.094,paving)
    block(-58,-15.716,166.45,173.98,-.144,.011,paving)
    block(R+9.431,72.312,246.663,263.179,-.15,.021,paving)
    block(R+9.56,72.812,125.769,133.51,-.148,.013,paving)
    block(58.22,172.19,119.265,128.78,-.12,.009,paving)
    block(56.09,107.6,168.222,171.618,-.12,.014,paving)
    block(59.182,82.212,188.411,191.82,-.103,.017,paving)
    for x in (L,R):
        for j in range(112):
            d=(N-S)/112;cy=S+(j+.5)*d
            box((x,cy,.043),(.184,d-.007,.146),stone)
        s=1 if x==R else -1
        for j in range(8):
            y=125.53+j*16.255
            lamp(x-.319*s,y,.091,0 if s>0 else pi,4.77)
        for j in range(7):
            y=126.931+j*17.623
            a=x+.513*s
            box((a,y,.005),(.411,.624,.014),'#514941')
            for k in range(10):box((a,y+(k-4.5)*.059,.016),(.391,.022,.026),'#786e60')
    for y in (S,N):
        for i in range(-25,25):
            x=A+(i+.5)*1.104
            if y==S and abs(x-A)<2.11:continue
            box((x,y,.039),(1.098,.176,.128),stone)
    # Left and right road marks split around the level stone landing.
    for x in (A-2.23,A+2.23):
        line((x,113.818),(x,S-.31),.009,.081,'#a69a88')
    line((A-2.226,113.818),(A+2.226,113.818),.009,.081,'#b6a894')
    for s in (-1,1):
        for y in (109.62,118.5):
            line((A+2.66*s,y),(A+31.28*s,y),.009,.016,'#716a64')
        for i in range(3):
            x=A+s*(32.84+i*8.44)
            if i!=1:lamp(x,119.84,.076,pi*1.5)
    finish('Old quadrangle · paths, kerbs and paved forecourt')

def bank_height(dx,y):
    # Slope at the foot of the terrace and a gentler fall towards each side lane.
    rise=max(0,min(1,(y-(H-10.08))/2.192))
    edges=max(0,min(1,(27.23-dx)/2.79))
    return .037+.808*rise*edges

def class48(x,y):
    # The Class of 1948 left a white marble tablet on the eastern bank.
    # Its sharply inclined face is parallel to the slope, not the flagstaff.
    stone=granite('#b9aa92')
    skin=granite('#b4a58f',.569)
    az=atan2(.795,1.338)
    direction=Vector((0.,cos(az),sin(az)))
    normal=Vector((0.,-sin(az),cos(az)))
    centre=Vector((x,y+.412,.648))
    def p(u,v,g):
        return centre+Vector((u,0.,0.))+v*direction+g*normal
    def plate(u,v,w,h,g,d,m):
        beam(p(u,v-h/2,g),p(u,v+h/2,g),w,d,m)
    plate(0,0,2.013,1.517,-.171,.342,stone)
    plate(0,0,2.014,1.519,.018,.038,skin)
    rim=granite('#8b7b66',.358)
    for s in (-1,1):
        plate(s*.927,0,.009,1.361,.039,.003,rim)
        plate(0,s*.677,1.856,.009,.039,.003,rim)
    # Transcription from the alumni register. A subdued engraved tone
    # works at oblique incidence and keeps the wear of the original.
    rows=['國立清華大學','一九四八級學','生於中華民國','三十七年七月',
          '畢業修此草地','闌干敬獻母校','永為紀念']
    for i,text in enumerate(rows):
        ob=sign('\n'.join(text),p((3-i)*.232,(6-len(text))*.094,.041),
                .182,'#a38e60',0,.004)
        ob.rotation_euler.x=az
        ob.scale=(2.331,2.648,1.)
        ob.data.space_line=.398

def banks():
    stone=granite('#b0a08c')
    metal=mat('#345340',.592,.42,.174)
    path=paved('#918276','#a89887',.793,.491,.004,.5)
    for s in (-1,1):
        def x(u):return A+s*u
        us=[9.295,12,16.35,19.164,21.934,24.44,25.812,27.248]
        ys=[H-10.08,H-9.025,H-7.888,H-6.,H+2.,H+12.37,H+35.]
        for a,b in zip(us,us[1:]):
            for y,y1 in zip(ys,ys[1:]):
                verts=[(x(dx),v,bank_height(dx,v)) for dx,v in ((a,y),(b,y),(b,y1),(a,y1))]
                face(verts if s>0 else verts[::-1],grass())
        for i in range(15):
            cap(x(9.934+1.188*i),H-10.039,-.018,1.183,.143,.094,.012,stone)
        block(x(9.31),x(24.474),H-7.857,H-5.994,.001,.856,path)
        block(x(17.816),x(19.823),H-6.404,H+35.,-.117,.866,path)
        block(x(19.357),x(21.934),H-9.934,H-7.816,-.061,.85,sett('#a99a85',1.122,.317,.5,'xy',.009,.12))
        for u in (9.51,24.763):
            for j in range(7):
                y=H-7.084+j*1.492
                if u>24 and j>2:continue
                cyl((x(u),y,.632),(x(u),y,1.108),.016,metal,7)
        for a,b in ((9.43,19.33),(21.962,24.777)):
            for z in (.967,1.114):
                cyl((x(a),H-7.754,z),(x(b),H-7.754,z),.018,metal,7)
            for j in range(round((b-a)/.799)+1):
                u=a+j*(b-a)/round((b-a)/.799)
                cyl((x(u),H-7.754,.835),(x(u),H-7.754,1.133),.019,metal,7)
        # The two narrow clipped beds surround the low branches of the cedars.
        for u in (10.294,17.304):
            clipped((x(u),H-5.427),(x(u),H+1.356),.852,.71,.849)
        clipped((x(10.292),H-5.427),(x(17.292),H-5.427),.835,.682,.879)
        clipped((x(19.929),H-5.513),(x(24.086),H-5.513),.841,.64,.85)
        clipped((x(24.015),H-5.511),(x(24.017),H+1.448),.83,.68,.942)
        for i in range(4):bush(x(20.415+i%2*2.35),H-3.58+i//2*2.83,2.876,.794+i*.139,.845)
        for j in range(4):
            y=H+3.165+8.236*j
            walk_tree(x(24.318),y,14.9+2.25*sin(j*s),'willow' if s>0 and j==0 else 'locust',.845)
            if j>0:
                walk_tree(x(20.883),y+3.698,16.08+2.75*sin(j*2.72),'plane' if j==2 else 'cypress',.845)
                bush(x(21.159),y,3.549,1.038+.18*j,.845)
        # Low, inclined memorial on the eastern side.
        if s>0:
            u=16.986
            class48(x(u),H-9.514)
        # Intermittent parked bicycles. Leave both flights and the path clear.
        rnd=random.Random(441+s)
        for j in range(14):
            u=10.6+.935*j
            if s==1 and j>2:continue
            if j in (2,5,6,12):continue
            y=H-11.235+rnd.uniform(-.16,.17)
            a=pi/2+rnd.uniform(-.28,.267)
            if j in (3,9,11):bike(x(u),y,a,.014)
            else:parked(x(u),y,a,.011,j%3==0,-.085)
    finish('Auditorium · sloping banks and lawns')

@lru_cache(None)
def walk_crown(kind,variant,lod):
    # The alley is seen side-on and in silhouette against the sky. At this
    # distance the framing trees still resolve into individual blades.
    from arbour import Individual
    specimen=Individual(kind,variant,lod)
    specimen.blade*=.713 if kind=='plane' else .828
    specimen.full*=1.648 if kind=='plane' else 1.491
    specimen.count+=3
    return specimen.grow()

def walk_tree(x,y,h,kind,z):
    shot=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else ''
    if shot not in ('hall','dial') or os.getenv('TREES')!='full' or kind not in ('locust','plane','willow'):
        tree(x,y,h,kind,z)
        return
    from canopy import motion
    from timeline import TAKES
    seed=round(x*171.8)+round(y*2931.41)+round(h*95)
    rng=random.Random(seed)
    U=rng.uniform
    d=hypot(x-A-1.2,y-205.) if shot=='hall' else hypot(x-A,y-D)
    if d>118. or (shot=='dial' and (y<149. or y>226.)):
        tree(x,y,h,kind,z)
        return
    stem,outer,height,_=walk_crown(kind,seed%2 if kind!='willow' else 0,2 if d<96. else 1)
    factor=h/height
    angle=U(0,tau)
    scale=(factor*U(.906,1.122),factor*U(.88,1.07),factor)
    phase=U(0,tau);age=U(.04,.99)
    trunk=place(stem,(x,y,z),angle,scale)
    motion([trunk],(x,y),d,h,True,phase,.0197,TAKES[shot][1],0.)
    for j,pair in enumerate(outer):
        leaves=[place(me,(x,y,z),angle,scale)for me in pair if me]
        for ob in leaves:ob.color=(age,age,age,1.)
        motion(leaves,(x,y),d,h,True,phase,.0197,TAKES[shot][1],0.)

def walks():
    rng=random.Random(8169)
    U=rng.uniform
    for x in [L+.449,R-.458]:
        s=1 if x>A else -1
        for i,y in enumerate((125.19,135.33,143.72,153.51,161.86,172.54,183.21,195.24,205.7,216.29,228.62,241.13)):
            h=U(10.41,15.269)
            if i==11:h=20.791 if s>0 else 17.827
            if s==1 and i in (0,3,6):h*=.84
            k='plane' if i in (1,4,7,11) else 'willow' if (i,s)==(8,-1) else 'locust'
            walk_tree(x+U(-.19,.16),y+U(-.7,.7),h,k,.087)
        for i in range(4):
            y0=(124,147,171,208)[i]
            total=(10,9,7,12)[i]
            if s==1 and i==2:continue
            for j in range(total):
                y=y0+j*.786
                if rng.random()<.22:continue
                u=x+s*(1.509+U(-.16,.19))
                a=U(-.266,.239)+(pi if s==1 else 0.)
                if (i+j)%4==1:parked(u,y,a,.003,j%2==1,-.083)
                else:bike(u,y,a,.003)
        for j in range(8):
            if j in (1,4,5):continue
            x2=x+s*9.488
            y=135+j*12.62
            if s==1 and j>3:x2+=1.055
            walk_tree(x2,y,U(10.,16.),'locust' if j%4 else 'plane',.002)
            if s>0 and j>3:
                bush(x2+.638,y,2.376,1.13,.0)
        for i in range(6):
            if i in (0,2) and s<0:continue
            h=U(14.3,19.785)
            if s<0 and i in (0,2):h*=.737
            walk_tree(x+s*(10.927+U(-.225,.141)),272+i*9.94,h,
                 'plane' if i%2 else 'pine',.011)
    for y,h,k in [(246.62,18.2,'plane'),(254.13,13.4,'locust'),(268.17,16.8,'plane'),
                  (280.29,17.44,'willow'),(291.8,18.18,'plane'),(311.6,15.23,'locust')]:
        x=R+10.069 if y<254 or y>265 else R+11.352
        walk_tree(x,y,h,k,.017)
    finish('Along the two sides of the Great Lawn')

def close_grass():
    # The initial low, off-axis camera sees the expanse southeast of
    # the main grass patch. Keep the roots off the eastern kerb.
    if not undergrowth() or '--' not in sys.argv or sys.argv[sys.argv.index('--')+1]!='hall':
        return
    from understory import _sward,_distance
    if '--views' in sys.argv:
        # Widen the grass wedge for the reverse and long axial survey views.
        rng=random.Random(8268)
        for j in range(58):
            for i in range(24):
                p=(A+(i-11.5)*2.164,S+1.202+j*2.141,.087)
                if p[1]<D+2.26 and abs(p[0]-A)<2.56:continue
                place(_sward(4,rng.randrange(5)),p,rng.randrange(4)*pi/2,
                      (1.,1.,rng.uniform(.311,.557)))
        return
    paths=[(A+19.7,180.8,A+1.201,205.)]
    rng=random.Random(42789)
    dx=38./51;dy=45./61
    for j in range(-19,15):
        y=200.+dy*(j+.5)
        for i in range(51):
            x=A-12.+dx*(i+.5)
            d=max(14.,_distance(x,y,paths))*rng.uniform(.79,1.37)
            if x<31.-.587*(y-188.):continue
            f=.602*rng.uniform(.79,1.08)*(1.-max(0.,(d-19.)/22.))
            lod=1 if d<10.9 else 2 if d<17.8 else 3
            t=rng.randrange(4)
            place(_sward(lod,rng.randrange(5)),(x,y,.087),pi*.5*t,
                  (dx/.747,dy/.747,f))
    # Carry the texture through to the distant kerb as the lens rises.
    for j in range(5):
        for i in range(21):
            h=(.264+.19*j/4.)*rng.uniform(.7,1.14)
            place(_sward(4,rng.randrange(5)),(A+2.17*(i-10.),244.-2.12*j,.087),
                  rng.randrange(4)*pi/2,(1.,1.,h))

def lawn():
    roadways()
    banks()
    walks()
    close_grass()
