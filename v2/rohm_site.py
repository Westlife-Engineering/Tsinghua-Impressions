"""Rohm's forecourt, outer streets, side gardens and the sunken NW court."""
from rohm_entry import *
from rohm_stone import outcrop,marker
from surfaces import ground
from qingju import parked
from grove import prototype

CORNER=(24.5,-18.5)
CURB=12.10
ROAD=8.0
VERGE=CURB+ROAD

def arc_xy(theta,rad):
    return (CORNER[0]+rad*sin(theta),CORNER[1]-rad*cos(theta))

def kerb(a,b,z=.085):
    lintel(a,b,-.106,z,.145,thermal('#afada6',.41))
    length=hypot(a[0]-b[0],a[1]-b[1])
    if length>1.67:
        for t in series(round(length/.978)):
            x,y=Vector(a).lerp(Vector(b),t)
            box((x,y,(z-.02)/2),(.007,.152,z+.02),'#756f68',atan2(b[1]-a[1],b[0]-a[0]))

def paving():
    turf=grass()
    # Leave the whole inner court open to basement depth.
    for x0,x1,y0,y1 in [(-257,248,-253,0),(-257,-59,0,55),(0,248,0,55),(-257,248,55,239)]:
        block(x0,x1,y0,y1,-1.3,-.135,turf)
    bit=asphalt()
    block(-162,24.5,-38.6,-30.6,-.18,-.023,bit)
    block(36.6,44.6,-18.5,184,-.18,-.023,bit)
    sweep=[t*pi/2 for t in series(42)]
    polygon([arc_xy(t,CURB) for t in sweep]+[arc_xy(t,VERGE) for t in reversed(sweep)],-.18,-.023,bit)
    block(-39.5,-32.4,-170,-38.6,-.18,-.023,bit)
    block(-155,36.6,55,60,-.18,-.023,bit)
    block(-96,-89,-30.6,191,-.18,-.023,bit)
    block(53,69,-218,213,-.18,-.025,bit)
    block(-59,36.6,-30.6,0,-.2,-.06,turf)
    block(0,36.6,0,55,-.2,-.06,turf)
    block(-64,7.6,-30.6,-26.15,-.16,-.009,bit)
    block(31,36.6,-12,54,-.16,-.008,bit)
    polygon([(-5,-17),(-5,-26.15),(7.6,-26.15),(7.6,-30.6),(24.5,-30.6),(36.6,-18.5),
             (36.6,-12),(31,-12),(31,-7),(17,-7),(17,0),(0,0)],-.185,0,paving_stone('#c6c0b7',1.165,.612))
    polygon([arc_xy(t,CURB) for t in sweep]+[(36.6,-16.90),(22.9,-30.6)],-.19,.096,turf)
    kerb((22.9,-30.6),(36.6,-16.9),.101)
    for a,b in zip(sweep,sweep[1:]):
        kerb(arc_xy(a,CURB+.01),arc_xy(b,CURB+.01),.118)
        kerb(arc_xy(a,VERGE),arc_xy(b,VERGE),.084)
    kerb((-62,-30.59),(22.90,-30.59),.019)
    kerb((22.9,-30.59),(24.5,-30.59),.106)
    kerb((36.6,-18.5),(36.6,-16.9),.106)
    kerb((36.6,-16.9),(36.6,54.95),.019)
    kerb((36.6,60),(36.6,143),.085)
    for a,b in [((-154,-38.6),(-39.5,-38.6)),((-32.4,-38.6),(24.5,-38.6)),
                ((-39.5,-38.6),(-39.5,-118)),((-32.4,-38.6),(-32.4,-118)),
                ((44.6,-18.5),(44.6,179)),((31.,-12),(31.,53))]:
        kerb(a,b)
    # Wide outside verge follows the turn. Bases for the cycle racks and hut.
    polygon([arc_xy(t,VERGE) for t in sweep]+[(49.,-18.5),(49.,-44.),(24.5,-44.)],-.187,.054,ground('soil'))
    block(44.6,50.2,-18.5,177,-.18,.052,ground('soil'))
    block(50.2,53,-177,177,-.18,.042,ground('aggregate'))
    block(-32.4,24.5,-43.99,-38.6,-.17,.051,sett('#a79d88',.44,.237,.5,'z'))
    block(-120,-39.5,-45.22,-38.6,-.17,.045,sett('#989088',.43,.27,.5,'z'))
    # Two raised lawns. Keep a real opening between the south and east aprons.
    for east in (False,True):
        if east:
            a,b,c,d=[(17.52,51,.774),(17.52,2.78,.774),(31,-10.70,.083),(31,51,.083)]
        else:
            a,b,c,d=[(-52,-17.51,.726),(.13,-17.51,.726),(8.73,-26.34,.046),(-52,-26.34,.046)]
        quad(a,b,c,d,turf)
        for p,q in [(a,b),(b,c),(c,d),(d,a)]:
            quad(p,q,(q[0],q[1],-.116),(p[0],p[1],-.116),thermal('#a49984'))
            beam(p,q,.154,.168,thermal('#ada69b'))
        for t in series(32):
            pos=Vector(c).lerp(Vector(d),t)
            bush(pos.x+(-.598 if east else .046),pos.y+(.01 if east else .584),1.976,.586 if east else .46,pos.z)
        for t in series(10):
            v=Vector(b).lerp(Vector(c),t)
            bush(v.x+(.158 if east else -.48),v.y+.563,1.81,.631,v.z)
    for x in [-49.3,-31.16,-3.86,13.67,21.052]:
        road_drain(x,-30.96,0)
    for y in [-16.3,-11.6,14.1,40.4]:
        road_drain(36.924,y,pi/2)
    for x,y in [(-14,-35.6),(17.4,-36.7),(41.42,-11.7),(39.361,18.65)]:
        iron=mat('#504c4b',.61,.42,.63)
        cyl((x,y,-.055),(x,y,-.015),.349,iron,32)
        cyl((x,y,-.015),(x,y,-.013),.303,mat('#474342',.6,.26,.5),32)
        for i in range(18):
            a=i*tau/18
            box((x+.23*cos(a),y+.23*sin(a),-.011),(.07,.019,.007),iron,a)
    finish('Rohm · bend, parking strips and forecourt')

def road_drain(x,y,a):
    steel=mat('#525050',.665,.27,.4)
    box((x,y,-.02),(.846,.35,.032),steel,a)
    for i in range(16):
        t=.049*(i-7.5)
        box((x+t*cos(a),y+t*sin(a),-.003),(.024,.243,.009),'#222328',a)

def garden_rail(a,b):
    warm=mat('#7d7973',.29,.67)
    rail(a,b,1.017,.032,1.15)
    count=max(1,round((Vector(b)-Vector(a)).length/.146))
    for t in series(count)[:-1]:
        p=Vector(a).lerp(Vector(b),t)
        cyl(p,p+Vector((0,0,1.012)),.011,warm,7)

def courtyard():
    """Curved NW apron and two separate sloping footbridges over basement windows."""
    frame=mat('#42474a',.43,.48)
    walls=thermal('#cdc5b7')
    crown=thermal('#bcb6ad')
    path=sett('#aaa39a',.64,.419,.5,'z',.0039,.12)
    bit=ground('aggregate')
    turf=grass()
    low=-2.10
    z1=LANDING
    arc0,arc1=16.04,17.34
    block(-59,-49,0,55,-.33,.058,bit)
    block(-49,0,49,55,-.27,.048,bit)
    block(-49,0,0,49,-3.17,low,bit)
    # Light well against the walls, then a shallow incline out to the inner garden.
    def pt(t,r,z):
        return (-r*sin(t),r*cos(t),z)
    for j in range(48):
        a,b=[(j+s)*pi/96 for s in (0,1)]
        for r0,r1,h,k in [(18.74,20.6,low,-1.86),(20.6,28.5,-1.86,-.576),(28.5,34.1,-.576,.062)]:
            quad(pt(a,r0,h),pt(a,r1,k),pt(b,r1,k),pt(b,r0,h),turf)
        quad(pt(a,34.1,.062),pt(a,49/max(sin(a),cos(a)),.056),
             pt(b,49/max(sin(b),cos(b)),.056),pt(b,34.1,.062),turf)
    # Limit the basement to the NW quadrant. The opposite sector is the lobby.
    def wall_sector(z0,z1,r,m):
        border=[pt(i*pi/2,r,0)[:2] for i in series(72)]+[(0,0)]
        polygon(border,z0,z1,m)
    wall_sector(low-.053,low+.44,arc0,walls)
    wall_sector(low+.439,.032,arc0-.158,glass('#476970'))
    wall_sector(.032,z1-.356,arc0,walls)
    # Only a quadrant of the balcony projects beyond the two wings.
    xy=[pt(i*pi/2,arc1,0)[:2] for i in series(64)]+[(0,0)]
    polygon(xy,z1-.47,z1-.044,walls)
    polygon(xy,z1-.043,z1+.009,path)
    # Basement transoms, standard-height railing at the curved lip.
    alpha0,alpha1=asin(5.35/arc1),asin(8.71/arc1)
    intervals=[(0,alpha0),(alpha1,pi/2-alpha1),(pi/2-alpha0,pi/2)]
    for a,b in intervals:
        tt=[a+(b-a)*t for t in series(max(2,round((b-a)*arc1/1.17)))]
        for x,y in zip(tt,tt[1:]):
            garden_rail(pt(x,arc1-.085,z1),pt(y,arc1-.085,z1))
    for i in range(24):
        a=pi+i*pi/48
        arc(a,arc0-.081,-.812,.066,.146,1.706,frame)
        if i%5==0:arc(a,arc0-.079,-.804,.538,.237,1.712,walls)
        wallsection(a,a+pi/48,arc0-.16,-.583,-.516,.095,frame)
    for east in (False,True):
        def xyz(u,v,z):return (-v,u,z) if east else (-u,v,z)
        def part(u,v,z,w,t,h,m):
            box(xyz(u,v,z),(w,t,h),m,pi/2 if east else 0)
        # Low windows in the two straight returns beside the bridge landings.
        part(32.52,-.31,-1.132,33.2,.64,2.326,walls)
        for i in range(15):
            u=17.34+i*2.
            part(u,.02,-.922,.67,.12,1.448,glass('#445e67'))
            part(u,.07,-1.67,.771,.185,.075,frame)
            part(u,.076,-.52,.62,.043,.052,frame)
        va,vb=5.35,8.71
        a,d=14.74,34.46
        n=18
        for i in range(n):
            k=i/n
            l=(i+1)/n
            u0,u1=a+k*(d-a),a+l*(d-a)
            h0,h1=z1+.016-k*.986,z1+.016-l*.986
            beam(xyz(u0,7.03,h0-.24),xyz(u1,7.03,h1-.24),vb-va,.481,crown)
            for v in (va,vb):
                p,q=xyz(u0,v,h0),xyz(u1,v,h1)
                if i>=1:garden_rail(p,q)
            quad(xyz(u0,va,h0+.004),xyz(u1,va,h1+.004),xyz(u1,vb,h1+.004),xyz(u0,vb,h0+.004),path)
        for u in [20.76,27.61]:
            part(u,7.03,-.95,.38,1.61,2.373,walls)
        end=55 if east else 59
        part((d+end)/2,7.03,.012,end-d,vb-va,.144,path)
        for v in [5.294,8.772]:
            part((d+end)/2,v,.063,end-d,.177,.084,crown)
        for x in (37.41,42.4,47.15):
            p=xyz(x,12.82,.075)
            tree(p[0],p[1],5.1+(sin(x)*.82),'locust',p[2])
            for k in range(4):
                bush(p[0]+.68*cos(k*1.57),p[1]+.68*sin(k*1.57),1.543,.872,p[2])
        for i in range(11):
            p=xyz(39.5,23.5+2.15*i,.06)
            if i%3==1: tree(*p[:2],8.+i%3,'locust',p[2])
    # The April 2024 photographs show a willow and pruned cherries.
    # Slender deciduous crowns stand in for the bare November cherries.
    tree(-43.91,15.43,9.31,'willow',.059)
    for x,y,h in [(-35.6,19.03,5.28),(-26.4,31.72,5.52),(-17.3,37.4,5.73),(-11.82,43.4,4.41)]:
        tree(x,y,h,'locust',.061)
    for x in [-38.02,-41.07,-43.88]:
        bush(x,22.53,1.98,1.338,.053)
    for i in [0,1]:
        u=18.831+1.781*i
        box((-.378,u,-1.38),(.75,1.501,1.407),walls)
        box((-.378,u,-.041),(.722,1.501,1.452),'#beb9b3')
        cyl((-.725,u,.053),(-.759,u,.053),.512,frame,24)
        for j in range(12):
            box((-.761,u-.468+j*.085,.051),(.017,.019,1.006),'#999891')
    grille=mat('#3c4244',.592,.375)
    for i in (0,1):
        m=(-2.619,41.81) if not i else (-42.73,2.599)
        box((*m,1.715),(4.963,9.03,3.71),frame,i*pi/2)
        for j in range(25):
            box((*m,.106+.138*j),(5.157,9.17,.066),grille,i*pi/2)
    finish('Rohm · northwest well and two bridge approaches')

def soft_post(x,y):
    rubber=mat('#2a292c',.62,.08,.4)
    yellow=mat('#f7d32a',.47,.126,.17)
    def band(lo,hi,r,m):cyl((x,y,lo),(x,y,hi),r,m,14)
    for z0,z1,r in [(-.02,.037,.147),(.035,.062,.116),(.052,.47,.071),(.465,.508,.079)]:
        band(z0,z1,r,rubber)
    for h in (.106,.258,.417):
        band(h,h+.067,.073,yellow)
    for k in range(4):
        a=k*pi/2
        xx=x+.116*cos(a)
        yy=y+.116*sin(a)
        cyl((xx,yy,.026),(xx,yy,.048),.011,mat('#767263',.43,.67),6)

def lamp(x,y,az=0,h=6.08,board=False):
    paint=mat('#929596',.434,.51,.28)
    hardware=mat('#5e605e',.28,.67)
    def q(d,z,w=0):return (x+cos(az)*d-sin(az)*w,y+sin(az)*d+cos(az)*w,z)
    cyl(q(0,0),q(0,h),.096,paint,14,.047)
    cyl(q(0,-.035),q(0,.19),.159,hardware,14,.111)
    cyl(q(0,.19),q(0,.62),.111,paint,14,.097)
    for i in range(7):
        a=i*DIAG/3.5
        b=(i+1)*DIAG/3.5
        cyl(q(.72*(1-cos(a)),h+.72*sin(a)),q(.72*(1-cos(b)),h+.72*sin(b)),.049,paint,10)
    cyl(q(.72,h+.72),q(1.223,h+.72),.045,paint,10)
    box(q(1.423,h+.698),(.699,.259,.096),paint,az)
    box(q(1.477,h+.628),(.499,.215,.056),'#e5e7e6',az)
    if not board:return
    # Blue parking direction sign seen behind the alumni photo of April 2026.
    a=1.296
    white=mat('#efefed',.32,.16)
    blue=mat('#083d9c',.453,.087)
    def p(u,d,z):return (x+cos(a)*u+sin(a)*d,y+sin(a)*u-cos(a)*d,z)
    for z in (2.23,2.84):
        box(p(0,.071,z),(.314,.041,.04),hardware,a)
    box(p(0,.112,2.514),(.467,.042,.856),white,a)
    box(p(0,.138,2.514),(.451,.017,.839),blue,a)
    for z,txt in [(2.63,'自行车'),(2.475,'存放处')]:
        sign(txt,p(0,.148,z),.312,white,a,.0024)
    sign('P',p(-.133,.149,2.799),.475,white,a,.0024)
    for x0 in [.007,.145]:
        pts=[p(x0+.0361*cos(t*tau),.151,2.779+.0361*sin(t*tau)) for t in series(18)]
        for a0,b in zip(pts,pts[1:]):cyl(a0,b,.0044,white,7)
    for line in [[(.007,2.78),(.040,2.839),(.099,2.839),(.145,2.78),(.072,2.78),(.007,2.78)],
                 [(.009,2.864),(.041,2.864),(.039,2.824),(.069,2.78),(.109,2.85)]]:
        for r,b in zip(line,line[1:]):
            cyl(p(r[0],.151,r[1]),p(b[0],.151,b[1]),.005,white,6)
    for end in [(-.046,2.294),(.046,2.294),(0,2.152)]:
        beam(p(0,.149,2.357),p(end[0],.149,end[1]),.028,.027,white)

@prototype
def scooter(index):
    from qingju import hoop,curved
    paint=mat(['#eee6d8','#623238','#373a42','#d5dbde','#a1a3a5','#336270'][index],.311,.28,.23)
    tire=mat('#252225',.68,0,.31)
    belt=mat('#282c33',.48,.245)
    seat=mat('#363435',.56,.024,.22)
    steel=mat('#898789',.29,.69)
    axle=mat('#76777a',.39,.72,.17)
    for x in [-.518,.518]:
        hoop(x,.246,.203,.043,tire,width=.051)
        hoop(x,.246,.155,.018,steel,width=.02)
        hoop(x,.246,.273,.019,paint,angle0=.545,angle1=2.72,width=.07)
        cyl((x,-.078,.246),(x,.078,.246),.067,axle,22)
        if x<0:cyl((x,-.061,.246),(x,.061,.246),.115,belt,24)
        for i in range(9):
            a=i*tau/9
            cyl((x,0,.246),(x+.167*cos(a),0,.246+.167*sin(a)),.013,axle,7)
    box((-.019,0,.168),(.61,.228,.104),belt)
    box((-.043,0,.221),(.562,.23,.04),paint)
    box((0,0,.241),(.366,.213,.009),seat)
    for i in range(6):
        box((i*.061-.151,0,.249),(.025,.157,.008),tire)
    ball((-.327,0,.359),(.254,.133,.234),paint,16)
    ball((-.418,0,.469),(.289,.151,.157),paint,16)
    box((-.273,0,.529),(.226,.243,.195),belt)
    box((-.202,0,.374),(.157,.243,.169),paint)
    ball((-.311,0,.649),(.28,.159,.081),seat,18)
    ball((-.582,0,.646),(.162,.161,.069),seat,16)
    ball((-.697,0,.515),(.052,.104,.042),mat('#85262e',.196,.26),10)
    box((-.707,0,.412),(.018,.156,.082),'#e7e5d8')
    for s in [-1,1]:
        curved([(-.518,s*.077,.246),(-.423,s*.087,.381),(-.299,s*.087,.484)],.021,axle,9)
        curved([(-.564,s*.128,.583),(-.72,s*.13,.668),(-.757,0,.67)],.016,steel,8)
        p=(.518,s*.064,.246)
        q=(.401,s*.069,.519)
        cyl(p,q,.026,axle,12)
        cyl(q,(.345,s*.069,.746),.021,steel,12)
    beam((.248,0,.172),(.379,0,.563),.167,.091,belt)
    beam((.369,0,.389),(.357,0,.771),.233,.087,paint)
    ball((.383,0,.638),(.074,.136,.173),paint,16)
    cyl((.382,0,.584),(.316,0,.934),.025,steel,12)
    ball((.348,0,.947),(.103,.125,.092),paint,16)
    ball((.433,0,.951),(.024,.093,.059),glass('#c5cbc7',.146),14)
    for s in (-1,1):
        curved([(.31,0,.949),(.241,s*.197,.962),(.211,s*.341,.985)],.014,steel)
        cyl((.247,s*.212,.968),(.207,s*.337,.985),.025,tire,10)
        if (index+s)%3:
            curved([(.286,s*.193,.964),(.305,s*.252,1.127),(.306,s*.308,1.159)],.009,belt,7)
            ball((.311,s*.313,1.158),(.028,.067,.047),belt,10)
        cyl((-.088,s*.065,.194),(-.205,s*.099,.01),.012,axle,8)
    if index%2:
        box((.579,0,.617),(.235,.309,.013),belt)
        for z in [.644,.702,.761,.823]:
            for s in [-1,1]:
                box((.579,.151*s,z),(.225,.01,.01),belt)
                box((.579+.113*s,0,z),(.009,.297,.01),belt)
        for i in range(7):
            for s in [-1,1]:
                box((.579+.036*(i-3),.153*s,.718),(.012,.009,.21),belt)
                box((.579+.113*s,.048*(i-3),.718),(.01,.011,.21),belt)
    if index in (3,4):
        # The padded winter flap hangs from the bars in the November photograph.
        wrap=mat('#89959e' if index==3 else '#879d9a',.86,0,.69)
        for j in range(7):
            y=(j-3)*.092
            a=.227+.039*cos(j)
            beam((.179,y,.923),(a,y,.287),.123,.066,wrap)
            ball((.163,y,.919),(.126,.077,.081),wrap,9)

@prototype
def parked_car(index):
    """Simple cars tucked against the service fence, also seen in reflection."""
    paint=mat(['#526171','#b8bbbc','#c6c7ca','#39373d','#eee8dd','#723a35'][index],.277,.53,.089)
    steel=mat('#9a9fa2',.25,.77)
    trim=mat('#292c31',.414,.31)
    tire=mat('#242327',.76,.037)
    pane=glass('#2b3945',.081)
    sections=[(-2.193,.697,.76),(-1.978,.833,.893),(-1.461,.878,.922),
              (-.822,.849,.979),(.97,.836,.927),(1.429,.853,.911),(2.034,.783,.837),(2.181,.667,.737)]
    v=[]
    f=[]
    for i,(x,w,z) in enumerate(sections):
        for s,h in [(-.86,.266),(-1,.435),(-1,z-.089),(-.922,z),(.922,z),(1,z-.089),(1,.435),(.86,.266)]:
            v.append((x,w*s,h))
        if i:
            for k in range(8):
                j=(i-1)*8
                f.append((j+k,j+(k+1)%8,j+(k+1)%8+8,j+k+8))
    f.extend([tuple(range(8)),tuple(reversed(range(len(v)-8,len(v))))])
    mesh(v,f,paint)
    top=1.486 if index%3 else 1.681
    for s in [-1,1]:
        q=[(-1.461,.776*s,.92),(-.824,.654*s,top-.052),(.385,.656*s,top-.054),(1.195,.753*s,.911)]
        quad(*q,pane)
        for p,r in zip(q,q[1:]+q[:1]):beam(p,r,.047,.038,paint)
        beam((-.27,.75*s,.897),(-.22,.641*s,top-.06),.052,.088,trim)
        ball((.813,.946*s,.994),(.11,.105,.073),paint,10)
        for x in (-1.343,1.332):
            cyl((x,s*.652,.32),(x,s*.861,.32),.319,tire,28)
            cyl((x,s*.86,.32),(x,s*.878,.32),.217,steel,22)
            cyl((x,s*.875,.32),(x,s*.885,.32),.094,trim,18)
        ball((2.139,.476*s,.695),(.091,.187,.062),glass('#babebc',.116),10)
        ball((-2.133,.496*s,.727),(.084,.174,.071),mat('#943533',.217,.24),10)
    for a,b,c,d in [(-1.461,.776,-.824,.654),(1.195,.753,.385,.656)]:
        quad((a,-b,.908),(a,b,.908),(c,d,top-.049),(c,-d,top-.049),pane)
    box((-.219,0,top-.042),(1.231,1.319,.093),paint)
    for s in [-1,1]:
        box((2.172*s,0,.553),(.046,.561,.117),trim)
        box((2.202*s,0,.518),(.017,.36,.089),mat('#33526f',.422,.17))

def cycle_parking():
    rng=random.Random(40412)
    def park(x,y,angle,z,motor=.193):
        a=angle+rng.uniform(-.177,.177)
        t=rng.random()
        if t<motor:
            scooter_obj=place(scooter(rng.randrange(6)),(x,y,z),a)
            scooter_obj.rotation_euler.x=rng.uniform(-.054,.036)
        elif t<motor+(1-motor)*.36:
            parked(x,y,a,z,rng.random()<.48,rng.uniform(-.152,-.068))
        else:
            bike(x,y,a,z)
    # The two wings are approached across a clear plaza between the rack rows.
    for j in range(73):
        x=-48.74+.747*j
        y=-27.681+rng.uniform(-.138,.152)
        if 12<j<31 or j in (5,38,39,47,55,65) or abs(x-2.03)<.38:continue
        park(x,y,1.424,-.009)
    for j in range(72):
        y=-9.23+.828*j
        x=32.23+rng.uniform(-.114,.195)
        if 24<j<34 or 56<j<62 or j in [0,4,8,13,19,36,45]:continue
        park(x,y,pi-.182,-.008)
    for i in range(12):
        a=radians(49.4+2.49*i)
        x,y=arc_xy(a,19.044+rng.uniform(-.15,.133))
        park(x,y,a-pi/2,-.022,.68)
    for j in range(14):
        x=43.55+rng.uniform(-.147,.167)
        y=-18.03+j*.909
        park(x,y,rng.uniform(-.16,.077),-.023,.782)
    for x,y,a,index,z in [(-35.44,-28.16,0,1,-.009),(-27.75,-28.1,.04,3,-.009),
                          (32.73,14.56,pi/2,2,-.008),(-21.08,-40.06,0,4,.051),(-16.41,-40.19,.12,0,.051),
                          (-48.9,-40.166,.04,4,.045),(-58.21,-40.19,.02,2,.045),(-84,54.52,.07,3,.022)]:
        place(parked_car(index),(x,y,z),a)
    for j in range(11):
        soft_post(8.87+1.329*j,-30.293)
    for j in range(8):
        soft_post(36.235,-16.153+1.171*j)
    lamp(2.03,-26.38,-1.57,6.08,True)
    lamp(-25.15,-26.28,-1.57)
    lamp(-53.02,-26.4,-1.57,6.08)
    for y in (12,45.1,76.3,106.45):
        lamp(31.02,y,0)
    lamp(47.52,-17.82,pi)
    finish('Rohm · parking and streetlights')

def street_furniture():
    frame=mat('#899196',.45,.427,.178)
    paint=mat('#d5d6cf',.552,.139,.232)
    white=mat('#d8d6cb',.46,.379)
    blue=mat('#115597',.38,.438)
    black=mat('#394142',.44,.48)
    # White cabinet on the brink of the outer verge.
    x,y=44.42,-24.49
    box((x,y,.111),(.659,.514,.166),frame)
    box((x,y,.81),(.643,.504,1.182),paint)
    box((x,y,1.422),(.701,.574,.058),white)
    box((x,y-.258,.801),(.601,.042,1.13),paint)
    box((x-.201,y-.282,.828),(.023,.015,.076),black)
    for j in range(5):
        box((x-.325,y,1.17-.045*j),(.01,.359,.015),frame)
    # Small blue-edged portable hut. The near door faces south.
    x,y=46.671,-21.177
    box((x,y,.147),(2.489,2.288,.22),thermal('#acaaa4'))
    box((x,y,1.541),(2.45,2.26,2.69),paint)
    box((x,y,2.846),(2.602,2.407,.179),blue)
    box((x,y,2.933),(2.53,2.39,.048),white)
    for i in range(7):
        box((x-1.19+i*.396,y-1.131,1.49),(.014,.016,2.47),frame)
    box((x-.105,y-1.16,1.401),(1.101,.113,2.255),frame)
    box((x-.105,y-1.233,1.401),(1.043,.068,2.197),paint)
    box((x-.514,y-1.29,1.364),(.039,.093,.107),black)
    for z in [.71,1.492,2.22]:
        box((x+.398,y-1.292,z),(.063,.036,.143),frame)
    for s in [-1,1]:
        box((x+1.225*s,y,1.763),(.159,1.864,1.067),frame)
        box((x+1.311*s,y,1.763),(.047,1.768,.969),glass('#3d4846'))
        for dy in (-.594,.594):
            box((x+1.346*s,y+dy,1.763),(.037,.036,1.004),white)
    # Slender pole by the right ginkgo survives in the current winter view.
    x,y=35.47,-19.79
    cyl((x,y,.093),(x,y,5.237),.059,frame,12,.044)
    box((x,y,4.489),(.158,.155,.43),white)
    frame_tip=(x+.322,y+.369,5.096)
    beam((x,y,5.096),frame_tip,.072,.067,frame)
    box(frame_tip,(.353,.125,.143),paint,.2)
    finish('Rohm · service cabinet and hut')

def planting_island():
    outcrop()
    tree(28.5,-27.2,11.7,'sparse',.096)
    tree(35.58,-21.8,12.5,'sparse',.096)
    tree(31.53,-23.43,7.8,'crooked',.096)
    rng=random.Random(3713)
    grass_tones=[mat(c,.82) for c in ['#867536','#887342','#7c782c','#768039','#5c6329','#97944b']]
    leaves=[mat(c,.73) for c in ['#e3ad2f','#e5bf35','#b9892d','#d7ac2d','#d9981d','#9e7a35']]
    # Leaf fans and short, wind-laid blades against the stone's lower contour.
    for k in range(3605 if os.getenv('UNDERSTORY','1')=='0' else 0):
        a=rng.uniform(.028,pi/2-.028)
        maxr=CURB-.064
        minr=10.628/(sin(a)+cos(a))
        r=sqrt(rng.uniform(minr*minr,maxr*maxr))
        x,y=arc_xy(a,r)
        if k%4==0:
            p=rng.uniform(0,tau)
            size=rng.uniform(.034,.084)
            def tip(j):
                f=p+j*.476
                w=size*(1-.155*abs(j))
                return (x+w*cos(f),y+w*sin(f),.102+.003*cos(3*j)+.003*abs(j))
            face([(x,y,.102),tip(-1.44),tip(-1),tip(-.56),tip(-.082),tip(.134),
                  tip(.561),tip(1.1),tip(1.45)],rng.choice(leaves))
        if k%4 and r<11 and k%3:continue
        for i in range(5):
            p=rng.uniform(0,tau)
            dx,dy=cos(p),sin(p)
            h=rng.uniform(.028,.084)
            w=rng.uniform(.002,.006)
            r0=rng.uniform(.005,.047)
            xx,yy=x+dx*r0,y+dy*r0
            face([(xx+dy*w,yy-dx*w,.089),(xx-dy*w,yy+dx*w,.089),
                  (xx+dx*h*.44-.011,yy+dy*h*.44,.093+h)],rng.choice(grass_tones))
    for x,y in [(28.5,-27.2),(35.58,-21.8),(31.53,-23.43)]:
        cyl((x,y,.09),(x,y,.102),.391,ground('soil'),21)
    finish('Rohm · ginkgo lawn')

def planting():
    rng=random.Random(10869)
    for i in range(25):
        x,y=45.88+rng.uniform(-.343,.508),-15.483+7.04*i
        tree(x,y,rng.uniform(15.8,20.51),'poplar',.053)
    tree(42.198,-29.552,15.69,'plane',.036)
    tree(44.86,-23.65,17.24,'poplar',.055)
    for j in range(7):
        tree(-46.9+7.988*j,-22.5,7+rng.uniform(-.65,1.82),'locust',.36)
        tree(25.74,-2.15+8.1*j,8.8+rng.uniform(-.423,1.564),'pine' if j in (1,4) else 'plane',.395)
    for j in range(6):
        tree(-81.3+7.14*j,-43.36,10.7+rng.uniform(-1.65,.85),'plane',.04)
    for j in [0,2,3,4,5,6,7,8,9]:
        tree(-56.81,.32+j*5.5,8.85+rng.uniform(-.67,1.134),'green',.059)
    for i in range(22):
        litter(-47.51+i*2.497,-26.66,2.447,.83,25,.002)
        litter(31.498,-9.58+i*2.856,.77,2.86,21,.004)
    litter(-5.13,-30.207,49.6,.563,206,-.001)
    litter(18.8,-29.93,12.16,1.13,53,.007)
    litter(35.732,-11.85,1.45,10.035,57,.008)
    litter(-32.57,-38.99,19.46,.67,48,.064)
    litter(45.92,-8.17,2.381,18.74,221,.067)
    finish('Rohm · planted verges')

def grounds():
    cycle_parking()
    street_furniture()
    planting_island()
    planting()
