"""Auditorium, 1921. Model datum is the line of Ionic columns facing south.
The drums, roofs and stairs share that datum. Dimensions in metres.
"""
from studio import *
from grove import prototype
from heritage import A,H
from heritage_detail import lathe,cap,limestone,speckle,carving,relief,arc
from heritage_blocks import Front
from heritage_site import run,paved
from surfaces import granite,sett,glazing,tint,vec,glow

FLOOR=2.075
CY=H+21.85
SPAN=4.005

@lru_cache(None)
def fired(col='#824339',scale=.267):
    # Small, dark kiln marks amongst the stretchers and a dusty, recessed joint.
    ma=brick(col,scale,.082).copy()
    ma.name='Fired clay · '+col
    nt=ma.node_tree
    bs=nt.nodes.get('Principled BSDF')
    pattern=next(n for n in nt.nodes if n.type=='TEX_BRICK')
    pattern.inputs[1].default_value=rgb(col,.509)
    pattern.inputs[2].default_value=rgb(col,1.175)
    pattern.inputs[3].default_value=rgb('#b0917c',.59)
    pattern.inputs['Mortar Size'].default_value=.0044
    pattern.inputs['Mortar Smooth'].default_value=.39
    rain=join(nt,vec(nt,None,(6.,6.,.61)),node(nt,'TexNoise',Scale=.69,Detail=4))
    washed=ramp(nt,rain,(.47,.43,.4,1),(1.04,1.04,1.07,1),.19,.457)
    col=bs.inputs[0].links[0].from_node
    blotch=ramp(nt,noise_tex(nt,.41,6),(.376,.391,.407,1),(1.102,1.061,1.11,1),.24,.67)
    brick_age=ramp(nt,pattern,(.94,.902,.916,1),(.76,.736,.721,1),.056,.121)
    join(nt,tint(nt,tint(nt,tint(nt,col,washed,.68),blotch,.87),brick_age),bs)
    return ma

@lru_cache(None)
def dressed():
    return sett('#dfd9cc',1.362,.397,.5,'xy',.005,.072)

@lru_cache(None)
def worn():
    ma,nt,bs=base('Limestone · drip moulding','#bbb5ad',.75,0)
    drops=join(nt,vec(nt,None,(13,13,.91)),node(nt,'TexNoise',Scale=1.41,Detail=5))
    a=ramp(nt,drops,'#796c63','#d7d1c6',.221,.426)
    b=ramp(nt,noise_tex(nt,2.7,6),(.53,.56,.58,1),(1.18,1.175,1.15,1),.23,.67)
    join(nt,tint(nt,a,b),bs)
    bump(nt,bs,noise_tex(nt,111,2),.36,.0023)
    return ma

def flower(x,y,z,r,mat,petals=7):
    # Cast relief. Raised tips, a pinched waist and a small central boss.
    for co,si in ring(petals):
        def p(u,v,d=0):
            return x+r*(u*co-v*si),y-r*d,z+r*(u*si+v*co)
        mesh([p(.17,0),p(.56,-.21),p(.94,-.14),p(.98,0),p(.94,.14),p(.56,.21),p(.52,0,.31)],
             [(j,(j+1)%6,6) for j in range(6)],mat)
    ball((x,y-r*.11,z),(r*.25,r*.21,r*.25),mat,10)

@prototype
def ionic(kind):
    # Local Z starts at the hall's upper landing.
    stone=limestone()
    old=worn()
    cap(0,0,.0,1.357,1.357,.157,.021,granite('#958573'))
    lathe(0,0,[(.15,.577),(.18,.609),(.201,.622),(.233,.626),(.269,.616),(.294,.587),
               (.316,.546),(.335,.52),(.383,.509),(.409,.546),(.419,.548),
               (.422,.592),(.456,.609),(.49,.606),(.513,.572),(.526,.514),
               (.537,.517),(.556,.524),(.577,.522),(.601,.482)],stone,80)
    # 24 dished flutes, fillets and entasis. Close the grooves under the neck.
    verts=[];N=24
    levels=[(.587,.488,.0),(.623,.483,.72),(.646,.482,1),(1.1,.483,1),(2.74,.48,1),
            (4.42,.467,1),(6.36,.44,1),(7.742,.411,1),(7.775,.41,.79),(7.806,.41,0)]
    for z,r,depth in levels:
        for j in range(N):
            for k in (-.39,-.325,-.187,0,.187,.325,.39):
                q=tau*(j+k)/N
                rr=r-.034*depth*sqrt(max(0,1-(k/.39)**2))
                verts.append((rr*cos(q),rr*sin(q),z))
    n=7*N
    mesh(verts,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)
                for i in range(len(levels)-1)for j in range(n)],stone)
    for z,r in [(2.735,.478),(4.426,.466),(6.35,.44)]:
        cyl((0,0,z-.003),(0,0,z+.004),r-.005,old,72)
    lathe(0,0,[(7.8,.41),(7.817,.445),(7.836,.449),(7.854,.432),(7.879,.457),
               (7.9,.477),(7.929,.498),(7.982,.511),(8.015,.529),
               (8.068,.513),(8.102,.536),(8.165,.564),(8.236,.561)],stone,72)
    for j,(c,s) in enumerate(ring(24)):
        ball((.467*c,.467*s,7.904),(.043,.043,.061),stone,9)
    for j in range(4):
        a=Front(0,0,j*pi/2)
        a.box(0,.467,8.274,.91,.14,.108,old)
        path=[a.xyz(i*.048,.48+.067*(i/10)**2,8.286+.043*(i/10)**2)for i in range(-10,11)]
        carving(path,.047,stone)
        for u in (-.22,-.136,-.065,0,.065,.136,.22):
            carving([a.xyz(u*.62,.498,8.035),a.xyz(u,.552,8.14),a.xyz(u,.508,8.24)],.027,stone,7)
        for s in [-1,1]:
            # Volutes are paired on the diagonal, also visible in profile.
            a.rod((s*.352,.302,8.119),(s*.404,.487,8.119),.191,old,32)
            a.rod((s*.404,.484,8.119),(s*.412,.505,8.119),.188,stone,32)
            path=[]
            for k in range(54):
                ang=-.55+tau*1.92*k/53
                r=.179-.153*k/53
                path.append(a.xyz(s*(.414-r*cos(ang)),.508+.027*k/53,8.119+r*sin(ang)))
            carving(path,.027,stone,9)
            ball(a.xyz(s*.412,.547,8.119),(.044,.044,.044),stone,12)
            for i in range(4):
                carving([a.xyz(s*(.05+.012*i),.55,8.29),a.xyz(s*(.11+.035*i),.568,8.293+.024*i),
                         a.xyz(s*(.16+.052*i),.55,8.26+.023*i)],.013,stone,6)
    cap(0,0,8.314,1.143,1.143,.093,.014,stone)

@prototype
def entrance(style):
    # Set on the plane of the white wall. A transom, a bronze fanlight
    # and two tall dark doors sit behind the profiled archivolt.
    light=limestone()
    old=worn()
    bronze=mat('#453932',.387,.66,.44)
    iron=mat('#261f1d',.396,.46,.29)
    gild=mat('#766254',.421,.68,.48)
    dark=mat('#121515',.53,.12,.32)
    glass=glazing('#4b5359',.023,.127,.113,.005)
    f=Front(0,0)
    radius=1.015
    spring=3.345
    f.box(0,.008,1.68,2.141,.032,3.366,dark)
    # Carved radial fan behind the darker inner arch.
    fan=[(radius*cos(k*pi/48),spring+radius*sin(k*pi/48)) for k in range(49)]
    relief(fan,-.052,-.006,dark)
    relief(fan,-.074,-.063,glass)
    for r,R,dep,m in [(.252,.282,.093,iron),(.32,.338,.097,bronze),
                       (.814,.836,.092,iron),(.917,.948,.088,bronze),(.948,1.034,.084,iron)]:
        arc(0,-dep,spring,r,R,.042,m,44)
    for i in range(17):
        a=pi*i/16
        f.rod((.27*cos(a),.092,spring+.27*sin(a)),(.945*cos(a),.092,spring+.945*sin(a)),.014,bronze,7)
    for i in range(16):
        path=[]
        for j in range(9):
            a=(i+j/8)*pi/16;r=.705+.142*sin(j*pi/8)
            path.append(f.xyz(r*cos(a),.098,spring+r*sin(a)))
        carving(path,.011,bronze,6)
    for z,w,b,h,m in [(3.043,2.11,.221,.08,old),(3.153,2.11,.234,.197,light),
                    (3.271,2.096,.249,.041,old),(3.31,2.09,.264,.044,light)]:
        f.box(0,.118,z,w,b,h,m)
    for s in (-1,1):
        x=s*.524
        f.box(x,.044,1.501,1.043,.084,2.997,iron)
        for u in (.062,.922):f.box(s*u,.103,1.55,.111,.073,2.87,bronze)
        for z in (.113,2.924):f.box(x,.088,z,.87,.06,.159,bronze)
        for j in range(4):
            z=.554+.622*j
            f.box(x,.096,z,.577,.063,.581,dark)
            f.box(x,.121,z,.444,.047,.452,bronze)
            for a in [-1,1]:
                for d,b,g in [(.271,.039,iron),(.232,.026,bronze)]:
                    f.box(x+a*d,.146,z,b,.055,2*d+b,g)
                    f.box(x,.146,z+a*d,2*d,.055,b,g)
            for r,y,m in [(.201,.148,gild),(.191,.157,iron),(.171,.168,bronze),(.15,.174,iron)]:
                f.rod((x,y-.016,z),(x,y,z),r,m,32)
            flower(x,-.181,z,.144,gild,12)
        f.rod((.123*s,.148,1.181),(.123*s,.148,1.596),.018,gild,12)
    for r,R,dep,m in [(1.006,1.038,.206,old),(1.034,1.087,.219,light),
                       (1.084,1.261,.188,old),(1.259,1.303,.24,light),
                       (1.302,1.337,.212,old),(1.335,1.377,.261,light)]:
        for s in [-1,1]:f.box(s*(r+R)/2,dep/2,spring/2,R-r,dep,spring,m)
        arc(0,-dep/2,spring,r,R,dep,m,52)
    for s in [-1,1]:
        f.box(s*1.193,.156,.202,.402,.345,.408,old)
        for j in range(3):
            z=.708+j*.988
            flower(s*1.169,-.199,z,.093,light,9)
            for sign in (-1,1):
                path=[]
                for i in range(29):
                    t=i/28
                    path.append(f.xyz(1.172*s+.073*sin(t*2*pi)*sign,.204,z+sign*(.11+.38*t)))
                carving(path,.017,light,6)
            for i in range(6):
                jz=z+.143+.102*i
                if jz<3.34:flower(1.174*s,-.205,jz,.048,light,5)
    for j in range(45):
        a=(j+.5)*pi/45
        flower(1.172*cos(a),-.19,spring+1.172*sin(a),.064,light,6)
    # Raised ashlar joints on the intrados.
    for k in range(11):
        a=(k+.5)*pi/11
        f.rod((1.015*cos(a),.227,spring+1.015*sin(a)),(1.363*cos(a),.227,spring+1.363*sin(a)),.005,old,5)

    # Second storey. The stone screens are shallow, with five by three coffers.
    f.box(0,.016,6.937,1.572,.048,2.209,dark)
    f.box(0,.052,6.937,1.555,.014,2.179,glass)
    for i in range(5):
        f.box((i-2)*.37,.082,6.944,.042,.078,2.122,iron)
        f.box(0,.091,5.87+i*.531,1.531,.068,.04,iron)
    for u in (-.809,.809):
        f.box(u,.105,6.93,.192,.219,2.368,old)
        f.box(u*1.087,.195,6.93,.054,.104,2.39,light)
    f.box(0,.122,8.031,1.854,.239,.171,old)
    f.box(0,.174,8.118,1.925,.198,.044,light)
    f.box(0,.246,8.021,.21,.243,.317,light)
    flower(0,-.373,8.044,.113,old)
    for s in (-1,1):
        f.box(.889*s,.261,4.974,.209,.414,.281,old)
        f.box(.889*s,.328,5.056,.252,.506,.135,light)
        f.box(.889*s,.371,5.617,.207,.398,.939,light)
        for i in range(6):flower(.888*s,-.576,5.287+i*.132,.069,old,8)
    for z,w,b,h,m in [(5.114,2.053,.633,.088,old),(5.189,2.19,.682,.071,light),
                      (6.102,2.067,.662,.132,old),(6.205,2.178,.689,.077,light)]:
        f.box(0,b/2,z,w,b,h,m)
    f.box(0,.377,5.632,1.62,.317,.869,old)
    for j in range(3):
        for i in range(5):
            x=(i-2)*.306;z=5.636+(j-1)*.269
            for s in (-1,1):
                f.box(x+s*.135,.544,z,.026,.053,.229,light)
                f.box(x,.544,z+s*.108,.257,.053,.023,light)
            for r,y,m in [(.095,.559,light),(.071,.565,old),(.048,.578,light)]:
                f.rod((x,y-.028,z),(x,y,z),r,m,12)
            flower(x,-.572,z,.056,light,6)

@prototype
def bracket(style):
    light=limestone();old=worn()
    for z,w,d,h,m in [(0,.141,.223,.049,old),(.055,.186,.298,.069,light),
                      (.147,.212,.415,.136,old),(.213,.25,.445,.059,light)]:
        box((0,-d*.5,z),(w,d,h),m)
    flower(0,-.211,.13,.077,light,9)

def cornice(f,length,front):
    stone=limestone()
    trim=worn()
    dz=0 if front else -.011
    for z,h,d,m in [(10.445,.142,.208,stone),(10.559,.051,.255,trim),
                    (10.678,.184,.292,stone),(10.795,.058,.329,trim),(10.885,.125,.365,stone),
                    (10.978,.064,.391,stone),(11.307,.608,.117,dressed()),
                    (11.633,.081,.173,trim),(11.716,.109,.23,stone),
                    (11.876,.22,.252,trim),(12.025,.052,.372,stone),
                    (12.084,.066,.433,trim),(12.169,.113,.493,stone),
                    (12.331,.216,.326,trim),(12.489,.108,.958,stone),
                    (12.554,.046,1.019,trim),(12.673,.206,1.059,stone),
                    (12.805,.083,1.121,stone)]:
        f.box(0,(d-.101)*.5,z+dz,length+(d if front else .005),d+.101,h,m)
    for z,step,h,d,w in [(11.831,.159,.18,.298,.091),(12.131,.122,.094,.51,.071)]:
        n=round(length/step)
        for j in range(n):f.box(length*((j+.5)/n-.5),d,z+dz,w,.195,h,stone)
    n=round(length/.634)
    for i in range(n):
        x=length*((i+.5)/n-.5)
        f.put(bracket('modillion'),x,.32,12.213+dz)
        # Rosette in the square coffer between modillions.
        if i<n-1:f.rod((x+length*.5/n,.569,12.445+dz),(x+length*.5/n,.569,12.385+dz),.109,trim,12)
    for i in range(round(length/.907)):
        u=-length/2+i*.907
        f.box(u,1.083,12.724+dz,.009,.097,.223,trim)

def portico():
    # The plain rectangular attic masks part of the brick gable. No exterior title.
    light=limestone();old=worn()
    front=H+1.245
    block(A-6.215,A+6.215,front,H+7.65,FLOOR,10.517,dressed())
    for j in range(3):
        x=A+(j-1)*SPAN
        place(entrance('bronze'),(x,front,FLOOR))
    for j in range(4):
        x=A+(j-1.5)*SPAN
        place(ionic('volutes'),(x,H,FLOOR))
    width=12.665
    block(A-width/2,A+width/2,H-.481,H+1.43,10.431,12.807,dressed())
    block(A-10.625,A+10.625,H-.041,H+7.672,10.44,12.78,dressed())
    cornice(Front(A,H-.484),width,True)
    for s in (-1,1):
        cornice(Front(A+s*8.433,H-.04),4.387,False)
        cornice(Front(A+s*10.618,H+3.645,s*pi/2),7.364,False)
        # Depth of the returns is visible through the outer bays.
        block(A+s*6.17,A+s*10.617,H-.023,H+7.631,.78,10.454,fired())
        block(A+s*6.22,A+s*6.496,H+1.246,H+6.66,FLOOR,10.446,dressed())
        block(A+s*10.06,A+s*10.627,H-.14,H+7.93,12.79,14.712,fired())
        block(A+s*6.09,A+s*10.599,H-.154,H+.368,12.78,14.661,fired())
        block(A+s*6.15,A+s*10.741,H-.255,H+.469,14.584,14.906,dressed())
        block(A+s*9.932,A+s*10.728,H-.054,H+8.92,14.654,14.905,dressed())
    block(A-6.293,A+6.293,H-.107,H+.417,12.799,15.295,dressed())
    for z,h,w,d,m in [(12.91,.143,12.933,1.16,old),(13.071,.171,12.735,1.058,light),
                      (13.236,.148,12.416,1.104,light),(15.067,.184,12.632,1.098,old),
                      (15.206,.097,12.799,1.224,light),(15.326,.147,12.933,1.354,light),
                      (15.427,.047,12.791,1.281,old)]:
        box((A,H-(.269 if z>14 else .071),z),(w,d,h),m)
    # Dark drip kerf underneath the cap where the projecting slab returns.
    for z,d,t in [(14.988,.622,.044),(15.018,.716,.036),(13.306,.314,.044)]:
        box((A,H-.031-d*.5,z),(11.989,d,t),worn())
    for s in (-1,1):
        cap(A+s*5.94,H-.038,13.109,.81,1.257,2.021,.04,light)
        cap(A+s*5.94,H-.154,13.322,.572,1.058,1.62,.028,old)
    finish('Auditorium · colonnade and ashlar attic')

@lru_cache(None)
def copper(i):
    # Verdigris varies across sheets and along seams. The meridians carry
    # actual raised hems so a glint follows the camera over the dome.
    ma,nt,bs=base('Weathered copper %d'%i,'#6c796f',.45,.49)
    scale=(.85,.91,.98,1.04,1.12)[i]
    noise=noise_tex(nt,1.72,6)
    weather=ramp(nt,noise,rgb('#494d45',scale),rgb('#95ac98',scale),.226,.686)
    flecks=noise_tex(nt,19.7,5)
    oxide=ramp(nt,flecks,(.53,.49,.48,1),(1.24,1.25,1.23,1),.311,.665)
    join(nt,tint(nt,weather,oxide,.76),bs)
    join(nt,ramp(nt,noise,(.23,.23,.23,1),(.70,.70,.70,1),.246,.689),bs,0,'Roughness')
    bump(nt,bs,flecks,.26,.003)
    return ma

@prototype
def drum_bay(kind):
    # Apothem 10.32 m. Project the bond within each wall's own plane.
    brickwork=fired('#8c4539')
    casing=granite('#735245')
    edge=mat('#5b4e47',.48,.29,.49)
    half=10.32*tan(pi/8)
    block(-half,half,0,1.37,15.57,22.74,brickwork)
    for z,w,h,d,m in [(16.72,.07,.17,.099,casing),(21.975,.039,.097,.096,casing),
                      (22.08,.042,.105,.114,brickwork),(22.524,.054,.805,.14,brickwork),
                      (22.935,.063,.061,.155,casing),(23.017,.094,.136,.221,brickwork),
                      (23.125,.117,.108,.277,brickwork),(23.249,.145,.132,.345,brickwork),
                      (23.351,.154,.081,.369,casing),(23.417,.175,.065,.422,edge)]:
        block(-half-w,half+w,-d,.093,z-h/2,z+h/2,m)
    for i in range(-10,11):
        x=i*.401
        r=.19 if i%4 else .183
        for t,depth,m in [(r+.022,.158,casing),(r,.193,brickwork if i%4 else limestone())]:
            relief([(x,22.53-t),(x+t,22.53),(x,22.53+t),(x-t,22.53)],-depth,-.111,m)
        if i%4:
            relief([(x,22.408),(x+.122,22.53),(x,22.652),(x-.122,22.53)],-.20,-.174,casing)
    for j in range(-19,20):
        box((j*.223,-.236,23.169),(.111,.097,.127),casing)

def dome():
    metal=mat('#49534e',.411,.61,.48)
    red=fired()
    for i in range(8):
        a=pi*i/4
        place(drum_bay('inlaid diamonds'),(A+10.32*sin(a),CY-10.32*cos(a),0),a)
    def octagon(z,h,r,m):
        radius=r/cos(pi/8)
        slab([(A+radius*cos(pi/8+i*pi/4),CY+radius*sin(pi/8+i*pi/4)) for i in range(8)],z,z+h,m)
    octagon(15.661,7.413,10.207,red)
    octagon(23.142,.239,10.353,red)
    octagon(23.36,.041,10.417,metal)
    lathe(A,CY,[(23.371,10.29),(23.483,10.198),(23.592,10.057),(23.689,10.057),
                (23.739,9.966),(23.751,9.832),(23.893,9.747),(23.987,9.747),
                (24.035,9.617),(24.048,9.448),(24.155,9.448),(24.244,9.329),
                (24.315,9.272),(24.318,9.19),(24.391,9.15)],metal,160)
    # Spherical segment, with its spring above the two circular steps.
    R=(9.15**2+5.084**2)/(2*5.084)
    theta=asin(9.15/R)
    def surface(a,b,step=0):
        r=(R+step)*sin(b)
        return A+cos(a)*r,CY+sin(a)*r,29.475-R+(R+step)*cos(b)
    rnd=random.Random(781)
    n=76
    for j in range(n):
        a=tau*j/n
        verts=[surface(a+du*tau/n,theta*k/32) for k in range(1,33)for du in (0,.25,.5,.75,1.)]
        material=copper(rnd.choice((0,1,2,2,2,3,3,4)))
        mesh(verts,[(p,p+5,p+6,p+1) for p in range(len(verts)-5) if p%5!=4],material)
        face([surface(a,0)]+verts[:5],material)
        path=[surface(a,theta*k/32,.017) for k in range(1,33)]
        carving(path,[.006+.016*min(1,k/11) for k in range(32)],metal,7)
        for k in [8,16,24]:
            # Short overlaps vary with the length of the sheet.
            b=theta*(k+(j%2)*.83)/32
            carving([surface(a+u*tau/(n*4),b,.005) for u in range(5)],.0058,metal,5)
    lathe(A,CY,[(29.439,.374),(29.479,.302),(29.484,.19),(29.5,.064)],metal,48)
    finish('Auditorium · octagonal drum and standing seams')

@prototype
def gable(kind):
    # U runs across the gable. The glass lights culminate in a segmental arch.
    red=fired()
    grey=granite('#bdaea0')
    stone=dressed()
    cover=mat('#995038',.712,.0,.63)
    rib=mat('#ac5a39',.709,.013,.44)
    purlin=mat('#58453b',.631,.085,.46)
    w=8.63;rise=4.996;z=15.876;h=z+rise
    block(-10.706,10.706,0,.468,12.21,z,red)
    relief([(-w,z-.025),(w,z-.025),(0,h)],0,.468,red)
    # The wall stops at the coping. Behind it the roof is clay, with
    # exposed barrel tiles and a central saddle at each re-entrant angle.
    block(-10.54,10.54,.42,6.811,12.231,15.54,red)
    for s in (-1,1):
        for dz,r,th,m in [(-.05,.164,.436,grey),(.072,.341,.551,stone),(.239,.052,.586,worn())]:
            u=(0,.233,h+dz);v=(w*s,.233,z+dz)
            beam(u,v,th,r,m)
            a=(s*w,.233,z+dz);b=(s*10.83,.233,z+dz)
            beam(a,b,th,r,m)
        # Narrow coping joints, laid normal to the slope.
        for j in range(1,9):
            u=j*w/9
            a=(s*u,-.047,h+.217-j*rise/9)
            b=(s*(u-.179),-.047,h-.09-j*rise/9)
            cyl(a,b,.008,grey,5)
        # Clay tiles meet the octagon where its diagonal facets cut the roof.
        base=.441
        top=(0,base,h-.214);edge=(w*s,base,z-.214)
        quad(edge,(w*s,8.63,z-.214),(0,8.63,h-.214),top,cover)
        for i in range(36):
            y=base+i*.231
            cyl((w*s,y,z-.196),(0,y,h-.196),.081,rib,8)
        for i in range(1,20):
            x=i*w/20
            cyl((x*s,.46,h-.162-i*rise/20),(x*s,8.63,h-.162-i*rise/20),.013,purlin,5)
        box((s*9.684,.55,z-.327),(1.991,1.024,.31),red)
    cyl((0,.08,h-.048),(0,7.73,h-.048),.149,rib,12)
    # Lower lights are screened by service ducts on the south return.
    frame=mat('#433631',.46,.44,.43)
    glass=glazing('#4d5a68',.171,.248,.115,.013)
    f=Front(0,0)
    def head(x):return 7.884+sqrt(7.295**2-x*x)
    for i in range(-2,3):
        x=i*2.026
        for bottom,upper in [(7.454,False),(11.487,True)]:
            if not upper and kind=='south':continue
            a,b=x-.751,x+.751
            top=lambda u:head(u) if upper else 11.03
            for d,m in [(.034,'#2c2725'),(.068,glass)]:
                pts=[(a,bottom),(b,bottom)]+[(b-(b-a)*k/8,top(b-(b-a)*k/8))for k in range(9)]
                relief(pts,-d,-d+.023,m)
            for j in range(5):
                u=a+(b-a)*j/4
                f.box(u,.11,(bottom+top(u))/2,.053 if j in (0,4) else .03,.114,top(u)-bottom,frame)
            t=bottom
            while t<min(top(a),top(b))-.125:
                f.box(x,.106,t,1.51,.117,.039,frame)
                t+=.597
            f.box(x,.081,bottom-.116,1.724,.328,.162,grey)
            for j in range(6):
                u=a+(b-a)*j/6;v=a+(b-a)*(j+1)/6
                beam((u,-.111,top(u)),(v,-.111,top(v)),.118,.083,frame)
                beam((u,-.029,top(u)+.135),(v,-.029,top(v)+.135),.108,.194,red)
    for i in (-1,1):
        x=i*10.11
        for z in (6.535,11.595):
            f.box(x,.062,z,.771,.141,1.85,frame)
            f.box(x,.14,z,.643,.027,1.695,glass)
            f.box(x,.167,z,.048,.074,1.701,frame)
            for k in range(3):f.box(x,.179,z+(k-1)*.466,.639,.066,.06,frame)

def shell():
    from heritage_blocks import sash,door
    clay=fired()
    grey=sett('#a59988',1.244,.453,.5,'xy',.009,.17)
    # The side transepts are wider than the forehall and stop short of the stage.
    block(A-10.59,A+10.59,H+6.95,H+44.27,-.17,12.759,clay)
    block(A-14.83,A+14.83,CY-14.091,CY+14.12,-.12,12.55,clay)
    block(A-10.531,A+10.531,CY-10.605,CY+10.675,12.441,15.558,clay)
    block(A-10.311,A+10.311,CY-10.309,CY+10.324,15.119,15.601,mat('#8f4b3a'))
    block(A-10.738,A+10.738,H-.15,H+44.39,-.128,1.893,grey)
    block(A-14.99,A+14.99,CY-14.224,CY+14.242,-.117,1.699,grey)
    for i,d in enumerate([14.423,15.,14.523,15.]):
        a=i*pi/2
        x=A+sin(a)*d;y=CY-cos(a)*d
        place(gable('south' if not i else 'transept'),(x,y,0),a)
        f=Front(x,y,a)
        if i in (1,3):
            f.box(0,-.59,6.457,21.389,1.181,12.953,clay)
            f.box(0,-.017,1.031,21.434,.215,2.097,grey)
            for j in range(-2,3):
                f.put(sash('stone',1.568,3.41,4,j%5),j*2.026,.062,2.499)
            for s in (-1,1):
                f.box(s*12.357,-1.793,6.275,3.534,3.389,12.697,clay)
                f.box(s*12.357,-1.837,12.694,3.825,3.763,.288,grey)
                f.put(door('side',1.849,3.016),s*12.357,.024,.312)
                f.put(sash('stone',1.027,1.967,2,2),s*12.357,.032,8.04)
                f.box(s*12.357,.462,.073,2.783,1.172,.201,grey)
                f.box(s*12.357,.26,.219,2.746,.782,.17,grey)
                f.rod((s*9.587,.146,.072),(s*9.587,.146,15.71),.077,'#6c483d')
        for s in (-1,1):
            # Low, nearly flat terraces under the hipped returns.
            f.box(s*12.687,-1.777,12.419,4.111,4.266,.327,'#544d45')
            f.box(s*12.707,-.097,12.791,4.177,.427,.697,clay)
            f.box(s*12.707,-.119,13.149,4.366,.531,.191,grey)
            for k in range(8):
                x=5.26+.389*k
                f.rod((s*x,-1.108,15.712),(s*x,-x,15.661-(x-4.39)*.486),.16,'#99462c')
    for s in [-1,1]:
        for a in (-pi/2,pi/2):
            f=Front(A+10.594*sin(a),CY+s*18.73,a)
            for j in [-1,1]:
                for k in range(2):
                    f.put(sash('stone',1.091,2.771,2,k),j*1.659,.04,3.243+4.7*k)
    f=Front(A,H+44.27,pi)
    for j in range(-3,4):
        if j:f.put(sash('stone',1.485,2.853,3,j%3),j*2.86,.01,2.27)
        else:f.put(door('dark',2.517,3.26),0,.022,.416)
        f.put(sash('stone',1.481,2.691,3,(j+1)%5),j*2.86,.01,7.857)
    block(A-10.76,A+10.76,H+36.31,H+44.43,12.642,12.984,dressed())
    block(A-10.17,A+10.17,H+36.37,H+43.956,12.894,12.994,'#625955')
    # Ducts observed on the flat portico roof.
    steel=mat('#958d84',.427,.37,.56)
    for s in [-1,1]:
        for d in [1.6,4.71]:
            x=A+s*d
            block(x-1.592,x+1.592,H+5.556,H+6.572,12.773,13.715,steel)
            block(x-.541,x+.528,H+4.537,H+6.385,12.756,13.816,steel)
            for j in range(7):box((x,H+4.504,12.925+.107*j),(1.02,.041,.059),'#645b50')
    finish('Auditorium · cruciform plan, transepts and service terrace')

def standard(x,y):
    stone=speckle()
    metal=mat('#332f28',.347,.71,.481)
    cap(x,y,.843,1.222,1.172,.281,.024,stone)
    cap(x,y,1.117,1.288,1.216,.087,.024,stone)
    lathe(x,y,[(1.197,.375),(1.24,.382),(1.27,.306),(1.319,.269),(1.348,.111),
               (1.417,.089),(2.914,.081),(2.936,.22),(3.024,.224),(3.056,.159),
               (3.132,.1),(3.253,.144),(3.303,.131)],metal,24)
    for c,s in ring(4):
        a=x+.15*(c-s);b=y+.15*(c+s)
        cyl((a,b,1.289),(a,b,2.984),.031,metal,9)
    for z in (1.323,2.743,2.854,2.964):
        box((x,y,z),(.383,.383,.046),metal)
    ball((x,y,3.476),(.223,.223,.23),glow('#ede0c0',.193),28)

def pole(x,y,flag):
    edge=granite('#c6b8a7')
    steel=mat('#8b8886',.371,.751,.455)
    cap(x,y,.846,2.72,2.733,.132,.034,edge)
    lathe(x,y,[(.957,1.133),(1.119,1.142),(1.152,.945),(1.29,.923),(1.382,.796),
              (1.558,.735),(1.929,.679),(2.596,.562),(2.746,.576),(2.793,.68),
              (2.903,.692),(2.978,.636),(3.181,.641),(3.269,.47),(3.417,.223)],edge,40)
    cyl((x,y,3.114),(x,y,20.52),.085,steel,20,.047)
    cyl((x+.114,y+.018,3.131),(x+.04,y,20.34),.007,'#675c54',6)
    ball((x,y,20.464),(.132,.132,.153),steel,18)
    if not flag:return
    finish('West standard and pedestal')
    # Cloth hangs to the lee of the western pole. Keep proportions at the hoist.
    red=mat('#c11c18',.735,0,.244)
    gold=mat('#f0c247',.761,0,.257)
    # Build the star centres, folds and hems on a single animated surface.
    # The displaced positions remain attached to the hoist along the full edge.
    from arbour import breeze
    from timeline import TAKES
    coords=[]
    def p(u,v,d=0):
        coords.append((u,v,d))
        return position(u,v,d,0)
    def position(u,v,d,t):
        speed=breeze(t,x,y)
        phase=u*8.8+1.572*v-t*5.37
        wave=u*(.163*sin(phase)+.078*sin(phase*2.03+1.5*v+t))
        reach=1.347+.154*speed+.103*v
        drop=1.487-.284*speed
        return (x+.087+u*reach-.71*wave+.716*d,
                y-.023+u*(1.051+.217*speed+.141*v)+.681*wave-.697*d,
                20.089-1.557*v-drop*u-.151*sin(pi*u)+.086*u*sin(phase+.53*v))
    nx,ny=54,36
    mesh([p(i/nx,j/ny)for j in range(ny+1)for i in range(nx+1)],
         [(i,i+1,i+2+nx,i+1+nx) for i in range(ny*(nx+1)) if i%(nx+1)<nx],red)
    for i,(a,b,r) in enumerate([(5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)]):
        ang=atan2(5-b,5-a) if i else -pi/2
        edge=[]
        for j in range(10):
            q=ang+j*pi/5
            rr=r if j%2==0 else .382*r
            edge.append(((a+rr*cos(q))/30,(b+rr*sin(q))/20))
        for j in range(10):
            # Subdivide the large star so its points follow the local curvature.
            a1,b1=edge[j];a2,b2=edge[(j+1)%10]
            n=4 if not i else 1
            for k in range(n):
                lo,hi=k/n,(k+1)/n
                def st(c,t):return p(a/30+(c[0]-a/30)*t,b/20+(c[1]-b/20)*t,.011)
                face([st((a1,b1),lo),st((a1,b1),hi),st((a2,b2),hi),st((a2,b2),lo)],gold)
    me=finish('Flag · wind from the southwest',False)
    flag=place(me,(0,0,0))
    if not float(os.getenv('WIND','1')):return
    flag.shape_key_add(name='Basis',from_mix=False)
    from sys import argv
    shot=argv[argv.index('--')+1] if '--' in argv else 'hall'
    for k in range(-3,TAKES.get(shot,(None,78))[1]+6,3):
        key=flag.shape_key_add(name='Breeze %d'%k,from_mix=False)
        key.data.foreach_set('co',[n for c in coords for n in position(*c,k/24)])
        for j,val in [(-3,0.),(0,1.),(3,0.)]:
            key.value=val
            key.keyframe_insert(data_path='value',frame=k+j)

def steps():
    cut=granite('#ada08d')
    edge=granite('#bfb1a3')
    base=sett('#a69483',1.613,.406,.5,'xy',.008,.13)
    paving=paved('#a59688','#b9b0a0',1.053,.588,.005,.5)
    # Lower flight, intermediate terrace, upper flight and two lamp standards.
    def flight(y,z,w,n,rise,going):
        for j in range(n):
            cy=y+(j+.5)*going
            ht=z+rise*(j+1)
            nosing=y+j*going
            cap(A,cy,-.021,w,going+.003,ht+.012,.009,granite('#9c9085'))
            box((A,nosing-.002,ht-.091),(w,.019,.017),granite('#675d56'))
            for k in range(11):
                x=(k-5+(j%2)*.49)*w/11
                box((A+x,cy,ht-.008),(.009,going,.004),'#655d54')
                box((A+x,nosing-.003,ht-rise*.5),(.009,.006,rise-.015),'#655d54')
            cap(A,cy-.008,ht-.063,w+.014,going+.057,.062,.015,granite('#b8ab9e'))
    flight(H-9.883,.01,17.133,5,.167,.401)
    block(A-9.442,A+9.442,H-7.923,H-3.85,.0,.845,paving)
    flight(H-4.025,.845,14.329,7,(FLOOR-.845)/7,.395)
    block(A-7.198,A+7.198,H-1.262,H+1.671,.0,FLOOR,paving)
    for s in (-1,1):
        x=A+s*9.087
        for j in range(5):
            xx=A+s*8.925
            box((xx,H-9.685+.405*j,.163+.081*j),(.792,.427,.317+.164*j),cut)
        beam((x,H-9.952,.247),(x,H-7.898,1.094),1.043,.142,edge)
        standard(x,H-7.516)
        pole(A+s*20.638,H-8.951,s<0)
        x=A+s*8.379
        block(x-1.21,x+1.21,H-4.041,H+.396,.0,FLOOR-.195,base)
        cap(x,H-1.84,FLOOR-.213,2.599,4.541,.131,.024,cut)
        cap(x,H-1.84,FLOOR-.097,2.723,4.672,.193,.029,edge)
        x=A+s*7.941
        cyl((x,H-.164,2.165),(x,H-.164,2.755),.165,'#862219',16)
        cyl((x,H-.164,2.72),(x,H-.164,2.806),.177,'#5c3927',16)
    finish('Auditorium · two flights, globe standards and flagstaffs')

def auditorium():
    portico()
    shell()
    dome()
    steps()
    deodar(A-13.612,H-1.865,14.626,481)
    deodar(A+13.482,H-1.794,17.206,784)

def deodar(x,y,Ht,seed):
    """A tiered cedar on either side of the steps. Each limb carries
    horizontal fans whose branch tips droop away from the older wood.
    """
    from arbour import Wood,horiz,UP
    from blades import leaf_mesh
    from canopy import motion
    if os.getenv('TREES')=='none':return
    if os.getenv('TREES','proxy')=='proxy':
        tree(x,y,Ht,'pine',.855)
        return
    rnd=random.Random(seed);U=rnd.uniform
    wood=Wood(U)
    sprays=[[] for _ in range(4)]
    phase=U(0,tau)
    def stem(t):return UP*(t*Ht)+horiz(phase+t*.97)*(.47*t)+horiz(8*t)*.134
    trunk=[-.022,0,.026,.065]+[.102+i*.894/22 for i in range(23)]
    wood.stem([stem(t)for t in trunk],[.57,.43,.349,.297]+[.287*(1-t)**.78 for t in trunk[4:]],14,0,.083)
    for j in range(14):
        t=j/14
        h=.103+.916*t+U(-.016,.016)
        angle=phase+2.729*j
        for k in range(5):
            if rnd.random()<.087:continue
            a=angle+tau*k/5+U(-.443,.443)
            group=int((a%tau)*4/tau)
            d=horiz(a);side=horiz(a+pi/2)
            base=stem(h+U(-.014,.013))
            reach=U(4.69,6.961)*(1-t**1.53)**.788
            lift=U(.091,.286)*(.31+t)+.046
            sag=U(.049,.152)
            bend=U(-.19,.21)
            def limb(q):
                return base+reach*(d*q+side*(q*q*bend)+UP*(lift*q+sag*(.37*sin(q*pi)-1.04*q**3)))
            radius=.028+.071*(1-t)*U(.722,1.084)
            wood.stem([limb(q/9) for q in range(10)],[radius*(1-.945*q/9)for q in range(10)],7,0,.112)
            count=int(8.+3.72*reach)
            for i in range(count):
                u=.158+.842*(i+U(.074,.981))/count
                s=1 if i%2 else -1
                ray=d*U(.297,.664)+side*(s*U(.59,.988))
                L=U(.122,.317)*reach*(1.-.921*u**2)+.172
                p=limb(u)
                drop=U(.06,.45)
                def off(v):
                    return p+L*(v*ray+UP*(v*.32-drop*v**2-.24*v**4))
                wood.stem([off(q/3)for q in range(4)],[.022,.014,.009,.003],4,1)
                m=int(6+L*8.14)
                for q in range(m):
                    v=(q+U(.067,1.041))/m
                    b=off(v)
                    a1=a+s*U(.078,1.97)
                    e=U(.12,.71)-v*v*1.09
                    size=U(.193,.451)
                    shade=rnd.choices([0,1,2,3,4],[2,1,4,1,4])[0]
                    sprays[group].append((*b,a1-pi/2,e,U(-1.2,1.2),size,shade))
                    if v>.18:
                        sprays[group].append((*b,a1-pi/2+s*U(.28,1.43),e-U(.23,.77),U(-1.4,1.4),size*.91,shade))
    # Narrow sprays on the leader break the blunt top silhouette.
    for j in range(9):
        t=.923+j*.009
        a=phase+2.424*j
        p=stem(t)
        d=horiz(a)*U(.38,1.13)*(1.091-j*.094)
        q=p+d+UP*.31
        wood.stem([p,p+.36*d+UP*.203,q],[.017,.012,.003],5,1)
        for i in range(28):
            b=p.lerp(q,U(.088,.982))
            sprays[j%4].append((*b,a+U(-3.,.4),U(-.33,.72),U(-.9,.9),U(.187,.346),i%5))
    place(wood.build('pine','Deodar'),(x,y,.857))
    for group,tips in enumerate(sprays):
        me=leaf_mesh('pine',tips,1,seed+group)
        ob=place(me,(x,y,.857))
        motion([ob],(x,y),54,Ht,False,phase,.011,84,group)
