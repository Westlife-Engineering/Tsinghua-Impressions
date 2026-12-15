"""Seed-grown instanced assets. No texture atlases or camera-facing cards."""
from studio import *
from studio import V,F,I,M
def prototype(func):
    @lru_cache(None)
    def create(*args):
        from contextlib import ExitStack
        import studio
        state=random.getstate()
        random.seed('|'.join(map(str,args)))
        prev=studio.V,studio.F,studio.I,studio.M
        studio.V,studio.F,studio.I,studio.M=[],[],[],{}
        func(*args)
        data=finish(func.__name__+' '+str(args[0]),False)
        studio.V,studio.F,studio.I,studio.M=prev
        random.setstate(state)
        return data
    return create
@lru_cache(None)
def foliage(col):
    ma,nt,bs=base('Leaves '+col,col,.71,0)
    bs.inputs["Emission Color"].default_value=rgb(col);bs.inputs["Emission Strength"].default_value=.22
    tr=node(nt,'BsdfTranslucent',Color=rgb(col,1.23))
    mix=node(nt,'MixShader');mix.inputs[0].default_value=.28
    join(nt,bs,mix,0,1);join(nt,tr,mix,0,2);join(nt,mix,nt.nodes.get('Material Output'))
    return ma
palettes={'gold':'#ffcd24 #c8950b #f5aa12 #ffe667 #c5b738','amber':'#f39022 #cc5315 #df7517 #f8ae32 #b9310d',
  'green':'#74852d #415c27 #52671d #a1a22c #818931','plane':'#c49b36 #ebae43 #9b982b #d28124 #aca139',
  'pine':'#263e31 #334927 #476439 #4a6141 #243d24','bush':'#63752b #475821 #82983c #718633 #384824'}
rng=random.uniform
def offset(r,v):
    return Vector((rng(-r,r),rng(-r,r),rng(-v,v)))
def tuft(c,r,h,palette,N,size):
    x,y,z=c;k=random.choice(palette)
    for j in range(N):
        u=rng(0,tau);w=rng(.38,1.13)*size;L=rng(.85,1.36)*size
        s=cos(u);t=sin(u);a=rng(-r,r);b=rng(-r,r)
        px=x+a;py=y+b;pz=z+rng(-h,h)-.46*(a*a+b*b)/r
        dx=w*s;dy=w*t;ex=-L*t;ey=L*s;dz=rng(-.6,.6)*w;ez=rng(-1.,1.)*L
        # asymmetric, pointed blade, lifted midrib
        face([(px-ex,py-ey,pz-ez),(px-.76*dx-.29*ex,py-.76*dy-.29*ey,pz-.76*dz-.29*ez),
              (px-.67*dx+.42*ex,py-.67*dy+.42*ey,pz-.67*dz+.42*ez),
              (px+1.23*ex,py+1.23*ey,pz+1.23*ez+.016),
              (px+.75*dx+.33*ex,py+.75*dy+.33*ey,pz+.75*dz+.33*ez),
              (px+.7*dx-.55*ex,py+.7*dy-.55*ey,pz+.7*dz-.55*ez)],k if j%4 else random.choice(palette))
@lru_cache(None)
def bark():
    ma,nt,bs=base('Ridged bark','#534338',.89,0)
    a=join(nt,node(nt,'TexCoord'),node(nt,'VectorMath'),'Object');a.operation='MULTIPLY'
    a.inputs[1].default_value=(10,10,1.5)
    p=join(nt,a,node(nt,'TexNoise',Scale=1.4,Detail=5))
    join(nt,ramp(nt,p,'#211b1a','#8a795f',.31,.71),bs);bump(nt,bs,p,.84,.044)
    return ma
@prototype
def sapling(kind,var):
    pal=[foliage(x) for x in palettes[kind].split()]
    if kind=='bush':
        for j in range(110):
            u=rng(0,tau);r=sqrt(random.random())
            tuft((r*cos(u)*.88,r*sin(u)*.88,rng(.19,1)-r*r*.13),.18,.16,pal,23,.061)
        return
    pine=kind=='pine';gink=kind=='gold'
    R=.149 if gink else (.184 if pine else .236)
    trunk=Vector((0,0,-.1));axis=offset(.32,0);wood=bark()
    start=1.7 if pine else rng(2.6,3.45)
    cyl(trunk,(0,0,.46),R*1.54,wood,12,R*1.04)
    trunk=Vector((0,0,.46))
    for i in range(15):
        z=start+(11.7-start)*i/14
        p=axis*(z/6)+Vector((0,0,z))+offset(.08,0)
        cyl(trunk,p,R*(1.04-i/15),wood,10,R*(.97-i/15));trunk=p
        for j in range(4 if pine else (3 if i<9 else 2)):
            a=2.4*i+j*tau/(4 if pine else 3)+rng(-.4,.4)
            reach=(2.8 if pine else 3.1 if gink else 4.9)*rng(.65,1.11)
            reach*=1-.89*(i/15)**(1.2 if pine else 2.4)
            lift=min(12.65-z,rng(.12,.93) if pine else rng(2.,4.85) if gink else rng(1.3,4.4))
            d=Vector((cos(a),sin(a),0));l=Vector((-sin(a),cos(a),0))
            last=p;thick=min(.115,max(.04,R*(1-i/15)))*rng(.45,.87)
            for q in range(1,5):
                t=q*.25
                v=p+d*(reach*t)+Vector((0,0,lift*t**1.3))+offset(.18,.21)
                cyl(last,v,thick*(1.25-t),wood,6,thick*(1.03-t));last=v
                if q==1 and not pine:continue
                for k in (-1,1):
                    end=v+l*k*rng(.24,1.12)+d*rng(.12,.84)+Vector((0,0,rng(-.27,.38) if pine else rng(.16,1.04)))
                    cyl(v,end,.023,wood,5,.006)
                    for j2 in range(6 if not pine else 4):
                        origin=v.lerp(end,rng(.41,1.))
                        tip=origin+offset(.52,.23 if pine else .54)
                        if j2%2==0:cyl(origin,tip,.009,wood,4,.002)
                        tuft(tip,.33 if not pine else .37,.22 if not pine else .13,pal,27,.087 if not pine else .104)
def tree(x,y,h=12,kind='gold',z=0):
    if kind not in palettes:kind='plane'
    s=h/12.9;r=s*rng(.85,1.13)
    place(sapling(kind,random.randrange(2)),(x,y,z),rng(0,tau),(r,r,s))
def bush(x,y,w=2,h=1,z=0):
    place(sapling('bush',random.randrange(2)),(x,y,z),rng(0,tau),(w/2,w/2,h))
def litter(x,y,sx,sy,count,z=.012):
    for i in range(count):
        a=rng(0,tau);r=rng(.019,.067);u=r*cos(a);v=r*sin(a)
        X=x+rng(-.5,.5)*sx;Y=y+rng(-.5,.5)*sy;Z=z+rng(0,.009)
        face([(X-u,Y-v,Z+.006),(X+v*.71,Y-u*.71,Z),(X+u,Y+v,Z+.014),(X-v*.71,Y+u*.71,Z)],random.choice(['#b26c18','#d58c21','#ffd433','#a76d34','#faba23','#a53b13']))
@prototype
def bicycle(index):
    black='#262326';chrome=mat('#adb0af',.26,.82);color=mat(['#fdbb16','#76bbbc','#2d4756','#d44517','#496061','#f5c338','#398fac','#392d38','#97c5ca','#ecdbb0'][index],.28,.37)
    def tube(p,q,r=.018,m=color):cyl(p,q,r,m,8)
    for x in (-.54,.54):
        for r,t,m in ((.319,.023,black),(.291,.011,chrome)):
            prev=(x+r,0,.343)
            for i in range(1,37):
                a=tau*i/36;p=(x+r*cos(a),0,.343+r*sin(a))
                tube(prev,p,t,m);prev=p
                if i%2==0 and r<.31:tube((x,.024*(-1)**(i//2),.343),p,.002,chrome)
        tube((x,-.065,.343),(x,.065,.343),.033,chrome)
    A=(-.54,0,.343);B=(-.08,0,.29);C=(-.22,0,.79);D=(.36,0,.77);E=(.54,0,.343)
    for p,q in [(A,B),(A,C),(B,C),(B,D),(D,E),(D,(.35,0,1.01))]:tube(p,q,.024)
    tube((-.145,0,.53) if index%3 else C,D,.019)
    tube(C,(-.24,0,.91),.017,chrome);ball((-.24,0,.91),(.14,.082,.042),black)
    tube((.35,-.28,1.01),(.35,.28,1.01),.016,chrome)
    for s in (-1,1):
        tube((.35,s*.28,1.01),(.235,s*.28,1.03),.023,black)
        tube((-.08,s*.072,.29),(-.08+s*.136,s*.072,.31),.013,chrome)
        box((-.08+s*.136,s*.108,.31),(.077,.11,.032),black)
    tube(B,(-.08,-.08,.29),.084,black)
    tube((-.25,0,.32),(-.36,-.18,0),.011,black)
    if index%4:
        box((.55,0,.765),(.26,.352,.019),black)
        for i in range(5):
            z=.77+i*.055
            for s in (-1,1):
                box((.55+.135*s,0,z),(.008,.36,.009),black);box((.55,.18*s,z),(.28,.008,.009),black)
        for i in range(8):
            for s in (-1,1):
                box((.55+.135*s,(i-3.5)*.05,.88),(.006,.006,.23),black);box((.55+(i-3.5)*.038,.18*s,.88),(.006,.006,.23),black)
def bike(x,y,rz=0,z=0):
    o=place(bicycle(random.randrange(10)),(x,y,z),rz)
    o.rotation_euler.x=rng(-.128,-.07)
