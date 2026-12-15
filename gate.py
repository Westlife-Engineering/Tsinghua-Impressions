"""Through the Old Gate, late afternoon. Local +Y points to the hall."""
from studio import *


def relief(path,y0,y1,m):
    """Extrude a profile in the facade plane."""
    n=len(path)
    verts=[(x,y,z) for y in (y0,y1) for x,z in path]
    mesh(verts, [tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],m)


def arc(x,y,z,r,R,d,m,n=48):
    for j in range(n):
        a=pi*j/n
        b=pi*(j+1)/n
        relief([(x+u*cos(v),z+u*sin(v)) for u,v in ((r,a),(R,a),(R,b),(r,b))],y-d/2,y+d/2,m)


def caparch(x,z,r,w,h,d,m,n=48):
    """Solid field above an opening. Leave the spring line free."""
    for j in range(n):
        a=pi*j/n
        b=pi*(j+1)/n
        u,v=x+r*cos(a),x+r*cos(b)
        relief([(v,z+r*sin(b)),(u,z+r*sin(a)),(u,h),(v,h)],-d/2,d/2,m)
    for s in (-1,1):
        box((x+s*(w+r)/2,0,(h+z)/2),(w-r,d,h-z),m)


def tiers(x,y,w,d,z,steps,m):
    for extra,h in steps:
        box((x,y,z+h/2),(w+2*extra,d+2*extra,h),m)
        z+=h


def turned(x,y,zr,m,n=48):
    for (z0,r0),(z1,r1) in zip(zr,zr[1:]):
        cyl((x,y,z0),(x,y,z1),r0,m,n,r1)


def bead(x,y,z,r,m,rr=1):
    cyl((x,y+.025,z),(x,y-.018,z),r,m,32)
    cyl((x,y-.018,z),(x,y-.04,z),r,m,32,r*.84)
    cyl((x,y-.041,z),(x,y-.052,z),r*.67,m,32,r*.61)


def calligraphy():
    # Freehand brush centre-lines of the three characters of the inscription.
    # Stroke width is measured in a local 100-unit square.
    ink=mat('#201f26',.88)
    yz=-.662
    for x in (-1.075,0,1.075):
        box((x,-.614,7.005),(1.068,.08,.635),ivory)
        for s in (-1,1):
            for h in (6.735,7.275):
                cyl((x+s*.501,-.65,h),(x+s*.501,-.669,h),.012,brass,12)
    def brush(x,strokes):
        for path in strokes:
            pts=[]
            for a,b,w in path:
                pts.append(((x+(a-50)*.0052,yz,7.005+(50-b)*.0054),w*.00262))
            for p,r in pts:
                ball(p,(r,.008,r),ink,12)
            for (p,r),(q,u) in zip(pts,pts[1:]):
                dx=q[0]-p[0]
                dz=q[2]-p[2]
                l=hypot(dx,dz)
                dx,dz=dx/l,dz/l
                relief([(c[0]-dz*a,c[2]+dx*a) for c,a in ((p,-r),(q,-u),(q,u),(p,r))],yz-.003,yz+.006,ink)
    brush(1.075,[
        [(17,14,4),(27,22,15),(21,26,5)],[(17,33,1),(20,42,13),(16,52,4)],
        [(16,71,8),(20,80,15),(26,89,6)],[(15,77,4),(17,57,3),(30,30,2)],
        [(47,5,6),(57,10,17),(53,42,14)],[(35,21,5),(45,19,10),(64,13,14),(72,15,6)],
        [(36,32,5),(66,25,10),(72,25,5)],[(30,45,4),(37,44,9),(80,36,12),(90,38,9)],
        [(41,48,4),(45,57,11),(42,88,12),(45,93,6)],[(45,52,6),(66,47,11),(72,53,15),(72,83,13),(68,92,12),(62,86,5),(56,82,1)],
        [(46,64,4),(64,60,9)],[(45,74,3),(63,72,10)]])
    brush(0,[
        [(31,8,4),(39,12,14),(43,32,11)],[(58,4,7),(68,11,14),(60,27,10),(55,32,2)],
        [(23,19,2),(29,24,10),(70,17,11),(76,18,7)],
        [(23,38,4),(32,38,11),(73,31,12),(79,35,6)],[(20,50,3),(25,56,12),(72,48,10),(78,43,5)],
        [(9,68,3),(16,72,10),(33,66,12),(79,57,13),(90,60,11)],
        [(27,41,8),(35,60,12)],[(68,37,13),(63,59,10)],
        [(30,78,3),(35,82,10),(65,74,11),(74,76,6)],[(47,33,8),(51,39,13),(52,78,15),(51,94,10),(49,98,2)]])
    brush(-1.075,[
        [(16,10,3),(20,20,13),(16,39,11),(15,73,13),(19,86,12),(21,90,5)],
        [(27,10,6),(34,13,12),(67,6,12),(77,10,17),(79,20,17),(76,44,15),(77,76,17),(73,88,19),(67,94,11),(58,84,6)],
        [(19,82,5),(24,86,9),(70,83,11)],[(42,13,8),(46,20,13),(44,36,12)],
        [(28,25,4),(34,26,9),(61,20,8)],[(22,37,4),(29,38,9),(68,31,10)],
        [(30,45,6),(35,58,9),(55,53,8)],[(35,45,5),(56,41,10),(60,44,11),(55,52,7)],
        [(47,53,8),(36,69,10),(20,79,3)],[(41,66,8),(42,77,11),(51,71,1)],
        [(48,58,6),(58,71,9),(71,76,4)],[(65,51,10),(58,63,5)]])
    for x,chars in ((-1.415,'那桐'),(1.445,'宣統辛亥')):
        for j,c in enumerate(chars):
            if c=='統':
                for path in [[(3,1),(1,4),(3,4)],[(4,2),(1,6),(4,5),(4,6)],
                             [(2,6),(2,10)],[(1,7),(0,9)],[(3,7),(4,9)],[(7,0),(8,2)],
                             [(5,2),(10,2)],[(7,2),(5,5),(9,4)],[(9,3),(10,5)],
                             [(6,5),(6,8),(4,10)],[(8,5),(8,9),(10,9),(10,8)]]:
                    carving([(x+(a-5)*.0087,-.659,7.185-j*.13+(5-b)*.0094) for a,b in path],.004,ink)
            else:
                label(c,(x,-.659,7.185-j*.13),.107,ink,depth=.004)
    for z in (6.925,6.814):
        box((-1.415,-.657,z),(.088,.006,.084),'#a75848')
        for i in range(4):
            box((-1.441+i*.017,-.662,z),(.006,.005,.064-i*.008),'#dca294')


def gate():
    # Central barrel and the recessed spandrels under the tablet.
    caparch(0,4.24,1.68,2.08,6.54,1.08,ivory)
    arc(0,0,4.24,1.724,1.82,1.135,cream)
    arc(0,0,4.24,1.818,1.867,1.176,ivory)
    arc(0,0,4.24,1.86,1.953,1.138,cream)
    arc(0,0,4.24,1.943,1.996,1.213,ivory)
    relief([(-.114,5.857),(.114,5.857),(.208,6.404),(-.208,6.404)],-.68,.64,cream)
    bead(0,-.69,6.195,.087,ivory)
    box((0,0,6.438),(.49,1.42,.078),ivory)
    tiers(0,0,4.13,1.13,6.46,[(.075,.046),(.015,.062),(.075,.055)],ivory)
    box((0,0,7.009),(4.34,1.19,.78),cream)
    calligraphy()
    for s in (-1,1):
        box((s*1.865,0,2.12),(.37,1.092,4.24),ivory)
        box((s*1.88,0,.394),(.51,1.365,.81),granite)
        tiers(s*1.86,0,.368,1.1,3.937,[(.005,.049),(.065,.055),(.071,.185),(.101,.058)],cream)
        box((s*1.876,0,2.439),(.20,1.143,3.015),cream)
        box((s*1.914,0,6.003),(.071,1.19,.87),ivory)
        box((s*1.36,0,6.33),(1.15,1.16,.069),ivory)
        x=3*s
        # Rusticated pilasters. The little setback between raised brick courses
        # continues all the way round the sides and into the central arch.
        box((x,0,3.976),(2.022,1.25,6.952),bluebrick)
        for j in range(12):
            box((x,0,1.167+.465*j),(2.098,1.343,.411),bluebrick)
        tiers(x,0,2.1,1.39,0,[(.10,.741),(.057,.117),(.014,.093)],granite)
        tiers(x,0,2.07,1.47,6.542,[(.045,.069),(.01,.22),(.082,.085)],cream)
        for sign in (1,-1):
            y=sign*1.065
            box((x,y,1.021),(1.818,.987,2.042),granite)
            box((x,y,2.104),(1.832,1.014,.165),granite)
            for px in (-.646,.646):
                box((x+px,sign*1.567,.991),(.038,.035,1.527),granite)
            for pz in (.238,1.744):
                box((x,sign*1.567,pz),(1.281,.035,.039),granite)
            for dx in (-.408,.408):
                u=x+dx
                turned(u,y,[(2.18,.355),(2.214,.377),(2.264,.378),(2.306,.327),(2.342,.331),
                            (2.373,.308),(4.546,.297),(6.183,.265),(6.206,.3),(6.237,.30),
                            (6.259,.268),(6.412,.275),(6.46,.326),(6.492,.34)],ivory)
                box((u,y,6.553),(.778,.76,.142),cream)
            tiers(x,y,1.567,.846,6.62,[(.053,.043),(.005,.104),(.061,.04),(.011,.101),(.063,.053),(.014,.075),(.084,.061)],ivory)
            box((x,y,7.283),(1.472,.819,.391),bluebrick)
        # The tall paired projections in the cornice and little sash medallions.
        for z,w,d in [(7.46,2.146,1.61),(7.52,1.575,3.026)]:
            tiers(x,0,w,d,z,[(0,.063),(.055,.055),(.118,.061),(.161,.066),(.195,.101),(.263,.084),(.264,.113),(.329,.075)],cream)
        box((x,0,8.728),(1.122,1.929,1.002),cream)
        tiers(x,0,1.13,1.922,8.933,[(.056,.147),(-.024,.389)],ivory)
        bead(x,-1.039,8.998,.112,ivory)
        for dx in (-.106,0,.106):
            box((x+dx,-.983,8.77),(.029,.049,.254),ivory)
            ball((x+dx,-.986,8.654-abs(dx)),(.026,.026,.05),cream)
        wing(s)
    tiers(0,0,8.27,1.287,7.382,[(.015,.088),(.097,.056),(.132,.173),(.17,.056),(.22,.094),(.26,.115),(.3,.043),(.344,.067)],cream)
    box((0,0,8.55),(7.003,1.452,1.153),cream)
    tiers(0,0,7.171,1.48,8.763,[(.067,.186),(-.007,.156)],ivory)
    box((0,0,9.161),(2.057,1.402,.153),cream)
    box((0,0,9.261),(.84,1.304,.158),ivory)
    cyl((0,0,9.29),(0,0,13.08),.048,brass,16,.026)
    ball((0,0,13.079),(.061,.061,.072),brass)


def wing(s):
    x=s*5
    caparch(x,2.641,.64,.964,3.949,.82,cream,24)
    for side in (-1,1):
        t=x+side*.81
        box((t,0,1.335),(.33,.835,2.67),cream)
        for i in range(4):
            box((t,0,.927+.485*i),(.36,.937,.447),ivory)
        box((t,0,.341),(.423,.981,.689),granite)
    for i in range(9):
        a,b=(pi*i/9+.013,pi*(i+1)/9-.013)
        def spoke(ang,r):
            return x+r*cos(ang),2.641+r*sin(ang)
        def limit(ang):
            return min(1.285/sin(ang),.967/abs(cos(ang)))
        pts=[spoke(a,.632),spoke(b,.632),spoke(b,limit(b))]
        for ang in (pi-atan(1.285/.967),atan(1.285/.967)):
            if a<ang<b:pts.append(spoke(ang,limit(ang)))
        relief(pts+[spoke(a,limit(a))],-.467,.467,ivory)
    x=s*6.441
    box((x,0,2.117),(.994,1.169,3.906),bluebrick)
    for j in range(6):
        box((x,0,.96+j*.486),(1.066,1.269,.447),bluebrick)
    tiers(x,0,1.075,1.289,0,[(.052,.697),(.014,.056)],granite)
    tiers(s*5.497,0,2.957,1.017,3.924,[(.021,.063),(.09,.089),(.104,.189),(.15,.064)],ivory)
    for y in (-.668,.668):
        box((x,y,3.639),(.493,.313,.793),cream)
        tiers(x,y,.513,.333,3.298,[(.042,.044),(.214,.056),(.111,.039)],ivory)
        for i in range(-2,3):
            box((x+i*.105,y,3.214),(.077,.259,.137),ivory)
    bead(x,-.823,3.779,.121,ivory)
    # Curved shoulders, horizontal spiral volutes and the diagonal seam.
    path=[(4.0*s,4.28),(6.662*s,4.28),(6.662*s,4.822),(5.83*s,4.907)]
    path.extend([(s*(5.753-1.789*sin(i*pi/38)),6.511-1.616*cos(i*pi/38)) for i in range(20)])
    relief(path,-.409,.409,cream)
    beam((s*3.961,-.414,4.296),(s*4.786,-.414,5.221),.197,.113,ivory)
    for sign in (-1,1):
        spiral=[]
        for j in range(81):
            a=j*.061*pi
            r=.418*(1-j/89)
            p=(x+s*r*cos(a),sign*.521,4.61+r*.754*sin(a))
            spiral.append(p)
        carving(spiral,[.055*(1-j/130) for j in range(81)],ivory,14)
        ball((x,sign*.4,4.591),(.409,.093,.309),cream,24)

# Distances are staged. Preserve the offset of the gate approach from
# the lawn and the hall, shifted eastward.
A=6.63
D=83.
H=D+122.


def camera(t):
    if t<9:
        u=t/9
        # Track the thickness of the reveal into shade, then lift to the lawn.
        x=-.912+1.46*(1-(1-u)**2.6)
        y=-17.27+20.93*u
        z=1.47+.24*u+.017*sin(t*5.7)
        pitch=.163+.091*sin(min(pi,t*.545))**2-.145*(.5-.5*cos(pi*max(0,min(1,(t-4.277)/2.574))))
        yaw=.051*(1-u)**2-.026*sin(u*pi)+.025*u
        look((x,y,z),(x+10*yaw,y+10,z+10*pitch),26.5-3.1*sin(pi*u)+10*u**3,.002*sin(3*t))
    else:
        u=(t-9)/7
        x=A-2.01+5.53*u
        y=D-5.89+5.732*u
        z=1.46+.646*u+.093*sin(pi*u)
        yaw=.103*(1-u)**2-.033*u
        pitch=.002+.106*u
        look((x,y,z),(x+yaw*20,y+20,z+pitch*20),33+22*(u*u*(3-2*u)))


def patina():
    # Lime deposits interrupted by fine vertical rain streaks on the stone.
    m,nt,bs=base('Gate · limewashed limestone','#e9e4d8',.74,0)
    co=join(nt,node(nt,'TexCoord'),node(nt,'VectorMath'),'Object')
    co.operation='MULTIPLY'
    co.inputs[1].default_value=(8.2,7.5,.591)
    streak=join(nt,co,node(nt,'TexNoise',Scale=1.65,Detail=5,Roughness=.721))
    t=ramp(nt,streak,'#a09178','#e9e5d9',.207,.392)
    a=ramp(nt,noise_tex(nt,2.43,7),'#aca490','#faf4e5',.234,.622)
    mix=node(nt,'MixRGB')
    mix.inputs[0].default_value=.39
    join(nt,t,mix,0,1)
    join(nt,a,mix,0,2)
    join(nt,mix,bs)
    bump(nt,bs,noise_tex(nt,45,3),.229,.004)
    return m


def materials():
    global ivory,cream,bluebrick,granite,brass,redbrick
    ivory=patina()
    cream=mat('#d7cfc1',.89,0,.47)
    bluebrick=brick('#575863',.246,.078)
    granite=stone('#afa998')
    brass=mat('#807569',.37,.48,.41)
    redbrick=brick('#995441',.292,.091)


def hall():
    x,y=A,H
    terracotta=mat('#a75336',.83,0,.8)
    copper=mat('#62716a',.6,.32,.64)
    rib=mat('#776f58',.55,.47,.36)
    bronze=mat('#46382d',.41,.48,.35)
    panel=mat('#302c28',.53,.25,.3)
    dark=glass('#251d17',.25)
    # Front arm of the Greek cross.
    box((x,y+11,6.187),(21.38,20,12.374),redbrick)
    box((x,y+17,6.986),(33.84,16.3,13.972),redbrick)
    box((x,y+28,6.099),(20.2,9.2,12.198),redbrick)
    box((x,y+17,13.98),(34.14,16.57,.283),cream)
    tiers(x,y+10.99,21.59,20,.02,[(.11,1.67),(.16,.22)],granite)
    tiers(x,y+10.987,21.49,20,10.369,[(.04,.193),(.166,.087),(.21,.121),(.29,.183)],cream)
    tiers(x,y+10.998,21.61,20,12.19,[(.09,.19),(.24,.115)],cream)
    # Side transept inclines, masonry ridges.
    for s in (-1,1):
        for t in (-1,1):
            u=x+s*16.8
            face([(x,y+17,18.979),(u,y+17,18.979),(u,y+17+t*8.25,14.02),(x,y+17+t*8.25,14.02)],terracotta)
            beam((u,y+17,19.062),(u,y+17+t*8.37,14.132),.656,.527,cream)
            for k in range(41):
                a=u-k*.16*s
                cyl((a,y+17,19.062),(a,y+17+t*8.27,14.064),.045,'#b56043',7)
        for j in range(5):
            a=x+s*(11.3+j*.972)
            box((a,y+8.805,6.6),(.66,.1,7.885),dark)
            box((a,y+8.784,6.6),(.066,.18,7.97),bronze)
    for j in range(-18,19):
        box((x+j*.57,y+.65,12.212),(.216,.478,.176),cream)
    # Raised gable tucked behind the attic.
    relief([(x-9.01,14.119),(x+9.01,14.119),(x,19.87)],y+3.3,y+11.2,redbrick)
    for s in (-1,1):
        beam((x,y+3.283,19.9),(x+9*s,y+3.283,14.205),.354,.354,cream)
        face([(x,y+3.4,19.776),(x+9*s,y+3.4,14.164),(x+9*s,y+17,14.164),(x,y+17,19.776)],terracotta)
        for k in range(40):
            yy=y+3.5+k*.185
            cyl((x,yy,19.81),(x+s*9,yy,14.199),.045,'#be7051',7)
    box((x,y+9.25,13.204),(21.47,12.036,1.877),redbrick)
    tiers(x,y+9.25,21.491,12.036,14.101,[(.082,.221)],cream)
    for s in (-1,1):
        box((x+s*9.876,y+3.209,14.125),(1.797,.385,.235),cream)
    # Drum, pale diamond tesserae and folded metal dome.
    cy=y+16.18
    drumbrick=redbrick.copy()
    drumbrick.name='Octagonal drum'
    for n in drumbrick.node_tree.nodes:
        if n.type=='MATH' and n.operation=='ADD':
            # Rotate the running bond on the diagonal face. The longitudinal
            # coordinate here must not collapse to a constant.
            drumbrick.node_tree.links.remove(n.inputs[1].links[0])
            n.inputs[1].default_value=0
    def octagon(z,h,r,m):
        vs=[(x+r*cos(a*pi/4+pi/8),cy+r*sin(a*pi/4+pi/8),v) for v in (z,z+h) for a in range(8)]
        mesh(vs,[[j,(j+1)%8,(j+1)%8+8,j+8] for j in range(8)]+[list(range(8,16))],m)
    octagon(11.85,10.93,11.17,drumbrick)
    octagon(21.668,.104,11.22,terracotta)
    octagon(22.636,.191,11.315,bronze)
    octagon(22.826,.197,11.31,copper)
    for i in range(8):
        co,si=cos(pi*i/4),sin(pi*i/4)
        for j in range(-2,3):
            a,b=x+10.339*co+j*1.69*si,cy+10.339*si-j*1.69*co
            face([(a,b,21.89),(a+.184*si,b-.184*co,22.1),(a,b,22.31),(a-.184*si,b+.184*co,22.1)],ivory)
    turned(x,cy,[(23.01,9.96),(23.299,9.92),(23.426,9.709),(23.73,9.679),(23.837,9.422)],copper,96)
    # Low spherical cap, with each seam modeled individually.
    profile=[(21.558+sqrt(9.857**2-r*r)*.733,r) for r in [9.355-i*.3598 for i in range(27)]]
    turned(x,cy,profile,copper,112)
    for j in range(84):
        a=j*tau/84
        prev=None
        for z,r in profile:
            p=(x+r*cos(a),cy+r*sin(a),z+.014)
            if prev:cyl(prev,p,.034,rib,5)
            prev=p
    turned(x,cy,[(28.74,.79),(28.89,.64),(29.01,.526),(29.076,.194)],rib)
    # Flights of steps interrupted by the crossing walkway.
    box((x,y-.75,.608),(17.52,7.185,1.235),granite)
    for j in range(5):
        box((x,y-6.11+j*.411,.088*(j+1)),(18.28,.415,.176*(j+1)),granite)
        box((x,y-6.291+j*.411,.176*(j+1)-.028),(18.275,.082,.039),cream)
    box((x,y-4.313,.981),(17.52,1.76,.304),granite)
    for k in range(6):
        box((x,y-3.243+.319*k,1.218+.079*k),(13.28,.321,.178+.158*k),granite)
        box((x,y-3.406+.319*k,1.297+.158*k),(13.28,.051,.031),cream)
    box((x,y-.461,1.74),(13.51,2.61,.569),granite)
    # Window and doorway furniture recesses.
    box((x,y+.905,6.312),(12.919,.351,8.765),cream)
    for dx in (-3.973,0,3.973):
        u=x+dx
        for h in (2.297,2.191,2.067):
            arc(u,y+.56,5.3,1.071,h/2+.129,.33,ivory,28)
        cyl((u,y+.611,5.3),(u,y+.583,5.3),1.081,dark,40)
        box((u,y+.526,3.643),(2.211,.253,3.31),panel)
        for s in (-1,1):
            box((u+1.214*s,y+.515,3.674),(.201,.402,3.379),ivory)
            box((u+s*.543,y+.39,3.66),(1.01,.104,3.3),bronze)
            for i in range(5):
                box((u+s*.53,y+.332,2.392+.618*i),(.743,.034,.48),panel)
            box((u+.139*s,y+.289,3.63),(.036,.044,.61),brass)
        box((u,y+.452,5.324),(2.493,.449,.21),cream)
        box((u,y+.573,8.92),(1.651,.404,1.966),dark)
        for j in range(-2,3):
            box((u+.299*j,y+.352,8.92),(.037,.171,2.027),bronze)
        tiers(u,y+.088,2.38,1.149,7.031,[(-.24,.157),(-.11,.273),(.01,.564),(.077,.094)],cream)
        for j in range(-6,7):
            box((u+j*.171,y-.486,7.679),(.071,.084,.626),ivory)
    # Four fluted Ionic columns with side volutes.
    for j in range(4):
        u=x+(j-1.5)*3.973
        v=y-1.028
        turned(u,v,[(1.902,.64),(2.156,.64),(2.211,.579),(2.305,.582),(2.385,.526),(2.466,.51),
                    (10.052,.46),(10.134,.511),(10.21,.58),(10.346,.644)],ivory,36)
        for i in range(18):
            a=i*tau/18
            cyl((u+.505*cos(a),v+.505*sin(a),2.416),(u+.458*cos(a),v+.458*sin(a),10.116),.029,cream,6)
        for s in (-1,1):
            bead(u+s*.507,v-.594,10.289,.196,cream)
        box((u,v,10.529),(1.386,1.304,.327),ivory)
    tiers(x,y-.374,13.288,2.657,10.671,[(.033,.158),(.179,.17),(.079,.745),(.123,.251),(.274,.154),(.252,.223),(.561,.202)],ivory)
    for j in range(-14,15):
        box((x+j*.462,y-2.058,12.124),(.235,.591,.262),cream)
    tiers(x,y-.393,12.989,2.186,12.541,[(.114,.222),(.069,.135),(-.059,1.693),(.031,.156),(.169,.12)],cream)
    for s in (-1,1):
        box((x+s*6.137,y-1.459,13.55),(.684,.141,2.08),ivory)
    box((x,y-1.452,13.52),(11.096,.198,1.483),ivory)
    for j in range(-3,4):
        box((x+j*1.557,y-1.555,13.52),(.015,.026,1.483),cream)
    for z in (12.861,13.123,13.928,14.187):
        box((x,y-1.546,z),(11.129,.047,.024),cream)
    # The stepped roof curb catches the light around the drum.
    turned(x,cy,[(23.147,9.994),(23.238,10.023),(23.339,9.907),(23.434,9.939)],rib,96)
    turned(x,cy,[(23.643,9.733),(23.742,9.749),(23.811,9.5)],rib,96)
    for s in (-1,1):
        # Paired masts and lamp standards.
        xx=x+s*16.
        turned(xx,y-4.8,[(0,.973),(.32,.973),(.388,.746),(.532,.681),(2.434,.455),(2.47,.563),(2.633,.593),(2.735,.473)],granite,24)
        turned(xx,y-4.8,[(2.69,.117),(17.616,.048),(17.677,.061)],brass)
        ball((xx,y-4.8,17.73),(.094,.094,.125),brass)
        lamp(x+8.069*s,y-4.239,1.232)
        for i in range(8):
            bush(x+s*(10.156+1.55*i),y-3.883,1.93,.776)


def lamp(x,y,z=0):
    lampmetal=mat('#304136',.47,.33,.27)
    turned(x,y,[(z,.217),(z+.09,.219),(z+.129,.145),(z+.561,.115),(z+.614,.093),
                (z+.687,.058),(z+3.906,.042),(z+3.996,.131),(z+4.045,.132)],lampmetal,12)
    ball((x,y,z+4.201),(.192,.192,.211),ivory,18)



def carving(path,r,m,n=10,closed=False):
    # Joined fillet for the raised marble work. Adjacent rings are shared.
    a=[Vector(t) for t in path]
    p=[]
    L=len(a)
    for k,v in enumerate(a):
        d=(a[(k+1)%L if closed else min(L-1,k+1)]-a[(k-1)%L if closed else max(k-1,0)]).normalized()
        u=Vector((0,1,0)).cross(d).normalized()
        if u.length<.5:u=Vector((1,0,0)).cross(d).normalized()
        w=d.cross(u)
        b=r[k] if isinstance(r,list) else r
        for c,s in ring(n):p.append(v+b*(c*u+s*w))
    faces=[]
    for k in range(L if closed else L-1):
        for j in range(n):
            k0=k*n
            k1=((k+1)%L)*n
            faces.append([k0+j,k0+(j+1)%n,k1+(j+1)%n,k1+j])
    if not closed:
        faces.extend([list(range(n-1,-1,-1)),list(range(n*(L-1),n*L))])
    mesh(p,faces,m)


def inscription(center,h,v,normal,highlight):
    # Explicit brush paths keep the four traditional forms legible without
    # requiring any additional fonts. Reading order is in vertical columns.
    xing=[[(34,5),(24,14),(12,20),(4,24)],[(35,27),(27,36),(15,45),(3,51)],
          [(23,42),(23,93)],[(53,14),(86,10)],[(39,40),(65,36),(97,34)],
          [(75,35),(73,71),(71,89),(66,92),(54,84)]]
    sheng=[[(14,13),(15,34),(14,59),(11,77),(4,90)],[(14,14),(34,11),(34,88),(31,92),(23,85)],
           [(15,36),(31,33)],[(14,57),(31,55)],[(45,12),(52,22)],[(63,4),(60,25),(53,42),(38,58)],
           [(85,7),(73,22)],[(43,29),(87,24)],[(39,43),(94,38)],[(72,30),(82,44),(97,55)],
           [(43,66),(80,60),(77,78),(72,89),(64,83)],[(61,51),(58,71),(51,83),(39,93)]]
    yu=[[(28,5),(36,16)],[(6,32),(48,24)],[(26,30),(20,52),(12,70),(2,81)],
        [(21,47),(41,42),(39,64),(32,82),(21,74)],[(67,8),(62,27),(53,44),(45,51)],
        [(66,12),(75,27),(86,39),(97,45)],[(59,51),(76,62)],[(51,74),(71,82),(85,92)]]
    yan=[[(43,4),(55,14)],[(4,27),(31,24),(71,20),(95,19)],[(25,40),(76,35)],[(25,55),(73,49)],
         [(23,68),(28,93)],[(26,68),(75,63),(70,84)],[(26,90),(75,85)]]
    for dx,dz,paths in [(1,1,xing),(-1,1,sheng),(1,-1,yu),(-1,-1,yan)]:
        for path in paths:
            pts=[center+h*(.068*dx+(a-50)*.00122)+v*(.079*dz+(50-b)*.00143)+normal*.004 for a,b in path]
            radii=[.004 if j==0 else .0058 if j==len(pts)-1 else .007 for j in range(len(pts))]
            carving(pts,radii,highlight)
            for t,r in zip(pts,radii):
                ball(t,(r,r,r),highlight,6)


def curved(points,radii,m):
    q=[Vector(p) for p in points]
    p=[q[0]]+q+[q[-1]]
    pts=[]
    r=[]
    for j in range(len(q)-1):
        a,b,c,d=p[j:j+4]
        for k in range(7):
            t=k/7
            pts.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
            r.append(radii[j]*(1-t)+radii[j+1]*t)
    carving(pts+[q[-1]],r+[radii[-1]],m,12)


def medallion(i,p,high,marble,dark):
    v=Vector(p(0,-.165,1.))-Vector(p(0,0,0))
    v.normalize()
    h=Vector(p(1,0,0))-Vector(p(0,0,0))
    normal=h.cross(v)
    origin=Vector(p(0,.51,1.164))
    def ellipse(k,delta):
        return [origin+h*(.210*k*cos(a*tau/56))+v*(.251*k*sin(a*tau/56))+normal*delta for a in range(56)]
    outlines=[ellipse(.886,.032),ellipse(.995,.019),ellipse(1.027,-.009),ellipse(1.02,-.106)]
    a=sum(outlines,[])
    mesh(a,[list(range(56))]+[[j+56*k,(j+1)%56+56*k,(j+1)%56+56*(k+1),j+56*(k+1)]
                              for k in range(3) for j in range(56)],marble)
    carving(ellipse(.949,.031),.012,high,12,True)
    carving(ellipse(1.032,.007),.021,high,12,True)
    # The two side and rear seals are outside the reading angle of this shot.
    if i==0: inscription(origin+normal*.032,h,v,normal,high)
    for side in (-1,1):
        for j in range(2):
            path=[]
            for k in range(25):
                t=k/24
                a=side*(.048+.164*t+.061*sin(pi*t)+j*.027)
                z=.851+.29*t+.025*j
                path.append(p(a,.575-(z-.851)*.234,z))
            carving(path,[.017+.008*sin(k*pi/24) for k in range(25)],high)
        for a,z in ((.076,.792),(.033,.805)):
            ball(p(side*a,.582,z),(.037,.025,.031),marble)
        for j in range(3):
            pts=[p(side*(.011+.029*j),.575,.702),p(side*(.029+j*.031),.594,.729),
                 p(side*(.027+j*.026),.593,.761)]
            carving(pts,[.011,.013,.007],high)
    for s in (-1,1):
        # hanging acanthus motif below the crown
        pts=[p(s*a,b,c) for a,b,c in ((.206,.451,1.625),(.232,.47,1.538),(.204,.462,1.432),(.172,.443,1.372))]
        curved(pts,[.036,.041,.03,.011],high)
        pts=[p(s*a,b,c) for a,b,c in ((.309,.42,1.686),(.223,.419,1.733),(.109,.437,1.651),(.008,.431,1.732))]
        curved(pts,[.035,.034,.025,.013],high)
        ball(p(s*.077,.391,1.716),(.026,.061,.026),marble,16)


def dial():
    x,y=A,D
    marble=stone('#c9b89d')
    high=stone('#ded0b9')
    dark=stone('#b49b77')
    tiers(x,y,1.29,1.29,0,[(.136,.195),(.092,.026),(.083,.153),(.059,.038),(.021,.034),(-.061,.252),(-.108,.026)],marble)
    tiers(x,y,.699,.701,1.682,[(.022,.055)],marble)
    tiers(x,y,.698,.698,1.731,[(.042,.08),(.022,.052),(.034,.047)],high)
    # Splayed marble foot and cusped sides.
    widths=[(.64,.513),(.746,.531),(.825,.479),(1.029,.419),(1.265,.376),(1.527,.353),(1.811,.345)]
    for (z,a),(h,b) in zip(widths,widths[1:]):
        mesh([(x+i*r,y+j*r,t) for t,r in ((z,a),(h,b)) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],
             [[j,(j+1)%4,(j+1)%4+4,j+4] for j in range(4)],marble)
    def width(z):
        return .36+.168*max(0,(1.656-z)/.982)**1.99
    # Relief on each face. Scrolls at base, paired curved leaves and roundels.
    for i in range(4):
        co=cos(i*pi/2)
        si=sin(i*pi/2)
        def p(a,b,c):
            return (x+co*a+si*b,y+si*a-co*b,c)
        medallion(i,p,high,marble,dark)
        def ribbon(path,r,m=high):
            curved([p(a,width(z)+.026,z) for a,z in path],[r]*len(path),m)
        for side in (-1,1):
            ribbon([(side*(width(z)-.035),z) for z in [.736+j*.031 for j in range(32)]],.055)
            ribbon([(side*(width(z)-.091),z) for z in [.773+j*.031 for j in range(30)]],.017)
            for xx,zz,r in [(.348,.815,.151),(.257,1.618,.098)]:
                scroll=[]
                for j in range(64):
                    a=(j/63*2.46+.66)*pi
                    l=r*(1-.86*j/63)
                    v=xx+cos(a)*l
                    z=zz+sin(a)*l
                    u=p(side*v,width(z)+.091,z)
                    scroll.append(u)
                carving(scroll,[.034-.013*k/63 for k in range(64)],high,12)
                ball(scroll[-1],(.045,.042,.045),marble,20)
                ball(p(side*xx,width(zz)+.026,zz),(.128 if r>.1 else .081,.059,.128 if r>.1 else .081),marble,24)
            ribbon([(side*.154,.785),(side*.18,.813),(side*.181,.901),(side*.209,.948)],.024)
        cyl(p(0,.359,1.54),p(0,.428,1.54),.104,high,32)
        cyl(p(0,.429,1.54),p(0,.446,1.54),.092,dark,32)
        ball(p(0,.451,1.54),(.086,.045,.086),marble,24)
    turned(x,y,[(1.83,.253),(1.9,.248),(2.,.16),(2.105,.152)],high,36)
    for i in range(23):
        a=i*tau/23
        cyl((x+.156*cos(a),y+.156*sin(a),1.87),(x+.194*cos(a),y+.194*sin(a),2.011),.032,marble,7,.014)
    # The plate stands perpendicular to the polar axis. Its southern face
    # is seen from below, with a pointer coming down towards the camera.
    for s in (-1,1):
        bead(x+s*.199,y-.125,2.091,.065,marble)
    deg=radians(40)
    center=Vector((x,y,2.265))
    axis=Vector((0,cos(deg),sin(deg)))
    up=Vector((0,-sin(deg),cos(deg)))
    east=Vector((1,0,0))
    for a,b,r,w in ((-.056,-.045,.295,.309),(-.045,.052,.309,.309),(.052,.063,.309,.295)):
        cyl(center+axis*a,center+axis*b,r,high,80,w)
    for side in (1,-1):
        o=center+axis*side*.0631
        cyl(o,o+axis*side*.008,.072,brass,38)
        cyl(o+axis*side*.009,o+axis*side*.014,.06,dark,38)
        for r in (.283,.264,.221,.09):
            prev=None
            for j in range(73):
                a=tau*j/72
                q=o+east*(r*cos(a))+up*(r*sin(a))
                if prev:cyl(prev,q,.0017,dark,5)
                prev=q
        for j in range(96):
            a=tau*j/96
            rad=cos(a)*east+sin(a)*up
            cyl(o+(.092 if j%4==0 else .236)*rad,o+.262*rad,.00145,dark,5)
    cyl(center-axis*.382,center+axis*.428,.0097,brass,12)


def blossoms(x,y,w,h,z,n):
    # Low seasonal beds. Tight tufts of scattered chrysanthemums.
    for j in range(n):
        a=random.random()*tau
        r=sqrt(random.random())
        u=x+w*.48*r*cos(a)
        v=y+h*.48*r*sin(a)
        t=z+random.uniform(.121,.24)-r*r*.045
        matl=random.choice(['#918b28','#f8c334','#f5a513','#e04515','#d52b20','#bc2543'])
        cyl((u,v,z+.015),(u,v,t),.006,'#4d6823',5)
        for k in range(5):
            b=a+tau*k/5
            p=(u+.028*cos(b),v+.028*sin(b),t+.012)
            ball(p,(.023,.023,.019),matl,5)
        ball((u,v,t+.014),(.019,.019,.016),'#fcbb30',5)


def urn(x,y):
    turned(x,y,[(.009,.481),(.064,.468),(.09,.437),(.14,.441),(.166,.338),(.269,.268),
                (.376,.239),(.462,.328),(.494,.291),(.530,.305),(.631,.524),(.806,.663),
                (.854,.666),(.884,.698),(.908,.664),(.932,.685),(.951,.672)],cream)
    cyl((x,y,.974),(x,y,.992),.618,'#483529',42)
    for i in range(29):
        a=tau*i/29
        ball((x+.637*cos(a),y+.637*sin(a),.78),(.046,.046,.061),ivory,8)
    bush(x,y,1.36,.409,.867)
    blossoms(x,y,1.077,1.077,1.127,58)


def flagstones(x,y,n,q,sx=.74,sy=.58):
    slabs=[stone(k) for k in ('#aea599','#b7ada0','#b9b1a8','#a59f95','#b3aba5','#b4ada2')]
    for j in range(q):
        for i in range(n):
            box((x+(i-.5*(n-1))*sx,y+(j-.5*(q-1))*sy,-.038+random.uniform(-.001,.001)),
                (sx-.009,sy-.009,.076),random.choice(slabs))
    box((x,y,-.047),(sx*n,sy*q,.078),stone('#665f57'))


def outskirts():
    # Science Building to the west, Tsinghua School on the east edge.
    for s in (-1,1):
        x=A+41.464*s
        for i in range(2):
            y=D+25.+i*54.
            length=49.
            m=redbrick if s<0 or i else bluebrick
            ridge=17.976 if s<0 else 16.689
            eave=ridge-4.387
            box((x,y,eave*.5),(13,length,eave),m)
            tiers(x,y,13.12,length,.019,[(.011,1.289),(.129,.179)],granite)
            tiers(x,y,13.286,length,eave-.25,[(0,.16),(.11,.201),(.27,.129)],cream)
            for j in range(16):
                for z in (3.47,8.48) if s>0 else (3.015,7.18,11.348):
                    v=y-21.88+j*2.915
                    box((x-s*6.56,v,z),(.101,1.497,2.666),glass('#3f3431'))
                    box((x-s*6.655,v,z-.1),(.093,.07,2.666),brass)
                    box((x-s*6.644,v,z+.534),(.092,1.57,.074),brass)
                    box((x-s*6.681,v,z-1.33),(.323,1.793,.127),granite if s<0 else ivory)
            for sign in (-1,1):
                face([(x+sign*6.756,y-length/2,eave),(x+sign*6.756,y+length/2,eave),
                      (x,y+length/2-5,ridge),(x,y-length/2+5,ridge)],mat('#84493a' if s>0 else '#7c6759',.8,0,.48))
                t=y+sign*length/2
                face([(x-6.76,t,eave),(x+6.76,t,eave),(x,t-5*sign,ridge)],'#995b42' if s>0 else '#756357')
    for s in (-1,1):
        box((s*17.15,46,6.02),(13,39,12.05),redbrick)
        tiers(s*17.15,46,13.13,39.12,11.896,[(.069,.148),(.19,.228)],cream)
        for j in range(12):
            for h in (2.537,6.045,9.683):
                box((s*10.59,28.1+j*3.251,h),(.203,1.734,2.166),glass())
                box((s*10.57,28.1+j*3.251,h-1.131),(.297,1.855,.092),cream)


def grounds():
    rng=random.uniform
    road=asphalt()
    lawn=grass()
    for n in lawn.node_tree.nodes:
        if n.type=='VALTORGB' and n.color_ramp.elements[0].position<.3:
            n.color_ramp.elements[0].color=rgb('#364b12')
            n.color_ramp.elements[-1].color=rgb('#97a845')
    box((0,84,-.175),(330,340,.131),lawn)
    box((0,-14.954,-.064),(112,20,.107),road)
    box((0,41.963,-.069),(7.15,69.994,.125),stone('#9d978e'))
    box((0,78.758,-.08),(104,10.929,.13),stone('#aba397'))
    flagstones(0,.998,24,20,.746,.60)
    flagstones(0,40.154,10,95,.711,.698)
    flagstones(A,79.281,19,16,.762,.715)
    box((A,D+54.281,-.105),(52.,107.12,.274),lawn)
    box((A,H-7.838,-.061),(74.1,8.757,.111),stone('#979289'))
    # Narrow polygonal apron in front of the sundial.
    cyl((A,D,-.048),(A,D,.041),3.344,granite,12)
    cyl((A,D,.042),(A,D,.051),3.157,stone('#c2b09d'),12)
    for j in range(-5,6):
        for i in range(2):
            a=(j+i*.551)*pi/11
            x=A+3.187*sin(a)
            y=D+3.187*cos(a)
            bush(x,y,.883,.217,.053)
            blossoms(x,y,.913,.817,.16,32)
    litter(0,-4,21,18,2321,.003)
    litter(0,29,7.22,53,2173,.003)
    litter(A,81,11.3,8.7,431,.002)
    state=random.getstate()
    litter(A,D-.521,4.185,3.281,91,.053)
    random.setstate(state)
    for s in (-1,1):
        box((A+s*29.121,D+54,-.108),(6.02,110.,.196),stone('#9c9a96'))
        box((A+26.061*s,D+54,.018),(.129,107.88,.097),granite)
        box((s*3.625,40.286,.042),(.171,67.106,.168),granite)
        box((s*6.911,39.174,-.047),(6.425,69.167,.225),lawn)
        box((s*9.039,.512,.181),(.267,12.422,.527),granite)
        for r in (2.995,6.852):
            urn(s*r,-2.646)
        for j in range(5):
            x=s*(3.216+1.095*j)
            tiers(x,2.05,.283,.284,.013,[(.064,.084),(.006,.496),(.02,.051)],granite)
            turned(x,2.05,[(.636,.198),(.833,.044)],granite,4)
        litter(3.39*s,24,1.13,41.25,1399,.004)
        litter(6.721*s,1.762,4.1,8.627,637,.009)
        for x,y,h,k in ((8.184,3.53,12.175,'pine'),(8.977,6.324,15.128,'pine'),
                        (12.769,3.099,13.57,'plane'),(12.321,-3.186,11.63,'gold'),
                        (6.486,11.28,11.22,'green'),(11.259,12.7,14.21,'gold')):
            tree(x*s+rng(-.3,.5),y+rng(-.61,.42),h+rng(-1,1),k)
        for j in range(8):
            y=14+j*7.033+rng(-.496,.791)
            tree(s*(rng(5.062,6.681)+(1.95 if j in (2,4,6) else .377)),y,rng(10.701,13.822),random.choice(('gold','plane','gold','plane')))
            tree(s*rng(8.469,9.811),y+3.,rng(7.427,11.291),random.choice(('amber','pine','green')))
            if j%2==0:lamp(s*4.039,y-1.521)
            for k in range(3):
                bush(s*rng(4.563,7.611),y+rng(-1.887,1.878),rng(1.542,3.55),rng(.62,1.658))
        for j in range(12):
            v=D+j*8.161+rng(1,3)
            tree(A+25.231*s,v,rng(10.728,15.91),random.choice(('plane','gold','green')))
            if j%2==1:lamp(A+s*25.966,v-3.62)
            if j<8:
                for i in range(3): bike(A+31.36*s,v+i*1.105,rng(-.315,.392))
        for j in range(7):
            tree(A+s*rng(19.632,32.571),H+rng(1.354,25.79),rng(10.085,16.978),random.choice(('gold','plane','pine','green')))
        tree(A+s*12.891,H-1.332,12.862,'pine')
        tree(A+s*15.786,H+5.921,15.532,'pine')
        for j in range(11):
            tree(s*rng(17.51,36.9),rng(64.82,72.146),rng(9.149,14.619),random.choice(('green','plane','amber','gold')))
        for j in range(6):
            bike(s*5.862,5.04+.877*j,rng(-.443,.411))
        for j in range(6):
            bike(A+s*25.731,85.343+.967*j,rng(-.2,.45))


    for s in (-1,1):
        for j in range(27):
            tree(A+s*rng(15.351,49.743),H+rng(17.325,44.711),rng(8.09,17.397),random.choice(('gold','plane','pine','green')))
        for j in range(16):
            tree(s*rng(12.631,26.136),rng(4.961,26.392),rng(7.024,14.969),random.choice(('amber','plane','pine','green')))
        for j in range(7):
            tree(s*rng(13.39,25.713),rng(-11.333,3.412),rng(10.719,17.831),random.choice(('pine','green')))
        for j in range(22):
            bush(A+s*rng(18.027,32.392),H+rng(6,19),rng(3,6),rng(1.78,3.21))
            bush(s*rng(11,16),rng(1,16),rng(2,5),rng(1.3,2.3))
    tree(-7.917,-11.361,11.137,'plane')
    # Fill the horizon with layers of distant foliage.
    for s in (-1,1):
        for j in range(25):
            tree(A+s*rng(32.11,56.89),H+rng(6.99,21.73),rng(8.83,14.73),random.choice(('gold','green','pine')))
            bush(A+s*rng(27.37,51.15),H+rng(4.81,26.83),rng(4,8),rng(2.6,4.9))
        for j in range(11):
            tree(A+s*rng(25.83,32.26),H+rng(23.,38.),rng(14.4,19.),random.choice(('plane','green')))
    greensward()


def greensward():
    # Concentrate fine grass and leaf litter where oblique illumination
    # silhouettes them along the walks and behind the dial.
    rng=random.uniform
    litter(A,D+9.476,30.81,17.35,1297,.049)
    for s in (-1,1):
        litter(A+s*22.981,D+49,5.185,89.2,4696,.046)
    shades=['#708134','#777f25','#838139','#5d7214','#757f38','#a9a23a','#7a8126']
    for j in range(31729):
        x=A+rng(-12.466,12.466)
        y=D+.739+min(95.61,random.expovariate(.0932))
        if (x-A)**2+(y-D)**2<11.166:continue
        w=rng(.005,.011)
        for a in (-1,1):
            face([(x-w,y,.026),(x+w,y+.005,.028),(x+a*w*2.13,y+rng(-.04,.043),rng(.051,.086))],random.choice(shades))


def build():
    materials()
    gate()
    finish('Second Gate · reconstructed portico and three arches')
    hall()
    finish('Auditorium · patinated roof, drum and projecting portico')
    dial()
    finish('Class of 1920 · sundial')
    outskirts()
    finish('Edges of the lawn')
    grounds()
