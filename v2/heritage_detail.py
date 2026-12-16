"""Masonry, handrails, chain and planting at the Second Gate."""
import studio
from studio import *
import gate as v1
from gate import arc,bead,caparch,tiers,relief,carving,curved
from grove import prototype

def lathe(x,y,profile,m,n=48,caps=True):
    verts=[(x+c*r,y+s*r,z) for z,r in profile for c,s in ring(n)]
    fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)
        for i in range(len(profile)-1) for j in range(n)]
    if caps:
        l=(len(profile)-1)*n
        fs.extend([tuple(range(n-1,-1,-1)),tuple(range(l,l+n))])
    mesh(verts,fs,m)

def cap(x,y,z,w,d,h,b,m):
    """A stone slab with a dressed bevel, including eased vertical corners."""
    verts=[]
    for zz,off in ((z,0),(z+h-b,0),(z+h,b)):
        u,v=w*.5-off,d*.5-off
        c=b*(1.7 if off==0 else 1)
        for a,bv in [(-u+c,-v),(u-c,-v),(u,-v+c),(u,v-c),(u-c,v),(-u+c,v),(-u,v-c),(-u,-v+c)]:
            verts.append((x+a,y+bv,zz))
    fs=[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(2) for j in range(8)]
    mesh(verts,fs+[tuple(reversed(range(8))),tuple(range(16,24))],m)

@lru_cache(None)
def limestone():
    ma,nt,bs=base('Gate · white stone','#e4e0d8',.75,0)
    uv=join(nt,node(nt,'TexCoord'),node(nt,'VectorMath'),'Object')
    uv.operation='MULTIPLY'
    uv.inputs[1].default_value=(8.,8.,.44)
    wet=join(nt,uv,node(nt,'TexNoise',Scale=2.84,Detail=5))
    flakes=ramp(nt,wet,'#a39e93','#e8e5df',.204,.418)
    blotch=ramp(nt,noise_tex(nt,4.12,6),'#acaca2','#faf5ef',.247,.649)
    mix=node(nt,'MixRGB');mix.inputs[0].default_value=.44
    join(nt,flakes,mix,0,1);join(nt,blotch,mix,0,2);join(nt,mix,bs)
    bump(nt,bs,noise_tex(nt,72,3),.31,.0026)
    return ma

@lru_cache(None)
def speckle(col='#ac9d8b',dark='#645e57',light='#dccfbd'):
    ma,nt,bs=base('Bush hammered granite '+col,col,.8,0)
    m=ramp(nt,noise_tex(nt,2.8,6),rgb(col,.56),rgb(col,1.25),.25,.64)
    grains=noise_tex(nt,185,3)
    n=ramp(nt,grains,dark,light,.34,.61)
    q=node(nt,'MixRGB');q.inputs[0].default_value=.52
    join(nt,m,q,0,1);join(nt,n,q,0,2);join(nt,q,bs);bump(nt,bs,grains,.55,.0032)
    return ma

def gate():
    """The reconstructed south face carries columns. The reverse has pilasters."""
    ivory,cream,granite=limestone(),stone('#d4cfc6'),speckle()
    blue=brick('#676560',.251,.078)
    brass=mat('#585549',.46,.58,.3)
    v1.ivory,v1.cream,v1.bluebrick,v1.granite,v1.brass=ivory,cream,blue,granite,brass
    # Central arch and voussoirs. Retain the first edition's drawn brush paths.
    caparch(0,4.24,1.68,2.08,6.54,1.08,ivory,72)
    for a,b,d,m in [(1.68,1.724,1.11,ivory),(1.724,1.82,1.135,cream),
                    (1.818,1.867,1.176,ivory),(1.86,1.953,1.14,cream),(1.943,1.996,1.213,ivory)]:
        arc(0,0,4.24,a,b,d,m,72)
    relief([(-.12,5.857),(.12,5.857),(.217,6.404),(-.217,6.404)],-.68,.67,cream)
    bead(0,-.69,6.195,.088,ivory)
    box((0,0,6.438),(.49,1.42,.078),ivory)
    for s in (-1,1):
        box((0,s*.684,6.22),(.079,.02,.085),ivory)
        for dx in (-.045,0,.045):box((dx,s*.689,6.037),(.015,.026,.113),ivory)
    tiers(0,0,4.13,1.13,6.46,[(.075,.046),(.015,.062),(.075,.055)],ivory)
    box((0,0,7.009),(4.34,1.19,.78),cream)
    v1.calligraphy()
    for s in (-1,1):
        x=3*s
        box((s*1.865,0,2.12),(.37,1.092,4.24),ivory)
        cap(s*1.88,0,.01,.51,1.365,.8,.028,granite)
        tiers(s*1.86,0,.368,1.1,3.937,[(.005,.049),(.065,.055),(.071,.185),(.101,.058)],cream)
        box((s*1.876,0,2.439),(.20,1.143,3.015),cream)
        box((s*1.914,0,6.003),(.071,1.19,.87),ivory)
        box((s*1.36,0,6.33),(1.15,1.16,.069),ivory)
        box((x,0,3.976),(2.022,1.25,6.952),blue)
        for j in range(12):box((x,0,1.17+.468*j),(2.098,1.343,.42),blue)
        tiers(x,0,2.1,1.39,0,[(.1,.741),(.057,.117),(.014,.093)],granite)
        tiers(x,0,2.07,1.47,6.542,[(.045,.069),(.01,.22),(.082,.085)],cream)
        for side in (-1,1):
            depth=.988 if side<0 else .327
            y=side*(.59+depth/2)
            cap(x,y,.005,1.815,depth,.666,.017,granite)
            cap(x,y,.67,1.817,depth,1.37,.017,granite)
            cap(x,y,2.04,1.85,depth+.04,.155,.017,granite)
            front=side*(.59+depth+.004)
            for d,e in ((.598,.41),(.701,.311)):
                for dx in (-d,d):
                    box((x+dx,front,1.36),(.015,.014,2*(.935-e)),stone('#806e5e'))
                for z in (.425+e,2.295-e):
                    box((x,front,z),(d*2,.014,.015),stone('#806e5e'))
            if x<0 and side>0:
                for j,text in enumerate(['一九一一年初建','一九九一年校友集资重建']):
                    label(text,(x,front+.008,.468-j*.126),.092,'#3c3631',pi,.004)
                box((x,front+.012,.184),(.327,.022,.091),mat('#553b2b',.38,.47))
                label('二校门',(x+.027,front+.025,.184),.051,'#cba77c',pi,.004)
            for dx in (-.408,.408):
                u=x+dx
                if side<0:
                    lathe(u,y,[(2.18,.352),(2.204,.373),(2.236,.38),(2.257,.361),(2.273,.327),
                           (2.32,.337),(2.35,.308),(4.546,.297),(6.183,.265),(6.206,.30),
                           (6.237,.30),(6.259,.268),(6.412,.275),(6.46,.326),(6.492,.34)],ivory,64)
                    cap(u,y,6.49,.778,.76,.142,.01,ivory)
                else:
                    cap(u,y,2.19,.723,.358,.131,.013,cream)
                    box((u,y,4.255),(.634,.324,3.945),ivory)
                    tiers(u,y,.647,.315,6.205,[(.043,.043),(.062,.212),(.11,.049),(.112,.08)],ivory)
            tiers(x,y,1.567,depth*.86,6.62,[(.053,.043),(.005,.104),(.061,.04),(.011,.101),
                  (.063,.053),(.014,.075),(.084,.061)],ivory)
            box((x,y,7.283),(1.472,depth*.83,.391),blue)
        for z,w,d,off in [(7.46,2.146,1.61,0),(7.52,1.575,2.36,-.33)]:
            tiers(x,off,w,d,z,[(0,.063),(.055,.055),(.118,.061),(.161,.066),(.195,.101),
                    (.263,.084),(.264,.113),(.329,.075)],ivory)
        box((x,0,8.728),(1.122,1.929,1.002),cream)
        tiers(x,0,1.13,1.922,8.933,[(.056,.147),(-.024,.389)],ivory)
        bead(x,-1.039,8.998,.112,ivory)
        for dx in (-.106,0,.106):
            box((x+dx,-.983,8.77),(.029,.049,.254),ivory)
            ball((x+dx,-.986,8.654-abs(dx)),(.026,.026,.05),cream)
        v1.wing(s)
        beam((s*3.961,.414,4.296),(s*4.786,.414,5.221),.197,.113,ivory)
        for dx in (-.075,0,.075):
            box((s*6.441+dx,-.829,3.597),(.024,.021,.21),ivory)
        cyl((s*6.441,.809,3.779),(s*6.441,.866,3.779),.122,ivory,24)
    tiers(0,0,8.27,1.287,7.382,[(.015,.088),(.097,.056),(.132,.173),(.17,.056),
         (.22,.094),(.26,.115),(.3,.043),(.344,.067)],ivory)
    box((0,0,8.55),(7.003,1.452,1.153),cream)
    tiers(0,0,7.171,1.48,8.763,[(.067,.186),(-.007,.156)],ivory)
    box((0,0,9.161),(2.057,1.402,.153),cream)
    box((0,0,9.261),(.84,1.304,.158),ivory)
    cyl((0,0,9.29),(0,0,13.08),.048,brass,16,.026)
    ball((0,0,13.079),(.061,.061,.072),brass)
    finish('Second Gate · limestone, blue brick and rear inscription')

def chain(x1,x2,y,z1,z2,slack,m):
    """Alternate links twist around a shallow catenary."""
    def point(t):
        return Vector((x1+t*(x2-x1),y,z1+(z2-z1)*t-4*slack*t*(1-t)))
    total=sum((point(j/26)-point((j-1)/26)).length for j in range(1,27))
    n=round(total/.089)
    for i in range(n):
        a,b=point(i/n),point((i+1)/n)
        along=(b-a).normalized()
        side=Quaternion(along,((i%2)*.5+.145)*pi)@Vector((0,1,0))
        path=[]
        for pp,theta in ((b,-pi/2),(a,pi/2)):
            for j in range(7):
                angle=theta+j*pi/6
                path.append(pp+(.023*cos(angle)+(1 if pp==a else -1)*.012)*along+.023*sin(angle)*side)
        carving(path,.0095,m,7,True)

def bollards():
    granite=speckle('#a19b8d')
    stain=mat('#855b45',.8,0,.64)
    iron=mat('#3b3431',.44,.62,.52)
    dark=mat('#211e20',.62,.44,.38)
    posts=[-10.5,-8.58,-6.56,-4.98,-3.16,-1.39,1.39,3.16,4.98,6.56,8.58,10.5]
    for i,x in enumerate(posts):
        y=2.9
        height=1.075 if abs(x)<2 else .75 if abs(x)<7 else .69
        w=.53 if height>1. else .438
        cap(x,y,.01,w+.135,w+.135,.082,.016,granite)
        levels=[(.089,w+.086),(.136,w+.069),(height-.18,w-.089),(height-.14,w-.112),(height,.038)]
        mesh([(x+dx*r*.5,y+dy*r*.5,z)for z,r in levels for dx,dy in [(-1,-1),(1,-1),(1,1),(-1,1)]],
             [(k*4+j,k*4+(j+1)%4,(k+1)*4+(j+1)%4,(k+1)*4+j)for j in range(4)for k in range(4)]
             +[(16,17,18,19)],granite)
        if abs(x)<7:
            for sign in (-1,1):
                face([(x+sign*a,y+sign*b,z) for a,b,z in [(-.013,(w+.07)*.5,.143),
                    (.019,(w+.07)*.5,.143),(.012,(w-.086)*.5,height-.187),(-.016,(w-.086)*.5,height-.187)]],stain)
            cyl((x-w*.56,y,height-.233),(x+w*.56,y,height-.233),.025,iron,10)
        if 2<=i<9:
            nx=posts[i+1]
            chain(x+.23,nx-.23,y,height-.234,.841 if abs(nx)<2 else .516,.33 if i!=5 else .358,iron)
    # Road-side portable belt barriers in the November sequence, with gaps at both flank crossings.
    for j in range(-4,5):
        x,y=j*2.48,-6.1
        lathe(x,y,[(0,.185),(.025,.19),(.042,.139),(.059,.049),(.078,.028),
                (.81,.028),(.827,.043),(.922,.043),(.937,.03)],dark,20)
        if j<4:
            for z in (.337,.862):
                for k in range(4):
                    def p(t):return (x+2.48*t,y,z-.026*sin(pi*t))
                    beam(p(k/4),p((k+1)/4),.008,.048,mat('#bc2b24',.65,0,.42))
    finish('Gate · granite posts, linked iron chain and portable belts')

@prototype
def planter(seed):
    stone=limestone()
    lathe(0,0,[(0,.49),(.05,.49),(.071,.466),(.112,.435),(.152,.44),(.21,.35),
           (.282,.315),(.322,.34),(.36,.329),(.38,.46),(.405,.476),(.554,.56),(.706,.60),
           (.75,.604),(.8,.612),(.834,.663),(.862,.655),(.895,.645),(.953,.682),(.996,.702),
           (1.02,.678),(1.02,.614),(.84,.59)],stone,72)
    for i in range(32):
        a=tau*i/32
        c,s=cos(a),sin(a)
        def relief_leaf(z,r,h,w):
            rows=7
            shape=[]
            for j in range(rows):
                u=j/(rows-1)
                for v in (-1,0,1):
                    b=a+v*w*max(.035,sin(pi*u)**.45)+.025*(u-.5)
                    rr=r+.112*u+.048*sin(pi*u)*(1.-abs(v)*.91)
                    shape.append((rr*cos(b),rr*sin(b),z+u*h))
            mesh(shape,[(i*3+k,i*3+k+1,i*3+k+4,i*3+k+3)
                 for i in range(rows-1) for k in range(2)],stone)
        relief_leaf(.415,.494,.32,.085)
        ball((.648*c,.648*s,.887),(.029,.029,.032),stone,8)
    cyl((0,0,.96),(0,0,1.),.615,'#372917',48)
    rng=random.Random(seed)
    greens=[mat(v,.71,0,.23) for v in ['#344716','#62552c','#567327','#765424']]
    petals=[mat(v,.59,0,.21) for v in ['#bc2932','#bf4737','#e45655','#c23539','#8f2731','#d76c6c']]
    def leaf(p,q,w,rise,m):
        u,v=basis(p,q);b=Vector(q)-Vector(p)
        ctr=p+b*.55
        t=ctr+v*rise
        mesh([p,ctr-u*w,t,ctr+u*w,q],[(0,1,2),(0,2,3),(1,4,2),(2,4,3)],m)
    for j in range(315):
        a=rng.random()*tau;r=rng.random()**.5*.645
        c,s=cos(a),sin(a)
        h=1.066+.268*sqrt(max(0,1-(r/.65)**2))+rng.uniform(-.06,.049)
        p=Vector((c*r*.85,s*r*.85,.985));q=Vector((r*c,r*s,h))
        cyl(p,q,.003,greens[0],4)
        for n in range(6):
            d=a+n*2.4+rng.uniform(-.45,.45)
            b=p.lerp(q,n*.122+.17)
            leaf(b,b+Vector((.076*cos(d),.076*sin(d),rng.uniform(-.046,.06))),rng.uniform(.023,.042),.015,rng.choice(greens))
        m=rng.choice(petals)
        up=Vector((c*r*1.3,s*r*1.3,1-r*.63)).normalized()
        u,v=basis(q,q+up)
        for k in range(5):
            p=a+k*tau/5
            e=u*cos(p)+v*sin(p)
            leaf(q,q+e*rng.uniform(.024,.043)+up*.011,.018,.009,m)
        if rng.random()<.52:ball(q+up*.009,(.006,.006,.006),'#ffba42',6)

    # The November 2026 press photographs show yellow-green leaves
    # cascading below a smaller, rust-red crown of flowers.
    trailing=[mat(c,.719,0,.41) for c in ('#d3ae22','#e1c245','#ac9d2d','#c4aa39','#9b922b','#a99722')]
    for j in range(82):
        a=tau*(j+rng.random())/82
        length=rng.uniform(.277,.795)
        count=rng.randint(10,19)
        def tip(v):
            b=a+.119*sin(v*3.17+j)
            r=.495+.419*sin(v*pi*.715)*length**.356
            h=1.131+.097*sin(v*pi*1.51)-length*v**1.813
            return Vector((r*cos(b),r*sin(b),h))
        p=tip(0)
        for i in range(count):
            u=(i+1)/count
            q=tip(u)
            cyl(p,q,.0033,greens[2],4)
            for s in [-1,1]:
                b=a+rng.uniform(.646,1.819)*s
                dx=rng.uniform(.081,.159)
                t=q+Vector((dx*cos(b),dx*sin(b),rng.uniform(-.016,.084)-u*.095))
                m=rng.choice(trailing)
                side=Vector((-sin(b),cos(b),rng.uniform(-.318,.318)))*dx*.358
                center=q.lerp(t,.454)
                ridge=center+Vector((0,0,.026))
                mesh([q,center-side*.77,center-side+(t-q)*.137,t,center+side,center+side*.61-(t-q)*.169,ridge],
                     [(k,(k+1)%6,6) for k in range(6)],m)
            p=q

def urns():
    for j in range(-2,3):
        place(planter(11+j%3),(j*3.22,-2.299,.017),j*.474)
