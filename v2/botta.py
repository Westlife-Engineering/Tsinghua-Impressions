"""Wentu. The road, north parking court, four flights, high garden, arc and south lawn."""
from studio import *
from qingju import parked
from surfaces import granite,ground,sett,glazing
import avenue

C=(56.6,102.2)
DECK=4.35
ROOF=DECK+18.36
RAD=26.5
FRONT=135.5
WEST=29.5
STAIR=10.2
STEP=(DECK-.13)/32
PITCH=.4
RUN=PITCH*8
REST=1.36
P=RUN+REST
END=FRONT-3*P-RUN
def grade(x,y):
    return DECK if y<END else .13 if y>=FRONT else .13+sum(min(8,max(0,(FRONT-y-i*P)/PITCH))*STEP for i in range(4))
def edge(y):
    return WEST-STAIR
def foot(y):
    return avenue.axis(y)+12.83

def access():
    R=random.Random(707)
    base=granite('#74716a')
    border=sett('#a18573',.8,.347,0,'z',.0027,.084)
    surface=[granite(c,.30,.66) for c in ['#898784','#938f8a','#8f8a89','#888685','#898782']]
    paving=sett('#9c9893',.593,.297,.5,'z',.0029,.095)
    block(WEST,133,129.47,144.94,-.03,.13,paving)
    slab([(foot(133),132),(WEST,132),(WEST,144.94),(-1.12,144.94)],-.066,.13,paving)
    slab([(-2.52,137.19),(foot(131),130.15),(19.31,135.49),(10.89,144.9),(-2.52,144.9)],-.064,.132,sett('#918b87',.717,.36,.5,'z',.003,.078))
    # Granite nosings, individual joins, drainage ledge, and a low slope following the flights.
    for i in range(4):
        y=FRONT-i*P
        for j in range(8):
            h=.13+(i*8+j+1)*STEP
            a=y-j*PITCH;b=a-PITCH
            block(WEST-STAIR+.34,WEST-.34,b-.012,a,.059,h-.008,base)
            x0=WEST-STAIR+.35
            for k in range(8):
                x=x0+(STAIR-.70)/8*k;t=x0+(STAIR-.70)/8*(k+1)
                block(x+.001,t-.001,b,a+.008,h-STEP+.003,h,R.choice(surface))
                block(x+.001,t-.001,a+.008,a+.011,h-.042,h-.004,R.choice(surface))
                for p in (.031,.053,.075):
                    block(x+.014,t-.014,a-p,a-p+.006,h,h+.00085,'#655f5b')
        if i<3:block(WEST-STAIR,WEST,y-P,y-RUN,.08,h,sett('#8c8782',1.1875,.34,0,'z',.002,.091,WEST-.35,y-RUN))
        for x in [WEST-STAIR,WEST-.35]:
            z=.13+i*8*STEP+.117
            a=y-RUN
            for u in [x,x+.35]:
                quad((u,y,.12),(u,y,z),(u,a,z+8*STEP),(u,a,.12),border)
            quad((x+.35,y,z),(x,y,z),(x,a,z+8*STEP),(x+.35,a,z+8*STEP),border)
            block(x,x+.35,y-.017,y,.08,z,border)
            if i<3:block(x,x+.35,y-P,y-RUN,.08,z+8*STEP,border)
    block(WEST-STAIR,WEST,END-.04,END,.15,DECK,base)
    channel=mat('#454546',.39,.65)
    block(WEST-STAIR,WEST,FRONT+.08,FRONT+.259,.13,.134,'#29292a')
    for i in range(296):
        x=WEST-STAIR+i*.03454
        block(x,x+.013,FRONT+.08,FRONT+.259,.134,.136,channel)
    finish('West | four flights, risers and drainage grille')
    # Parking occurs on the low, shaded side of the wing, not on the library forecourt.
    for j in range(14):
        x=32.58+j*7.41
        y=143.61
        block(x-1.12,x+1.12,y-1.17,y+1.17,.113,.139,ground('soil'))
        for d in (-1,1):
            block(x-1.19,x+1.19,y+d*1.13-.07,y+d*1.13+.07,.13,.188,base)
            block(x+d*1.13-.07,x+d*1.13+.07,y-1.1,y+1.1,.13,.19,base)
        tree(x,y,R.uniform(14,21),'poplar',.14)
    block(29.51,133,144.76,145,.02,.16,base)
    for y,lo,hi,skip in [(143.62,30.46,130,.19),(140.81,29.93,129,.24),(136.34,30.56,126,.39),(133.71,31.27,77,.36)]:
        for j in range(ceil((hi-lo)/.786)):
            x=lo+j*.786
            if R.random()<skip or (39.6<x<46.3 or 59<x<63):continue
            if y>143 and x>30.94 and abs((x-32.58+3.705)%7.41-3.705)<1.68:continue
            a=R.uniform(-1.66,-1.12)+pi*(R.random()<.45)
            bx=x+R.uniform(-.051,.081);by=y+R.uniform(-.15,.17)
            if R.random()<.74:parked(bx,by,a,.132,R.random()<.6,R.uniform(-.16,-.063))
            else:bike(bx,by,a,.133)
    for x in (10.74,12,12.88,13.63,14.41,16.1,16.84,17.59,18.42,19.18,27.33,28.23,29.15,30.13):
        parked(x,137.06+R.random()*.58,R.uniform(-1.51,-.86),.132,R.random()<.72,-.087)
    finish('North court | parking and tree wells')

def vent(x,y,z,w,d,h,angle=0):
    stone=granite('#918d83')
    grille=mat('#444445',.51,.54)
    for dx in (-w*.5+.091,w*.5-.091):
        box((x+dx*cos(angle),y+dx*sin(angle),z+h*.5),(.18,d,h),stone,angle)
    box((x,y,z+.255),(w,d,.51),stone,angle)
    box((x,y,z+h-.11),(w+.061,d+.06,.22),stone,angle)
    box((x,y,z+h*.5),(w-.36,d-.46,h*.94),'#373638',angle)
    for signum in (-1,1):
        for i in range(int((h-.77)/.063)):
            v=signum*(d*.5-.106)
            box((x-v*sin(angle),y+v*cos(angle),z+i*.063+.54),(w-.353,.11,.027),grille,angle)
        for dx in (-w*.249,0,w*.249):
            box((x+dx*cos(angle),y+dx*sin(angle),z+h*.5),(.035,d-.15,h*.89),grille,angle)

def bankheight(x,y):
    footZ=.356 if y<131 else .338
    f=min(1,max(0,(x-foot(y))/(edge(y)-foot(y))))
    z=footZ+(DECK-footZ)*f
    if y>END:
        z=footZ+min(f,max(0,(grade(x,y)-footZ)/(DECK-footZ)))*(DECK-footZ)
    return z
def bank():
    lawn=grass()
    lut=granite('#716e6a')
    trim=granite('#515252')
    R=random.Random(63)
    # The ridge and the run of the steps are break lines of the same surface.
    rows=[76.01+i*.974 for i in range(54) if 76.01+i*.974<END]
    rows+=list(sorted({FRONT-i*P-j*RUN/8 for i in range(4) for j in range(9)}))
    def section(y):
        lo=foot(y);hi=edge(y)
        k=lo+(hi-lo)*max(0,(grade(0,y)-.356)/(DECK-.356))
        return [lo,k,hi]
    def pt(x,y):return x,y,bankheight(x,y)
    for a,b in zip(rows,rows[1:]):
        p,q=section(a),section(b)
        for i in (0,1):
            v=[pt(p[i],a),pt(p[i+1],a),pt(q[i+1],b),pt(q[i],b)]
            if p[i]==p[i+1]:del v[1]
            if q[i]==q[i+1]:del v[-1]
            if len(v)>2:face(v,lawn)
        x0=foot(a);x1=foot(b)
        lintel((x0,a),(x1,b),.011,.399,.269,lut)
        lintel((x0,a),(x1,b),.399,.449,.298,trim)
    for y in (FRONT,):
        a,b,c=section(y)
        for x,u in ((a,b),(b,c)):
            if u>x:quad((x,y,.088),(u,y,.088),pt(u,y),pt(x,y),lut)
    for i,y in enumerate([85.04,92.05,99.4,105.95,111.24,118.64,125.43,132.45]):
        x=R.uniform(17.17,18.88)
        tree(x,y,R.uniform(3.9,5.67) if i<5 else R.uniform(5.21,7.58),'green',bankheight(x,y)-.126)
    # Two dark retaining strips and flush round light wells visible just above eye level from the road.
    for y in (83.05,100.52):
        for d in (-.74,.74):
            a,b=foot(y),edge(y);v=y+d
            h=bankheight(a,v)+.296;H=bankheight(b,v)+.19
            beam((a,v,h),(b,v,H),.19,.13,trim)
            beam((a,v,h-.253),(b,v,H-.253),.16,.43,lut)
        quad((a,y-.74,h-.17),(b,y-.74,H-.17),(b,y+.74,H-.17),(a,y+.74,h-.17),trim)
    for i,(x,y) in enumerate([(14,131),(10,123),(15,118),(11,112),(13,106),(11.28,91.25),(15.4,88.6),(15.41,96.6),(11.33,96.6),(13.3,78),(16.3,69)]):
        h=bankheight(x,y)
        normal=Vector((bankheight(x-.01,y)-bankheight(x+.01,y),bankheight(x,y-.01)-bankheight(x,y+.01),.02)).normalized()
        p=Vector((x,y,h))
        cyl(p-.38*normal,p+.037*normal,.601,granite('#d3cbb6'),36)
        cyl(p+.036*normal,p+.049*normal,.461,glass('#424849'),36)
        cyl(p+.048*normal,p+.056*normal,.032,trim,12)
    vent(27.9,94.12,DECK,4.13,2.61,2.89,pi*.58)
    vent(14.48,83.01,bankheight(14.48,83.01)-.88,3.95,1.62,2.37,.04)
    for i in range(15):
        bush(25.98+.22*i,92.31+.38*i,R.uniform(1,1.76),R.uniform(.76,2.42),DECK)
    finish('High western bank | slope, wells, retaining stone and vents')

def terrace():
    # Four concave ribbons of autumn lawn along the arc, with a stair against the east end.
    granite1=sett('#aca696',1.251,.335,.5,'xy',.0035,.112)
    trim=granite('#b6b09f')
    way=sett('#98958f',.65,.65,0,'z',.0035,.061)
    stone=sett('#958d84',.885,.446,.5,'z',.003,.071)
    R=random.Random(507)
    block(19.3,129.35,75.99,END,.02,DECK-.024,granite1)
    block(29.71,129.02,END,130.36,.02,DECK-.06,stone)
    block(19.3,129.35,75.99,END,DECK-.068,DECK,way)
    block(29.71,129.02,END,130.36,DECK-.08,DECK-.023,way)
    block(19.3,129.35,75.62,76.01,DECK-.31,DECK,trim)
    def front(x,k):
        return 57.3+4.654*k+min(1,(x-54)**2/1322)*2.87*(1-k/4)
    def h(k):return .13+k*(DECK-.13)/4
    def band(x,j,k):
        y=front(x,k);Y=front(x,k+1)
        return (x,y+[0,.38,Y-y][j],h(k)+[.557,.557,(DECK-.13)/4][j])
    for k in range(4):
        z=h(k)
        def berm(p,q):
            a,b=band(p,0,k),band(q,0,k)
            c,d=band(p,1,k),band(q,1,k)
            e,f=band(p,2,k),band(q,2,k)
            quad((p,a[1],z-.16),(q,b[1],z-.16),b,a,granite1)
            quad(a,b,d,c,trim)
            quad(c,d,f,e,grass())
            beam(a,b,.054,.062,trim)
        for j in range(44):
            x=19.3+j*(77.65-19.3)/44
            berm(x,x+(77.65-19.3)/44)
        for j in range(4):berm(90+j*3.02,90+(j+1)*3.02)
        for x in (19.3,77.65,90.,102.08):
            a,b,c=[band(x,j,k) for j in (0,1,2)]
            face([(x,a[1],.07),a,b,c,(x,c[1],.07)],granite1)
        r=front(90,k)
        for i in range(8):
            z=h(k)+(i+1)*STEP
            y=r+.373*i
            block(77.65,90,y,y+.373,.022,z,stone)
            block(77.66,89.99,y-.02,y+.038,z-.023,z+.003,trim)
        block(77.65,90,r+8*.373,front(90,k+1)+.012,.015,z,stone)
    for x in (101.71,90.61,77.22):
        for k in range(4):
            a=front(x,k);b=front(x,k+1)
            block(x-.37,x+.37,a,b,.04,h(k+1)+.087,granite1)
            block(x-.39,x+.39,a,b,h(k+1)+.08,h(k+1)+.146,trim)
    # The south-west corner wraps the flank of each terrace. Bring the
    # sloping bank down to the exact ramped section of the four flights.
    def crest(y):
        if y<front(19.3,0):return .17+(y-54.27)/(front(19.3,0)-54.27)*.436
        for k in range(4):
            u=front(19.3,k);v=front(19.3,k+1)
            if u<=y<v:return h(k)+.55+.505*max(0,(y-u-.38)/(v-u-.38))
        return DECK
    def corner(x,y):
        r=min(1,max(0,(x-foot(y))/(19.3-foot(y))))
        k=min(1.,max(0.,(y-54.27)/21.65))
        return .154+.202*k+r*(crest(y)-.154-.202*k)
    ys=[54.27,56.13,58.21]+[front(19.3,k)+d for k in range(4) for d in [-.162,.02,.39,1.67,2.68]]+[75.916,76.01]
    for y,Y in zip(ys,ys[1:]):
        def row(t,j):
            x=foot(t)+(19.3-foot(t))*j/11
            return (x,t,corner(x,t))
        for j in range(11):quad(row(y,j),row(y,j+1),row(Y,j+1),row(Y,j),grass())
        beam(row(y,0),row(Y,0),.224,.176,trim)
        beam(row(y,11),row(Y,11),.167,.101,trim)
        quad((19.3,y,.071),(19.3,Y,.071),row(Y,11),row(y,11),granite1)
    beam(row(ys[0],0),row(ys[0],11),.146,.143,trim)
    for x,y in [(13.32,58.12),(15.71,59.06),(18.11,59.55),(16.51,63.112)]:
        bush(x,y,1.653,.467+.218*cos(y),corner(x,y)-.082)
    # The descending garden stops west of the plaque and the lower horizontal walk.
    wall=granite('#959285')
    for i in range(8):
        x=102.08+3.408*i
        for j in range(8):
            y=64.92+1.384*j
            def zz(v):return .16+(DECK-.16)*(v-64.92)/(75.992-64.92)
            a,b=zz(y),zz(y+1.384)
            quad((x,y,a),(x+3.408,y,a),(x+3.408,y+1.384,b),(x,y+1.384,b),grass())
            if i in (0,7):
                X=x if i==0 else x+3.408
                quad((X,y,.083),(X,y+1.384,.083),(X,y+1.384,b),(X,y,a),wall)
        if i%3!=2:
            tree(x+1.46,70.,6.6+sin(x),'green',2.06)
            for j in range(5):bush(x+j*.692,65.15,1.16,.684,.164)
    block(102.26,117.06,53.06,64.69,.074,.186,grass())
    for j in range(3):
        for k in range(6):bush(103.34+2.41*k,54.42+4.02*j,2.324,.584+.124*sin(k+j),.175)
    # The east court is a grid of planted beds interrupted by paving.
    for i in range(4):
        for j in range(3):
            x=83.67+10.82*i;y=87.18+j*8.67
            if i==0 and j==0:continue
            block(x,x+9.15,y,y+7.62,DECK-.021,DECK+.078,trim)
            block(x+.13,x+9.02,y+.12,y+7.52,DECK+.07,DECK+.137,grass())
            if i+j in (1,3,5) or j==2:
                tree(x+4.51,y+3.9,R.uniform(6,10),'green',DECK+.114)
    for i in range(3):
        for j in range(6):
            x=83.19+7.215*j;y=78.1+2.55*i
            block(x,x+6.63,y,y+2.35,DECK-.01,DECK+.081,grass())
            if j>4:continue
            for k in range(6):bush(x+.59+k*1.023,y+1.11,1.27,.31+.161*sin(j+k),DECK+.06)
    for x,y in [(23,84.33),(21.11,95.14),(21.35,106.54)]:
        block(x-1.27,x+1.27,y-2.3,y+2.3,DECK,DECK+.165,trim)
        block(x-1.14,x+1.14,y-2.23,y+2.23,DECK+.16,DECK+.183,ground('soil'))
        for j in range(4):bush(x,y+(j-1.53)*1.11,1.81,R.uniform(.37,.92),DECK+.16)
    for j in range(68):
        x=26.7+.72*j
        if j in (8,12,22,29,40,56,64) or R.random()<.25:continue
        if 31<x<40 or 53<x<60 or (j%6 in (2,5) and x<62):continue
        parked(x,55.848+R.uniform(-.45,.53),R.uniform(.81,1.68)+pi*(R.random()<.36),.132,R.random()<.51,R.uniform(-.141,-.076))
    for x in [43.12,65.43,70.48]:
        block(x-.91,x+.91,54.68,56.61,.125,.177,ground('soil'))
        tree(x,55.62,5.53+R.random()*2.15,'sapling',.174)
        for y in (54.68,56.61):block(x-.92,x+.92,y-.05,y+.05,.125,.206,trim)
    finish('South | terraced lawn and planted squares')

def forecourt():
    R=random.Random(6323)
    way=sett('#a29c94',.88,.41,.5,'z',.0035,.11)
    pavers=sett('#9e745b',.24,.122,.5,'z',.0022,.101)
    base=granite('#867a71')
    # Hand-set bond at the road, pale stone through the open bay.
    slab([(avenue.axis(5)+9.06,5),(129.46,5),(129.46,85),(19.31,85),(19.31,56.47),(avenue.axis(56.47)+9.06,56.47)],-.041,.13,way)
    slab([(avenue.axis(52)+9.06,52),(19.3,52),(19.3,133.0),(avenue.axis(133)+9.06,133)],-.025,.127,way)
    avenue.strip(9.01,12.19,5,136.2,.138,sett('#968781',.579,.291,0,'z',.003,.082))
    slab([(12.7,5.1),(34.16,5.1),(28.77,51.34),(9.78,51.34)],.128,.139,pavers)
    for i in range(3):
        y=9.53+14.28*i;end=y+9.73
        a=avenue.axis(y)+12.46;b=avenue.axis(end)+12.46
        pts=[(a,y),(a+6.29,y),(b+6.29,end),(b,end)]
        slab(pts,.13,.192,grass())
        for p,q in zip(pts,pts[1:]+pts[:1]):lintel(p,q,.138,.233,.139,base)
        x=a+4.39
        block(x-.18,x+.18,y+.5,y+1.1,.175,3.47,mat('#5a5959',.52,.54))
        for j in range(8):
            block(x-.19,x-.18,y+.71,y+.88,2.84-j*.17,2.86-j*.17,'#bdbaad')
    # Red sidewalk, level kerb cuts and tree wells flank the portal. A second
    # row and a low, open barrier precede the recessed glass.
    steel=mat('#55514f',.345,.65,.155)
    edging=granite('#ada99f')
    block(34.81,86.73,8.13,11.79,.129,.154,pavers)
    for lo,hi in [(35.1,57.26),(59.47,84.74)]:
        for a,b in [(5.24,8.13),(11.79,17.86)]:
            block(lo,hi,a,b,.124,.174,grass())
            for v in (a,b):
                block(lo-.06,hi+.06,v-.069,v+.069,.132,.224,edging)
        for x in (lo,hi):
            block(x-.061,x+.061,5.22,8.14,.139,.214,edging)
            block(x-.061,x+.061,11.79,17.92,.139,.214,edging)
    for x in (37.13,42.44,47.53,52.16,56.12,61.1,66.06,71.33,76.18,81.49):
        for y in (6.55,14.27):
            z=y+R.uniform(-.531,.31)
            block(x-.88,x+.88,z-.87,z+.87,.147,.181,ground('soil'))
            tree(x,z,R.uniform(5.91,9.8),'green',.156)
    for lo,hi in ((36.62,57.10),(60.17,84.11)):
        for k in range(2):
            z=.242+.998*k
            cyl((lo,18.613,z),(hi,18.613,z),.037,steel,10)
        for j in range(1,int((hi-lo)*6.464)):
            x=lo+j*.153
            cyl((x,18.613,.152),(x,18.613,1.251),.022,steel,8)
    # Low stone plinth around the side of the sunken corridor.
    block(86.07,88.82,12.57,20.61,.13,.727,base)
    block(86.01,88.88,12.48,20.71,.726,.823,edging)
    for y in (12.5,20.59):
        for i in range(21):
            x=86.12+.128*i
            cyl((x,y,.801),(x,y,1.726),.026,steel,8)
        cyl((86.09,y,1.726),(88.78,y,1.726),.042,steel,10)
    for y in [6.12,18.14]:
        block(90.01,120.01,y,y+.25,.13,.134,base)
    # Faceted charcoal bollards with a cut bamboo inlay on the long face.
    # The white strip looks like writing until the west approach is enlarged.
    graphite=mat('#59595a',.384,.57,.097)
    paper=mat('#dcdcd3',.32,.27)
    for x in [87.11,121.1]:
        a=radians(-98);y=8.512
        def cp(u,v,z):return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z)
        box(cp(0,0,1.563),(.33,.154,2.864),graphite,a)
        box(cp(0,0,.201),(.352,.171,.141),steel,a)
        box(cp(0,0,3.0),(.33,.154,.013),steel,a)
        for i in [-1,0,1]:
            z=.927-.026*i
            for j in range(6-i*i):
                u=i*.071+.009*sin(j+i)
                t=z+.311+.033*sin(2*j-i)
                v=u+.009*sin(i+j*.74)+.001
                beam(cp(u,-.079,z),cp(v,-.079,t),.009,.003,paper)
                box(cp(u,-.079,z),(.021,.003,.008),paper,a)
                for m in [-1,1]:
                    c=u+.035*m;d=c+.016*m
                    face([cp(u,-.0796,z+.013),cp(c,-.0796,z+.067),
                         cp(d,-.0796,z+.074),cp(c,-.0796,z+.046)],paper)
                z=t+.014
    for xx,yy in [(125.1,7.38),(132.65,9.74),(129.6,5.99)]:
        tree(xx,yy,6.15+sin(xx),'sapling',.17)
        for j in range(3):
            t=.64+2*pi*j/3
            cyl((xx+.731*cos(t),yy+.731*sin(t),.178),(xx-.052*cos(t),yy-.052*sin(t),1.928),.031,'#857158',7)
        cyl((xx,yy,1.768),(xx,yy,1.841),.104,'#494138',9)
    for j in range(4):
        a=5.599+3.623*j
        b=a+3.606
        block(121.53,135.16,a,b,.11,.188,ground('soil') if j<2 else grass())
        block(121.46,121.6,a,b,.119,.231,edging)
        for y in [a,b]:block(121.48,135.22,y-.059,y+.048,.134,.244,edging)
        for k in range(6):
            if j==2 and k in [1,2]:continue
            bush(122.64+2.06*k,a+1.653,1.28+R.random()*.49,.561+R.random()*.586,.181)
        tree(127.26 if j%2 else 131.27,a+2.22,9.6-j*.56,'green',.21)
    # A narrow bay behind the lip. Wheels run along the footway, clear of the road.
    block(122.53,135.47,4.395,5.588,.115,.147,way)
    for i in range(8):
        if i==4:continue
        x=123.442+i*1.574
        parked(x,4.764+R.uniform(-.096,.13),R.uniform(-.411,-.095)+(pi if i in [1,3] else 0),.148,R.random()<.58,R.uniform(-.132,-.069))
    for y in [21.72,26.,30.,37.,41.12,45.81]:
        tree(133.11,y,R.uniform(6.9,9.62),'sapling',.14)
    for i in range(23):
        parked(93.7+i*1.25,46.53+R.uniform(-.32,.28),R.uniform(.94,1.31),.137,R.random()<.4,-.082)
    finish('Humanities | west and south courts')
def mmw():
    import humanities
    humanities.build()
def build():
    access()
    forecourt()
    bank()
    terrace()
    import reading
    reading.build()
    mmw()
def views():
    return {
        'intersection':((-7,165,1.66),(24,127,8.6),26),
        'canosteps':((16.4,150,1.47),(35,125,10.4),22),
        'lawn':((44,51,1.64),(56,101,12.41),24),
        'slope':((2.1,104.5,1.65),(49,104,11.8),23),
        'upper':((23,115,6.17),(18,144,3.4),23),
        'gable':((24,124.5,4.3),(39.5,100,10),19),
        'parking':((32,145,1.68),(94,130,4.6),27),
        'mmw':((9.7,-3,1.7),(37,44,10),26),
        'westface':((1.6,26.5,2.86),(33,30.5,10.79),32),
        'portal':((127.8,-2.88,1.7),(101,23,9.73),22),
        'crossing':((15,13,1.77),(46,50,8.48),24),
        'southwest':((12,61,2.3),(48,95,12.7),23),
        'roof':((78,40,74),(62,100,8),22),
        'landing':((23.8,117.7,5.95),(45,94,11.35),23),
        'northeast':((149,158,3.1),(79,121,11.2),24)
    }
def camera(shot,t):
    u=t*t*(3-2*t)
    if shot=='turn':
        # Cross the fork only after the canopy on the right-hand verge clears.
        eye=(-7.85+23.14*(t*.49+.51*t*t),156.3-12.68*t+1.62*sin(pi*t),1.65+.31*u)
        target=(21.1+13.57*t,121.42-3.97*t,6.13+2.72*u)
        if os.getenv('QTURN','e')=='a':
            eye=(-6.3+23.61*t,152.32-7.07*t,1.67+.82*u)
            look(eye,(42.4-9.27*t,127.35-4.01*t,4.54+3.12*u),22.73-2.*t,.002*sin(t*pi),.084)
        elif os.getenv('QTURN')=='b':
            eye=(-7.33+27.32*t,154.81-12.27*t,1.64+.37*sin(t*pi*.71))
            a=radians(54.4-31.89*(.25*t+.75*u))
            look(eye,(eye[0]+30*sin(a),eye[1]-30*cos(a),6.45+1.58*u),21.8-.8*t,.002*sin(t*pi),.073)
        else:look(eye,target,24.7-3.05*t,.002*sin(t*pi),.071)
    elif shot=='library':
        v=t+.19*t*(1-t)
        y=138.57-27.03*v
        def shoulder(val):
            return val if val>1.29 else max(val+1.29,0)**2/5.16
        z=1.766+4.22*(shoulder(FRONT-y)-shoulder(END-y))/(FRONT-END)+.071*sin(t*pi)
        e=max(0,min(1,(t-.16)/.84))
        e=e*e*(3-2*e)
        x=21.94+.85*t+.59*e
        a=radians(19.5+61.93*e)
        look((x,y,z),(x+sin(a)*21,y-cos(a)*21,z+3.58-.69*e),21.43,.0008*sin(16*t),.061-.019*e)
    elif shot=='courtview':
        x=15.89+12.67*t
        y=32.14+10.96*t
        look((x,y,1.88+t*2.26),(50.5+5.31*t,84.1+4.38*t,9.26+t*1.38),28.5,0,.053)
