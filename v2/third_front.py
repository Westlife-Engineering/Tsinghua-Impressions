"""The common west entrance, west-facing title and memorial wall of the Third."""
from acad_parts import *
from grove import prototype

@lru_cache(None)
def framecoat():
    return mat('#362f2e',.342,.673,.193)

@lru_cache(None)
def shell(side='y'):
    origin=-97.35 if side=='y' else 55.70
    return aged(sett('#d9ccb6',1.733,2.062,0,side,.0064,.083,origin,DECK-.132),.841,.482)

@lru_cache(None)
def timber():
    ma,nt,bs=base('Oiled maple signboard','#ce8848',.446,.014)
    from surfaces import vec
    n=join(nt,vec(nt,None,(7.,2.,37.)),node(nt,'TexNoise',Scale=1.4,Detail=4.,Roughness=.485))
    join(nt,ramp(nt,n,'#975635','#dd9e55',.23,.683),bs)
    bump(nt,bs,n,.15,.0012)
    return ma

@lru_cache(None)
def serif():
    return bpy.data.fonts.load(str(root/'fonts'/'CG.ttf'),check_existing=True)

def room_plate(w,x,depth,z,unit):
    # Dimensions from the nameplates visible in the university's coverage.
    ink=mat('#352620',.47,.34)
    w.b(x,depth-.023,z,.809,.077,.564,timber())
    w.b(x,depth-.062,z,.792,.006,.546,timber())
    w.text('第三教室楼',x,depth-.071,z+.078,.149,ink,.005)
    caption=w.text('No. 3 Teaching Building',x,depth-.071,z-.052,.066,ink,.004)
    caption.data.font=serif()
    mandarin(w,unit,x,depth-.071,z-.139,.045,ink,.005)
    for side in (-1,1):
        for up in (-1,1):
            w.pipe((x+.365*side,depth-.061,z+.241*up),(x+.365*side,depth-.071,z+.241*up),
                .0064,mat('#b88245',.38,.44),8)

def ribbed(w,x,depth,z,width,height):
    w.b(x,depth,z,width,.205,height,mat('#93584b',.605,.16,.428))
    # Fine rolled channels run vertically through the spandrels.
    for j in range(10):
        u=x+width*((j+.5)*.1-.5)
        w.b(u,depth-.116,z,.082,.033,height,mat('#975d50',.546,.23,.44))
        w.b(u-.051,depth-.109,z,.018,.018,height,'#77463b')

def west_sash(w,x,z,index):
    m=framecoat()
    a=clearpane('#718798',.286,.146,.046,.006)
    for j,d in enumerate((-.975,0,.975)):
        u=x+d
        w.b(u,1.314,z+.114,.994,.052,2.637,glazing((j+index)%5))
        if index%11 in (0,3) and j==2:
            w.b(u,.96,z+.245,.833,.08,1.95,mat('#9e9683',.648,.033,.25))
        if index%7==1 and j==0:
            w.b(u,1.076,z+.741,.75,.064,1.16,'#b6ab93')
        pane(w,u,.632,z+.744,.974,.761,a)
        if (index,j) in {(1,0),(4,2),(5,2),(14,2),(22,0)}:
            leaf=tilt_leaf(w,u-.469,.573,.94,-.31)
            frame(leaf,.47,0,z-.38,.939,1.584,1,m,0,a,.045)
        else:
            pane(w,u,.629,z-.363,.975,1.608,a)
        if (index*3+j)%8 in (1,3):
            height=.476+.137*((5*index+j)%9)
            w.b(u,1.104,z+1.134-height/2,.881,.044,height,mat('#b4b2a4',.746,0,.213))
            w.b(u,1.078,z+1.137-height,.901,.046,.032,mat('#8c877d',.456,.326))
        if j==0:
            w.b(u-.416,.545,z-.312,.143,.058,.023,mat('#7e7770',.333,.59))
    for i in (-1.45,-.48,.48,1.45):
        w.b(x+i,.573,z,.074,.131,2.465,m)
    for q in (-1.184,.422,1.205):
        w.b(x,.582,z+q,2.964,.132,.084,m)
    w.b(x,.572,z-1.229,3.015,.284,.077,mat('#76675f',.349,.54,.25))

def pane(w,x,y,z,width,height,m):
    # The thin glazing shader represents both surfaces, hence one sheet.
    quad(*(w.p(x+i*width/2,y,z+j*height/2) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]),m)

def pair_doors(w,x,index):
    """Double leaf with full-height side lights and an unbroken overlight."""
    z=WEST;y=-2.957
    m=framecoat()
    steel=mat('#c4b8a8',.237,.779,.125)
    trim=mat('#5d534b',.347,.63,.075)
    pane_mat=clearpane('#828f8b',.246,.237,.041,.0034)
    purple=mat('#603d72',.511,.068,.076)
    ivory='#ded5cb'
    w.b(x,y,z+.018,3.156,.173,.036,steel)
    w.b(x,y,z+3.103,3.14,.136,.088,m)
    w.b(x,y,z+2.429,2.06,.138,.106,m)
    w.b(x,y-.073,z+2.443,2.084,.013,.017,trim)
    pane(w,x,y+.019,z+2.77,2.035,.622,pane_mat)
    for k in [-1,1]:
        for u in [1.565,1.029]:
            w.b(x+k*u,y,z+1.56,.092,.131,3.12,m)
        # Fixed lights either side of the opening.
        u=x+k*1.293
        w.b(u,y,z+.105,.472,.118,.148,m)
        pane(w,u,y+.006,z+1.599,.483,2.965,pane_mat)
        w.b(u,y-.006,z+1.224,.457,.004,.108,purple)
        w.b(u,y,z+2.546,.457,.119,.064,m)
        # The two moving leaves meet at the centre stile.
        angle=(-.257 if index==-1 and k==1 else -.017 if index==0 else 0)
        a=Bay(w.p(x+.991*k,y,0)[:2],w.p(x+.991*k*(1-cos(angle)),y+.991*sin(angle),0)[:2])
        for q in (.037,.949):
            a.b(q,0,z+1.198,.066,.089,2.332,m)
        a.b(.495,.003,z+.138,.886,.09,.184,m)
        a.b(.495,.003,z+2.301,.891,.092,.128,m)
        a.b(.495,.054*k,z+.086,.839,.015,.031,trim)
        pane(a,.495,0,z+1.225,.868,2.036,pane_mat)
        a.b(.495,.009*k,z+1.224,.853,.005,.108,purple)
        # Printed band on the two leaves only, as seen from the forecourt.
        p=a.p(.495,.014*k,z+1.224)
        sign('严谨勤奋  求实创新',p,.136,ivory,w.r-k*angle,.0007)
        for side in [-1,1]:
            a.pipe((.853,side*.107,z+.861),(.853,side*.107,z+1.522),.02,steel,14)
            for elev in (.927,1.453):
                a.pipe((.853,0,z+elev),(.853,side*.113,z+elev),.018,steel,10)
                a.pipe((.853,side*.013,z+elev),(.853,side*.035,z+elev),.033,trim,12)
        for elev in (.258,1.88):
            a.pipe((.01,.044*k,z+elev),(.01,.044*k,z+elev+.146),.012,trim,10)

@lru_cache(None)
def worn_steps():
    from surfaces import tint,vec
    from patina import fade,operation,offset
    ma=aged(granite('#cbcac7',.633),.316,.943).copy()
    nt=ma.node_tree;bs=nt.nodes.get('Principled BSDF')
    pos=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    frac=operation(nt,'FRACT',offset(nt,(pos,2),1/.14,-DECK/.14))
    rising=fade(nt,frac,.693,.164)
    stripe=join(nt,vec(nt,None,(5.,5.,2.8)),node(nt,'TexNoise',Scale=1.,Detail=4.6))
    rough=fade(nt,stripe,.58,.321)
    tinting=operation(nt,'MULTIPLY',rough,offset(nt,rising,.54,.394))
    col=bs.inputs[0].links[0].from_node
    join(nt,tint(nt,col,(.41,.432,.475,1),tinting),bs)
    join(nt,offset(nt,stripe,.391,.389),bs,0,'Roughness')
    return ma

def entrance(w,mid):
    # The floor extends behind the doors. None of the glazing is a flat mural.
    m=framecoat()
    stucco=mat('#d5c6ab',.765,0,.648)
    pale=aged(granite('#d3c6ab',.216),.779,.612)
    w.q(mid-8.31,mid+8.31,-3.03,.624,DECK-.13,WEST-.003,pale)
    w.q(mid-8.31,mid+8.31,-3.03,.624,WEST+3.13,6.972,stucco)
    w.q(mid-7.556,mid+7.556,-2.95,5.466,WEST-.026,WEST,
        sett('#c0bdb3',.726,.735,0,'z',.003,.044))
    w.q(mid-5.46,mid+5.46,-2.926,5.628,WEST+3.16,WEST+3.315,'#e0dccc')
    w.q(mid-5.375,mid+5.375,4.774,5.256,WEST,WEST+3.273,'#b1a498')
    for k in (-1,1):
        w.q(mid+k*5.125,mid+k*8.334,-3.027,.89,WEST-.036,WEST+3.182,stucco)
        w.q(mid+k*1.557,mid+k*1.962,-3.02,-2.464,WEST-.034,WEST+3.162,stucco)
        w.q(mid+k*5.14,mid+k*5.819,.24,4.926,WEST-.03,WEST+3.19,'#c9bba5')
        w.b(mid+k*8.25,-3.044,DECK+.246,.501,.646,.541,pale)
    for k in (-1,0,1):
        pair_doors(w,mid+3.54*k,k)
        frame(w,mid+k*3.5,4.623,WEST+1.477,3.22,2.929,4,m,.714,glazing(2))
        w.b(mid+k*3.5,-.17,WEST+3.124,1.43,.18,.072,glow('#fbecda',1.7))
    room_plate(w,mid-6.748,-3.036,WEST+2.196,'一段 1101—1317')
    # A thin flashing, broad soffit and six recessed lights.
    w.q(mid-9.801,mid+9.801,-5.553,.46,6.832,7.771,pale)
    w.q(mid-9.762,mid+9.762,-5.514,-2.884,6.772,6.84,'#d5cbb8')
    w.q(mid-9.815,mid+9.815,-5.581,.471,7.749,7.799,mat('#b9ae9e',.469,.286))
    w.q(mid-9.815,mid+9.815,-5.559,-5.496,6.788,6.839,mat('#716557',.464,.35))
    for i in range(1,10):
        u=mid-9.8+i*1.96
        w.b(u,-5.556,7.291,.009,.008,.934,mat('#9f9687',.561,.095))
    for j in range(6):
        x=mid+(j-2.5)*2.129
        w.pipe((x,-4.334,6.752),(x,-4.334,6.78),.209,'#7f766e',24)
        w.pipe((x,-4.334,6.747),(x,-4.334,6.759),.163,glow('#ffe6c5',.55),20)
    # Four treads below the lobby. The two outer ends wrap the corner.
    stair=Bay((49.95,-74.3),(51.316,-74.3))
    g=worn_steps()
    for j in range(4):
        x=.342*j;z=DECK+(j+1)*.14
        wd=7.765-.344*j
        stair.q(x+.04,2.876,-wd,wd,DECK-.02,z-.026,granite('#afa8a4',.354))
        tread(stair,x,x+.342,-wd,wd,z,.14,g,12)
        for k in (-1,1):
            stair.q(x+.338,2.739,k*wd,k*(wd-.34),z-.027,z-.002,g)
        if j in (0,3):
            safety=mat('#ddb248',.531,.099,.57)
            stair.b(x+.046,0,z+.002,.049,wd*2-.077,.004,safety)
            for k in (-1,1):
                stair.q(x+.061,2.735,k*(wd-.043),k*(wd-.092),z-.004,z+.003,safety)
    stair.q(1.366,2.973,-6.699,6.699,WEST-.093,WEST+.0006,sett('#cfcac4',.697,.94,0,'z',.0027,.086))
    stair.q(2.034,2.765,-5.135,5.135,WEST,WEST+.012,mat('#514f4f',.878,0,.663))
    for i in range(36):
        stair.b(2.047+i*.0198,0,WEST+.0124,.007,10.27,.001,'#383533')

@lru_cache(None)
def cast_metal():
    from surfaces import tint,vec
    ma,nt,bs=base('Third · weathered cast bronze','#705e48',.54,.74)
    blue=noise_tex(nt,11.5,5)
    copper=ramp(nt,blue,'#424842','#68523b',.31,.51)
    fine=noise_tex(nt,53.,4)
    glow=ramp(nt,fine,(.59,.52,.43,1),(1.42,1.36,1.21,1),.23,.76)
    join(nt,tint(nt,copper,glow,.71),bs)
    join(nt,ramp(nt,blue,(.72,.72,.72,1),(.504,.504,.504,1),.23,.74),bs,0,'Roughness')
    chase=join(nt,vec(nt,None,(81.,69.,34.)),node(nt,'TexNoise',Scale=1.,Detail=3.6))
    bump(nt,bs,chase,.49,.0047)
    return ma

def medallion(w,u,z):
    """An abstract, shallow cast silhouette on the memorial masonry."""
    # The contour turns continuously into the ground of the relief. Broad
    # planes carry the light without adding a literal portrait or appliqués.
    bronze=cast_metal()
    outline=[(-.858,-.378,.333),(-.814,-.447,.362),(-.606,-.414,.283),
        (-.497,-.35,.264),(-.416,-.379,.416),(-.237,-.452,.435),
        (-.179,-.509,.461),(-.075,-.524,.455),(.009,-.479,.516),
        (.241,-.488,.466),(.466,-.466,.453),(.612,-.404,.497),
        (.747,-.285,.466),(.822,-.078,.334),(.837,.141,.207)]
    def cat(i,t,k):
        a,b,c,d=[outline[max(0,min(len(outline)-1,i+n))][k] for n in [-1,0,1,2]]
        return b+.5*t*((c-a)+t*((2*a-5*b+4*c-d)+t*(3*b-a-3*c+d)))
    pts=[];quads=[]
    n=68
    for i in range((len(outline)-1)*5+1):
        j,t=min(i//5,len(outline)-2),i%5*.2 if i<5*(len(outline)-1) else 1.
        h,lo,hi=[cat(j,t,k) for k in range(3)]
        for k in range(n+1):
            a=pi*k/n
            x=mix(lo,hi,.5-.5*cos(a))
            v=h-.133*x*blend((-h-.41)/.37)
            saddle=.073+.016*cos(5.7*v)+.021*sin(5.4*x-1.1*v)+.006*cos(14*x+6*v)
            crest=blend((v-.377-.165*x)/.258)
            collar=blend((-.442-.239*x-v)/.108)
            depth=(.047+saddle+.004*sin(29*v-3*x))*sin(a)**.81
            depth+=.039*crest+.016*collar+.006*crest*sin(49*x-12*v)
            # Grazing highlights along the rolled upper edge and the two
            # shallow engraved bands at the foot of the casting.
            lower=v+.502+.226*x
            depth+=.009*exp(-((lower+.041)/.024)**2)-.012*exp(-(lower/.017)**2)
            depth+=.007*exp(-((lower+.253)/.024)**2)
            depth+=.016*exp(-((v-.434-.168*x)/.061)**2)
            edge=blend((.837-h)/.079)*blend((h+.858)/.054)
            depth=.028+edge*depth
            pts.append(w.p(u+x,-.134-depth,z+v))
            if i*k:
                b=len(pts)-1
                quads.append((b-n-2,b-n-1,b,b-1))
    # Return the edge to the marble in a narrow bronze lip.
    r=(len(outline)-1)*5
    rim=list(range(n+1))+[i*(n+1)+n for i in range(1,r+1)]
    rim+=list(range(r*(n+1)+n-1,r*(n+1)-1,-1))+[i*(n+1) for i in range(r-1,0,-1)]
    start=len(pts)
    for i,k in enumerate(rim):
        p=pts[k]
        along=(p[0]-w.x)*w.c+(p[1]-w.y)*w.s
        pts.append(w.p(along,-.118,p[2]))
        f=(i+1)%len(rim)
        quads.append((k,start+i,start+f,rim[f]))
    mesh(pts,quads,bronze)
    cast=finish('Third · low relief in cast bronze')
    for f in cast.polygons:f.use_smooth=True
    cast.set_sharp_from_angle(angle=.746)

def remembrance(w):
    x=3.235;z=6.125
    w.b(x,-.048,z,4.293,.108,2.373,mat('#ad9f88',.76,0,.348))
    for j in range(3):
        for i in range(5):
            stone=granite(('#e5e0d7','#e3ded4','#e6e0d9')[(j+i*2)%3],.19,.52)
            w.b(x+(i-2)*.861,-.115,z+(j-1)*.794,.856,.037,.789,stone)
    # The small worn gilt characters are below reading size in the shot.
    # Follow the observed indents and ragged final lines without inventing text.
    gilt=mat('#af9163',.501,.456,.423)
    w.text('施 滉',x+.676,-.136,z+.167,.106,gilt,.002)
    rng=random.Random(3176)
    for row,(first,last) in enumerate([(2,27),(0,27),(0,27),(0,27),(0,26),(0,10),(2,15),(11,16),(12,17),(15,21)]):
        for col in range(first,last):
            if rng.random()<.036:continue
            a=x-.166+col*.066
            b=z-.036-.068*row
            for side in (-1,1):
                u=a+side*.012
                w.b(u,-.1346,b+rng.uniform(-.004,.004),rng.uniform(.006,.013),.0013,rng.uniform(.015,.047),gilt)
            for dz in (-.012,.009):
                w.b(a+rng.uniform(-.004,.004),-.1347,b+dz,rng.uniform(.016,.045),.0014,.007,gilt)
    w.q(.96,5.641,-.794,-.006,DECK-.015,DECK+.391,brick('#9e5441'))
    w.q(.925,5.672,-.818,.01,DECK+.386,DECK+.463,sett('#a36149',.248,.114,0,'z'))
    for i in range(7):
        w.b(3.353,-.735+.106*i,DECK+.506,3.583,.096,.064,mat('#8a5c44',.602,0,.536))
    finish_rounded('Third · memorial stone and lettering',.0035,1)
    medallion(w,x-1.238,z+.079)

def west():
    wall=Bay((55.7,-51.25),(55.7,-97.35))
    w=3.62
    mid=wall.w/2;l=mid-4.5*w;r=mid+4.5*w
    stone=shell()
    wall.q(0,wall.w,5.176,8.64,.04,16.117,stone)
    wall.q(0,wall.w,.538,5.37,.12,WEST-.026,stone)
    wall.q(0,wall.w,.588,5.397,15.528,16.098,stone)
    for a,b in [(0,l+.122),(r-.122,wall.w)]:
        wall.q(a,b,0,5.237,DECK-.18,16.195,stone)
    wall.q(l-.315,r+.315,-1.055,1.162,15.212,16.55,stone)
    wall.q(l-.345,r+.345,-1.074,1.681,16.525,16.604,mat('#a49d8f',.55,.3,.223))
    wall.q(l,r,1.474,5.39,6.863,15.431,'#676056')
    for i in range(10):
        x=l+i*w
        wall.q(x-.281,x+.281,-1.053,1.178,WEST-.44,15.245,stone)
        # Fine cap flashes and corner reveals.
        wall.b(x-.253,-1.052,9.995,.014,.02,10.426,'#c0b299')
    # Pairs of joints on the tall roof fascia continue down the returns.
    for i in [2,7]:
        x=l+i*w
        for d in (-.112,.112):
            wall.b(x+d,-1.061,15.89,.028,.027,1.342,mat('#8f8376',.65,.12))
            wall.b(x+d,-1.067,11.195,.016,.024,8.031,mat('#ac9d88',.639,.134))
    for i in range(9):
        x=l+(i+.5)*w
        for j in range(3):
            if not j and 2<=i<=6:continue
            z=WEST+4.*j
            ribbed(wall,x,.591,z+.542,3.088,1.553)
            west_sash(wall,x,z+2.506,9*j+i)
        ribbed(wall,x,.591,14.972,3.085,.521)
    entrance(wall,mid)
    # Eight calligraphic letters on two staggered vertical lines, facing west.
    bronze=mat('#6a5743',.351,.662,.179)
    for x,words in [(wall.w-2.158,'严谨勤奋'),(wall.w-4.012,'求实创新')]:
        for i,ch in enumerate(words):
            z=13.91-i*2.144-(.953 if x<wall.w-3 else 0)
            txt=wall.text(ch,x,-.083,z,1.532,bronze,.111)
            txt.data.bevel_depth=.0047;txt.data.bevel_resolution=2
            for dz in (-.168,.179):
                wall.pipe((x,.006,z+dz),(x,-.074,z+dz),.032,bronze)
    finish_rounded('Third · west entrance with three doors, lettering and relief',.0055)
    remembrance(wall)
    # Two separate planting beds leave the broad stair clear.
    for a,b in [(5.913,14.7),(31.454,42.38)]:
        wall.q(a,b,-4.957,-.376,DECK-.022,DECK+.095,grass())
        wall.q(a,b,-5.044,-4.932,DECK-.03,DECK+.181,granite('#b3a991'))
        for u in (a,b):
            wall.q(u-.061,u+.061,-5.044,-.17,DECK-.03,DECK+.181,granite('#b7ab93'))
        n=ceil((b-a)/1.58)
        for j in range(n):
            u=mix(a,b,(j+.5)/n)
            bush(*wall.p(u,-4.058,0)[:2],1.782,.683,DECK+.097)
            bush(*wall.p(u,-2.486,0)[:2],1.71,.412,DECK+.097)
    for y,h in [(-59.944,3.975),(-64.026,3.58),(-84.53,3.88),(-88.513,3.649),(-92.579,3.025)]:
        tree(52.53+RNG.uniform(-.155,.201),y,h,'pagoda',DECK+.087)
    block(54.477,55.754,-97.105,-93.54,DECK-.145,DECK+.084,grass())
    for y in [-95.155,-92.13,-90.65]:
        bush(55.19,y,1.217,1.186,DECK+.09)
    finish('Third · low planting at the western door')
