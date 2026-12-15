"""Rohm EE Hall, Tsinghua.  The origin is the centre of the curtain wall,
+X east, +Y north.  The public entrance faces southeast across the stone.
Metric estimates from the gallery and ground photos are for the film only.
"""
from studio import *

R = 13.35
FACE = 14.88
BAY = 7.35
BAYS = 6
PIER = .88
END = 1.56
LENGTH = BAYS*BAY + END - PIER/2
BASE = .98
LOBBY = 7.77
H = 3.9
TOP = LOBBY + H*7
ROOF = TOP + 2*H
PANELS = 22
STEP = pi/2 / PANELS
TILT = pi/4
SQ = sqrt(.5)
SEED = random.Random(11522)

def se(u,d,z=0):
    """u runs across the entry steps, d runs toward the street."""
    return ((u+d)*SQ,(u-d)*SQ,z)

def southeast(u,d,z,w,t,h,m):
    box(se(u,d,z),(w,t,h),m,TILT)

def polar(a,r,z):
    return (sin(a)*r,-cos(a)*r,z)

def arcbox(a,r,z,w,d,h,m):
    box(polar(a,r,z),(w,d,h),m,a)

def chord(i,r,z,d,h,m):
    arcbox((i+.5)*STEP,r*cos(STEP*.5),z,2*r*sin(STEP*.5)+.004,d,h,m)

@lru_cache(None)
def clearcoat(tint='#94aeb9', amount=.19, rough=.04, wave=.009):
    # A plane of coated glazing. Transmission without thick refraction keeps
    # rails and the white front columns visible through the outer sheet.
    m,nt,bs = base('Low-E '+tint,tint,.12,0)
    nt.nodes.remove(bs)
    t=node(nt,'BsdfTransparent',Color=rgb(tint))
    g=node(nt,'BsdfAnisotropic',Roughness=rough,Color=rgb('#e8f6ff'))
    bump(nt,g,noise_tex(nt,.51,1.8),.54,wave)
    f=node(nt,'Fresnel',IOR=1.63)
    mix=node(nt,'Math'); mix.operation='MULTIPLY_ADD'
    mix.inputs[1].default_value=.78
    mix.inputs[2].default_value=amount-.041
    join(nt,f,mix)
    sh=node(nt,'MixShader');join(nt,mix,sh);join(nt,t,sh,0,1);join(nt,g,sh,0,2)
    join(nt,sh,nt.nodes.get('Material Output'))
    return m

@lru_cache(None)
def veneer(vertical=False, shade='#b1523d'):
    # Narrow aligned brick slips, with upright soldier courses at each lintel.
    m,nt,bs = base('Red ceramic slips '+shade,shade,.76,0)
    v=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    uv=node(nt,'CombineXYZ')
    a=node(nt,'Math'); a.operation='ADD'
    join(nt,v,a,0,0);join(nt,v,a,1,1)
    join(nt,a,uv,0,int(vertical));join(nt,v,uv,2,int(not vertical))
    tex=node(nt,'TexBrick',Scale=1,Brick_Width=.302,Row_Height=.066,Mortar_Size=.003,Mortar_Smooth=.56)
    tex.offset=0;tex.offset_frequency=1
    tex.inputs[1].default_value=rgb(shade,.85)
    tex.inputs[2].default_value=rgb(shade,1.12)
    tex.inputs[3].default_value=rgb('#c99b86',.86)
    join(nt,uv,tex)
    mix=node(nt,'MixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.46
    join(nt,tex,mix,0,1);join(nt,ramp(nt,noise_tex(nt,1.7,5),(.60,.53,.48,1),(1.25,1.30,1.14,1)),mix,0,2)
    join(nt,mix,bs)
    bb=join(nt,tex,node(nt,'Bump',Strength=.38,Distance=.003),1,'Height')
    bb.invert=True;join(nt,bb,bs,0,'Normal')
    return m

@lru_cache(None)
def luminous(hexcolor,strength):
    m,nt,b=base('Porcelain '+hexcolor,hexcolor,.63,0)
    b.inputs['Emission Color'].default_value=rgb(hexcolor)
    b.inputs['Emission Strength'].default_value=strength
    return m

def wing(east):
    """South and east elevations. Facade-local coordinates u and outward r."""
    angle=pi/2 if east else 0
    def w(u,r,z,width,depth,height,material):
        x,y=(r,u) if east else (-u,-r)
        box((x,y,z),(width,depth,height),material,angle)
    def p(u,r,z):
        return (r,u,z) if east else (-u,-r,z)
    red=veneer(); upright=veneer(True)
    mull=mat('#292c32',.23,.56)
    rails=mat('#53606a',.32,.65)
    blind=mat('#aba79a',.8,.08,.18)
    reveal=veneer(False,'#893c2c')
    cast=stone('#b6aba0')
    panes=[glass(c,.059) for c in ['#364650','#353d4b','#2f404b','#35454d','#263442']]
    g=FACE-.69
    crown=ROOF+.12
    # A service core behind the glazing. The front reveal is deep enough to
    # cast a true strip of afternoon shadow over each band of windows.
    w(LENGTH*.5,-.48,crown/2,LENGTH,27.4,crown,red)
    w(LENGTH*.5,13.5,crown/2,LENGTH,.71,crown,'#2d3032')
    w((LENGTH+END)*.5,14.16,BASE/2,LENGTH-END,1.28,BASE,cast)
    w(END/2,FACE-1.17,(crown+BASE)*.5,END,2.34,crown-BASE,red)
    w(END/2,FACE-1.18,BASE/2,END,2.34,BASE,cast)
    w((LENGTH+.18)/2,FACE-.74,crown+.08,LENGTH+.6,1.98,.16,rails)
    w((LENGTH+.18)/2,FACE+.12,crown-.07,LENGTH+.36,.34,.12,mull)
    w(LENGTH/2,0,crown+.045,LENGTH,FACE*1.96,.085,rails)
    for b in range(BAYS):
        edge=END+b*BAY
        wd=BAY-PIER
        c=edge+wd/2
        pier=edge+wd+PIER/2
        w(pier,FACE-.82,(crown+BASE)/2,PIER,1.64,crown-BASE,red)
        # continuous full-height glazed lobby and two-storey attic
        for attic in (False,True):
            z0=TOP+.42 if attic else BASE
            z1=ROOF-.35 if attic else LOBBY-.38
            zmid=(z0+z1)/2
            h=z1-z0
            w(c,g-.21,zmid,wd,.36,h,SEED.choice(panes))
            w(c,g+.026,zmid,.67,.38,h,reveal)
            if not attic:w(c,g+.07,zmid,wd,.14,.72,reveal)
            if attic:
                w(c,g+.02,zmid,wd,.19,.69,glass('#365454',.09))
                for k in range(6):
                    if (k+4*b)%5==2:
                        w(edge+wd*(k+.5)/6,g+.093,zmid+1.81,wd/6-.03,.015,2.78,glass('#85918e',.15))
            for k in range(7):
                x=edge+wd*k/6
                w(x,g+.01,zmid,.057,.16,h,mull)
            for z in (z0+.07,zmid-1.11,zmid+.02,zmid+1.03,z1-.06):
                w(c,g+.05,z,wd,.14,.058,mull)
            for cc in [c-wd*.272,c+wd*.272]:
                if attic:
                    w(cc,g+.13,z0+.55,wd*.42,.18,.039,rails)
                for z in (z0+.68,zmid+.63):
                    for k in range(6):
                        w(cc-wd*.21+k*.54,g+.13,z,.024,.045,1.03,rails)
                if attic:
                    for k in range(7):
                        w(cc,g+.2+.105*k,z1-.31,wd*.467,.062,.029,rails)
                    for x in [cc-.98,cc+.98]:
                        beam(p(x,g+.14,z1-.62),p(x,g+.87,z1-.32),.058,.04,mull)
                        w(x,g+.48,z1-.34,.052,.85,.046,mull)
        w(c,FACE-.63,(ROOF-.35+crown)*.5,wd,1.26,crown-(ROOF-.35),red)
        # seven courses of deeply inset paired windows with continuous
        # projected aluminium sun breakers and fine brackets.
        for j in range(8):
            z=LOBBY+j*H
            low=z-.48 if j else z-.38
            high=z+.81 if j<7 else z+.42
            w(c,FACE-.62,(low+high)/2,wd,1.24,high-low,red)
            w(c,FACE-.022,low+.151,wd,.046,.302,upright)
            if b==0:w(END/2,FACE-.01,low+.151,END,.022,.302,upright)
            w(pier,FACE-.01,low+.151,PIER,.022,.302,upright)
            if j==7:continue
            s=z+.81
            t=z+H-.48
            h=t-s
            zc=(s+t)*.5
            w(c,g+.078,zc,.75,.50,h,reveal)
            w(c,FACE-.3,s+.028,wd+.04,.72,.056,rails)
            for side in (-1,1):
                ww=(wd-.75)/2
                cx=c+side*(ww+.75)/2
                w(cx,g-.05,zc,ww,.076,h,SEED.choice(panes))
                # internal blinds seen through part of the darkened window
                if SEED.random()<.4:
                    lh=SEED.choice((.54,.9,1.4,2.05))
                    w(cx,g-.005,t-lh*.5,ww-.045,.012,lh,glass(SEED.choice(('#777b7b','#616c73','#6d767b')),.13))
                for dx in (-ww*.5,ww*.5,side*ww*.185):
                    w(cx+dx,g+.05,zc,.065,.152,h,mull)
                for dz in (s+.058,t-.59,t-.05):
                    w(cx,g+.065,dz,ww,.125,.068,mull)
                w(cx,g+.048,s+.57,ww,.067,.039,rails)
                if (b*7+j*3+side)%9==2:
                    # partly open upper casement and its two slender stays
                    x0=cx+side*ww*.185
                    x1=cx+side*ww*.5
                    face((p(x0,g+.067,t-.58),p(x1,g+.067,t-.58),
                          p(x1,g+.43,s+.57),p(x0,g+.43,s+.57)),glass('#4a5153',.11))
                    for x in (x0,x1):
                        beam(p(x,g+.067,t-.58),p(x,g+.43,s+.57),.048,.04,rails)
                        beam(p(x,g+.058,s+.61),p(x,g+.39,s+.68),.023,.035,mull)
                    w((x0+x1)*.5,g+.43,s+.57,abs(x1-x0),.067,.051,rails)
                # perforated screen above each unit
                for k in range(6):
                    w(cx,g+.13+.129*k,t-.23,ww+.044,.085,.038,rails)
                for dx in (-ww*.36,ww*.36):
                    w(cx+dx,g+.48,t-.275,.058,.95,.066,mull)
                    beam(p(cx+dx,g+.13,t-.63),p(cx+dx,g+.83,t-.28),.037,.05,mull)
    # solid end wall and dark recessed plinth
    w(LENGTH-.45,0,(crown+BASE)/2,.93,FACE*2,crown-BASE,red)
    w(LENGTH*.5,-FACE+1.1,crown/2,LENGTH,1.01,crown,'#9a503f')
    finish('Rohm • '+('east' if east else 'south')+' wing')

def drum():
    trim=mat('#3a4048',.32,.54)
    steel=mat('#798f9c',.25,.64)
    coping=mat('#d0d0c2',.37,.21)
    wall=mat('#59636b',.74)
    column=luminous('#ecece3',.46)
    br=mat('#343737',.4)
    curtain=clearcoat('#adc7d1',.165,.044,.010)
    dim=clearcoat('#95b6c1',.176,.044,.014)
    # Raised glass parapet, white columns and interior balustrades.
    crown=ROOF+2.08
    cyl((0,0,ROOF+.02),(0,0,ROOF+.85),R-.76,wall,96)
    cyl((0,0,LOBBY-.12),(0,0,ROOF+.1),R-5.02,'#222c34',96)
    for a in (-.016,.455,pi/2-.455,pi/2+.016):
        cyl(polar(a,R-1.24,LOBBY),polar(a,R-1.24,ROOF-.08),.489,column,36)
    for j in range(10):
        z=LOBBY+j*H
        cyl((0,0,z-.43),(0,0,z+.12),R-.23,coping,96)
        if j==9:continue
        closed=j in (0,1,8)
        for i in range(PANELS):
            a=(i+.5)*STEP
            if j==4 and 2<=i<PANELS-2:
                height=2.59 if i%7 else 1.43
                chord(i,R-.81,z+H-.51-height/2,.059,height,luminous('#c7c6bc',.22))
                chord(i,R-.81,z+H-.51-height,.09,.043,steel)
            if closed:
                # the auditorium and top conference room show pale drapery
                for k in range(7):
                    aa=(i+(k+.5)/7)*STEP
                    arcbox(aa,R-.845+.061*sin(k*2.7),z+H*.47,.161,.036,H-.41,
                           ('#dddac9','#bfbdae','#a1a39e','#c5c4ba')[k%4])
            else:
                chord(i,R-3.89,z+H*.47,.081,H-.46,SEED.choice(('#43484b','#4f565a','#485459')))
                chord(i,R-3.83,z+H-.64,.21,.13,br)
            chord(i,R-.48,z+.977,.043,.047,steel)
            for k in range(5):
                a=(i+k/5)*STEP
                arcbox(a,R-.48,z+.53,.025,.032,.875,steel)
            for k in range(3):
                a=(i+(k+.5)/3)*STEP
                arcbox(a,R-2.69,z+H-.46,.16,.16,.047,wall)
    for i in range(PANELS+1):
        a=i*STEP
        arcbox(a,R-.033,(LOBBY+crown)/2,.052,.12,crown-LOBBY,trim)
        arcbox(a,R+.033,(LOBBY+crown)/2,.018,.017,crown-LOBBY,steel)
        if i==PANELS:break
        b=a+STEP
        for j in range(10):
            z=LOBBY+j*H
            edge=(i<2 or i>PANELS-3) and j<9
            z1=z-.44
            z2=z+.39
            z3=z+H-.44 if j<9 else crown
            chord(i,R,z1,.077,.041,trim)
            chord(i,R,z2,.073,.043,trim)
            # fritted glass band with darker stainless cover caps
            chord(i,R-.031,(z1+z2)*.5,.056,z2-z1-.02,glass('#305557',.093))
            if edge:
                zm=z2+(z3-z2)*.44
                chord(i,R,zm,.12,.083,trim)
                if (i+3*j)%5==0:
                    # top-hinged awning windows at the ends of the arc
                    for ang in (a,b):
                        beam(polar(ang,R+.34,zm),polar(ang,R,z3),.064,.065,steel)
                    chord(i,R+.34,zm,.105,.072,trim)
                    face([polar(a,R+.34,zm),polar(b,R+.34,zm),polar(b,R,z3),polar(a,R,z3)],glass('#435566'))
            if j==9:
                chord(i,R,z3,.12,.103,trim)
                chord(i,R,z3-.54,.043,.024,steel)
            face([polar(a,R,z2),polar(b,R,z2),polar(b,R,z3),polar(a,R,z3)],
                 curtain if (i+7*j)%5 else dim)
        chord(i,R,LOBBY-.485,.14,.12,trim)
    # Close the side of the gallery between glass and masonry.
    for sign in (-1,1):
        z=LOBBY-.51
        a=0 if sign<0 else pi/2
        arcbox(a,R+.27,(z+ROOF)/2,.061,.64,ROOF-z,trim)
    # Complete the parapet where the drum projects above the roof line.
    z1,z2=ROOF+.03,crown
    for i in list(range(-21,0))+list(range(PANELS,2*PANELS)):
        a=i*STEP;b=a+STEP
        arcbox(a,R-.033,(z1+z2)*.5,.052,.12,z2-z1,trim)
        chord(i,R,z2,.12,.103,trim)
        chord(i,R,z2-.54,.043,.024,steel)
        face([polar(a,R,z1),polar(b,R,z1),polar(b,R,z2),polar(a,R,z2)],curtain)
    finish('Rohm • drum / gallery levels / crown')

def portal():
    granite=stone('#c4c0b8')
    white=mat('#cdd0c9',.47,.17)
    rails=mat('#666867',.23,.7)
    dark=mat('#252931',.25,.55)
    lights=luminous('#fff0d6',4.3)
    window=clearcoat('#a7b4b4',.128,.039,.015)
    # Dark recessed entrance with two round columns in front.
    e=LOBBY-.46
    cyl((0,0,e-.083),(0,0,e+.08),R-.04,mat('#878788'),96)
    for i in range(PANELS+1):
        a=i*STEP
        beam(polar(a,R-4.64,e-.108),polar(a,R-.08,e-.108),.034,.04,dark)
        if i%4==1:
            cyl(polar(a,R-1.28,e-.145),polar(a,R-1.28,e-.095),.118,lights,16)
    for side in (-1,1):
        x=side*3.84
        cyl(se(x,11.42,BASE),se(x,11.42,e),.628,granite,48)
        for k in range(6):
            z=BASE+k*1.05
            cyl(se(x,11.42,z),se(x,11.42,z+.016),.634,white,48)
        cyl(se(x,11.42,BASE),se(x,11.42,BASE+.12),.661,granite,48)
    southeast(0,1.6,BASE*.5,20.2,22.4,BASE,granite)
    southeast(0,3.8,(BASE+e)*.5,12.7,.93,e-BASE,'#19242b')
    southeast(0,5.6,2.79,8,.43,3.6,'#716e66')
    for i in range(13):
        x=i-6
        southeast(x,8.49,(e+BASE)/2,.074,.135,e-BASE,dark)
        if i==12:break
        face([se(x,8.5,BASE),se(x+1,8.5,BASE),se(x+1,8.5,e),se(x,8.5,e)],window)
        if -4<=x<4:
            for xx in (x+.053,x+.947):
                southeast(xx,8.56,BASE+1.19,.057,.093,2.38,dark)
            xx=x+(.892 if i%2==0 else .108)
            southeast(xx,8.69,BASE+1.17,.025,.028,.715,rails)
            for z in [BASE+.835,BASE+1.5]:
                southeast(xx,8.625,z,.023,.13,.025,rails)
    for z in [BASE+.074,BASE+2.38,BASE+3.04,BASE+4.46,e-.05]:
        southeast(0,8.5,z,12.2,.18,.114,dark)
    for s in (-1,1):
        for i in range(5):
            x=s*(6.0+.82*i)
            southeast(x,9.14,(BASE+e)/2,.062,1.4,e-BASE,dark)
            southeast(x+.38*s,9.8,(BASE+e)/2,.78,.068,e-BASE,glass('#263945'))
    for k in range(7):
        d=13.1+(6-k)*.36
        h=BASE*(k+1)/7
        southeast(0,d,h/2,23.3,.38,h,granite)
        southeast(0,d+.182,h-.029,23.3,.034,.052,white)
    for s in (-1,1):
        x=11.46*s
        southeast(x,12.04,BASE/2,.39,6.68,BASE+.09,granite)
        for k in range(6):
            d=10.24+.96*k
            southeast(x,d,BASE+.43,.05,.05,.89,rails)
        southeast(x,12.64,BASE+.89,.073,4.85,.063,rails)
        southeast(x,12.64,BASE+.49,.037,4.85,.042,rails)
    # Small bronze department markers flanking the vestibule.
    for k in range(2):
        box((FACE+.022,.46+k*.55,BASE+2.29),(.055,.42,.32),mat('#8c673b',.23,.74))
    # Glimmer of the internal shadow wall and the soffit lights.
    southeast(0,5.844,2.8,7.85,.038,3.51,luminous('#aea692',.18))
    for i in range(17):
        southeast((i-8)*.436,5.872,2.8,.014,.018,3.51,white)
    for i in range(9):
        southeast(0,5.87,1.08+.43*i,7.85,.016,.014,white)
    for x in (-5,-3,-1,1,3,5):
        for y in (4.7,7.82):
            southeast(x,y,e-.17,.32,.42,.025,lights)
    finish('Rohm • entry and granite steps')


def standing_stone():
    """Hand-shaped granite outcrop with a recessed face for the hall name."""
    ma,nt,bs=base('Fissured granite','#908f82',.84,0)
    tex=join(nt,node(nt,'TexCoord'),node(nt,'VectorMath'),'Object')
    tex.operation='MULTIPLY';tex.inputs[1].default_value=(4.8,4.2,1.6)
    f=join(nt,tex,node(nt,'TexNoise',Scale=.85,Detail=5,Roughness=.67))
    pal=ramp(nt,f,'#403e3e','#c4beaa',.28,.71)
    g=noise_tex(nt,28,4)
    gm=node(nt,'MixRGB');gm.blend_type='MULTIPLY';gm.inputs[0].default_value=.6
    join(nt,pal,gm,0,1);join(nt,ramp(nt,g,'#716d60','#f4f5ea'),gm,0,2);join(nt,gm,bs)
    bump(nt,bs,g,.76,.055)
    verts=[];faces=[];ct=58
    for j,(z,w,d,off) in enumerate([(-.2,2.91,1.22,-.06),(.28,3.02,1.30,-.01),
            (1.06,2.91,1.27,-.02),(2.21,2.74,1.18,.046),(2.74,2.35,1.07,-.04),
            (3.0,1.81,.88,-.24),(3.14,1.11,.75,-.35),(3.2,.64,.48,-.46),
            (3.25,.26,.2,-.55)]):
        for k in range(ct):
            a=tau*k/ct
            p=cos(a);q=sin(a)
            profile=1+.038*sin(a*12)+.051*cos(a*22)+.017*sin(5*a+j*.54)
            x=w*copysign(abs(p)**.62,p)*profile+off+.047*sin(5*a+3*j)
            y=d*copysign(abs(q)**.68,q)*profile+SEED.uniform(-.064,.064)
            if y>0 and .44<x<2.7:
                y=min(y,1.06-.113*(x-.6)-.06*z)
            z1=z+SEED.uniform(-.089,.084)+.062*sin(3*a)
            verts.append(se(x,27.6+y,z1+.15))
            if j:
                b=(j-1)*ct+k;c=(j-1)*ct+(k+1)%ct
                faces.extend(((b,c,c+ct),(b,c+ct,b+ct)))
    faces.append(tuple(range(len(verts)-ct,len(verts))))
    mesh(verts,faces,ma)
    # Red lettering on the right-hand face of the stone.
    def mark(text,x,z,height):
        y=27.6+1.11-.113*(x-.6)-.06*(z-.15)
        ob=label(text,se(x,y,z),height,mat('#922e27',.46,.22),TILT+.113,.018)
        ob.rotation_euler.x=pi/2-.06
    for k,txt in enumerate('电子工程馆'):
        mark(txt,1.14,2.43-.37*k,.392)
    for k,txt in enumerate('清华罗姆'):
        mark(txt,1.66,2.37-.27*k,.247)
    finish('Rohm • inscribed granite')

def lightpost(x,y,a):
    col=mat('#c1c2bb',.26,.68)
    def q(d,z):return (x+cos(a)*d,y+sin(a)*d,z)
    cyl(q(0,0),q(0,5.7),.088,col,12,.041)
    cyl(q(0,0),q(0,.36),.124,col)
    for k in range(8):
        def t(i):
            f=pi*.5*i/8
            return q(.72*(1-cos(f)),5.7+.72*sin(f))
        cyl(t(k),t(k+1),.043,col,8)
    cyl(q(.72,6.42),q(1.28,6.42),.042,col,10)
    box(q(1.39,6.39),(.65,.25,.096),col,a)
    box(q(1.39,6.325),(.56,.18,.048),'#dddcd0',a)

def environment():
    # North neighbour. Only the corner visible past the east wing is built.
    # The south neighbour sits predominantly in reflection.
    ivory=stone('#bfb9ab')
    for north in [True,False]:
        x,y,w,h=(-17,71,67,37.64) if north else (-69,-74,79,38)
        s=-1 if north else 1
        grid=8 if north else 22
        pitch=w/grid
        glass2=glass('#3d4c57',.115)
        box((x,y,h*.5),(w,20,h),glass2)
        for j in range(11):
            z=h*j/10
            box((x,y,z),(w+.21,21,.52 if north else .35),ivory)
            box((x,y+10*s,z-.4),(w,.72,.36),'#494b4c')
        for j in range(grid+1):
            u=x-w*.5+j*pitch
            box((u,y+10.45*s,h*.5),(.48,.94,h),ivory)
            for k in range(1,4) if j<grid else ():
                box((u+k*pitch*.25,y+10.04*s,h*.5),(.044,.12,h),'#32383c')
        for k in range(4):
            box((x+w/2+.19,y+4.7*k-7.05,h*.5),(.44,.6,h),ivory)
        t='#984e40' if north else ivory
        box((x+w*.5+.1,y+1.45*s,h*.5),(.79,15.5,h+.5),t)
        box((x+w*.5-1.43,y+9*s,h*.5),(2.87,3.4,h+.4),t)
        if north:
            # The stepped roof and pale gridded south wall appear in the
            # northward aerial view at 9.48 s of the department film.
            box((x+2,y+1,h+.96),(w-2,16.6,2.76),t)
            for j in range(22):
                box((x+w/2-.98-j*2.72,y-7.348,h+.98),(.68,.14,1.84),glass2)
            for j in range(9):
                box((x+w/2+.53,y-9+j*2.13,h*.5-1.84),(.13,1.18,h-3.67),glass2)
            for j in range(10):
                box((x+w/2+.57,y,h*j/10),(.14,19,.74),t)
            box((x+w/2+.57,y,h+.16),(.22,20.15,.43),t)
            # pale concrete perimeter grid over the south elevation
            for j in range(19):
                box((x+w/2-2.9-j*3.336,y-10.7,h*.5),(.527,.47,h),ivory)
            for j in range(11):
                box((x-1,y-10.68,h*j/10),(w-3.55,.53,.47),ivory)
    finish('Rohm • distant neighbours')


def entrance_ginkgo(side):
    """Late-season ginkgos, openwork branches with residual fans of yellow."""
    from grove import foliage,bark
    rand=random.Random(4186+side)
    uni=rand.uniform
    origin=Vector(se(side*4.81,27.46,.11))
    h=9.92+side*1.01
    wood=bark()
    gold=[foliage(c) for c in ('#f9bf0e','#ffdf46','#e2a11c','#e88c17','#eab42a','#f9c929')]
    trunk=origin
    def fan(p,d):
        # clusters at the ends of spurs; a fan is two folded faces.
        for j in range(rand.randint(3,8)):
            v=Vector((uni(-.135,.135),uni(-.13,.13),uni(-.06,.085)))
            a=p+v*.39
            b=p+v+d*uni(.055,.175)
            w=Vector((v.y,-v.x,uni(-.045,.045))).normalized()*uni(.037,.087)
            m=rand.choice(gold)
            face((a,b-w,b+Vector((0,0,.027)),b+w),m)
    for i in range(17):
        z=1.75+(h-1.75)*i/16
        t=Vector((.163*side*sin(z*.45),-.153*z/h,.0))
        tip=origin+t+Vector((uni(-.04,.04),uni(-.035,.035),z))
        cyl(trunk,tip,.173*(1-i/17),wood,10,.173*(1-(i+1)/17)+.008)
        trunk=tip
        if i==0:continue
        for j in range(2 if i<14 else 1):
            a=2.42*i+pi*j+uni(-.51,.51)
            d=Vector((cos(a),sin(a),0))
            w=Vector((-sin(a),cos(a),0))
            reach=uni(1.5,2.98)*(1-(i/18.3)**2)
            dz=min(h+.22-z,uni(1.45,3.2))
            last=tip
            for k in range(1,6):
                t=k/5
                new=tip+d*reach*t+Vector((uni(-.119,.118),uni(-.103,.122),dz*t**1.29))
                r=.049*(1-i*.024)
                cyl(last,new,r*(1.18-t),wood,7,r*(1.04-t))
                last=new
                if k<2:continue
                for q in (-1,1):
                    stem=(d+q*w*uni(.47,1.9)+Vector((0,0,uni(.54,2.16)))).normalized()
                    twig=new+stem*uni(.32,.81)
                    cyl(new,twig,.012,wood,5,.004)
                    if rand.random()<.18:continue
                    for l in range(rand.randint(2,4)):
                        start=new.lerp(twig,uni(.24,.94))
                        spur=(stem+Vector((uni(-1,1),uni(-1,1),uni(-.72,.84)))).normalized()
                        end=start+spur*uni(.12,.34)
                        cyl(start,end,.005,wood,4,.002)
                        for r in (.56,1,1.31):fan(start.lerp(end,r),spur)
    finish('Rohm • ginkgo '+str(side))

def entrance_pine():
    """Low, spreading pine behind the inscribed stone."""
    from grove import bark,tuft,foliage
    wood=bark()
    pal=[foliage(c) for c in ('#234835','#445938','#33482d','#476137')]
    rand=random.Random(91); uni=rand.uniform
    place=Vector(se(.48,25.97,0))
    last=place
    for i in range(9):
        z=1.23+i*.57
        p=place+Vector((.69*sin(z*.29),-.16*z,z))
        cyl(last,p,.19*(1-i/10),wood,10,.18*(1-(i+1)/10))
        last=p
        if i<2:continue
        for k in range(4):
            a=i*1.27+k*tau/4
            d=Vector((cos(a),sin(a),0))
            w=Vector((-sin(a),cos(a),0))
            l=uni(1.68,3.24)*(1-(i/9.6)**2)
            end=p+d*l+Vector((0,0,uni(.145,.71)))
            cyl(p,end,.059,wood,6,.014)
            for j in range(6):
                mid=p.lerp(end,uni(.37,.95))
                tip=mid+d*.43+w*uni(-.77,.77)+Vector((0,0,uni(.18,.57)))
                cyl(mid,tip,.024,wood,5,.005)
                for u in (.53,.82,1,1.22):
                    tuft(mid.lerp(tip,u),.34,.165,pal,44,.071)
    finish('Rohm • sculptural pine')

def grounds():
    box((0,0,-.13),(480,480,.24),asphalt())
    tile=stone('#c9c4b9');trim=stone('#bbb6ac');edge=stone('#ada899')
    # Entrance forecourt bounded by two service lanes. Lighter, slightly
    # offset paving slabs read as a single tonality from a distance.
    grout=mat('#9a9389')
    southeast(0,18.35,-.03,24.65,17.65,.16,grout)
    pavers=[stone(hx) for hx in ('#c9c3b7','#bfbcb2','#c4beb2','#c6c1b6')]
    for j in range(17):
        for k in range(25):
            southeast(k-12,10.61+j,.045,.989,.988,.043,SEED.choice(pavers))
    for side in (-1,1):
        # splayed ends from the stairs to the road corners
        face([se(side*12.4,d,.055) for d in (11,27)]+[se(side*17.7,19.4,.055)],tile)
    # Planted island around the rough stone and paired ginkgos.
    n=68
    def rim(k,z):
        a=k*tau/n
        return se(7.23*cos(a),27.33+2.73*sin(a),z)
    face([rim(k,.107) for k in range(n)],grass())
    for k in range(n):beam(rim(k,.08),rim(k+1,.08),.15,.143,trim)
    for k in range(2900):
        a=SEED.uniform(0,tau)
        r=sqrt(SEED.uniform(.4,1.3))
        u,d=7.2*r*cos(a),27.33+2.73*r*sin(a)
        z=(.119 if r<=1.035 else .002)+SEED.uniform(-.001,.014)
        if d<27.1:z=max(z,.068)
        face([se(x+u,d+y,z) for x,y in ((-.057,0),(.016,.055),(.059,.032),(-.014,-.04))],
             SEED.choice(('#d59717','#efc339','#b9620f','#baa327')))
    # Mirrored walks with bicycle stands, street lights and striped bollards.
    for east in (False,True):
        def w(u,d,z,ww,dd,hh,m):
            if east:box((d,u,z),(dd,ww,hh),m)
            else:box((-u,-d,z),(ww,dd,hh),m)
        def pp(u,d):return (d,u) if east else (-u,-d)
        w(24.6,18.7,.04,53.5,7.84,.14,grass())
        w(22,35.04,.017,101,2.27,.094,tile)
        w(26.5,47.77,.031,95,23.5,.12,grass())
        w(24.6,24.2,.018,53.6,3.15,.095,tile)
        for i in range(78):w(-25.2+i*1.28,33.93,.049,1.274,.16,.13,edge)
        for i in range(41):
            w(-1.6+i*1.32,25.8,.036,1.313,.16,.132,edge)
            w(-1.6+i*1.32,22.67,.072,1.31,.17,.168,edge)
        for i in range(11):
            x,y=pp(-.64-1.04*i,25.5)
            cyl((x,y,0),(x,y,.79),.073,'#212227',12)
            for j in (.14,.4,.66):
                cyl((x,y,j),(x,y,j+.103),.077,'#e0b325',12)
        for i in range(4):
            lightpost(*pp(3.+13.7*i,25.2),a=0 if east else -pi/2)
        for i in range(3):
            lightpost(*pp(2+17*i,34.7),a=pi if east else pi/2)
        for u in [0,45]:
            w(u,18.8,.55,1.55,7.6,.88,tile)
        finish('Rohm • '+('east' if east else 'south')+' forecourt')
        for i in range(56):
            if i%13==3:continue
            bike(*pp(1.9+i*.76,24.1+SEED.uniform(-.18,.18)),rz=(.17 if east else -1.06)+SEED.uniform(-.18,.18),z=.07)
        for i in range(11):
            tree(*pp(3.48+i*4.93,21.06),SEED.uniform(7.1,12.4),SEED.choice(('green','gold','plane','green')),.125)
        for i in range(31):
            bush(*pp(1.78+i*1.61,21.6),w=SEED.uniform(1.9,2.42),h=SEED.uniform(.74,1.08),z=.11)
        for i in range(9):
            tree(*pp((-10 if east else 3.04)+i*8.36,36.33),SEED.uniform(11.,16.1),SEED.choice(('amber','green','plane','plane')))
        for i in range(9):
            tree(*pp((-8 if east else 5.42)+i*8,43),SEED.uniform(9.,16.),SEED.choice(('pine','amber','green','gold')))
        for i in range(2):
            litter(*pp(20,25.9+i*7.9),*( (1.5,54) if east else (54,1.5) ),count=800)
    for s in (1,-1):
        def plane(u,d,z):
            return (d,u,z) if s>0 else (-u,-d,z)
        for i in range(18):
            x,y,z=plane(1+i*2.98,35.89,.088)
            if i%6>2:continue
            bike(x,y,rz=(.36 if s>0 else -1.22)+SEED.uniform(-.15,.15),z=z)
        for i in range(48):
            x,y,z=plane(-14.4+i*1.94,37.39,.11)
            bush(x,y,w=SEED.uniform(2.1,2.55),h=SEED.uniform(.61,1.37),z=.11)
        for i in range(28):
            u=SEED.uniform(-14.,54);v=SEED.choice((26.1,33.43,35.1))
            x,y,z=plane(u,v,.076 if v>34 else .012)
            litter(x,y,2.85,2.07,SEED.randint(75,177),z)
    # Planting at the end of each sight line closes the gaps under the trees.
    for j in range(24):
        for x,y in ((-88.,-86.+4*j),(7.+j*3.4,96.)):
            bush(x,y,w=6.3,h=3.61)
    for i in range(15):
        tree(-92+SEED.uniform(-3.,5.),-56.+5.1*i,SEED.uniform(11.,18.),SEED.choice(('plane','amber','green')))
    # Tree lines in the far park and along the campus edge.
    for i in range(15):
        tree(18+i*1.85,78+SEED.uniform(-9.,11),SEED.uniform(8.,16.),SEED.choice(('pine','plane','green')))
    for i in range(26):
        tree(-67+SEED.uniform(-6,7),-42+i*5.4,SEED.uniform(9,18.7),SEED.choice(('green','plane','amber','gold')))
    for i in range(34):
        tree(30+i*2.93,55+SEED.uniform(-12,11),SEED.uniform(9.2,18),SEED.choice(('gold','amber','plane','green')))
    for i in range(35):
        tree(67+SEED.uniform(-5,7),-79+i*4,SEED.uniform(11,18),SEED.choice(('gold','plane','green')))
    for s in (-1,1):
        entrance_ginkgo(s)
    entrance_pine()
    finish('Rohm • plane leaves and ginkgo fans')
    standing_stone()
    environment()

def build():
    SEED.seed(11522)
    wing(False)
    wing(True)
    drum()
    portal()
    grounds()
    sun((-.295,-.85,.42))

def camera(t):
    u=max(0,min(1,t/7.5))
    f=u*(1.26+.32*u-.58*u*u)
    a=radians(6+42*f)
    r=36+30*f
    eye=polar(a,r,3.42+5.42*f)
    target=Vector(polar(a,12,10.45+8.98*f)) - Vector((cos(a),sin(a),0))*2.4*(1.-f)
    look(eye,target,lens=24.25-4.42*f)
