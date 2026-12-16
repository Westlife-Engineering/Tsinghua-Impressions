"""Southeast steps and forecourt, through lobby and northwest gallery.
Supporting views in research/rohm.md. All coordinates in metres.
"""
from rohm_arch import *

@lru_cache(None)
def paving_stone(colour='#b5b1aa',size=.84,pitch=.58):
    """Align the flagstones with the entrance, including their rough seams."""
    m=sett(colour,size,pitch,.5,'z',.0027,.068,.083,.188).copy()
    nt=m.node_tree
    separate=next(n for n in nt.nodes if n.type=='SEPXYZ')
    tc=separate.inputs[0].links[0].from_node
    rot=join(nt,tc,node(nt,'VectorRotate'),'Object')
    rot.rotation_type='Z_AXIS'
    rot.inputs['Angle'].default_value=-DIAG
    join(nt,rot,separate)
    return m

def rail(a,b,h=.91,width=.042,pitch=1.19):
    """Inclined stainless handrail with a child-height second rail."""
    steel=mat('#a6aaad',.227,.72)
    n=max(1,round((Vector(b)-Vector(a)).length/pitch))
    def pt(t,z):return Vector(a).lerp(Vector(b),t)+Vector((0,0,z))
    for t in series(n):
        cyl(pt(t,-.03),pt(t,h),width*.69,steel,10)
        cyl(pt(t,-.014),pt(t,.039),width*1.59,steel,12)
    for z in (h*.52,h):
        cyl(pt(0,z),pt(1,z),width*(1 if z==h else .63),steel,12)
        for s in (0,1):ball(pt(s,z),(width,width,width),steel,8)

def steps():
    field=paving_stone('#c7c4bd')
    rim=thermal('#cbc6be')
    dark=thermal('#9d9893')
    treads=[thermal(c) for c in ('#b8b5b2','#bdbab7','#bab7b4','#b4b1ae')]
    rng=random.Random(43533)
    def edge(u,i):
        return 34.48-sqrt((16.76-i*.334)**2-u*u)
    def curve(u,i):return se(u,edge(u,i))[:2]
    us=[-11.7+t*23.4 for t in series(36)]
    # Seven concave risers. The radial joints pass continuously over the nose.
    border=[curve(u,0) for u in us]+[se(11.70,10.20)[:2],se(-11.70,10.20)[:2]]
    polygon(border,-.3,LANDING-.038,field)
    for i in range(7):
        z=LANDING-.15*i
        for k,(u,v) in enumerate(zip(us,us[1:])):
            a,b=curve(u,i),curve(v,i)
            if i:
                c,d=curve(v,i-1),curve(u,i-1)
            else:
                c,d=se(v,10.2)[:2],se(u,10.2)[:2]
            p=lambda x,z0:(x[0],x[1],z0)
            quad(p(a,z),p(b,z),p(c,z),p(d,z),rng.choice(treads) if i else field)
            quad(p(a,z-.151),p(b,z-.151),p(b,z),p(a,z),rng.choice(treads))
            lintel(a,b,z-.028,z+.002,.026,rim)
            lintel(a,b,z-.045,z-.027,.006,dark)
            lintel(a,b,z-.15,z-.146,.007,dark)
            if i and k%2:
                lintel(a,d,z-.002,z+.003,.006,dark)
                beam(p(a,z-.148),p(a,z),.006,.007,dark)
            if i and k in (0,35):
                x,y=(a,d) if not k else (b,c)
                quad(p(x,z-.16),p(y,z-.16),p(y,z),p(x,z),rim)
    # Side cheeks and planting beds. The east cheek opens at the ramp head.
    for s in (-1,1):
        lo=12.11 if s<0 else 15.1
        top=25.58
        u=s*11.97
        local(u,(top+lo)/2,.509,.56,top-lo,1.10,rim)
        local(u,(top+lo)/2,1.075,.614,top-lo+.02,.082,dark)
        local(u,(top+lo)/2,1.121,.635,top-lo+.042,.064,rim)
        for t in series(12):
            local(u,lo+(top-lo)*t,.56,.566,.007,1.037,dark)
        local(u,top-.124,1.074,.79,.449,.18,rim)
        # The two short handrails border the side gardens.
        a,b=se(u,23.59,1.11),se(u,17.32,1.11)
        rail(a,b,.822,.033,1.23)
        for f in series(5):
            x,y,z=Vector(a).lerp(Vector(b),f)
            cyl((x,y,z+.03),(x,y,z+.85),.031,mat('#7e8487',.27,.65),10)
    local(13.02,13.44,.50,2.89,3.48,1.09,field)
    u0,u1=12.24,14.24
    d0,d1=15.08,28.54
    ramp=thermal('#b9b4aa',.29,.86)
    for w in series(11):
        x=d0+(d1-d0)*w
        z=LANDING*(1-w)
        local((u0+u1)/2,x,z-.003,u1-u0,.012,.012,dark)
    for u in (u0,u1):
        a,b=se(u,d0,LANDING),se(u,d1,0)
        quad(a,b,se(u,d1,-.124),se(u,d0,-.124),rim)
        rail(a,b,.88,.035,1.029)
        beam(a,b,.117,.106,rim)
    quad(se(u0,d0,LANDING),se(u0,d1,0),se(u1,d1,0),se(u1,d0,LANDING),ramp)
    rail(se(u1,11.95,LANDING),se(u1,d0,LANDING),.88,.035)
    rail(se(u1,11.92,LANDING),se(12.24,11.92,LANDING),.88,.035)
    finish('Rohm · seven curved granite steps and east ramp')

def soffit():
    cladding=mat('#a09e96',.52,.22,.08)
    trim=mat('#3d4344',.27,.61)
    collar=mat('#8a8883',.4,.39)
    light=luminous('#edfbff',2.68)
    granite=thermal('#d4d1c8',.216,.52)
    # Radial panel joints, two arcs of recessed lamps, and the slender rim.
    cyl((0,0,SOFFIT-.041),(0,0,SOFFIT+.047),R-.043,cladding,84)
    for s in (0,pi):
        for i in range(22):
            a=s+i*STEP
            lim=8.54/max(.76,cos(a-s-DIAG)) if not s else 12.77
            if i<21:
                for r in (11.36,13.43,15.27):
                    wallsection(a,a+STEP,r,SOFFIT-.053,SOFFIT-.032,.021,trim)
                if i%4==2:
                    for r in ((14.49,11.96) if not s else (14.3,)):
                        aa=a+STEP/2
                        for z0,z1,rad,m in [(-.078,-.039,.135,trim),(-.083,-.078,.118,collar),(-.087,-.083,.096,light)]:
                            cyl(polar(aa,r,SOFFIT+z0),polar(aa,r,SOFFIT+z1),rad,m,24)
            beam(polar(a,lim,SOFFIT-.048),polar(a,R-.05,SOFFIT-.048),.023,.025,trim)
    for s in [-1,1]:
        for k in [-1,1]:
            u,d=3.86*s,14.26*k
            radius=.589
            lo=LANDING if k>0 else LANDING-.02
            h=(SOFFIT-lo)/7
            cyl(se(u,d,lo),se(u,d,SOFFIT),radius-.008,collar,56)
            for j in range(7):
                z=lo+h*j
                cyl(se(u,d,z+.003),se(u,d,z+h-.003),radius,granite,60)
                for n in range(3):
                    a=DIAG+n*tau/3
                    x=u+radius*sin(a)
                    y=d+radius*cos(a)
                    cyl(se(x,y,z),se(x,y,z+h),.0027,collar,5)
            cyl(se(u,d,lo),se(u,d,lo+.055),radius+.023,collar,56)
    finish('Rohm · round granite columns and canopy')

def plaques():
    """The little brass plaques share the soldier course on the right return."""
    bronze=mat('#b19356',.30,.72,.12)
    edge=mat('#cfb572',.21,.79)
    backing=mat('#513624',.44,.27)
    ink=mat('#352526',.55,.14)
    for x,text in [(15.24,'电子工程系'),(16.154,'电子工程馆')]:
        z=5.145
        box((x,-.026,z),(.736,.036,.441),backing)
        box((x,-.05,z),(.723,.024,.426),edge)
        box((x,-.063,z),(.704,.009,.408),bronze)
        label(text,(x,-.070,z+.011),.123,ink,0,.004)
        label('清 华 大 学',(x,-.070,z+.133),.043,ink,0,.003)
        # The two much smaller lines on each plaque cannot be read reliably.
        for n in range(2):
            box((x,-.0685,z-.089-.027*n),(.364+.12*n,.002,.0045),backing)
        for dx in (-.321,.321):
            for dz in (-.172,.172):
                cyl((x+dx,-.067,z+dz),(x+dx,-.073,z+dz),.006,edge,10)
    box((17.02,-.103,4.46),(.222,.21,.252),'#e2dedd')
    cyl((17.02,-.235,4.266),(17.02,-.235,4.424),.147,'#f0efea',22)
    ball((17.02,-.236,4.24),(.123,.123,.132),glass('#23282a'),20)
    finish('Rohm · department and building plaques')

def entrance():
    frame=mat('#252a2d',.32,.72)
    bronze=mat('#403b35',.34,.57)
    handles=mat('#acada4',.24,.75)
    drape=luminous('#bac2ca',.123)
    pane=coated('#cfdcde',.109,.023,.005)
    transom=coated('#adc4c7',.161,.036,.01)
    threshold=thermal('#9d9b92')
    film=luminous('#d5d9cf',.29)
    dim=glass('#2a4951',.085)
    y=8.57
    top=LANDING+2.517
    sill=LANDING+.042
    # Main door, two leaves per opening. Narrow transom pans are fixed.
    for c in (-3.0,0,3.0):
        local(c,y+.01,top+.158,2.11,.425,.31,bronze)
        local(c,y+.221,top-.035,2.12,.069,.108,frame)
        local(c,y-.232,top+.365,1.62,.187,.24,'#c8c6ba')
        local(c,y-.34,top+.362,1.45,.021,.088,'#797e78')
        local(c,y+.018,sill-.031,2.06,.627,.067,threshold)
        local(c,y-.201,top-.024,.312,.058,.129,frame)
        sign('出口',se(c,y-.234,top-.023),.072,luminous('#87ddad',1.61),DIAG+pi,.002)
        for side in (-1,1):
            x=c+.49*side
            mid=(sill+top)/2
            for u in (x-.458,x+.458):
                local(u,y,mid,.068,.124,top-sill,frame)
            for z,h in [(sill+.056,.129),(top-.048,.097)]:
                local(x,y,z,.975,.132,h,frame)
            quad(se(x-.45,y,sill),se(x+.45,y,sill),se(x+.45,y,top),se(x-.45,y,top),pane)
            local(x,y+.017,LANDING+1.19,.898,.005,.103,film)
            local(x,y+.022,LANDING+1.244,.898,.006,.011,'#896669')
            for s in (-1,1):
                u=x-side*.381
                d=y+s*.151
                z=LANDING+1.17
                cyl(se(u,d,z-.386),se(u,d,z+.386),.019,handles,12)
                for dz in [-.353,.353]:
                    cyl(se(u,d,z+dz),se(u,y,z+dz),.016,handles,10)
    for i in range(-6,7):
        door=-4<=i<4 and i not in (-2,1)
        z0=top+.29 if door else LANDING
        local(i,y,(SOFFIT+LANDING)/2,.083,.176,SOFFIT-LANDING,frame)
        if i==6:break
        quad(se(i,y,z0),se(i+1,y,z0),se(i+1,y,SOFFIT),se(i,y,SOFFIT),transom)
        if not door:
            for z in [LANDING+.074,top]:
                local(i+.5,y,z,1,.178,.124,frame)
            local(i+.5,y+.011,LANDING+1.19,.96,.006,.10,film)
    for x in (-4.51,-1.50,1.50,4.51):
        label('电子工程系',se(x,y+.016,LANDING+1.19),.092,'#81728d',DIAG,.002)
    for z in [top+.29,4.766,5.97,SOFFIT-.071]:
        local(0,y,z,12.12,.159,.084,frame)
    for s in (-1,1):
        # Faceted angled returns back to the masonry. Four lights a side.
        def pt(i,z):return se(s*(6+i*.988),y+i*.341,z)
        for i in range(5):
            beam(pt(i,LANDING),pt(i,SOFFIT),.091,.113,frame)
            if i==4:break
            p,q=pt(i,LANDING),pt(i+1,LANDING)
            t,r=pt(i,SOFFIT),pt(i+1,SOFFIT)
            if s>0:quad(p,q,r,t,transom)
            else:quad(q,p,t,r,transom)
            for z in [LANDING+.06,top-.18,top+.88,5.97,SOFFIT-.062]:
                beam(pt(i,z),pt(i+1,z),.149,.083,frame)
            for z in [4.966,5.954]:
                beam(pt(i,z),pt(i+1,z),.23,.951,dim)
            for j in range(7):
                a,b=pt(i+j/7,LANDING),pt(i+(j+1)/7,LANDING)
                shift=Vector(se(0,-.13-.06*(j%2),0))
                a=Vector(a)+shift
                b=Vector(b)+shift-Vector(se(0,.06*(-1)**j,0))
                up=Vector((0,0,2.325))
                quad(a,b,b+up,a+up,drape)
    finish('Rohm · three pairs of glazed doors and flanking lights')

def lobby():
    dark=mat('#272f32',.32,.55)
    metal=mat('#989793',.34,.64)
    frosted=mat('#dad8d2',.34,.15)
    glow=luminous('#fff4da',2.47)
    walls=luminous('#ddd9d3',.075)
    slab=mat('#d3cec6',.21,.04,.19)
    # Open corridor between the front doors and the courtyard garden.
    cyl((0,0,-.18),(0,0,LANDING+.006),13.461,slab,84)
    for s in (-1,1):
        local(s*10.14,-.21,4.23,.44,20.10,6.52,walls)
        local(s*8.44,.63,4.09,3.6,15.3,.39,walls)
        local(s*6.76,.66,4.26,.29,14.87,.79,walls)
        for i in range(9):
            local(s*6.775,7.25-i*1.71,5.07,.042,.048,.96,metal)
        local(s*6.775,.411,5.55,.065,14.463,.06,metal)
        for d in (6.953,-5.63):
            local(s*5.61,d,4.23,1.263,1.148,6.48,walls)
            local(s*5.61,d,1.14,1.28,1.157,.18,metal)
            for delta in (-.28,-.128,.128,.28):
                x=s*(5.61+delta)
                y=d+.579
                z=3.33+.67*delta
                x2=x+s*copysign(.23,delta)
                zz=z+.48
                for p,q in [((x2,1.18),(x2,z)),((x2,z),(x,zz)),((x,zz),(x,7.33))]:
                    beam(se(p[0],y,p[1]),se(q[0],y,q[1]),.019,.026,glow)
        local(s*6.15,.62,4.54,.14,11.253,2.216,dark)
        local(s*6.052,.62,4.54,.061,11.128,2.085,luminous('#123553',.43))
        local(s*6.14,.62,3.28,.279,11.267,.29,frosted)
        for i in range(5):
            local(s*6.102,.62,3.18+i*.051,.263,11.21,.018,dark)
        local(s*8.61,-.24,2.173,.43,9.25,2.62,dark)
        local(s*8.36,-.24,2.323,.103,8.66,1.50,luminous('#205680',.71))
        for d in [-7,7.78]:
            local(s*8.1,d,4.26,3.61,.11,.84,walls)
    local(0,.41,7.388,12.,13.867,.116,dark)
    local(0,.41,7.31,11.77,13.621,.071,walls)
    for i in range(17):
        for j in range(19):
            x=(i-8)*.655
            y=(j-9)*.685+.41
            r=.081 if (i+j)%3 else .128
            cyl(se(x,y,7.254),se(x,y,7.279),r,glow,6)
    # Renovated department screen. The repeated E strokes face the front door.
    y=-5.927
    local(0,y,2.848,7.305,.464,3.603,thermal('#c6c0b5',.25,.46))
    local(0,y+.246,2.848,6.1,.036,3.603,thermal('#d8d2c6',.33,.49))
    relief=thermal('#8e9090',.22,.425)
    raised=luminous('#efede4',.211)
    sign('清 华 大 学 电 子 工 程 系',se(0,y+.276,4.25),.713,raised,DIAG,.02)
    sign('DEPARTMENT   OF   ELECTRONIC   ENGINEERING    ·    TSINGHUA   UNIVERSITY',
         se(0,y+.277,3.964),.237,relief,DIAG,.012)
    for s,txt in ((1,'勤奋创造'),(-1,'严谨求实')):
        local(s*1.074,y+.28,2.465,.434,.051,2.539,relief)
        for z in [1.47,2.465,3.46]:
            local(s*1.684,y+.28,z,1.66,.057,.441,relief)
        for k,ch in enumerate(txt):
            u=s*1.922+(.697*(k%2)-.348)
            sign(ch,se(u,y+.275,2.969-1.009*(k//2)),.478,raised,DIAG,.018)
    for k in range(4):
        a=k*pi/2
        b=a+pi/2
        beam(se(.48*sin(a),y+.31,2.55+.48*cos(a)),se(.48*sin(b),y+.31,2.55+.48*cos(b)),
             .023,.035,raised)
    rng=random.Random(6609)
    for i in range(38):
        x=-3.99+.215*i
        cyl(se(x,y+.58,1.04),se(x,y+.58,1.236),.075,frosted,10,.105)
        ball(se(x,y+.58,1.313),(.151,.165,.12),'#2b4c2d',7)
        for k in range(3):
            ball(se(x+rng.uniform(-.077,.077),y+.58+rng.uniform(-.093,.093),1.449+rng.uniform(-.021,.048)),
                 (.086,.086,.098),rng.choice(['#b52e28','#a71e21','#86201f']),6)
    # The false ceiling is a luminous field above the entrance gallery.
    light=bpy.data.lights.new('Rohm · foyer daylight','AREA')
    light.energy=1470
    light.color=(1.,.939,.852)
    light.shape='DISK'
    light.size=8.4
    place(light,se(0,.051,7.187))
    finish('Rohm · through lobby, screen wall and lights')
    # NW arc. Two pairs of doors face the two bridge paths.
    for i in range(22):
        r=13.16
        a=pi+i*STEP
        b=a+STEP
        arc(a,r,4.249,.068,.195,6.44,dark)
        if i==21: break
        quad(polar(a,r,LANDING),polar(b,r,LANDING),polar(b,r,SOFFIT),polar(a,r,SOFFIT),
             coated('#c2d6d7',.112,.031,.014))
        isdoor=i in (4,5,15,16)
        for z in (1.125,3.59,4.561,6.817,7.38):
            wallsection(a,b,r,z-.043,z+.043,.18,dark)
        if isdoor:
            rim=a+STEP/2
            arc(rim,r,3.67,.998,.26,.23,dark)
            arc(rim,r,1.16,.969,.204,.16,dark)
            k=a+.822*STEP if i in (4,15) else a+.177*STEP
            for d in [.122,-.122]:
                cyl(polar(k,r+d,1.826),polar(k,r+d,2.62),.021,metal,10)
            wallsection(a,b,r-.015,2.18,2.279,.121,frosted)
    finish('Rohm · courtyard exit')

def entry():
    steps()
    soffit()
    plaques()
    entrance()
    lobby()
