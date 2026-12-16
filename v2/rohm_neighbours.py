"""Buildings that frame or appear in reflection in the south and east wings.
Footprints follow the 2025 campus plan and the roof outlines in the study.
"""
from rohm_arch import *
from surfaces import ground
from rohm_site import lamp,parked_car

def screen(center,angle,width,height,nw,nh,stonework,pane,depth=.26,lintel=.7,pier=.72,div=True):
    """Punched elevations. Place true returns between the outer and glazing planes."""
    x,y,z0=center
    a=cos(angle)
    b=sin(angle)
    dw,dh=width/nw,height/nh
    steel=mat('#414241',.434,.56)
    frame=mat('#938d80',.33,.38)
    def cell(u,r,z,w,t,h,m):
        box((x+a*u+b*r,y+b*u-a*r,z+z0),(w,t,h),m,angle)
    cell(0,-depth-.046,height/2,width,.141,height,pane)
    for i in range(nw+1):
        u=dw*(i-nw/2)
        cell(u,-depth/2,height/2,pier,depth,height,stonework)
        if i==nw or not div:continue
        cell(u+.368*dw,-depth+.086,height/2,.054,.073,height,steel)
    for j in range(nh+1):
        z=j*dh
        cell(0,-depth/2+.006,z,width+.11,depth+.012,lintel,stonework)
        cell(0,.019,z-lintel/2+.07,width+.13,.032,.074,frame)
        if j==nh:break
        cell(0,-depth+.076,z+dh*.677,width,.061,.064,steel)
        if div:
            cell(0,-depth+.066,z+lintel/2+.116,width,.073,.252,frame)

def mong_man_wai():
    """Twin long bars and the much lower curved link, north of the exit lane."""
    red=veneer(False,'#aa5848')
    stonework=sett('#d2c6af',1.154,.68,0,'wrap',.0035,.023)
    facing=glass('#536774',.096)
    trim=mat('#665b51',.32,.49)
    for y in [65.42,130.09]:
        block(-54.3,17.54,y+.51,y+19.94,-.137,43.94,red)
        for s in [1,-1]:
            a=pi if s<0 else 0
            y0=y if s==1 else y+20.45
            col=stonework if s==1 else red
            screen((-17.95,y0,1.18),a,68.83,42.28,21,10,col,facing,.41,.92,.717)
            for x in [-53.03,17.21]:
                box((x,y0+.168*s,22.42),(1.12,.856,43.22),col)
            box((-17.66,y0-.077*s,44.11),(71.8,.587,.879),col)
            box((-17.66,y0-.077*s,.49),(71.82,.524,1.19),col)
            for i in range(6):
                x=-47.73+11.86*i
                box((x,y0-.296*s,22.38),(.69,.581,43.39),col)
        block(17.03,18.62,y-.007,y+20.72,-.042,44.42,red)
        screen((18.957,y+9.93,.91),pi/2,15.92,42.84,5,10,red,glass('#425260'),.344,1.04,1.16,False)
        block(-54.8,-53.04,y+.12,y+20.57,-.041,44.67,red)
        for k in range(2):
            block(-49.12,15.52,y+11.67+k*6.9,y+12.11+k*6.9,43.51,49.31,red)
            for j in range(15):
                x=-47.07+j*4.22
                box((x,y+11.645+k*6.9,46.41),(1.31,.165,2.806),facing)
        block(-49.12,15.53,y+11.78,y+18.801,49.26,49.57,trim)
        for i in range(13):
            x=-43.1+4.47*i
            box((x,y+8.09,45.41),(3.36,2.76,2.94),mat('#c9c3ae',.564,.15))
            box((x,y+6.59,45.49),(3.32,.312,2.49),trim)
            for j in range(2):
                cyl((x-.72+1.51*j,y+8.09,46.85),(x-.72+1.51*j,y+8.09,46.95),.597,trim,14)
    # The two inside elevations terminate in brick fins beside a low bridge.
    for y in [86.28,121.72]:
        block(7.21,17.32,y+.26,y+7.92,.02,44.71,red)
        block(5.23,17.85,y,y+7.14,43.64,48.61,red)
        screen((17.72,y+3.79,1),pi/2,6.25,42.8,3,10,red,facing)
    block(11.4,16.31,92,123,3.88,11.82,red)
    for j in range(10):
        box((16.319,93.5+2.91*j,8.1),(.27,1.24,4.44),facing)
    cyl((6.08,106.49,-.072),(6.08,106.49,14.56),11.33,red,56)
    for i in range(28):
        a=i*tau/28
        box((6.08+11.3*sin(a),106.49-11.3*cos(a),7.),(.461,.17,8.57),facing,a)
    for x in [-52,-35,-18,2,14]:
        tree(x,63,7.57,'locust',-.08)
    for y in range(68,149,7):
        tree(27.14,y,11.14+(y%5),'poplar',-.1)
    finish('Rohm · Mong Man Wai Science and Technology Building')

def ziqiang():
    ivory=sett('#d2c9ba',1.418,.638,0,'wrap',.0042,.042)
    dark=mat('#656362',.327,.51,.095)
    panes=glass('#374550',.076)
    pale=thermal('#c4beb1',.147,.513)
    bit=ground('aggregate')
    # Four high parts around a courtyard. The low east side leaves an opening.
    block(-157.4,-40.1,-177.15,-54.32,-.255,.027,bit)
    for i,y in enumerate((-80.31,-170.48)):
        for j,(x0,x1) in enumerate(((-153.41,-99.49),(-93.89,-41.29))):
            a,d=24.61,x1-x0
            h=57.26-(.36 if j else 0.)
            x=(x0+x1)/2
            v=y+a/2
            block(x0,x1,y,y+a,-.08,h,ivory)
            block(x0+.32,x1-.32,y+.32,y+a-.32,h,h+.244,dark)
            block(x0+5.38,x1-6.12,y+8.21,y+16.6,h,h+2.64,pale)
            for sign in (-1,1):
                y0=v+sign*(a/2+.517)
                az=pi if sign>0 else 0
                screen((x,y0,1.128),az,d-5.06,47.19,16,12,ivory,panes,.462,1.158,1.01)
                screen((x,y0,48.37),az,d-5.06,7.857,8,1,ivory,panes,.462,1.077,1.192)
                box((x,y0-sign*.142,56.701),(d-.037,.803,.676),ivory)
                box((x,y0-sign*.132,.44),(d-.115,.78,.913),pale)
                for s in (-1,1):
                    box((x+s*(d/2-1.013),y0-sign*.147,28.49),(2.037,.798,57.07),ivory)
                xw=x+sign*(d/2+.517)
                screen((xw,v,1.04),sign*pi/2,a-5.01,55.37,6,14,ivory,panes,.458,1.134,1.128)
                box((xw-sign*.204,v,56.728),(.854,a,.825),ivory)
                for s in (-1,1):
                    box((xw-sign*.162,v+s*(a/2-1.067),28.33),(.885,2.274,56.99),ivory)
                if j==1:
                    # Recessed attic panes on the paired top storeys.
                    for k in range(8):
                        box((x+(k-3.5)*(d-5.06)/8,y0+sign*.06,51.78),(.16,.306,6.98),dark)
            for k in range(6):
                box((x0+10.3+5.74*k,y+6.75,h+1.127),(3.07,2.45,2.012),pale)
        block(-99.49,-93.89,y+1.68,y+21.11,.068,54.45,dark)
        for z in range(14):
            box((-96.59,y+21.04,2.511+3.9*z),(5.776,.34,2.947),panes)
    block(-59.41,-41.26,-145.92,-81.11,-.07,20.84,ivory)
    screen((-40.73,-113.73,1.04),pi/2,57.22,17.9,16,4,ivory,panes,.421,1.36,1.216)
    block(-103.89,-85.79,-146.43,-80.19,-.071,19.11,ivory)
    for j in range(9):
        x=-102.38+j*1.776
        box((x,-107.63,19.17),(.979,37.79,.634),panes)
    for y in (-72.51,-115.12,-152.6):
        box((-40.35,y,2.414),(2.861,8.01,4.99),pale)
        for j in range(4):
            box((-38.91,y+1.706*(j-1.5),2.42),(.062,1.353,2.351),dark)
    for x,y in [(-46.39,-53),(-68.3,-51.17),(-79,-52.83),(-109,-47.4),(-132,-45.51)]:
        tree(x,y,11.1,'plane',-.074)
    for j in range(8):
        tree(-39.83,-57.42-j*9.175,8.713,'locust',.04)
    finish('Rohm · Ziqiang, the pale return in the south-facing glass')

def heating():
    """Peach-coloured heating centre on the south side of the street."""
    pale=sett('#ce9c80',.921,.613,0,'wrap',.0044,.044)
    pale2=thermal('#b39481',.209)
    silver=mat('#a9aaab',.367,.605,.13)
    steel=mat('#666764',.41,.562)
    fence=mat('#59413d',.535,.418,.32)
    glazing=glass('#42515f')
    block(-31.92,27.12,-151,-42.18,-.177,-.046,ground('aggregate'))
    block(-19.02,14.57,-138.19,-48.84,-.06,20.05,pale)
    block(-18.67,14.21,-137.7,-49.1,20.05,20.13,steel)
    for s,y in [(1,-48.84),(-1,-138.19)]:
        for x in [-15.37,10.99]:
            box((x,y+.074*s,10.57),(1.57,.32,16.846),'#e2d5b8')
            box((x,y+.232*s,10.57),(1.312,.061,16.535),glazing)
            for j in range(11):
                box((x,y+.263*s,3.015+1.49*j),(1.406,.031,.058),silver)
        for j in range(4):
            z=3.687+4.37*j
            for x,w in [(-11.951,1.488),(-7.854,3.382),(-2.119,3.383),(3.121,3.754),(7.461,1.547)]:
                box((x,y+.029*s,z),(w,.155,2.539),glazing)
                for a in [-1,1]:
                    box((x+a*w*.148,y+.126*s,z),(.039,.055,2.54),silver)
                box((x,y+.13*s,z+.541),(w,.061,.055),steel)
            if s>0:continue
            for k in range(6):
                box((-2.207,y+s*(.138+.19*k),z-1.335-.074*k),(21.83,.12,.154),silver)
            box((-2.207,y+1.184*s,z-1.773),(22.126,.223,.122),pale2)
        for k in range(45):
            x=-18.894+k*.747
            cyl((x,y,20.),(x,y,21.037),.028,silver,7)
        box((-2.23,y,21.055),(33.517,.064,.071),silver)
    for s,x in ((1,14.57),(-1,-19.02)):
        for i in range(5):
            y=-60.465-i*16.213
            screen((x+.396*s,y,4.92),s*pi/2,14.637,7.244,7,2,pale,glazing,.32,.316,.29)
            for d in [-5.78,-2.22,2.22,5.78]:
                box((x+.061*s,y+d,15.805),(.196,1.327,2.477),glazing)
    for j in range(7):
        y=-60.09-j*10.5
        x=8.63
        cyl((x,y,20.),(x,y,31.196),.759,silver,28)
        for z in (22.4,26.37,30.06):
            cyl((x,y,z),(x,y,z+.09),.825,steel,24)
        cyl((x,y,31.27),(x,y,31.432),1.375,steel,24)
        for i in range(4):
            xx,yy=x+.68*cos(i*1.57),y+.68*sin(i*1.57)
            cyl((xx,yy,31.1),(xx,yy,31.4),.073,steel,9)
    # Masonry base and picket panels along the corner.
    def railing(a,b):
        p,q=Vector(a),Vector(b)
        steps=round((q-p).length/3.651)
        lintel(a,b,-.035,.494,.33,pale2)
        for z in (.56,1.89,2.119):
            lintel(a,b,z,z+.042,.051,fence)
        for i,t in enumerate(series(steps*22)):
            x,y=p.lerp(q,t)
            if i%22==0:
                box((x,y,1.126),(.334,.334,2.367),pale)
                box((x,y,2.321),(.426,.426,.141),pale2)
            else:
                box((x,y,1.386),(.023,.023,1.818),fence)
    railing((-30.28,-42.38),(22.19,-42.38))
    railing((22.19,-42.38),(22.19,-147.4))
    railing((-30.28,-42.38),(-30.28,-57.6))
    for x in [-27.171,-22.19,-12.65,-3.25,7.25,15.7,19.1]:
        tree(x,-44.48,7.+sin(x)*1.22,'locust',-.04)
    finish('Rohm · heating centre and side street')

def workshops():
    """Low flat roofs beyond the west end. Counts away from the street are estimates."""
    cream=thermal('#d3c8b4')
    cement=thermal('#bcb7aa')
    bit=ground('aggregate')
    strip=mat('#6d8183',.61,.131)
    pane=glass('#59656a',.172)
    block(-161,-59.01,-28.76,54.08,-.195,-.045,bit)
    block(-160,-69,61.38,151.26,-.194,-.051,bit)
    for i,(x0,x1,y0,y1,h) in enumerate([(-87,-65,-11,1,6.55),(-99,-70,13,26,7.461),
      (-140,-104,-18,12,9.54),(-153,-110,27,49,18.51),(-82,-64,32,49,7.59),
      (-139,-91,67,87,14.1),(-156,-144,65,121,11.74),(-121,-95,97,119,12.96),
      (-155,-92,127,149,14.03),(-187,-164,64,102,11.38)]):
        w,d=x1-x0,y1-y0
        n=max(1,round(h/3.92))
        col=cream if i%3 else cement
        block(x0,x1,y0,y1,-.07,h,col)
        block(x0-.183,x1+.183,y0-.183,y1+.18,h,h+.246,strip if i%2 else cement)
        block(x0+1.6,x1-1.6,y0+1,y1-1.1,h+.24,h+.282,mat('#797369',.81))
        screen(((x0+x1)/2,y0-.23,1.007),0,w-2.98,h-1.78,max(3,int(w/4.01)),n,col,pane,.181,1.075,1.17)
        screen((x1+.23,(y0+y1)/2,1.014),pi/2,d-2.24,h-1.83,max(2,int(d/3.77)),n,col,pane,.18,.984,1.33)
        box((x1+.05,y0+2.61,1.398),(.591,2.216,2.795),strip)
        box((x1+.529,y0+2.61,2.783),(1.52,3.66,.192),cement)
    for i in range(19):
        tree(-92.5+i%2*7,-14.21+i*7.41,7.29+i%4,'locust',-.069)
    for x in range(-153,-61,7):
        tree(x,-20.4+sin(x)*1.421,8.57+cos(x),'plane',-.073)
    finish('Rohm · low west workshops')

def east_verge():
    """The campus edge, parallel road, tracks and the opposing blocks."""
    steel=mat('#697271',.46,.49)
    dark=mat('#46514f',.549,.411)
    white=mat('#d1d0bf',.671,.134)
    gravel=ground('aggregate')
    block(69,73,-219,206,-.19,.055,gravel)
    block(74.3,99.5,-220,220,-.18,.677,ground('cracks'))
    for x in (49.74,73.59):
        for k in range(73):
            y=-92.25+k*3.458
            box((x,y,.947),(.091,.086,2.26),dark)
            for h in (.389,1.704,1.891):
                box((x,y+1.729,h),(.051,3.469,.044),dark)
            for j in range(13):
                box((x,y+3.458*(j+.5)/13,1.049),(.021,.029,1.776),steel)
    for j in range(2):
        box((60.98+.182*j,0,-.019),(.105,402,.022),'#bdaa59')
        x=57.4+7.6*j
        for y in range(-171,182,10):
            box((x,y,-.014),(.109,5.14,.009),white)
    for k in range(33):
        y=-116+8.82*k
        tree(71.1,y,8.47+k%5,'plane',.06)
        if k%3==1:lamp(69.97,y+.42,pi,8.17)
        if k%4==1:place(parked_car(k%6),(54.39,y+.501,-.016),-pi/2)
    for x in (78.64,83.01,94.75):
        for dx in (-.718,.718):
            block(x+dx-.052,x+dx+.052,-220,220,.756,.871,steel)
        for y in range(-172,172):
            box((x,y,.717),(2.487,.261,.147),dark)
    for y in range(-180,227,29):
        box((76.14,y,4.429),(.154,.253,7.71),steel)
        box((80.22,y,7.26),(8.47,.098,.135),steel)
        for x in [78.64,83.01]:
            box((x,y+14.5,7.21),(.026,29.,.032),dark)
    for x,y,dy,h,col in [(148,-91,64,24,'#904d3c'),(174,16,57,17,'#b2aa93'),
                         (161,-190,38,55,'#9d8979'),(184,-228,36,56,'#a8a89d')]:
        block(x,x+18,y,y+dy,-.14,h,col)
        screen((x-.41,y+dy/2,.82),-pi/2,dy-3.1,h-1.41,int(dy/3.843),round(h/3.8),col,glass('#63777b'))
        block(x+4,x+10,y+6,y+dy-4,h,h+1.75,col)
    # Roof dormers on the broad red building east of the tracks.
    for i in range(13):
        y=-88.56+4.81*i
        box((151.68,y,24.78),(7.54,4.67,1.58),'#80554b')
        for s in (-1,1):
            quad((147.9,y,27.42),(154.9,y,27.42),(154.9,y+2.31*s,24.94),(147.9,y+2.31*s,24.94),'#735447')
        face([(147.89,y-2.31,24.94),(147.89,y+2.31,24.94),(147.89,y,27.43)],'#a27e6a')
    # Beyond the west workshops are the open courts, not a tower block.
    block(-224,-178,-52,41,-.137,-.044,mat('#7d8f7e',.87,.014,.4))
    for x in (-219,-205,-191):
        for y in (-31,1,31):
            for s in [-1,1]:
                box((x+s*5.4,y,-.036),(.077,23.91,.015),white)
                box((x,y+11.86*s,-.036),(10.81,.074,.015),white)
    for x in (-143,-113,-83,-54,-28):
        box((x,224.07,15.21),(25.31,21.14,30.47),'#acaa9c')
        screen((x,213.26,.92),0,23.44,28.6,8,9,'#ada99b',glass('#566778'),.187,.884,.781,False)
    finish('Rohm · outer street and track corridor')

def neighbours():
    mong_man_wai()
    heating()
    ziqiang()
    workshops()
    east_verge()

def precinct():
    """Distant skyline. South street runs to the tennis court and the east stand.
    Its roof is visible from the road at eye level. Axes follow the winter orthophoto.
    """
    from distance import wing,court
    rng=random.Random(2047)
    block(-1120,735,-940,892,-2,-1.13,grass())
    bit=ground('tarmac')
    pale='#b2ada6'
    # Narrow strip of sports grounds and south access, east of the main track.
    block(-210,-162,-38.6,-30.6,-.22,-.024,bit)
    block(-181,-166,-207,354,-.28,-.028,bit)
    block(-575,-215,-206,379,-.46,-.136,grass())
    block(-244,-207,-161,-51,-.17,-.072,'#594c43')
    for x in (-235,-217):
        for y in (-141,-105,-69):court(x,y)
    for y in range(-163,152,7):
        if -46<y<-21:continue
        for x in [-203,-163]:
            if rng.random()<.17:continue
            tree(x+rng.uniform(-2,1.2),y+rng.uniform(-.87,.81),rng.uniform(8.4,15.1),'locust',-.1)
    block(-396,-287,-155,-70,-.342,14.7,'#aba59d')
    for i in range(28):
        a=i*pi/28;b=(i+1)*pi/28
        def q(t):return (-342-55*cos(t),14.7+11*sin(t))
        (x,z),(X,Z)=q(a),q(b)
        quad((x,-156,z),(x,-67,z),(X,-67,Z),(X,-156,Z),'#c4bdb1')
        quad((x,-156,14.4),(X,-156,14.4),(X,-156,Z),(x,-156,z),'#8c9495')
    # East and west stands end on a projecting triangular roof truss.
    for x in (-427.,-277.):
        wing((x,-17),(x,143),19,3,'#a8a295')
        block(x-12.61,x+12.61,-22,147,10.8,11.47,'#bfbdb8')
        for i in range(11):
            y=-19+i*16.21
            beam((x-13,y,11.47),(x,y+2.73,13.89),.145,.227,pale)
            beam((x,y+2.73,13.89),(x+13,y+1,11.49),.145,.227,pale)
    wing((-455,260),(-325,260),42,4,'#aaaa9f')
    wing((-290,260),(-208,260),46,4,'#c1bdb3')
    # Beyond the workshops to the north and across the line.
    for a,b,w,h in [((-149,191),(-35,191),18,3),((-84,258),(-16,258),25,4),((-21,281),(-21,335),24,5),
             ((154,174),(237,174),21,5),((268,3),(284,81),23,8),((298,87),(349,74),16,6),
             ((273,-117),(273,-21),28,6),((235,-188),(235,-136),17,9),((302,-147),(302,-216),20,10),
             ((-548,98),(-441,98),17,5),((-560,-129),(-551,45),24,5),((-46,-220),(-139,-220),15,5),
             ((-519,336),(-479,352),18,7),((-530,417),(-419,417),16,6),((-382,538),(-321,538),36,9)]:
        wing(a,b,w,h,rng.choice(['#b68f83','#b5b1a7','#938479','#c6bbaa']))
    for i in range(21):
        x=-158+7.061*i
        if abs(x+92)<7:continue
        tree(x,-47.23,rng.uniform(9,14.8),'plane',-.054)
    for x in [-293,-416,-472,-503]:
        for y in range(-154,174,13):
            tree(x,y,rng.uniform(10.1,16.1),'poplar',-.136)
    for i in range(27):
        x=-209+i*9.13
        tree(x,165,rng.uniform(8.,16.),'locust',-.11)
    # Continuation of the north lane and the curving arterial above the station.
    # The crossing at the end of the gate lane is ahead of the curve.
    block(36.6,44.6,184,202,-.18,-.023,bit)
    block(-15,44.6,202,211,-.18,-.023,bit)
    block(-15,-7,211,353,-.185,-.023,bit)
    block(-4,36.6,60,201.93,-.4,-.116,grass())
    block(44.6,53.,177,211,-.31,-.11,grass())
    edge=mat('#aaa59d',.71)
    pole=mat('#858a89',.53,.52)
    def centre(y):return 61-.00083*(y-213)**2
    for y in range(213,493,10):
        x=centre(y);xx=centre(y+10)
        quad((x-8,y,-.025),(x+8,y,-.025),(xx+8,y+10,-.025),(xx-8,y+10,-.025),bit)
        for s in [-1,1]:
            quad((x+s*8,y,-.048),(x+s*13,y,-.048),(xx+s*13,y+10,-.048),(xx+s*8,y+10,-.048),edge)
    for y in range(19,173,32):
        x=35.75
        cyl((x,y,0),(x,y,7.97),.109,pole,9,.061)
        for s in [-1,1]:
            beam((x,y,7.29),(x+s*1.96,y,8.028),.064,.082,pole)
            box((x+s*2.146,y,8.06),(.742,.268,.108),pole)
    for y in range(66,204,8):
        if 152<y<164:continue
        tree(34.7+rng.uniform(-1.01,.03),y,rng.uniform(9.5,15.3),'plane',-.116)
    for y in range(182,489,11):
        x=centre(y) if y>213 else 61.
        for s in [-1,1]:
            if rng.random()<.19:continue
            tree(x+s*rng.uniform(10.3,13.2),y,rng.uniform(10.3,15.6),'poplar',-.111)
    for a,b,w,h in [((6,77),(6,147),22,3), ((9,219),(9,255),15,3), ((-6,299),(-6,345),19,3),
                     ((-125,359),(-42,359),15,4),((-127,394),(-40,394),19,4),
                     ((-93,448),(9,448),15,5), ((40,501),(132,501),17,6), ((155,411),(210,440),16,6)]:
        wing(a,b,w,h,rng.choice(['#b2a699','#a19a8d','#c1b4a6']))
    finish('Rohm | context beyond the two local blocks')
