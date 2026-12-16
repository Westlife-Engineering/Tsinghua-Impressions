"""The Sixth, looking from the Third's north lane. Local X east, Y north."""
from acad_parts import *

RED='#a25443'
RUST='#8b483a'
LIGHT='#bac1ca'
FRAME='#503f40'
STEEL='#74665c'
TILE='#c6b9ab'
def p6(u,v):
    # Interior guide F1, orthographic scale.
    return (B_X+.109*(u-371),B_Y+.109*(147-v))
def plate(points,z,t,m):extrude([p6(*p) for p in points],z,t,m)
def edge(a,b):return Bay(p6(*a),p6(*b))

import six_entry as porch

def air(w,x,z,tube=1.94,y=-.082):
    m=mat('#d6d6cf',.49,.29,.27)
    a=porch.alloy()
    w.b(x,y-.216,z,.864,.369,.62,m)
    for k in (-.31,.31):
        w.b(x+k,y-.165,z-.326,.036,.464,.047,a)
    w.pipe((x-.076,y-.395,z),(x-.076,y-.422,z),.233,'#3f4345',14)
    for k in range(7):
        dz=(k-3)*.057
        w.b(x-.076,y-.424,z+dz,2*sqrt(.232**2-dz**2),.015,.012,m)
    w.pipe((x+.417,y-.208,z+.075),(x+.589,y-.108,z+.167),.032,m)
    w.pipe((x+.589,y-.108,z+.167),(x+.589,y-.108,z+tube),.032,m)

def wing():
    # Silver panels, recessed lower corridor and an open ground-level passage.
    l=B_DOOR;r=B_X+624*.109-10.35
    y=B_Y+4.108
    w=Bay((r,y),(l,y))
    m=mat('#503e3c',.32,.63,.17)
    cladding=aged(sett('#b7c5d0',1.206,.871,0,'x',.006,.058,l,6.015),.52,.25)
    stripmat=sett('#8d99a5',1.21,.792,0,'x',.006,.067,l,B1)
    edgecol=granite('#aab5bf',.21,.49)
    # The void below the north band runs through to the central court.
    w.q(.116,w.w-.116,.415,10.4,5.561,23.65,porch.red())
    w.q(-.12,w.w+.12,-.618,.515,5.829,24.317,cladding)
    w.q(.12,w.w-.12,.35,10.22,23.637,23.824,'#c1bda9')
    w.q(-.11,w.w+.11,-.59,-.31,24.31,24.40,'#dedace')
    for i in range(6):
        unit=w.w/6
        x=(i+.5)*unit
        for j in range(4):
            z=8.428+j*4.34
            for k in (-1,0,1):
                u=x+k*1.899
                frame(w,u,-.721,z,1.247,2.628,1,m,.72,glazing((i+j+k)%5),.062)
                w.b(u,-.684,z-1.38,1.334,.282,.096,edgecol)
                if j in (0,1,2):
                    frame(w,u,-.681,z+1.754,1.12,.47,1,m,0,glazing(2),.056)
                if (i,j,k) in {(5,3,1),(4,3,1),(3,3,1),(2,3,0),(4,1,1),(2,1,0),(3,0,1),(1,2,-1)}:
                    air(w,u+.286,z-1.557,1.4,-.77)
        for h in range(2):
            x0=(i+.5*h)*unit
            u=x0+unit*.25
            # Ground-floor strip above the air vents.
            frame(w,u,-.121,4.307,unit*.5-.124,2.491,3,m,.734,
                  clearpane('#798891',.24,.164,.05,.01),.057)
            w.b(u,-.11,2.925,unit*.5+.02,.232,.776,stripmat)
            if i in (0,1,4,5):
                w.q(x0,x0+unit*.5,.04,.54,-.04,B1,porch.red())
                for k in (-.763,.763):
                    frame(w,u+k,-.038,1.96,1.17,.4,1,m,0,glazing(0),.041)
                    for q in range(4):
                        w.b(u+k,-.098,1.812+q*.095,1.135,.053,.024,m)
            elif h==0:
                w.b(x0,.026,1.28,.402,.764,2.64,porch.red())
        w.b(x-unit*.5,.037,4.112,.348,.376,3.729,porch.red())
        w.b(x-unit*.5,-.211,4.135,.178,.416,3.582,m)
    w.b(w.w,.03,4.11,.347,.381,3.74,porch.red())
    # Corridor-side classroom panels between the two turning vestibules.
    w.q(5.20,w.w-5.20,.01,5.09,B1-.31,B1,sett('#c5bdac',.642,.642,0,'z'))
    w.q(4.12,w.w-4.12,.11,4.,5.347,5.581,'#493d3b')
    w.q(5.98,w.w-5.98,4.073,4.638,-.05,5.65,porch.red())
    for i in range(1,13):
        u=4.662+i*(w.w-9.324)/13
        w.b(u,3.983,4.063,2.957,.237,2.57,'#c2bcaf')
        if i%3!=2:
            frame(w,u,3.811,4.189,2.61,1.51,3,m,.69,glazing(3))
        else:
            frame(w,u,3.817,3.643,1.726,2.23,2,m,.7,glazing(1))
        w.b(u,2.181,5.311,.731,.244,.048,glow('#ffedd9',1.62))
        if i in (1,5,9,12):
            lamp=bpy.data.lights.new('B · corridor','AREA')
            lamp.energy=87.;lamp.color=(1.,.88,.714);lamp.shape='RECTANGLE'
            lamp.size=6.;lamp.size_y=1.86
            place(lamp,w.p(u,2.181,5.265))
    finish('Sixth · pale panels and recessed northern corridor')
    for e in (False,True):porch.make(e)

def tower():
    # The slit windows sit behind the outer plane. The sharp corners stay open to the sky.
    corners=[(371,147),(546,147),(546,213),(683,350),(820,213),(820,147),
             (995,147),(659,483),(613,436),(631,418),(605,391)]
    pts=[p6(*p) for p in corners]
    for i in (0,1,5,6):
        x,y=pts[i]
        pts[i]=x+(.24 if i==0 else -.24 if i==6 else 0),y-.234
    extrude(pts,5.687,44.47,porch.red('wrap'))
    extrude(pts,PAVE-.15,B1-.007,porch.red('wrap'))
    # Leave the turns from the two outer doors free below the strip of classrooms.
    base=[(371,147),(465,147),(465,207),(524,207),(524,147)]
    base+=corners[1:6]+[(842,147),(842,207),(901,207),(901,147),(995,147)]+corners[7:]
    shifted=[(x,y-.231 if v==147 else y) for u,v in base for x,y in [p6(u,v)]]
    extrude(shifted,B1-.017,5.698,porch.red('wrap'))
    w=Bay(p6(995,147),p6(371,147))
    facade=porch.red()
    framecol=mat('#523c3a',.29,.59,.09)
    for side in [-1,1]:
        x=w.w*(.5+.5*side)-7.54*side
        for l,r in [(w.w*(.5+.5*side),x+.537*side),
                    (x-.537*side,x-11.54*side)]:
            w.q(l,r,.0,.246,5.678 if abs(l-r)>9. else -.026,44.483,facade)
            if abs(l-r)>9.:
                w.q(l,x-2.795*side,.0,.256,-.012,5.69,facade)
            w.q(l,r,-.029,.251,-.052,.352,granite('#824e45'))
        floor=.0
        for j in range(9):
            z=4.739+j*4.136
            for dz in [-.436,.436]:
                cz=z+dz
                w.q(x-.54,x+.54,.004,.259,floor,cz-.278,facade)
                for d in (-1,1):
                    w.b(x+d*.5,.133,cz,.075,.257,.568,facade)
                frame(w,x,.142,cz,.914,.548,1,framecol,0,glazing(1),.048)
                w.b(x,.055,cz-.265,.919,.18,.038,granite('#906354'))
                if j%2==0:w.b(x+.107,.098,cz,.028,.048,.523,framecol)
                floor=cz+.278
            if not j:continue
            u=x-7.181*side
            frame(w,u,-.101,z+1.438,5.894,2.26,5,framecol,.695,glazing((j+3)%5))
            w.b(u,-.059,z+.278,5.927,.268,.091,granite('#8e574a'))
            if j in (4,6,7,8):air(w,u-2.447*side,z+.045)
            if j in (5,8):air(w,u+2.339*side,z+.026)
        w.q(x-.54,x+.54,.004,.259,floor,44.48,facade)
        # The original B and 区 are separate raised metal letters on the wall.
        signx=w.w*(.5+.5*side)-2.443*side
        for d in (-.251,.251):
            for u in (-.112,.112):
                w.pipe((signx+d+u,-.011,5.141),(signx+d+u,-.117,5.141),.018,porch.alloy())
        txt=mandarin(w,'B区',signx,-.121,5.141,.634,mat('#bdb8ab',.37,.54,.135),.07)
        txt.data.bevel_depth=.0042;txt.data.bevel_resolution=2
        u=signx+side*1.339
        w.b(u,-.052,2.698,.223,.139,.389,framecol)
        w.b(u,-.136,2.698,.171,.073,.322,glow('#e2d8bf',.32))
    # Recessed courtyard facades. Above the tenth floor only a beam crosses.
    for a,b,c,d in [((546,213),(683,350),(546,147),(683,284)),
                    ((683,350),(820,213),(683,284),(820,147))]:
        wi=edge(b,a); sky=edge(d,c)
        for j in range(9):
            z=4.26+j*4.152
            frame(wi,wi.w*.5,-.109,z+.17,wi.w-.52,2.437,14,FRAME)
            wi.q(-.12,wi.w+.12,-1.32,.32,z-1.57,z-1.078,porch.red('wrap'))
            sky.q(0,sky.w,-.12,5.395,z-1.61,z-1.13,porch.red('wrap'))
            if j>=4:frame(sky,.5*sky.w,.645,z+.22,sky.w-.27,2.45,14,FRAME)
        sky.q(-.071,sky.w+.071,-.098,.411,43.006,44.281,porch.red('wrap'))
        for u in (.106,.5*sky.w,sky.w-.106):
            sky.b(u,.165,31.07,.546,.642,24.768,porch.red('wrap'))
        sky.q(0,sky.w,-.184,5.452,39.577,40.151,porch.red('wrap'))
        rail(sky.p(0,0,40.15),sky.p(sky.w,0,40.15),.807,.032,porch.alloy(),1.751,2)
    finish('Sixth · twin northern projections')
    wing()

def sector():
    # Each glazed segment is a chord; the spandrels turn at the mullions.
    cx,cy=p6(621,520)
    r=31.3
    m=porch.red('wrap')
    mull=mat('#544442',.368,.588,.116)
    def pc(a,R=r):return (cx+R*cos(a),cy+R*sin(a))
    pts=[pc(radians(135+i*2.5)) for i in range(37)]
    extrude([(cx,cy)]+pts,-.03,23.57,m)
    extrude([(cx,cy)]+[pc(radians(135+i*2.5),r+.069) for i in range(37)],23.544,23.68,m)
    for i in range(18):
        w=Bay(pts[2*i],pts[2*i+2])
        u=w.w*.5
        if i not in (0,1,16,17):
            for j in range(4):
                z=4.576+j*3.963
                frame(w,u,-.174,z,w.w-.056,2.846,3,mull,.724,glazing((i+j//2)%4),.057)
                w.b(u,-.141,z-1.978,w.w+.057,.219,1.097,mat('#bfc0bc',.529,.328,.167))
                w.b(u,-.259,z-1.978,.047,.034,1.097,'#968c7e')
                w.b(u,-.314,z+1.428,w.w+.052,.493,.077,'#857f74')
                if j in (1,3):w.b(u,-.322,z+.445,w.w+.094,.464,.062,'#bbc0bc')
            if i in (2,6,10,14):
                w.b(-.006,-.142,10.693,.231,.384,16.902,m)
        else:
            for j in range(4):
                z=5.102+j*3.954
                frame(w,u,-.134,z,.846,2.129,1,mull,.563,glazing(j),.073)
        for dz in (-.412,.412):
            frame(w,u+(.264 if i%2==0 else -.264),-.135,21.218+dz,1.388,.496,2,mull,0,glazing(2),.04)
        w.b(u,-.167,2.673,w.w+.051,.361,.173,m)
        w.b(u,-.166,18.506,w.w+.047,.374,.341,m)
    # Two red end walls enclose the arc and its lecture rooms.
    for a,b in [(pc(radians(225)),(cx,cy)),((cx,cy),pc(radians(135)))]:
        w=Bay(a,b)
        for i in range(4):
            u=.5*w.w+(i-1.5)*3.617
            for j in range(4):
                frame(w,u,-.156,4.38+j*4.11,3.414,2.393,3,mull,.687,glazing((i+j)%6))
                w.b(u,-.264,2.913+j*4.11,3.615,.526,.314,m)
    finish('Sixth · quarter-circle C')
    link_hall()

def link_hall():
    # Second entrance in the angle. The door looks NW, between B and C.
    m=porch.red('wrap')
    glassframe=mat('#563d36',.393,.413,.217)
    points=[(529,425),(587,367),(656,436),(598,494)]
    plate(points,.025,17.781,m)
    w=edge((587,367),(529,425))
    mid=.616*w.w
    for j in range(3):
        z=B1+1.604+j*4.124
        if j==0:
            entry(w,mid,-.216,B1,w.w*.68,3.141,6,glassframe,'#763675',glazing(2))
            w.b(mid,-.549,B1+3.599,.791*w.w,1.172,1.002,m)
            for k in (-1,1):
                w.b(mid+k*.316*w.w,-.62,5.582,.237,.239,.099,glow('#ffe1c0',.371))
        else:
            frame(w,mid,-.213,z+.24,.659*w.w,3.231,6,glassframe,.561,glazing(3))
            for k in range(3):
                u=mid+(k-1)*w.w*.218
                w.b(u,-.287,z+.333,.059,.087,3.014,'#443b38')
                w.b(u,-.218,z-.939,1.904,.126,.723,mat('#bdb9ad',.55,.324))
    frame(w,mid,-.213,14.641,.659*w.w,1.139,6,glassframe,.55,glazing(1))
    w.q(0,w.w,-.126,.055,15.205,15.621,m)
    rail(w.p(0,0,17.74),w.p(w.w,0,17.74),.804,.046,porch.alloy(),1.514,2)
    # The lower return of the ramp occupies the near corner of this landing.
    w.q(-.201,3.135,-1.468,.214,PAVE-.04,B1,granite('#a59588'))
    w.q(3.135,w.w,-3.086,.214,PAVE-.04,B1,granite('#a59588'))
    d=w.w-2.144
    sw=Bay(w.p(d,-7.573,0)[:2],w.p(d,-3.077,0)[:2])
    stairs(sw,-2.066,2.066,PAVE,B1,16,m=granite('#b5a69b'))
    for k in (-1,1):
        rail(sw.p(.071,k*2.02,PAVE+.15),sw.p(4.481,k*2.02,B1),1.014,.047,porch.alloy(),1.21,3)
        rail(sw.p(4.481,k*2.02,B1),sw.p(7.253,k*2.02,B1),1.014,.047,porch.alloy(),1.215,3)
        for j in range(6):
            sw.pipe((-.48,k*2.094,PAVE+.115*j),(-.48,k*2.094,PAVE+.115*(j+1)),.098-.008*j,
                '#f3cb5b' if j%2 else '#363333',12)
    # Three traverses of a folded ramp in the angular recess to the left.
    st=granite('#a39385',.37)
    for j in range(3):
        u=.861+j*1.516
        y0,y1=(-9.137,-3.066) if j!=1 else (-3.066,-9.137)
        lane=Bay(w.p(u,y0,0)[:2],w.p(u,y1,0)[:2])
        z=PAVE+.8*j
        profile(lane,[(0,PAVE-.046),(lane.w,PAVE-.046),(lane.w,z+.803),(0,z+.007)],-.753,.753,st)
        rail(lane.p(0,.716,z),lane.p(lane.w,.716,z+.8),.984,.05,porch.alloy(),1.288,3)
    w.q(.108,3.135,-3.071,-1.468,PAVE-.043,PAVE+.8,st)
    rail(w.p(.108,-1.512,PAVE+.8),w.p(3.121,-1.512,PAVE+.8),1.019,.047,porch.alloy(),1.121,3)
    rail(w.p(.108,-1.421,B1),w.p(3.121,-1.421,B1),1.019,.047,porch.alloy(),1.121,3)
    w.q(1.574,4.649,-10.624,-9.118,PAVE-.048,PAVE+1.6,st)
    w.b(3.116,-10.486,PAVE+1.13,3.073,.293,2.198,st)
    rail(w.p(1.651,-10.48,PAVE+2.21),w.p(4.542,-10.48,PAVE+2.21),.69,.047,porch.alloy(),1.531,2)
    w.b(3.032,-10.677,PAVE+1.955,.769,.063,1.109,'#f7efdf')
    w.b(3.032,-10.716,PAVE+1.955,.719,.027,1.058,'#255b99')
    mandarin(w,'P',3.032,-10.754,PAVE+2.035,.781,'#f2f2ed')
    finish('Sixth · B–C stair, ramp and windowed link')

def gallery(w,count,n,band=True,start=0,stop=None,tall=False):
    """Narrow red shade bands and external handrails on the inner street."""
    stop=w.w if stop is None else stop
    unit=(stop-start)/n
    m=porch.red('wrap')
    framecol=mat('#573d38',.346,.516,.186)
    railcol=mat('#a7aaa4',.366,.667,.119)
    for k in range(n):
        x=start+(k+.5)*unit
        for j in range(count):
            z=4.436+j*4.151
            width=unit-.456
            frame(w,x,-.178,z,width,2.37,max(2,round(width/1.117)),framecol,.685,glazing((j+k)%5))
            if band:
                w.b(x,-.316,z-1.61,unit+.005,.707,.814,m)
                w.b(x,-.513,z+.657,width,.857,.076,railcol)
                for dz in (.841,1.0):
                    w.b(x,-.836,z+dz,width,.029,.036,railcol)
                for u in (-.454,-.17,.17,.454):
                    w.b(x+u*width,-.491,z+.98,.037,.786,.048,railcol)
            if tall and j in (2,7,8) and k%3==1:air(w,x+width*.377,z-1.472,2.174,-.784)
        if k and tall:w.b(x-unit/2,-.03,21.299,.26,.763,37.54,m)

def B_sides():
    # The acute corner becomes a long diagonal behind the stair.
    for a,b in [((371,147),(605,391)),((659,483),(995,147))]:
        w=edge(a,b)
        if a[0]==371:
            for j in range(9):
                z=5.96+j*4.13
                frame(w,3.02,-.16,z,1.071,2.11,1,FRAME)
            gallery(w,9,5,True,start=5.731,stop=w.w-1.27,tall=True)
        else:gallery(w,9,8,True,start=1.84,stop=w.w-4.39,tall=True)
    for a,b in [((605,391),(631,418)),((631,418),(613,436)),((613,436),(659,483))]:
        w=edge(a,b)
        for j in range(9):frame(w,w.w*.5,-.123,4.406+4.163*j,w.w-.893,2.24,3,FRAME)
    finish('Sixth · diagonal sides of B')

def front_A():
    # The bevel of A faces the corner of Xinmin Road and the south lane.
    w=edge((996,905),(1145,758))
    u=w.w*.5
    framecol=mat('#534141',.334,.574,.145)
    m=porch.red('wrap')
    col=mat('#c2c6c3',.471,.342,.234)
    white=mat('#d6d3c8',.493,.286,.057)
    for s in (-1,1):
        x=u+s*.333*w.w
        for j in range(3):
            z=B1+6.389+j*4.251
            frame(w,x,-.446,z,.324*w.w,2.542,5,framecol,.651,glazing(j+1))
            w.b(x,-.624,z+.429,.321*w.w,.897,.092,col)
            w.b(x,-.858,z-2.143,.348*w.w,1.795,1.72,m)
        frame(w,x,-.254,B1+1.638,.33*w.w,3.303,4,framecol,.621,glazing(2))
        w.pipe((u+s*3.422,-1.17,B1),(u+s*3.422,-1.17,B1+3.369),.364,white,24)
        w.b(u+s*(w.w*.5-.265),-.264,12.664,.428,.601,17.158,m)
    w.q(u-4.012,u+4.012,-1.854,.108,B1+3.201,20.26,m)
    w.q(-.079,w.w+.083,-1.818,.064,18.546,20.339,m)
    w.q(-.031,w.w+.031,-1.896,.028,20.341,20.441,'#a5a19b')
    frame(w,u,-.334,21.71,w.w-.492,2.502,16,framecol,.696,glazing(2))
    for i in range(6):
        w.b((i+.5)*w.w/6,-.654,21.916,.312,.871,3.861,white)
    entry(w,u,-.481,B1,6.287,3.127,6,framecol,'#854680',glazing(1))
    for j in range(3):
        x=u+(j-1)*2.413
        w.pipe((x,-1.32,B1+3.155),(x,-1.32,B1+3.218),.179,glow('#ffd983',.337),16)
    brass=mat('#ac8b48',.316,.66,.198)
    for x,z,text in [(u+3.93,6.889,'第六教学楼'),(u+4.681,6.392,'裕元楼')]:
        w.text(text,x,-1.867,z,.476,brass,.047)
    # Fourteen risers and the two thin white lines below the first landing.
    sw=Bay(w.p(u,-8.472,0)[:2],w.p(u,-4.032,0)[:2])
    stairs(sw,-7.725,7.725,PAVE,B1,15,m=granite('#ac9f8b',.419))
    w.q(0,w.w,-4.033,.059,.032,B1,sett('#b1a893',.968,.614,0,'z'))
    for s in (-1,1):
        w.q(u+7.731*s,u+s*w.w/2,-5.23,-4.,.035,B1,granite('#b7ae9c'))
        for j in range(2):
            rail(w.p(u+7.897*s,-4.187-j*.83,B1),w.p(u+11.04*s,-4.187-j*.83,B1),1.052,.054,porch.alloy(),1.558,3)
    for k in (0,1):w.b(u,-9.133-.387*k,PAVE+.002,17.39,.132,.003,'#e3e1d3')
    stone=granite('#b7aa91',.441)
    x=u+3.725;y=-12.173
    w.b(x,y,PAVE+.059,5.827,2.106,.142,granite('#a39886'))
    # A low, irregular stone offset to the right of the doorway.
    outline=[(-2.403,0),(-2.417,.325),(-2.221,.803),(-1.78,1.069),(-.79,1.319),
             (.127,1.322),(.686,1.473),(1.377,1.433),(1.842,1.269),(2.347,.946),
             (2.334,.716),(2.236,.537),(2.371,.312),(2.325,.018)]
    profile(w,[(x+a,PAVE+.123+b) for a,b in outline],y-.663,y+.655,stone)
    for i in range(8):
        co=x+RNG.uniform(-1.368,1.334)
        ball(w.p(co,y+.073,PAVE+1.34),(.494,.381,RNG.uniform(.121,.311)),stone,8)
    for dx,z,text in [(.031,.886,'第六教学楼'),(.724,.479,'裕元楼')]:
        w.text(text,x+dx,y-.684,PAVE+z,.48,'#423831',.035)
    finish('Sixth · A corner entrance and engraved stone')

def walkway(p0,p1,p2,p3,levels):
    w=edge(p0,p1);r=edge(p2,p3)
    m=porch.red('wrap')
    framecol=mat('#503b3b',.316,.542,.184)
    for z,h in levels:
        plate([p0,p1,p2,p3],z,z+h,m)
        for wall in (w,r):
            frame(wall,.5*wall.w,-.149,z+h*.53,wall.w-.944,h*.626,max(1,round(wall.w/1.179)),framecol,.677,glazing(2))
            wall.b(wall.w*.5,-.156,z+h*.381,wall.w-.947,.064,.072,framecol)
            wall.b(wall.w*.5,-.061,z+.084,wall.w+.041,.168,.174,m)
            for k in (-1,1):
                wall.b(wall.w*.5+k*(wall.w*.5-.286),-.034,z+h*.5,.329,.26,h,m)
        plate([p0,p1,p2,p3],z-.064,z+.011,'#d9cec2')

def skybridges():
    for a,b,c,d in [((921,207),(1018,304),(994,328),(897,231)),
                    ((869,259),(966,356),(943,379),(846,282))]:
        walkway(a,b,c,d,[(6.683+4.151*j,4.125) for j in range(3)])
    # The two storeys of the C–A bridge turn in plan and have open air between.
    levels=[(6.649,4.516),(12.236,4.493)]
    for p in [((561,568),(575,584),(600,555),(584,538)),
              ((574,582),(589,672),(620,641),(602,554)),
              ((587,669),(611,693),(639,665),(615,641))]:walkway(*p,levels)
    for x,y in [(576,582),(602,555),(589,672),(616,644)]:
        for z,h in [(PAVE,6.649-PAVE),(11.155,1.135)]:
            hand(*p6(x,y),z,.393,.482,h,porch.red('wrap'))
    finish('Sixth · two raised north passages and the dogleg link to C')

def southwing():
    # A semicircular recess opens on to the inner street at ground level.
    pts=[(393,905)]+[(770+86*cos(a),531-86*sin(a)) for a in [radians(-135+i*6) for i in range(31)]]
    pts+=[(1145,156),(1145,758),(996,905)]
    plate(pts,-.09,23.652,porch.red('wrap'))
    for a,b,n in [((393,905),(996,905),9),((1145,758),(1145,156),9),
                  ((1145,156),(831,470),6),((708,592),(393,905),6)]:
        w=edge(a,b)
        gallery(w,5,n,start=2.16,stop=w.w-1.774)
        if n==9:
            for k in range(8):
                w.b(w.w*(k+1)/9,-.153,21.823,.381,.98,3.662,'#c5bfac')
            w.q(0,w.w,-.972,.211,23.281,23.773,porch.red())
        else:
            x=w.w*.55
            entry(w,x,-.384,B1,4.99,2.929,6,FRAME,'#78447b',glazing(1))
            w.q(x-4.637,x+4.634,-2.822,.093,PAVE-.046,B1,granite('#a39781'))
            rail(w.p(x-4.552,-2.797,B1),w.p(x+1.529,-2.797,B1),1.081,.056,porch.alloy(),1.622,4)
            sw=Bay(w.p(x+3.015,-7.416,0)[:2],w.p(x+3.015,-2.819,0)[:2])
            stairs(sw,-1.517,1.517,PAVE,B1,16,m=granite('#b6a38e'))
    for i in range(6):
        w=edge(pts[1+5*i],pts[6+5*i])
        for j in range(5):
            if i%2==0 or j==0:
                frame(w,.5*w.w,-.142,4.663+j*4.041,1.608,3.196,2,FRAME,.551,glazing((i+j)%4))
    finish('Sixth · A and the curved inner court')
    front_A();skybridges()

def build():
    tower();B_sides();sector();southwing()
