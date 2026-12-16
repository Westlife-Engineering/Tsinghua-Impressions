"""Detail of the library. All plans share the two datums in botta.py."""
from studio import *
from surfaces import granite,sett,glazing,glow

CX,CY=56.6,102.2
G=4.35
BASE=G+3.24
COURSE=.270
TOP=BASE+56*COURSE
R=26.5
BAYS=72
PITCH=tau/BAYS
WALL='#bb9581'
BACK='#5e4940'
EDGE='#363437'
BRONZE='#262732'

def rad(z):
    return 21.98+(R-21.98)*(z-BASE)/(TOP-BASE)
def polar(a,r,z):
    return (CX+sin(a)*r,CY-cos(a)*r,z)
def panel(a,b,r,s,z,t,m):
    quad(polar(a,r,z),polar(b,r,z),polar(b,s,t),polar(a,s,t),m)
def disk(r,R,z,t,m,n=144):
    for i in range(n):
        a=i*tau/n;b=(i+1)*tau/n
        panel(a,b,r,R,z,t,m)
def curb(r,z0,z1,m,n=144):
    disk(r,r,z0,z1,m,n)
def detail(a,b,r,s,z,w,m):
    beam(polar(a,r,z),polar(b,s,z),w,w,m)

@lru_cache(None)
def tilebook():
    cols=['#c69f8c','#bb9583','#c09d89','#c4a08b','#ba9481','#bf9a84','#bf9a88','#c19b84','#b7907d']
    return [granite(c,.26,.73) for c in cols]
def apron():
    # Individual courses have a break at each reveal. The projected slot widens by level.
    rand=random.Random(801)
    shades=tilebook()
    grout=mat(BACK)
    def edge(a,b,zlo,zhi):
        for q,l in ((a,b),):
            z=zlo+.0054;t=zhi-.0054
            u=q+.0047/rad(z);v=l-.0047/rad(z)
            if u>=v:return
            M=rand.choice(shades)
            # Four 45° chamfers down to the mortar plane.
            p=[polar(u,rad(z),z),polar(v,rad(z),z),polar(v,rad(t),t),polar(u,rad(t),t)]
            q=[polar(a,rad(zlo)-.006,zlo),polar(b,rad(zlo)-.006,zlo),polar(b,rad(zhi)-.006,zhi),polar(a,rad(zhi)-.006,zhi)]
            mesh(p+q,[(0,1,2,3),(4,5,1,0),(5,6,2,1),(6,7,3,2),(7,4,0,3)],M)
    for j in range(BAYS):
        a=(j-.5)*PITCH;b=a+PITCH
        if 28<=j<=44:continue
        for i in range(56):
            bottom=BASE+i*COURSE;top=bottom+COURSE
            level=i//16
            if i%16>=4 and level<3:
                f=(.282,.232,.181)[level]
                ranges=[(a,a+f*PITCH),(b-f*PITCH,b)]
            else:ranges=[(a,b)]
            for e,l in ranges:
                s=e
                for k in ([.25,.75,1] if i%2 else [.5,1]):
                    t=min(l,a+k*PITCH)
                    if t>s+.0001:
                        edge(s,t,bottom,top);s=t
        panel(a,b,rad(BASE)-.028,rad(BASE)-.028,BASE-.061,BASE,EDGE)
        panel(a,b,rad(BASE),19,BASE,BASE,'#343537')
        panel(a,b,R-.013,R+.022,TOP-.021,TOP+.066,'#594e43')
    finish('Rotunda | pink stippled stone, 56 courses')

def reveals():
    glasswork=glazing('#617583',.21,.39,.041,.0034)
    metal=mat('#2d3033',.29,.5)
    lining=sett('#a88673',.9,COURSE,.5,'xy',.004,.08,0,BASE)
    lintelmat=granite('#846c62')
    rand=random.Random(2333)
    for j in range(BAYS):
        if 28<=j<=44:continue
        a=(j-.5)*PITCH;b=a+PITCH
        for level,f in enumerate((.282,.232,.181)):
            z=BASE+(4+16*level)*COURSE;t=z+12*COURSE
            lo=rad(z);hi=rad(t);r=lo-.84
            A=a+f*PITCH;B=b-f*PITCH
            c=polar(A,r,z);d=polar(B,r,z)
            for q in (A,B):
                quad(polar(q,lo,z),polar(q,hi,t),polar(q,r,t),polar(q,r,z),lining)
                beam(polar(q,r,z),polar(q,r,t),.071,.092,metal)
            panel(A,B,lo,r,z,z,lintelmat)
            panel(A,B,hi,r,t,t,lintelmat)
            panel(A,B,r,r,z,t,glasswork)
            # Shelf, centre sash, concealed roller blind, lintel and recessed light.
            for e in (z+.035,z+.82,z+2.35,t-.048):
                detail(A,B,r+.034,r+.034,e,.066,metal)
            s=rand.uniform(0,1)
            rise=rand.choice([.22,.27,.37,1.46,2.32,2.83]) if s>.37 else .27
            panel(A,B,r-.142,r-.142,t-rise,t-.028,rand.choice(('#9a958a','#827f79','#d0cfc7','#706e6b')))
            detail(A,B,r-.139,r-.139,t-rise,.036,'#5d605c')
            panel(A,B,r-.31,r-.31,z+.1,z+.76,'#918881')
            if rand.random()<.38:
                u=(A+B)*.5
                cyl(polar(u,r-.71,t-.15),polar(u,r-.71,t-.18),.083,glow('#fff4da',2.7),12)
        for z in (BASE+1.5*COURSE,BASE+17.4*COURSE,BASE+33.3*COURSE,TOP-3*COURSE):
            panel(a,b,rad(z)-1.32,rad(z)-1.32,z-.37,z+.27,'#6e605b')
    finish('Rotunda | window jambs and recessed blinds')

def reading_room():
    floor=granite('#716e69',.15,.39)
    col=granite('#605d58')
    rim=mat('#464247',.33,.55)
    window=glazing('#687c7c',.207,.54,.025,.002)
    dark=mat('#272729',.35,.52)
    # Black threshold with stainless steel drain at the arc.
    disk(17.2,22.1,G+.024,G+.024,floor)
    curb(22.1,G-.1,G+.024,rim)
    disk(22.1,22.16,G+.012,G+.012,rim)
    for j in range(24):
        a=j*tau/24
        if j not in range(10,15) and j not in (16,17):
            cyl(polar(a,21.02,G-.06),polar(a,21.02,BASE+.01),.384,col,36)
            cyl(polar(a,21.02,G+.014),polar(a,21.02,G+.135),.397,rim,36)
        cyl(polar(a,15.95,G),polar(a,15.95,TOP-.2),.308,col,24)
        if j not in range(8,17):cyl(polar(a+.10,20.01,BASE-.078),polar(a+.10,20.01,BASE),.108,glow('#fff1dc',.75),12)
    for i in range(96):
        if 36<=i<66:continue
        a=i*tau/96;b=(i+1)*tau/96;r=19.15
        panel(a,b,r,r,G+.024,BASE+.016,window)
        for z in (G+.09,G+2.26,G+3.11):
            detail(a,b,r+.014,r+.014,z,.072,dark)
        panel(a,b,r+.021,r+.021,G+1.205,G+1.315,'#6e265d')
        beam(polar(a,r,G),polar(a,r,BASE),.069,.071,dark)
        if i%4:
            panel(a,b,r-.133,r-.133,G+.52,BASE-.09,('#929385','#909089','#878983')[i%3])
            detail(a,b,r-.126,r-.126,G+.53,.043,'#60625f')
    for z in (G,BASE+.35,BASE+4.72,BASE+9.08,TOP-.86):
        disk(10.1,rad(z)-.9 if z>BASE else 18.5,z,z,floor)
        if z>BASE:
            disk(10.1,rad(z)-.9,z-.235,z-.235,'#aaa395')
            curb(10.1,z-.235,z,'#805b3e')
            for a in range(180):
                u=a*tau/180
                beam(polar(u,10.15,z-.2),polar(u,10.02,z+.98),.067,.13,'#ad8050')
    for a in range(24):
        q=a*tau/24
        box(polar(q,13.32,G+1.05),(.53,3.6,2.1),'#372e26',q)
        for level in range(5):
            z=G+level*.372+.20
            for s in (-1,1):
                x,y,h=polar(q,13.32,z)
                box((x+s*.27*cos(q),y+s*.27*sin(q),h),(.027,3.48,.28),'#86775b',q)
    finish('Arcade | columns, vision strip and radial stacks')

def roof():
    coping=granite('#bda99a',.19)
    metal=mat('#6b757e',.37,.67)
    z=TOP-.29
    for r,s,m in [(9.15,11.4,coping),(11.4,15.4,grass()),(15.4,17.,coping),(17.,25.25,grass()),(25.25,26.45,coping)]:
        disk(r,s,z,z,m)
    curb(R-.37,z-.1,TOP+.013,coping)
    disk(R-.37,R+.04,TOP+.035,TOP+.035,coping)
    for i in range(4):
        a=tau*i/4
        box(polar(a,17.7,z+.046),(1.45,16.28,.087),coping,a)
    for i in range(32):
        a=i*tau/32;b=(i+1)*tau/32
        panel(a,b,9.18,.21,z+.16,z+1.68,glass('#384d5b',.052))
        beam(polar(a,9.18,z+.18),polar(a,.21,z+1.69),.084,.095,metal)
        for r in (3.28,6.38,8.99):
            detail(a,b,r,r,z+1.706-1.52*r/9.18,.069,metal)
    cyl((CX,CY,z+1.5),(CX,CY,z+1.79),.32,metal,24)
    curb(9.18,z-.63,z+.16,metal)
    finish('Roof garden | circular paths and steel skylight')

def curtain(a,b,z,t,n,entry=-1,light=False):
    ax,ay=a;bx,by=b
    length=hypot(bx-ax,by-ay);u=(bx-ax)/length;v=(by-ay)/length
    m=mat('#252426',.33,.66);chrome=mat('#d6ccac',.266,.632)
    glasswork=glazing('#6b7874',.24,.46 if light else .25,.038,.008)
    def pt(i,h,d=0):
        return ax+(bx-ax)*i/n+v*d,ay+(by-ay)*i/n-u*d,h
    def span(i,j,h,d,r,w,ma):
        beam(pt(i,h,d),pt(j,h,d),w,r,ma)
    for i in range(n+1):
        beam(pt(i,z),pt(i,t),.062,.107,m)
        if i==n:break
        door=(entry,entry+1)
        quad(pt(i,z),pt(i+1,z),pt(i+1,t),pt(i,t),glasswork)
        if entry>=0 and i in door:
            q=i+(.88 if i==entry else .12)
            for k in (.92,1.53):cyl(pt(q,z+k,.04),pt(q,z+k,.15),.021,chrome,10)
            cyl(pt(q,z+.85,.15),pt(q,z+1.64,.15),.024,chrome,12)
        elif light:
            d=-1.18-(i%4)*.15
            quad(pt(i,z,d),pt(i+1,z,d),pt(i+1,t-.4,d),pt(i,t-.4,d),'#49473f' if i%5 else '#817360')
    for h in (z+.08,z+2.23,t-.04):
        span(0,n,h,.018,.077,.081,m)
    if t>z+4.1:
        for h in (z+3.2,z+3.96,t-1.17):
            span(0,n,h,.005,.073,.076,m)
        span(0,n,z+3.57,-.09,.72,.052,'#34333a')
    span(0,n,z+1.19,.059,.104,.012,'#671e56')
    for i in range(n):
        if i%2==0 and z<5.:
            for k in range(7):
                span(i+.39+.034*k,i+.411+.034*k,z+1.19,.066,.027,.003,'#ab8eaa')

def wing():
    skin=sett(WALL,1.05,COURSE,.5,'x',.005,.085,29.5,BASE)
    short=sett(WALL,1.07,COURSE,.5,'y',.005,.087,113.7,BASE)
    diagonal=sett('#af8b78',1.46,COURSE,.5,'xy',.005,.11,0,BASE)
    glasswork=glass('#304046',.073)
    head=mat('#242429',.35,.64)
    W=29.50;E=129.15;N=137.85;S=113.53
    # A hollow notch, a slit and a dark return below the western overhang.
    for y,Y in ((S+.784,124.82),(125.36,N)):
        block(W,W+.66,y,Y,BASE,TOP,short)
    block(W,W+.66,117.25,124.82,.05,BASE,short)
    block(W,W+.66,125.36,134.8,.05,BASE,short)
    block(W,W+.66,124.82,125.36,.05,G+.78,short)
    block(W+.21,W+.39,124.80,125.38,G+.78,TOP-.14,glasswork)
    for i in range(8):
        block(W+.16,W+.24,124.83,125.35,G+.81+i*2.1,G+.873+i*2.1,head)
    block(W+.65,W+4.26,117.25,134.80,.05,BASE,short)
    block(E-.54,E,S,N,BASE,TOP,short)
    block(E-1.35,E,116,134.61,.12,BASE,short)
    for side in (-1,1):
        x=W if side<0 else E
        block(min(x,x-side*.79),max(x,x-side*.79),134.8,N,BASE-.04,BASE,head)
    def bays(x,n,y,sign):
        # Solid piers between alternating T openings. A pair of narrow lights in each suspended stone pier.
        pitch=11.53
        for j in range(n):
            a=x+j*pitch
            def solid(p,q,z,t,ma=skin,d=2.51):
                block(a+p,a+q,y,y-sign*d,z,t,ma)
            solid(0,11.53,TOP-1.74,TOP)
            solid(8.32,11.53,BASE,TOP-1.74)
            solid(0,8.32,BASE,BASE+1.91)
            for p,q in ((0,2.39),(2.84,3.38),(3.83,6.11)):
                solid(p,q,BASE+1.91,TOP-4.27)
            solid(2.39,3.83,BASE+1.91,BASE+3.65)
            solid(2.39,3.83,TOP-5.82,TOP-4.27)
            for k in range(8):
                x0=a+k*1.05
                block(x0,x0+1.053,y-sign*2.48,y-sign*2.57,BASE,TOP-.52,glasswork)
                block(x0-.024,x0+.024,y-sign*2.42,y-sign*2.49,BASE,TOP-.52,head)
            for h in (BASE+.26,BASE+4.62,BASE+8.89,TOP-3.81):
                block(a,a+8.32,y-sign*2.416,y-sign*2.52,h,h+.11,head)
        block(x+n*pitch-.002,x+n*pitch+.61,y,y-sign*2.49,BASE,TOP,skin)
    bays(32.14,8,N,1)
    block(W+.65,32.14,N-2.51,N,BASE,TOP,skin)
    block(124.985,E-.53,N-2.51,N,BASE,TOP,skin)
    bays(81.80,4,S,-1)
    block(128.51,E-.539,S,S+2.51,BASE,TOP,skin)
    # West and east walls of the glazed neck. The two dark round vents repeat up the diagonal cheek.
    for s in [-1,1]:
        a=(CX+s*27.09,S);b=(CX+s*19.15,121.42)
        if s<0:
            slab([(W,S),(W+.663,S+.663),(W+.663,S+.785),(W,S+.785)],BASE,TOP,short)
            slab([(W+.661,S+.661),b,(b[0]-.23,b[1]+.23),(W+.661,S+1.119)],BASE,TOP,diagonal)
        else:lintel(a,b,BASE+.012,TOP,.305,diagonal)
        for j in range(3):
            for m in (.28,.403):
                x=a[0]+(b[0]-a[0])*m;y=S+(121.42-S)*m
                h=G+6.1+4.31*j
                cyl((x,y,h),(x-s*.168,y-.168,h),.235,head,24)
        if s<0:
            slab([(W,S),(W+7.95,121.42),(W+7.95,124.61),(W,124.61)],BASE-.058,BASE,'#353437')
            slab([(W,117.25),(34.26,117.25),(38.06,121.42),(38.06,125.32),(W+.23,125.32)],G-.171,BASE-.017,skin)
            block(W+.008,34.17,117.195,117.25,G+.02,BASE,skin)
        else:
            lintel(a,b,G-.02,BASE,.36,diagonal)
            block(79.35,81.83,S,S+2.55,BASE,TOP,skin)
        # Close the residual strip where the taper meets the chamfered wing.
        for z,t in [(BASE,TOP)]:
            for f in range(9):
                h=z+(t-z)*f/9;H=z+(t-z)*(f+1)/9
                j=27.501*PITCH*s
                quad((b[0],b[1],h),polar(j,rad(h)-.12,h),polar(j,rad(H)-.12,H),(b[0],b[1],H),glasswork)
    curtain((127.88,134.8),(W+.66,134.8),.14,BASE,67,57)
    curtain((82.0,116.12),(127.88,116.12),G+.023,BASE,32,25,True)
    block(82.0,E,114.39,134.79,.13,G-.02,short)
    block(83.79,E-1.33,113.59,116.36,BASE-.09,BASE,head)
    block(30.12,E-.52,122.12,N-.3,TOP-.34,TOP-.049,granite('#918681'))
    block(83.53,E-.69,S+.45,122.28,TOP-.4,TOP-.08,granite('#918681'))
    for j in range(11):
        x=35+j*7.83
        block(x,x+2.1,130.2,131.33,TOP-.08,TOP+.64,'#8a8983')
        for k in range(6):
            block(x-.01,x+2.11,130.14,130.28,TOP+.09*k,TOP+.09*k+.033,'#515254')
    finish('Stacks | T bays, service court, cleft and roof plant')

def front_door():
    m=mat('#333438',.32,.5)
    # A high narrow slot of daylight where the inclined cylinder retreats from the pointed end of the north wing.
    curtain((34.17,117.13),(42.12,117.13),G+.02,G+7.47,6,2)
    frame=mat('#353434',.31,.65)
    work=glazing('#a0a298',.174,.68,.034,.005)
    for j in range(5):
        z=G+7.47+j*1.914
        for k in range(6):
            x=34.17+k*1.325
            quad((x,117.13,z),(x+1.325,117.13,z),(x+1.325,117.13,z+1.914),(x,117.13,z+1.914),work)
            block(x-.031,x+.031,117.039,117.203,z,z+1.914,frame)
        block(34.17,42.12,117.035,117.194,z,z+.082,frame)
    # Daylit interior reveals and light-coloured ceiling seen through the high window.
    for i in range(4):
        z=BASE+4.19*i
        block(35.61,44.07,120.47,125,z-.214,z+.038,'#d4cbac')
        block(36.96,37.25,118.78,119.06,z,z+4.26,'#99846d')
        block(35.61,44.09,123.96,124.24,z+.02,z+4.22,'#d8c6a3')
    curtain((42.12,117.12),(42.12,110.36),G+.02,BASE,7,3)
    curtain((42.12,110.36),(37.85,110.36),G+.02,BASE,4,1)
    curtain((37.85,110.36),(37.85,105.56),G+.02,BASE,4,1)
    # The return wall under the fascia stops short of the curve. Two
    # glass leaves close the interval to the round reading room.
    curtain((37.85,105.56),(36.95,105.65),G+.019,BASE,1,-1)
    curtain((36.95,105.65),(37.45,102.20),G+.019,BASE,4,1)
    for j in [0,1]:
        z=G+1.122
        x,y=37.09+.18*j,104.516-1.198*j
        box((x-.12,y,z),(.046,.172,.211),mat('#b39445',.36,.51),.144)
    for y in [102.3,103.23,104.16,105.09]:
        cyl((36.09,y,BASE-.087),(36.09,y,BASE-.022),.061,glow('#f8e7cb',3.),14)
    block(39.92,40.25,101.55,105.6,G+.061,G+2.811,'#ccbda2')
    block(39.86,39.93,101.6,105.4,G+.07,G+.24,'#373431')
    for i in range(9):
        box((39.81,101.93+i*.403,G+.917),(.071,.035,1.31),'#865c37')

    slab([(28.9,110.54),(34.69,104.12),(40.21,102.77),(44.68,117.19),(29.36,117.2)],G-.029,G+.021,granite('#515152',.22,.29))
    # Purple fascia follows both faces of the entry. A freestanding directory and a clear queueing apron.
    violet=mat('#501b43',.392,.113,.27)
    block(36.86,41.91,110.61,110.85,G+2.412,G+3.14,violet)
    block(36.63,36.89,105.69,110.85,G+2.412,G+3.14,violet)
    for side,mid,rz in [(1,(36.62,108.28,G+2.781),-pi/2)]:
        sign('人 文 社 科 图 书 馆',mid,1.173,glow('#fbeeed',.88),rz,.016)
    block(35.3,35.77,109.63,110.311,G+.03,G+.08,m)
    block(35.54,35.611,109.85,110.026,G+.073,G+.89,m)
    box((35.56,109.95,G+1.131),(.049,.712,.652),'#b8ae9d')
    from directory import panel
    from acad_parts import Bay
    w=Bay((35.535,110.306),(35.535,109.594))
    panel(w,.356,-.001,G+1.078,.651,.466,0)
    sign('人文社科图书馆',(35.531,109.95,G+1.378),.199,violet,-pi/2,.001)
    # Side of the vestibule behind the purple fascia. The approach turns left at the mat.
    block(36.79,37.11,105.71,110.18,G+.023,G+2.438,granite('#cdbda9'))
    for i in range(6):
        y=105.723+i*.743
        block(36.771,36.792,y,y+.737,G+.121,G+2.419,granite('#e1d7c6'))
    block(36.756,36.802,105.72,110.18,G+.022,G+.109,m)
    block(36.92,37.056,105.84,110.32,G+3.14,G+3.42,m)
    block(35.1,36.841,102.648,105.991,G+.026,G+.042,mat('#226353',.88))
    for i in range(107):
        block(35.122,36.811,102.657+.031*i,102.672+.031*i,G+.041,G+.044,'#386c5b')
    for i in range(3):
        y=106.64+i*1.15
        box((36.752,y,G+1.58),(.029,.534,.718),m)
        w=Bay((36.736,y+.25),(36.736,y-.25))
        panel(w,.25,-.003,G+1.583,.481,.655,1+int(i==1)*2)
    for i in range(2):
        cyl((36.331+i*.202,110.025,G+.022),(36.331+i*.202,110.025,G+.556),.078,'#983932',14)
        box((36.341+i*.202,110.025,G+.592),(.121,.042,.046),m)

    # Small brass dedication plaque facing the high forecourt.
    plaque=mat('#b99555',.35,.68)
    block(31.84,32.89,117.157,117.196,G+1.23,G+1.94,plaque)
    label('清 華 大 學',(32.37,117.143,G+1.723),.166,mat('#ede7d3',.29,.62),depth=.015)
    sign('凯风人文社科图书馆',(32.37,117.148,G+1.417),.288,'#45331f',depth=.009)
    # Western column, the corner inside the foyer, and a low stone-lined circulation desk.
    x=36.94;y=110.61
    cyl((x,y,G+.01),(x,y,BASE),.347,granite('#797878'),44)
    cyl((x,y,G+.01),(x,y,G+.154),.353,mat('#332d2c',.39,.42),44)
    block(33.18,37.52,118.97,119.71,G,G+.93,'#8f7965')
    block(33.04,37.66,118.93,119.78,G+.91,G+1.,'#a49988')
    block(35.06,35.56,119.11,119.43,G+1.,G+1.38,'#353534')
    block(40.17,40.55,110.38,110.69,G+.02,G+2.416,granite('#947d72'))
    for i in range(31):
        k=i%6
        box((34.+k*.66,120.22+i//6*.196,G+1.38),(.505,.072,1.79),'#5a4835' if i%3 else '#806854')
    for i in range(10):
        x=38.61+(i%5)*1.127
        y=112.61+(i//5)*2.33
        cyl((x,y,BASE-.038),(x,y,BASE),.069,glow('#ffeddc',2.4),16)
        if i<6:cyl((x,118.92,BASE-.118),(x,118.92,BASE-.011),.075,glow('#ffe7cc',3.2),16)
    slab([(38.68,111.13),(40.4,108.51),(43.,108.16),(43.,117.21),(40.32,117.21)],BASE-.025,BASE+.034,'#3a3938')
    block(39.83,46.1,117.23,125.27,BASE+.01,BASE+.26,'#b3a690')
    # Light stone reception counter, cabinet doors, desk-top screen, warm downlights.
    block(34.13,37.69,118.44,119.04,G+.031,G+.932,granite('#cdc7b4'))
    block(34.039,37.74,118.389,119.14,G+.921,G+1.02,'#ddd9cf')
    for k in range(5):
        x=34.18+k*.689
        block(x,x+.665,118.411,118.438,G+.19,G+.86,'#d4ccbf')
        block(x+.522,x+.604,118.403,118.414,G+.77,G+.794,m)
    block(36.044,36.13,118.74,118.88,G+1.,G+1.244,m)
    block(35.834,36.37,118.812,118.86,G+1.158,G+1.475,'#56585b')
    for p,watts,size,target in [
             ((38.583,104.16,BASE-.24),91,2.4,(38.5,103.05,5.52)),
             ((35.51,104.8,BASE-.25),78,2.6,(37.,103.9,4.78)),
             ((38.54,114.11,BASE-.41),211,3.3,(41.9,114.02,5.3)),
             ((40.41,114.1,BASE-.54),173,3.,(35.41,114.02,4.76)),
             ((37.13,119.87,BASE-.32),174,3.7,(36.6,117.5,5.4)),
             ((40.5,114.61,BASE-.21),64,3.7,(40.,114.7,4.35)),
             ((37.5,118.88,13.01),173,3.0,(38,119.,10.)),
             ((41.12,122.54,BASE-.31),151,3.4,(39.63,120.17,4.37))]:
        l=bpy.data.lights.new('Library | warm ceiling','AREA')
        l.energy=watts;l.color=(1.,.9,.76);l.shape='DISK';l.size=size
        ob=place(l,p)
        ob.visible_glossy=False
        ob.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    finish('West entrance | brass plate and glazed vestibule')
def build():
    apron()
    reveals()
    reading_room()
    roof()
    wing()
    front_door()
