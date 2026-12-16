"""Street, retaining walls and passages separating the lecture buildings."""
from acad_parts import *
from grove import prototype
from third_court import manhole

def curb(y):return 6.3-.065*y
def turn(x,y,r,a,b,n=12):
    return [(x+r*cos(t),y+r*sin(t)) for t in (radians(mix(a,b,j/n)) for j in range(n+1))]

@lru_cache(None)
def curbmat():
    return granite('#a49e92',.431)

def edging(points,z=.081,height=.141,width=.142,section=1.36):
    for a,b in zip(points,points[1:]):
        w=Bay(a,b)
        n=max(1,round(w.w/section))
        for i in range(n):
            w.b(w.w*(i+.5)/n,0,z+height*.5,max(.006,w.w/n-.005),width,height,curbmat())

def crossing():
    white=mat('#d5d1c2',.773,0,.737)
    paint=mat('#b79c5a',.748,0,.814)
    for i in range(10):
        y=-3.932+i*.811
        block(118.41,121.846,y,y+.377,.0007,.003,white)
    for i in range(11):
        x=125.44+i*9.421
        block(x,x+3.513,-.062,.058,.0003,.002,paint)
    # A short field of diagonal yellow hatching lies beyond the crossing.
    for i in range(9):
        x=131.312+i*1.283
        lintel((x,-3.73),(x+1.461,-2.162),.001,.0035,.113,paint)
    for i in range(4):
        y=3.09-i*1.88;x=122.95
        matl=granite(('#b4ac9c','#ada599','#c2b7ac','#b5aca4')[i],.536)
        cyl((x,y,.001),(x,y,.026),.214,matl,28,.226)
        cyl((x,y,.026),(x,y,.061),.226,matl,28,.22)
        cyl((x,y,.061),(x,y,.127),.219,matl,28,.152)
        cyl((x,y,.119),(x,y,.159),.139,matl,24,.156)
        ball((x,y,.315),(.211,.211,.211),matl,32)
    for x,y in [(129.671,-2.282),(174.29,1.07),(28.831,-3.252),(145.571,-5.697),
                (118.34,-29.441),(119.872,-56.794),(20.534,-77.483),(30.184,-107.421)]:
        place(manhole(1),(x,y,(.13 if y<-4.25 and (x<112 or x>124) and y>-103.6 else 0)+.0008),x+y)

def terrain():
    block(6.0,231,-112,5,-7.98,-1.078,'#776551')
    black=asphalt()
    plaza=sett('#a09b94',.572,.286,.5,'z',.0027,.087)
    pale=sett('#aaa197',.41,.205,.5,'z',.003,.121)
    for a,b in [(-111.4,-103.6),(-4.25,4.25)]:
        extrude([(curb(a),a),(231,a),(231,b),(curb(b),b)],-.56,0,black)
    # Raised footways surround a fully continuous asphalt lane.
    # The side lane starts east of the raised deck. The sunken court has its own floor.
    block(111.13,231,-103.602,-4.249,-.919,-.005,black)
    for a,b in [(-103.6,-94.),(-94.,-50.91),(-50.91,-4.25)]:
        extrude([(curb(a),a),(22,a),(22,b),(curb(b),b)],-.68,PAVE,pale)
    for a,b in [(-103.6,-94.),(-50.91,-4.25)]:block(22.,111.16,a,b,-.64,PAVE,plaza)
    block(41.54,111.16,-94,-50.91,-.71,PAVE,plaza)
    for a,b in [(-112,-111.4)]:
        extrude([(curb(a),a),(231,a),(231,b),(curb(b),b)],-.27,.12,grass())
    extrude([(curb(4.25),4.25),(231.,4.25),(231.,5.),(curb(5.),5.)],-.233,PAVE,plaza)
    edging([(curb(4.25),4.25),(117.68,4.25)],.012,.145,.177)
    edging([(122.42,4.25),(229.775,4.25)],.012,.145,.177)
    left=[(111.16,-4.25)]+turn(111.185,-8.195,3.945,90,0)+turn(114.011,-99.527,4.073,0,-90)
    left.append((111.16,-103.6))
    right=turn(125.534,-8.623,4.373,90,180)+turn(128.547,-99.177,4.423,180,270)
    extrude(left,-.704,PAVE,plaza)
    extrude(right+[(231.,-103.6),(231.,-4.25)],-.664,PAVE,plaza)
    edging(left,.012,.166,.143)
    edging(right,.011,.162,.147)
    for y,x0,x1 in [(-4.25,9.756,111.185),(-4.25,125.534,210.315),(-4.25,222.61,229.8),
                    (-103.6,16.85,111.154),(-103.6,128.557,132.677),(-103.6,144.455,204.81)]:
        edging([(x0,y),(x1,y)],.008,.173,.207)
    for lo,hi in [(-101.633,-66.55),(-63.889,-48.701),(-38.59,-6.47)]:
        edging([(curb(lo)+.113,lo),(curb(hi)+.113,hi)],-.019,.225,.224,1.)
    # A paved pedestrian street continues under the overhead walkways.
    walk=Bay((219.51,-11.12),(129.68,-100.95))
    walk.q(0,walk.w,-4.568,4.568,.115,.138,sett('#918e87',.662,.331,.5,'z',.003,.079))
    for v in (-4.453,4.453):
        walk.b(walk.w*.5,v,.139,walk.w,.149,.002,granite('#8a837b'))
    for i in range(11):
        walk.b(5.+11.846*i,0,.14,.123,9.119,.004,granite('#aca294'))
    crossing()
    finish('Lecture district · north and south lanes, four spheres and pedestrian street')

def rubble(wall):
    # Broken-faced rubble like the retaining wall below III.
    rock=[granite(c,.518) for c in ['#806e62','#72635a','#826e57','#766352','#7e7468','#7d644f','#60564b','#776961']]
    for j in range(5):
        x=.0
        while x<wall.w-.043:
            length=min(wall.w-x,RNG.uniform(.257,.64));z=.163+j*.283
            p=RNG.uniform(.026,.068);q=min(.072,length*.12)
            base=z+RNG.uniform(-.032,.046);h=.249+RNG.uniform(-.012,.029)
            profile(wall,[(x+.006,base+.036),(x+q,base-.009),
                        (x+length-q,base+.012),(x+length-.01,base+.066),
                        (x+length-.012,base+h-.025),(x+length-q,base+h+.014),
                        (x+q,base+h),(x+.006,base+h-.043)],-p,.023,RNG.choice(rock))
            x+=length

def northwall():
    # Steps interrupt the retaining wall along the north edge of the Third.
    for a,b in [(26.346,51.428),(56.481,99.16),(102.916,111.249)]:
        w=Bay((b,-4.473),(a,-4.473))
        w.q(0,w.w,.011,.582,PAVE-.086,1.58,granite('#65594d'))
        rubble(w)
        w.q(-.023,w.w+.023,-.085,.574,1.579,1.664,sett('#a59884',.762,.315,0,'z',.004,.136))
        for x in (a,b):
            block(x-.106,x+.106,-14.411,-4.454,PAVE-.018,1.603,sett('#897766',.398,.283,.5,'y'))
        block(a,b,-14.352,-4.931,.129,1.554,grass())
        block(a,b,-14.368,-11.513,1.553,1.593,pavingstrip())
        block(a,b,-14.049,-13.562,1.483,DECK+.162,sett('#aaa192',.695,.318,0,'x'))
    for a,b in [(51.428,56.481),(99.16,102.916)]:
        stair=Bay(((a+b)/2,-4.507),((a+b)/2,-7.481))
        stairs(stair,-stair.w*.003-.5*(b-a),.5*(b-a),PAVE,1.593,9,m=granite('#aba197',.476))
        block(a,b,-13.827,-7.469,PAVE-.12,1.593,pavingstrip())
        block(a,b,-14.379,-13.691,1.579,DECK-.026,shellstone())
    # The lane-side trees have slender pointed crowns, with gaps at both stair mouths.
    for i in range(20):
        x=28.44+4.192*i
        if 51.5<x<56.42 or 99.182<x<102.89:continue
        tree(x,-7.011+RNG.uniform(-.687,.612),RNG.uniform(10.225,15.049),'cypress',1.539)
        if i%3:
            bush(x+.442,-8.941,2.504,.818,1.54)
        if i%4 in (0,1):
            tree(x+1.84,-10.03,RNG.uniform(9.128,12.496),'cypress',1.54)
    block(24.061,26.429,-14.26,-4.759,.06,1.577,shellstone())
    for y in (-14.489,-19.494,-26.676,-33.452):
        tree(27.773,y,RNG.uniform(10.296,15.091),'locust' if y<-22 else 'pine',DECK-.035)
    for j in range(8):bush(25.266,-15.13-j*2.691,2.45,1.169,DECK-.032)
    block(23.928,24.172,-36.738,-13.754,PAVE-.085,DECK+.106,sett('#927b66',.428,.264,.5,'y'))
    # Red and white short bollards at the west corner.
    for x in (25.977,26.477):
        for j in range(5):
            a=.195-j*.014
            cyl((x,-4.018,.111*j),(x,-4.018,.111*j+.112),a,'#a44535' if j%2 else '#ddd7ca',8,a-.015)
    finish('Third · fieldstone retaining wall, two laneside stairs and upright conifers')

@lru_cache(None)
def pavingstrip():return sett('#a29b91',.612,.302,.5,'z',.004,.11)
@lru_cache(None)
def shellstone():return granite('#a1998b')

def rear():
    # A short stair and sloping access down from the terrace, behind II and III.
    w=Bay((115.25,-41.477),(111.56,-41.477))
    stairs(w,-3.606,3.606,PAVE,DECK,14,m=granite('#aaa194'))
    for s in (-1,1):
        rail(w.p(.033,3.43*s,PAVE+.18),w.p(w.w,3.43*s,DECK),.955,.047,mat('#a89d94',.312,.772),1.047,3)
    for y0,y1 in [(-97.312,-45.069),(-37.901,-14.115)]:
        block(111.419,111.716,y0,y1,.122,DECK+.015,sett('#ada393',.741,.338,.5,'y'))
        for y in (y0,y1):
            block(111.71,111.855,y-.068,y+.068,DECK-.077,DECK+1.134,granite('#c1b5a2'))
        rail((111.69,y0,DECK),(111.69,y1,DECK),1.046,.044,'#766a5d',1.83,3)
    # The north terrace returns into the lane-side retaining wall. Only the
    # top of the planting bed is turf. Cover the exposed edge with its stone cheek.
    face_stone=sett('#ada393',.741,.338,.5,'y')
    block(111.162,111.716,-14.115,-13.527,.116,DECK+.015,face_stone)
    block(111.158,111.732,-14.117,-13.525,DECK+.015,DECK+.051,granite('#ada699'))
    for y0,y1,n in [(-96.556,-75.408,4),(-31.319,-15.826,3)]:
        block(111.755,114.655,y0,y1,PAVE-.006,PAVE+.03,grass())
        edging([(114.641,y0),(114.641,y1)],PAVE-.028,.116,.104)
        for j in range(n):
            y=mix(y0,y1,(j+.5)/n)
            tree(112.761,y,6.767 if j%2 else 8.678,'cypress',PAVE+.03)
            bush(113.563,y,1.625,1.215,PAVE+.019)
    # Narrow ramp from the side of II.
    ramp=Bay((113.074,-68.273),(113.074,-45.138))
    profile(ramp,[(0,PAVE-.013),(ramp.w,PAVE-.013),(ramp.w,DECK),(0,PAVE+.009)],-1.231,1.231,granite('#b7b1a1'))
    for k in (-1,1):
        rail(ramp.p(.032,k*1.152,PAVE+.036),ramp.p(ramp.w,k*1.152,DECK+.012),.976,.043,
             mat('#acaa9d',.301,.742),1.421,3)
    block(111.622,114.301,-45.191,-43.962,DECK-.251,DECK,pavingstrip())
    # Rear lawn toward the south lane.
    for a,b in [(28.495,45.425),(55.342,109.8)]:
        block(a,b,-102.612,-97.046,PAVE-.014,PAVE+.104,grass())
        edging([(a,-102.641),(b,-102.641)],PAVE-.043,.181,.137)
        for i in range(round((b-a)/8.42)):
            x=a+3.978+i*8.391
            h=RNG.uniform(10.263,14.114)
            if abs(x-59.32)<.91:tree(60.7,-100.2,10.8,'pine',PAVE+.096)
            else:tree(x,-99.271,h,'pine' if i%3!=2 else 'maple',PAVE+.096)
            bush(x+2.582,-101.333,2.232,.878,PAVE+.096)
    finish('Third · rear passage and approach to the southern lane')

@prototype
def grass_tuft(index):
    # Sparse, dry, uncut tufts. Their origins are always inside tree pits.
    m=[mat(c,.774,.0,.322) for c in ('#76713f','#9c853f','#857336','#bca05e','#695f38')]
    for j in range(37):
        a=random.uniform(0,tau);r=random.random()*.212
        x=r*cos(a);y=r*sin(a)
        h=random.uniform(.052,.188);k=random.uniform(.024,.182)
        u=.0056*cos(a+pi*.5);v=.0056*sin(a+pi*.5)
        mid=(x+k*.34*cos(a),y+k*.34*sin(a),h*.78)
        end=(x+k*cos(a),y+k*sin(a),h)
        mesh([(x-u,y-v,0),(x+u,y+v,0),(mid[0]+.57*u,mid[1]+.57*v,mid[2]),
              (mid[0]-.57*u,mid[1]-.57*v,mid[2]),end],[(0,1,2,3),(2,4,3)],random.choice(m))

def patch(x,y,dx,dy,z,count):
    # Keep the same random stream for every later pit, tree and parked bike.
    use_proxy=not undergrowth()
    for j in range(count):
        k=RNG.uniform(.647,1.16)
        pt=(x+RNG.uniform(-dx,dx),y+RNG.uniform(-dy,dy),z-.008)
        angle=RNG.uniform(0,pi)
        if use_proxy:
            place(grass_tuft(j%4),pt,angle,(k,k,k))

def leafbank(x,y,sx,sy,z,count):
    # Small static pockets, mixed gold and olive, at curbs and retaining walls.
    hues=[mat(c,.617,0,.264) for c in ('#ac7338','#a55b29','#ba7735','#b98a3f','#d8a447','#9c8141','#d7ae48','#836131')]
    for i in range(count):
        k=RNG.uniform(.027,.071);a=RNG.uniform(0,tau);u=k*cos(a);v=k*sin(a)
        X=x+RNG.uniform(-sx*.5,sx*.5);Y=y+RNG.uniform(-sy*.5,sy*.5)
        Z=z+RNG.uniform(.002,.006)
        def p(l,r,t):return (X+u*l-v*r,Y+v*l+u*r,Z+k*t)
        mesh([p(-1.,0,.03),p(-.553,-.281,.09),p(.194,-.527,.163),p(1.,0,.179),
              p(.248,.398,.143),p(-.518,.325,.008),p(0,0,0)],
             [(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6),(5,0,6)],RNG.choice(hues))

def pit(x,y,d,h,kind,stakes=False):
    q=d*.5
    block(x-q,x+q,y-q,y+q,PAVE-.011,PAVE+.021,ground('soil'))
    for k in (-1,1):
        box((x+k*q,y,PAVE+.041),(.122,d+.119,.123),curbmat())
        box((x,y+k*q,PAVE+.041),(d-.116,.122,.123),curbmat())
    tree(x,y,h,kind,PAVE+.018)
    if stakes:
        rope=mat('#5c493a',.703,.03,.158)
        pole=mat('#937b54',.593,.0,.25)
        for j in range(3):
            a=j*tau/3+.356
            cyl((x+q*.862*cos(a),y+q*.862*sin(a),PAVE),(x+.116*cos(a),y+.116*sin(a),2.238),
                 .039,pole,9,.031)
        for z in (2.111,2.148,2.181):
            cyl((x,y,z),(x,y,z+.021),.172,rope,12)
    patch(x,y,q-.185,q-.136,PAVE+.021,3 if stakes else 7)
    leafbank(x,y,d-.11,d-.16,PAVE+.027,31)

def historic_tree():
    # Old scholar tree. Diameter was reported at breast height, not at the roots.
    x=126.56;y=-57.977;z=.209
    tree(x,y,18.,'locust',z)
    from surfaces import photo,vec,tint
    ma,nt,bs=base('Ridged trunk at the ancient grove','#5b5143',.815,0)
    tex=photo(nt,'chinese_hackberry_bark',vec(nt,None,(.786,.786,.295)),boxmap=True)
    join(nt,tint(nt,tex,(.713,.691,.633,1)),bs)
    bump(nt,bs,tex,.342,.018)
    n=22;pts=[];faces=[];v=[RNG.uniform(.847,1.115) for i in range(n)]
    for j,(h,r) in enumerate([(-.02,1.264),(.271,.808),(.77,.697),(1.314,.635),(2.606,.578),(3.712,.491),(5.082,.331)]):
        for i in range(n):
            a=tau*i/n
            k=r*v[i]
            pts.append((x+k*cos(a)+.019*h,y+k*sin(a)+.073*sin(h),z+h))
            if j:
                i0=n*(j-1)+i;i1=n*(j-1)+(i+1)%n
                faces.append((i0,i1,i1+n,i0+n))
    mesh(pts,faces,ma)
    for i in range(7):
        a=tau*i/7
        cyl((x+.381*cos(a),y+.381*sin(a),.619),(x+1.776*cos(a),y+1.753*sin(a),z-.067),
             .246,ma,11,.087)
    # A square iron fence and a green inclined brace.
    m=mat('#393f36',.473,.549,.227)
    green=mat('#475d4d',.484,.471,.26)
    for i in range(4):
        a=pi*.25+i*pi*.5;b=a+pi*.5
        w=Bay((x+4.583*cos(a),y+4.583*sin(a)),(x+4.583*cos(b),y+4.583*sin(b)))
        w.q(0,w.w,-.088,.088,z-.038,z+.098,granite('#938675'))
        for j in range(43):
            u=w.w*j/43
            w.b(u,0,z+.503,.029,.029,.913,m)
            if j%11==0:w.b(u,0,z+.531,.073,.073,1.051,m)
        for dz in (.184,.886):w.b(w.w*.5,0,z+dz,w.w,.059,.051,m)
    cyl((x-2.821,y+1.997,z),(x-.225,y+.112,4.86),.111,green,12)
    cyl((x-3.239,y+2.307,z-.018),(x-2.751,y+1.998,.452),.239,granite('#a59e93'),9,.133)
    box((x-3.282,y+1.494,.942),(.043,.514,.324),green)
    sign('古树名木',(x-3.319,y+1.494,.973),.177,'#e1d7b3',-pi*.5,.003)
    finish('Yong’an grove · scholar tree, fence and inclined brace')

def planting():
    # West verge along Xuetang Road. Keep the opening to the upper stair clear.
    for y in [-99.0,-92.2,-85,-79.3,-73.7,-68,-61.2,-55.,-49.6,-36.4,-30.6,-24.2,-17.8,-11.4,-6.15]:
        x=curb(y)+1.82
        pit(x,y,2.006,RNG.uniform(19.,24.5),'poplar')
        leafbank(x+.107,y,2.69,2.923,.133,24)
        if y<-51 or y>-36:
            k=y+1.936
            if k<-53. or -35<k<-6.9:
                block(curb(k)+.395,curb(k)+2.876,k-.826,k+.837,PAVE-.011,PAVE+.009,ground('soil'))
                bush(curb(k)+1.709,k,1.746,.721,PAVE+.012)
    # Young trees between the north doorway and the side lane.
    for x in (144.587,150.299,155.824,161.139,166.82,172.124,177.914,183.871,189.634,195.11,200.406):
        pit(x,-7.17+RNG.uniform(-.24,.24),1.596,RNG.uniform(7.269,9.28),'sapling',True)
    for x,y in [(124.178,-8.219)]:
        pit(x,y,1.756,RNG.uniform(7.81,9.38),'sapling')
    # The Yongan Temple trees run north to south from two junipers to two ginkgos.
    lawn=[(122.876,-27.62),(126.44,-26.347),(132.883,-27.623),(134.456,-31.03),
          (133.73,-38.6),(130.493,-47.82),(130.147,-58.716),(131.183,-64.952),
          (134.31,-74.126),(136.318,-79.815),(136.553,-86.449),(124.304,-86.233),
          (123.14,-61.433),(122.16,-40.262)]
    extrude(lawn,PAVE-.047,.208,grass())
    edging(lawn+[lawn[0]],.127,.148,.139)
    # The junipers bracket the first band of C glazing from the NW intersection.
    tree(132.129,-28.974,14.84,'cypress',.206)
    tree(125.316,-37.01,13.68,'cypress',.206)
    historic_tree()
    for x in [125.91,133.128]:tree(x,-84.358,17.4,'gold',.203)
    for x,y in [(124.23,-39.11),(127.24,-71.683)]:tree(x,y,5.313,'maple',.201)
    for x,y in [(126.142,-48.54),(129.32,-35.889),(125.579,-76.721),(130.236,-68.89)]:
        bush(x,y,1.631,.877,.207)
        patch(x,y,1.314,1.13,.208,7)
    for a,b in [(123.441,128.2),(130.13,132.811)]:
        block(a,b,-23.316,-21.748,.121,.189,grass())
        for i in range(3):bush(mix(a,b,(i+.5)/3),-22.527,1.532,.659,.183)
    # Shorter trees beside the cycle stands. Keep a sightline to the C windows.
    for x,y,h in [(125.473,-16.92,6.08),(129.841,-21.879,8.97)]:
        pit(x,y,1.84,h+RNG.uniform(-.225,.217),'cypress')
    # Foliage pockets in the grove, along the west curb, at B and behind the Third.
    leafbank(129.662,-84.51,12.01,3.308,.214,486)
    leafbank(129.87,-87.808,16.729,2.407,.132,357)
    leafbank(126.728,-92.171,18.651,4.07,.133,163)
    leafbank(125.691,-61.41,4.927,16.13,.213,184)
    for y in (-93.11,-85.982,-76.611,-62.321,-54.898,-42.161,-23.121,-12.02):
        leafbank(curb(y)+.561,y,.602,7.77,.133,67)
        leafbank(113.981,y,.881,4.831,.133,28)
    for x in (128.381,143.364,149.547,163.319,183.698):
        leafbank(x,-5.337,4.899,.927,.133,39)
    # Keep the stair clear. A few leaves collect only at its two edges.
    from acad_parts import B_STAIR,B_CENTRE
    for i in [1,4,7,8,10,12,15]:
        x=B_STAIR+.285*(i%8)+3.44*(i//8)+.14
        leafbank(x,B_CENTRE+(1.57 if i%3 else -1.57),.132,.19,PAVE+.151+i*.15,2)
    # The retaining bank and adjacent street trees at the northeast corner.
    for x,y in [(225.841,-29.411),(224.747,-45.183),(225.072,-62.39),(225.679,-79.124),
                (163.589,-100.831),(174.073,-100.365),(191.059,-100.197)]:
        pit(x,y,2.081,RNG.uniform(12.08,17.506),'plane')
    finish('Lecture district · planting and sparse autumn litter')
