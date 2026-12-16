"""The two north entrances to Building B. Reference levels in acad_parts."""
from acad_parts import *

@lru_cache(None)
def red(which='front'):
    # Joint spacing inferred from the two narrow vents and the platform.
    if which=='front':
        return aged(sett('#af6d5c',1.18,.824,0,'x',.004,.106,B_X,B1),.59,.591)
    if which=='edge':
        return aged(sett('#b36b5b',1.16,.822,0,'y',.004,.096,B_Y,B1),.581,.538)
    return sett('#a25c51',1.29,.824,0,'wrap',.0035,.065,0,B1)

@lru_cache(None)
def bronze():
    return mat('#6a5046',.36,.57,.24)

@lru_cache(None)
def alloy():
    return mat('#7f8586',.245,.78,.18)

def ladder(w,side):
    ga=granite('#918c83')
    m=bronze()
    # The bottom post is fastened to the second riser.
    path=[(.064,PAVE+.218),(2.235,PAVE+1.332),(3.399,PAVE+1.332),
          (5.664,B1+.13),(7.608,B1+.13)]
    for j,((l,a),(r,b)) in enumerate(zip(path,path[1:])):
        outside=side*1.791
        wlo=outside-.076;whi=outside+.076
        profile(w,[(l,a),(r,b),(r,b-.158),(l,a-.158)],wlo,whi,ga)
        for k in range(5):
            z=.17+k*.174
            strip(w,(l,outside,a+z),(r,outside,b+z),.028 if k!=4 else .052,.028 if k!=4 else .056,m)
        for i in range((2 if j==0 or j==2 else 1)+(1 if j==3 else 0)):
            t=i/(2 if j in (0,2) else 1)
            u=mix(l,r,t);v=mix(a,b,t)
            w.b(u,outside,v+.427,.049,.049,.87,m)
            w.b(u,outside,v+.008,.108,.095,.016,alloy())
            for dx in (-.036,.036):
                w.pipe((u+dx,outside,v+.012),(u+dx,outside,v+.023),.009,m,6)

def steps(w,east):
    stonewall=sett('#928780',1.25,.824,0,'x',.004,.116,B_STAIR,B1)
    bed=granite('#968b80',.55)
    # Solid masonry cheek. The panel joints continue round the landing.
    profile(w,[(0,PAVE-.04),(7.78,PAVE-.04),(7.78,B1+.002),
               (5.538,B1+.002),(3.376,PAVE+1.22),(2.13,PAVE+1.22),
               (0,PAVE+.159)],-1.86,1.86,stonewall)
    for side in [-1,1]:
        ladder(w,side)
        w.q(0,.146,1.71*side,1.86*side,PAVE,PAVE+.206,granite('#958d84'))
    for f in range(2):
        for j in range(8):
            x=f*3.44+.285*j
            z=PAVE+.15*(1+f*8+j)
            end=x+.285
            m=aged(granite(['#d2c6b5','#d2c8b9','#cec3b6','#d2c5b7'][j%4],.56),.26,1.)
            # Recessed nosing lines break up reflections on the granite.
            tread(w,x,end,-1.714,1.714,z,.159,m,3,.004,.017)
            for dx in (.022,.037,.052):
                w.b(x+dx,0,z+.0005,.004,3.419,.0009,bed)
        z=PAVE+1.20*(f+1)
        x=2.28+f*3.44;end=3.44 if f==0 else 8.09
        w.q(x,end,-1.713,1.713,z-.133,z+.003,sett('#c4b9ac',.61,.859,0,'z',.0035,.08,B_STAIR+x,B_CENTRE))
    w.b(.018,0,PAVE+.031,.068,3.43,.087,bed)
    # A narrow plinth prevents a dark gap beneath the outer balustrade.
    for k in (-1,1):
        for x0,x1,z in [(2.145,3.45,PAVE+1.2),(5.50,7.77,B1)]:
            w.q(x0,x1,1.72*k,1.86*k,z-.035,z+.057,granite('#958b87'))
    # Low blue parking notice outside the first post.
    if east:return
    sign=Bay(w.p(-.015,1.765,0)[:2],w.p(.023,1.445,0)[:2])
    sign.pipe((.15,0,PAVE+.05),(.15,0,PAVE+1.20),.022,alloy())
    sign.b(.15,-.045,PAVE+1.12,.672,.029,.248,alloy())
    sign.b(.15,-.061,PAVE+1.12,.664,.007,.234,'#f3efe0')
    sign.b(.15,-.067,PAVE+1.12,.645,.007,.213,mat('#185398',.39,.17))
    mandarin(sign,'请勿停车',.15,-.074,PAVE+1.12,.131,'#f4f0df',.001)

def door(w,west):
    # Left jamb and the shade over the threshold lie just behind the silver fascia.
    m=mat('#463535',.345,.62,.18)
    dark=mat('#332829',.41,.47,.15)
    cream=mat('#cec5ae',.65,0,.23)
    framecol=mat('#644844',.28,.58,.05)
    steel=alloy()
    sz=w.w
    w.q(-.012,sz+.12,-.021,.46,.03,B1-.032,red('edge'))
    w.q(-.012,sz+.12,-.021,.39,B1+2.807,23.61,red('edge'))
    for a,b in [(0,.45),(3.59,sz+.03)]:
        w.q(a,b,-.019,.39,B1,B1+2.814,red('edge'))
    # The narrow vestibule has a second set of glazed doors.
    band=mat('#894484',.37,.05,.1)
    entry(w,2.02,.091,B1+.003,3.16,2.831,4,framecol,band,
          clearpane('#96a3ac',.196,.186,.021,.0027),1.338,west)
    inner(w,west,m,dark,cream,framecol,steel,band)
    if west:
        # Bounce under the hood and the lit vestibule, both local to the stair.
        lamp=bpy.data.lights.new('B · vestibule','AREA')
        lamp.energy=136.;lamp.color=(1.,.851,.69);lamp.shape='RECTANGLE';lamp.size=1.72;lamp.size_y=2.
        lum=place(lamp,w.p(2.02,2.05,B1+2.756))
        lum.visible_glossy=False
        # Broad reflected light from the open forecourt.
        fill=bpy.data.lights.new('B · forecourt bounce','AREA')
        fill.energy=184.;fill.color=(1.,.89,.76)
        fill.shape='DISK';fill.size=7.2
        source=place(fill,(141.14,-7.85,5.73))
        source.rotation_euler=Vector((2.,-5.45,-2.4)).to_track_quat('-Z','Y').to_euler()
        source.visible_glossy=False
    # A narrow metal weather hood, a small downlight and the posted opening times.
    w.q(-.1,sz+.11,-1.32,.025,6.445,6.505,mat('#a9b1af',.216,.72,.18))
    w.b(2.045,-1.307,6.438,4.29,.068,.123,steel)
    for x in (.03,1.926,3.98):
        w.b(x,-.66,6.406,.061,1.31,.096,steel)
    w.b(2.02,-.058,B1+3.308,.237,.094,.219,framecol)
    w.b(2.02,-.14,B1+3.313,.179,.125,.173,dark)
    w.pipe((2.02,-.187,B1+3.222),(2.02,-.212,B1+3.292),.066,glow('#ffe0ae',.64),14)
    w.b(3.85,-.045,B1+1.635,.319,.028,.725,steel)
    w.b(3.85,-.062,B1+1.635,.28,.013,.688,'#e7e6dd')
    for j in range(2):
        w.b(3.85,-.0695,B1+1.922-j*.317,.243,.003,.064,band)
        from directory import panel,hall_map
        hall_map(w,3.85,-.0694,B1+1.769-.317*j,.235,.216,j==0)
    mandarin(w,'B  区',3.85,-.072,B1+1.605,.031,'#f9f4df',.001)
    for h in (1.34,1.933):
        for x in (3.729,3.971):
            w.pipe((x,-.068,B1+h),(x,-.075,B1+h),.009,steel,7)
    mandarin(w,'第六教学楼',3.85,-.072,B1+1.922,.038,'#f9f4df',.001)

def make(east=False):
    # Mirrored approaches to the two ends of the grey wing.
    s=-1 if east else 1
    x0=B_X+624*.109 if east else B_X
    xc=x0+s*(B_STAIR-B_X)
    cy=B_CENTRE
    flight=Bay((xc,cy),(xc+s*B_RUN,cy))
    # Looking up, the free edge is left at the west stair and right at the east stair.
    steps(flight,east)
    finish_rounded('Sixth · stair nosings and balustrades',.0031)
    sy=B_Y+2.06
    opening=Bay((x0+s*10.35,sy+s*2.048),(x0+s*10.35,sy-s*2.048))
    door(opening,not east)
    finish_rounded('Sixth · '+('east' if east else 'west')+' stair and glazed vestibule')

def inner(w,west,m,dark,cream,framecol,steel,band):
    # The end of the wing is a turning vestibule. The inner leaves face north.
    # Walking east through the west door, turn right before entering the hall.
    def side(x):return x if west else 4.096-x
    def q(a,b,d,f,g,h,col):w.q(side(a),side(b),d,f,g,h,col)
    def boxlocal(x,y,z,W,D,H,col):w.b(side(x),y,z,W,D,H,col)
    floor=sett('#c7c4b9',.608,.608,0,'z',.0022,.052,B_DOOR,B_CENTRE)
    q(.015,10.31,.102,6.158,B1-.105,B1+.0027,floor)
    q(4.135,10.33,-.161,.129,B1-.07,5.706,cream)
    q(4.115,10.39,5.889,6.126,B1-.017,5.682,cream)
    q(6.958,9.674,5.811,6.163,B1-.017,5.602,'#767068')
    q(10.19,10.4,-.125,6.13,B1-.013,5.692,cream)
    q(4.135,10.33,.116,.149,B1,B1+1.147,'#bcb196')
    q(4.135,10.33,.147,.171,B1,B1+.112,dark)
    # A window onto the north forecourt, a small information stand, service ledge.
    q(.102,.294,.114,5.137,B1-.061,B1+.434,'#b5a58f')
    q(.11,.324,.131,5.121,B1+.436,B1+.494,'#9a8975')
    q(0.,4.119,4.952,5.17,B1,B1+2.97,cream)
    q(.139,4.165,4.922,4.956,B1,B1+.129,dark)
    q(.194,3.989,4.935,4.958,B1+.117,B1+1.174,'#bdad91')
    # Polished skirting and dado, with regularly spaced reveals.
    dado=sett('#c8bda5',.606,.583,0,'y',.0018,.036)
    q(.312,3.856,4.905,4.936,B1+.129,B1+1.158,dado)
    q(.28,3.856,4.893,4.934,B1+.019,B1+.146,mat('#493b37',.39,.068))
    q(.28,3.856,4.886,4.938,B1+.142,B1+.151,m)
    q(.412,3.644,4.875,4.936,B1+1.224,B1+2.57,m)
    for i in range(4):
        q(.462+i*.788,1.189+i*.788,4.848,4.879,B1+1.286,B1+2.515,glazing((i+3)%5))
    q(.299,3.72,4.646,4.929,B1+1.137,B1+1.231,'#e4ded1')
    for h in (1.24,2.216):q(.199,3.758,4.795,4.853,B1+h,B1+h+.035,m)
    q(.32,.729,2.468,3.245,B1,B1+.096,'#bbad97')
    q(.407,.69,2.533,3.153,B1+.093,B1+1.098,cream)
    q(.317,.804,2.406,3.281,B1+1.07,B1+1.144,'#e4dece')
    for j in range(3):
        boxlocal(.534,2.623+j*.213,B1+1.252,.136,.171,.237,mat('#437b96',.579,.046,.219))
    # A small pinboard by the side of the ledge. Its notices are abstract.
    ink=mat('#654255',.561,.041,.219)
    if west:
        for x0 in (.816,1.396):
            q(x0-.228,x0+.228,4.817,4.881,B1+1.265,B1+1.878,ink)
            q(x0-.205,x0+.205,4.814,4.829,B1+1.279,B1+1.816,'#e3ded1')
            from directory import panel,hall_map
            panel(w,x0,4.812,B1+1.545,.383,.501,1 if x0<1 else 3)
            if x0<1:mandarin(w,'第六教学楼',x0,4.81,B1+1.773,.024,ink,.0008)
            for x in [-.183,.182]:
                w.pipe((x0+x,4.811,B1+1.786),(x0+x,4.807,B1+1.786),.006,ink,9)
        for x0 in (1.964,2.171,2.399):
            boxlocal(x0,4.757,B1+1.248,.164,.076,.077,'#b7a592')
        # The green arched panel is immediately east of the doors as seen from the lift.
        q(3.965,4.119,4.875,6.14,B1+.113,B1+2.735,cream)
        q(4.115,4.19,4.897,6.142,B1+.017,B1+.134,m)
        w.pipe((4.182,5.516,B1+1.698),(4.213,5.516,B1+1.698),.49,'#80ada1',36)
        q(4.179,4.213,5.026,6.006,B1+.134,B1+1.698,'#80ada1')
        w.pipe((4.199,5.523,B1+.349),(4.223,5.523,B1+.349),.013,steel)
    # The outer board and a brass-coloured freestanding directory sit at the turn.
    q(3.082,3.828,.425,.622,B1+1.251,B1+1.797,'#a99a87')
    q(3.13,3.786,.61,.647,B1+1.291,B1+1.758,mat('#a48967',.57,.11,.29))
    boxlocal(3.438,.898,B1+.479,.035,.055,.928,'#a99768')
    boxlocal(3.438,.898,B1+.031,.344,.274,.044,'#a99768')
    boxlocal(3.438,.898,B1+.991,.421,.128,.327,'#c7b48f')
    boxlocal(3.438,.821,B1+.991,.39,.05,.294,'#e4dacc')
    if west:
        from directory import panel,hall_map
        hall_map(w,3.448,.421,B1+1.52,.677,.488)
        hall_map(w,3.444,.794,B1+.991,.367,.273,True)
        mandarin(w,'B   区',3.447,.414,B1+1.735,.041,'#40363a',.001)
    a,b=(4.897,.461) if west else (.461,4.897)
    inner=Bay(w.p(side(4.039),a,0)[:2],w.p(side(4.039),b,0)[:2])
    entry(inner,inner.w*.5,0,B1+.003,inner.w,2.861,4,framecol,band,None,1.488,west)
    inner.b(inner.w*.5,.166,B1+2.558,.401,.057,.157,dark)
    inner.b(inner.w*.5,.133,B1+2.558,.386,.012,.141,glow('#2d917b',.535))
    mandarin(inner,'安全出口',inner.w*.5,.116,B1+2.558,.06,glow('#bfe5c1',1.14),.001)
    q(3.929,4.177,.128,.448,B1,B1+2.892,cream)
    q(3.929,4.177,4.929,5.932,B1,B1+2.892,cream)
    # Recycling at the side of the passage, cabinet and screen on the far wall.
    for i,col in enumerate(['#426796','#588556','#55504e']):
        x=4.391+i*.396
        boxlocal(x,.368,B1+.346,.362,.401,.654,'#aaa39b')
        boxlocal(x,.368,B1+.688,.382,.433,.104,dark)
        boxlocal(x,.583,B1+.393,.302,.017,.377,col)
    boxlocal(6.418,5.819,B1+1.966,.988,.108,.543,m)
    boxlocal(6.418,5.751,B1+1.966,.921,.046,.493,glazing(1))
    # The mat remains below the swing of the glazed leaves.
    w.q(.486,3.563,.7,1.846,B1+.0028,B1+.016,mat('#4a4040',.87,0,.69))
    for k in range(54):w.b(2.02,.709+k*.0209,B1+.0161,3.054,.008,.0011,'#362d2d')
    q(.09,10.46,.154,6.03,B1+2.922,B1+2.996,'#2b2827')
    for j in range(39):
        boxlocal(5.162,.215+j*.151,B1+2.872,10.087,.01,.092,dark)
    for j in range(68):
        boxlocal(.159+j*.15,3.033,B1+2.872,.01,5.781,.092,dark)
    for u,d in [(1.433,1.049),(2.64,3.01),(5.339,3.07),(8.64,1.521)]:
        x=side(u)
        w.b(x,d,B1+2.816,.443,.443,.022,mat('#c8c1b6',.51,.15))
        w.pipe((x,d,B1+2.79),(x,d,B1+2.824),.101,steel,20)
        w.pipe((x,d,B1+2.785),(x,d,B1+2.795),.089,glow('#ffefd8',3.212),20)
    if west:
        lamp=bpy.data.lights.new('B · west hall','AREA')
        lamp.energy=76.;lamp.color=(1.,.917,.774);lamp.shape='RECTANGLE';lamp.size=3.4;lamp.size_y=2.4
        place(lamp,w.p(6.499,2.771,B1+2.753))
