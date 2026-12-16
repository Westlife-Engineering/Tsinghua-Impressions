"""Buildings framing the old quadrangle, viewed from the lawns and paths.
The short shadows in the orthophoto constrain the plans. Facade divisions
follow the south walk, autumn photographs and campus aerial views.
"""
from studio import *
from grove import prototype
from surfaces import granite,sett,ground,glazing
from heritage_detail import lathe,cap,arc,relief,limestone
from heritage_blocks import Front,hips,door,sash
from heritage_site import run,wall,paved,lamp
from heritage import A
from heritage_lawn import clipped
from heritage_hall import fired
from qingju import parked

@prototype
def arch(width,height,trim,kind):
    # Segment above the spring line with radial bars and separate voussoirs.
    nr=7 if width<2 else 13
    r=width/2
    m=mat('#372d26',.327,.373,.417)
    a=Front(0,0)
    t=granite('#c5b5a2') if kind=='light' else fired('#99553c',.131)
    glass=glazing('#475866',.165,.269,.107,.018)
    a.box(0,.031,height/2,width,.077,height,'#221d19')
    a.box(0,.117,height/2,width,.018,height,glass)
    outline=[(r*cos(i*pi/32),height+r*sin(i*pi/32))for i in range(33)]
    relief(outline,-.073,.012,'#211f1d')
    relief(outline,-.123,-.089,glass)
    arc(0,-.166,height,r-.067,r+.04,.099,m,32)
    a.box(0,.17,height,width,.109,.098,m)
    for i in (range(1,nr) if kind!='west' else []):
        u=pi*i/nr
        a.rod((0,.168,height),(r*cos(u),.168,height+r*sin(u)),.019,m,6)
    for i in (range(nr//2+1) if kind!='west' else []):
        a.box(width*(i/(nr//2)-.5),.162,height*.5,.058,.081,height,m)
    for i in (range(1,5) if kind!='west' else []):a.box(0,.171,height*i*.20,width,.074,.039,m)
    for n in (-1,1):a.box(n*(r+trim*.5),.147,height*.5,trim,.271,height,t)
    ns=27 if r>1.8 else 19
    for i in range(ns):
        aa=(i+.029)*pi/ns;bb=(i+.971)*pi/ns
        relief([(u*cos(v),height+u*sin(v)) for u,v in ((r,aa),(r+trim,aa),(r+trim,bb),(r,bb))],
               -.284 if i!=ns//2 else -.317,-.017,t)

@prototype
def ivy(kind,j):
    """Narrow curtains along the reveals, pulling back over the glass."""
    rng=random.Random(1075+97*j);U=rng.uniform
    tones=['#9c3423','#903223','#923f26','#a4502a','#855b32','#76662b','#734126'] if kind=='red' else [
        '#786a29','#977837','#b14b25','#4b5226','#646435','#65681e','#936834']
    leaves=[mat(a,.716,0,.327)for a in tones]
    root=mat('#584330',.72,.0,.611)
    for i in range(16):
        x=U(-.63,.63);z=U(-.08,.09);y=U(-.15,-.02)
        length=U(.75,3.2)
        s=U(-.16,.16)
        for n in range(round(length/.069)):
            u=x+s*U(.037,.181);w=z-U(.051,.089);v=y+U(-.016,.016)
            if n%3==0:cyl((x,y,z),(u,v,w),.009,root,4)
            for d in [-1,1]:
                p=Vector((u,v,w))
                q=Vector((U(.039,.122)*d,U(-.095,-.016),U(-.117,.076)))
                along=Vector((.016,U(-.027,.027),.044))
                c=p+q*.45
                mesh([p,c-along,c+q*.292-along*.847,p+q,c+along*.958,c+Vector((0,-.026,.006))],
                     [(0,1,5),(1,2,5),(2,3,5),(3,4,5),(4,0,5)],rng.choice(leaves))
            x,y,z=u,v,w

def facades(x,y,w,d,h,stone,roof,rise,floors,kind='stone',skip=None,spacing=3.12,tiles=False):
    """A hip roof, masonry plinth and recurring sashes on all four sides."""
    skirt=sett('#ada28e',1.12,.39,.5,'xy',.008,.121)
    box((x,y,h/2-.203),(w,d,h+.406),stone)
    box((x,y,.524),(w+.122,d+.122,1.381),skirt)
    box((x,y,1.215),(w+.184,d+.184,.102),granite('#b6ad99'))
    for j in range(1,floors):
        box((x,y,.68+j*(h-.71)/floors),(w+.097,d+.097,.117),stone)
    hips(x,y,w,d,h+.223,rise,roof,.68,tiles)
    faces=[]
    for i,L in enumerate((w,d,w,d)):
        f=Front(x+sin(i*pi/2)*w/2,y-cos(i*pi/2)*d/2,i*pi/2)
        faces.append(f)
        if i in (skip or []):continue
        n=max(2,round(L/spacing))
        for j in range(n):
            u=L*((j+.5)/n-.5)
            for t in range(floors):
                size=(h-.71)/floors
                f.put(sash(kind,min(1.73,spacing*.55),size*.579,3 if spacing>2.75 else 2,(i+j+t)%5),u,.006,1.42+size*t)
        for s in (-1,1):
            u=s*(L*.5-.54)
            f.rod((u,.13,.112),(u,.13,h-.042),.063,'#64514a',8)
    return faces

def science():
    stone=fired('#a86447')
    roof='#776452'
    _,f,_,_=facades(-28.015,204.43,22.7,59.766,13.164,stone,roof,5.58,3,
                      skip=[1],spacing=2.329,tiles=True)
    trim=granite('#b9a891')
    f.box(0,.371,7.246,7.913,.836,14.334,stone)
    for s in (-1,1):
        # Reading from the central gable: 3,1,3,1,3 full-height bays.
        for i,u in enumerate((5.41,7.107,8.804,11.72,14.681,16.378,18.075,21.026,23.964,25.661,27.358)):
            for j in range(3):f.put(sash('stone',1.073,2.391,3,(i+j+s)%5),s*u,.016,1.5+j*4.007)
        f.rod((s*28.475,.154,.152),(s*28.475,.154,12.728),.077,'#544640')
        # Two horizontal dormers on the long pitch.
        f.box(s*10.408,-3.646,15.721,10.173,2.491,1.22,stone)
        f.box(s*10.408,-3.646,16.419,10.411,2.817,.182,'#675747')
        for i in range(3):f.put(sash('stone',3.063,.85,3,i+1),s*10.408+(i-1)*3.332,-2.347,15.39)
        for i in range(3):f.put(ivy('red' if s>0 else 'gold',i+1),s*(4.146+.775*i),.33,13.538)
    for i in range(-1,2):
        f.put(sash('stone',1.087,2.445,3,i+2),i*1.396,.785,9.459)
    f.put(arch(3.596,4.763,.304,'brick'),0,.79,1.341)
    f.put(door('side',2.502,3.334),0,1.037,1.347)
    f.box(0,1.272,4.773,2.951,1.193,.231,'#685a49')
    f.box(0,1.261,4.928,3.016,1.191,.083,trim)
    f.box(0,.898,13.562,7.85,.219,.247,stone)
    face([f.xyz(x,.811,z) for x,z in ((-3.957,14.37),(3.957,14.37),(0,16.673))],stone)
    for s in (-1,1):
        beam(f.xyz(0,.707,16.64),f.xyz(s*4.095,.707,14.327),.544,.215,stone)
        beam(f.xyz(0,1.198,5.322),f.xyz(s*1.411,1.198,4.975),.491,.113,'#574c3a')
        f.rod((s*2.688,.903,2.926),(s*2.688,.903,3.845),.113,'#554737')
        x=f.xyz(s*3.592,1.63,.004)
        cap(*x,.826,.772,1.501,.03,trim)
    f.rod((0,.779,14.556),(0,.868,14.556),.391,trim,32)
    f.rod((0,.531,16.632),(0,.531,20.571),.023,'#6e6964',8)
    run(-12.681,204.43,.006,6.741,8,.168,.358,pi/2)
    block(-16.21,-15.51,200.94,207.99,.012,1.351,trim)
    for s in (-1,1):
        for i in range(3):
            tree(-13.91,204.43+s*(6.924+8.474*i),10.176+1.692*i,'locust',.097)
        for j in range(18):
            if j%5==2:continue
            y=204.43+s*(5.45+j*1.247)
            bike(-14.897,y,.23*sin(y),.093)
    for j in range(8):
        f.put(ivy('red' if j<3 else 'gold',j%3),6.631+j*.998,.15,9.848+.683*sin(j*.71))
    finish('Science Building · projecting gable and twin dormers')

def second():
    red=fired('#9c6047');roof='#6d5b4a'
    trim=granite('#c6b7a1')
    _,east,_,_=facades(-22.848,144.954,14.895,41.98,10.621,red,roof,3.175,2,
                      skip=[1,3],spacing=3.156,tiles=True)
    facades(-35.22,132.041,10.39,16.008,10.61,red,roof,3.173,2,skip=[1],tiles=True)
    rear=Front(-30.295,152.899,-pi/2)
    for k in range(7):
        for j in range(2):
            rear.put(sash('stone',1.739,2.871,3,(j+k)%5),3.314*(k-3),.016,1.623+j*4.634)
    for j in range(2):
        for i in range(8):
            u=-1.397+i*2.889
            east.put(sash('stone',1.824,2.944,3,(i+j)%5),u,.017,1.617+j*4.756)
    # The first bay faces east at the south end of the L-shaped block.
    y=132.117
    f=Front(-15.401,y,pi/2)
    f.box(0,.41,5.074,15.458,.898,10.303,red)
    hips(-22.485,y,15.944,15.645,10.979,3.16,roof,.712,True)
    f.put(arch(6.275,5.434,.592,'light'),0,.875,1.27)
    f.box(0,1.113,5.208,6.879,.713,.514,trim)
    for i in [-1,0,1]:f.put(door('dark',1.788,3.355),i*2.046,1.147,1.294)
    for i in [-1.5,-.5,.5,1.5]:
        f.box(i*2.121,1.353,3.133,.346,.479,3.801,trim)
        f.box(i*2.121,1.348,4.958,.539,.627,.243,trim)
    for s in (-1,1):
        f.put(arch(.822,1.73,.164,'brick'),s*5.395,.889,6.179)
        f.box(s*5.416,1.05,3.106,.709,.114,.752,'#504031')
        f.box(s*5.416,1.14,3.113,.436,.043,.448,'#998a6e')
        cap(-12.98,y+s*4.958,.007,1.787,1.139,1.57,.044,trim)
    run(-11.272,y,.004,8.981,8,.161,.357,pi/2)
    block(-14.514,-14.118,y-4.555,y+4.566,.006,1.293,trim)
    for j in range(18):
        a=.193*cos(j*2.173)
        p=141.191+j*1.208
        if j%4==2:parked(-14.021,p,a,.004,j%3==0,-.077)
        elif j%6:bike(-14.027,p,a,.004)
    finish('Second Teaching Building · south return and arched entrance')

def west_stairs():
    red=fired('#9f5239')
    trim=granite('#c7beb2')
    frame=mat('#302f2e',.396,.394,.274)
    glass=glazing('#405161',.211,.39,.082,.016)
    f=Front(-18.397,251.525,pi/2)
    z=7.829;rise=4.026;half=9.857;depth=26.871
    f.box(0,-depth/2-.493,z/2,half*2,depth-.943,z,red)
    f.box(0,-.318,z*.5,2*half,.648,z,'#352d28')
    for s in (-1,1):
        f.box(s*7.11,.476,z*.5,5.324,1.497,z,red)
        f.box(s*7.11,.488,.287,5.323,1.58,.544,trim)
        t=f.xyz(s*half,1.525,z);u=f.xyz(s*half,-depth,z)
        v=f.xyz(0,-depth,z+rise);w=f.xyz(0,1.525,z+rise)
        quad(t,u,v,w,mat('#6a5d53',.78,.0,.68))
        for off,h,d,m in ((-.193,.283,.73,trim),(.086,.176,.85,trim),(.234,.148,.82,trim)):
            beam(f.xyz(s*half,1.532,z+off),f.xyz(0,1.532,z+rise+off),d,h,m)
        for i in range(7):f.put(ivy('red' if i%3 else 'gold',i%4),
                s*(4.966+.731*i),1.317,9.496-.293*i)
        for i in range(5):f.put(ivy('red',i%4),s*(5.367+.746*i),1.301,6.672-.471*cos(i))
        for i in range(6):
            f.box(s*(4.7+.838*i),1.26,4.504-.161*i,.171,.274,6.201,red)
    face([f.xyz(u,.03,h)for u,h in ((-half,z),(half,z),(0,z+rise))],red)
    face([f.xyz(u,-depth,h)for u,h in ((-half,z),(half,z),(0,z+rise))],red)
    for i in range(-4,5):
        h=z+rise-abs(i)*.408-.37
        f.box(i,.187,(h+.691)/2,.983,.083,h-.691,glass)
        f.box(i+.5,.232,(h+.691)/2,.059,.136,h-.691,frame)
    for j in range(8):
        h=.756+j*1.155
        f.box(0,.262,h,8.983,.138,.059,frame)
    f.put(arch(3.575,6.68,.345,'west'),0,.357,.718)
    f.put(door('dark',2.073,2.605),0,.594,.714)
    for i in range(-2,3):f.box(i*.812,.537,5.289,.062,.084,8.325,frame)
    for i in range(8):f.box(0,.524,1.43+i*1.125,3.481,.072,.064,frame)
    for i in range(4):
        width=13.15-i*.76
        f.box(0,2.319-.193*i,.092+i*.177,width,2.72-i*.387,.195,trim)
    block(-18.7,-14.65,244.52,258.93,.009,.034,ground('road'))
    finish('West lecture hall · glazed gable with brick arch and vines')

def xuetang():
    # The long grey wing turns into the east walk on a forty-five-degree bevel.
    stone=fired('#716d65');base=sett('#92887c',.896,.423,.5,'xy',.007,.148)
    trim=limestone();grey=granite('#c3b7a5')
    roof='#954731'
    a,b=59.964,128.713
    cut=7.023
    outline=[(a+cut,b),(164.221,b),(164.221,140.028),(71.437,140.028),
             (71.437,168.097),(a,168.097),(a,b+cut)]
    slab(outline,-.088,11.423,stone)
    slab([(x+(-.059 if x<65 else .062),y+(-.058 if y<139 else .059))
          for x,y in outline],.011,1.212,base)
    hips(65.691,153.07,11.771,30.562,11.399,2.16,roof,.603,True)
    hips(116.817,134.335,94.642,11.365,11.454,2.203,roof,.604,True)
    hips(65.702,162.627,11.948,10.878,11.661,4.048,roof,.534,True)
    for i,(f,L,n) in enumerate(((Front(a,151.922,-pi/2),32.372,12),
                                 (Front(115.594,b),97.258,32),
                                 (Front(71.437,154.055,pi/2),28.083,10),
                                 (Front(117.829,140.028,pi),92.79,29))):
        for z,h,d,m in [(1.213,.16,.322,trim),(5.428,.096,.149,grey),(10.547,.138,.192,trim),
                      (10.741,.13,.243,trim),(10.94,.185,.34,grey),(11.136,.226,.622,trim),(11.354,.16,.811,trim)]:
            f.box(0,.269*d,z,L+.113,d,h,m)
        # The face of the long stone skirt is just proud of the wall.
        f.box(0,.087,.64,L,.199,1.18,base)
        for j in range(n):
            x=L*((j+.5)/n-.5)
            for k in range(2):f.put(sash('scholar',1.492,2.964,3,(j+2*k)%5),x,.064,1.986+k*4.359)
            if j%4==0:
                for z in (2.488,4.943,7.261,9.532):f.box(x-1.147,.133,z,.123,.286,.033,'#584938')
                f.rod((x-1.147,.147,.107),(x-1.147,.147,10.946),.052,'#65574b')
        if i<2:
            for x in [-L*.5+.64,L*.5-.64]:
                for k in range(20):f.box(x,.061,1.525+k*.46,1.297,.139,.421,stone)
                f.box(x,.118,10.035,1.32,.306,.426,trim)
    f=Front(a+cut/2,b+cut/2,-pi/4)
    for j in range(20):f.box(0,.056,1.436+.46*j,9.924,.138,.422,stone)
    f.box(0,.196,5.76,5.535,.246,9.622,trim)
    f.put(door('side',2.165,3.318),0,.301,.293)
    f.box(0,.416,.144,2.993,1.072,.318,grey)
    f.box(0,.791,.095,3.132,1.467,.201,grey)
    for k in range(21):
        t=(k-10)/10.
        z=3.309+.566*sqrt(max(0.,1.-t*t))
        f.box(t*.987,.597,(z+3.297)*.5,.105,.023,z-3.296,'#1c1714')
    for i in range(21):
        ang=pi*i/20
        f.rod((0,.633,3.314),(.99*cos(ang),.633,3.314+.554*sin(ang)),.016,'#483a31',6)
    for s in (-1,1):
        for j in range(18):
            f.box(s*(3.498+.027*sin(j*.78)),.269,1.721+j*.481,1.293,.423,.438,stone)
    f.box(0,.438,3.596,2.552,.292,.212,grey)
    for i in range(14):
        q=pi*i/14;r=pi*(i+1)/14
        beam(f.xyz(1.193*cos(q),.438,3.448+.344*sin(q)),
             f.xyz(1.193*cos(r),.438,3.448+.344*sin(r)),.281,.132,trim)
    for s in (-1,1):
        f.box(s*2.047,.366,2.169,.868,.147,1.846,'#2f2b27')
        f.box(s*2.048,.409,1.172,1.018,.243,.186,trim)
        f.rod((s*2.061,.485,3.212),(s*2.061,.485,3.783),.093,'#4a3728')
        f.put(sash('scholar',1.394,2.169,2,1),s*.916,.367,6.181)
        for k in range(19):
            t=(k-9.)/9
            u=s*.916+t*.684
            z=8.306+.232*sqrt(max(0.,1.-t*t))
            f.box(u,.629,(z+8.201)*.5,.082,.041,z-8.201,'#322e2c')
            f.box(u,.639,z+.213,.082,.131,.419,trim)
        f.box(s*.916,.668,8.199,1.396,.069,.056,'#443129')
        x,y,_=f.xyz(s*2.048,.685,5.02)
        lathe(x,y,[(4.971,.347),(5.116,.343),(5.191,.271),(8.971,.214),(9.083,.27),(9.16,.323)],trim,20)
        f.box(s*2.048,.667,9.191,.692,.62,.171,trim)
        f.box(s*3.557,.192,5.923,.303,.267,9.2,grey)
        f.box(s*4.665,.218,6.001,.273,.313,8.617,grey)
        for j in range(3):f.box(s*(3.197+j*.351),.386,10.353,.197,.526,1.194,trim)
    for j in range(14):
        x,y,_=f.xyz((j-6.5)*.269,.821,5.2)
        lathe(x,y,[(5.169,.088),(5.317,.064),(5.412,.112),(5.522,.081),(5.648,.068),(5.804,.123)],trim,9)
    for z,h,w,d in [(4.706,.177,5.705,.703),(4.927,.237,5.716,.864),(5.158,.134,4.157,.896),
                    (5.842,.147,4.22,.936),(9.426,.192,5.676,.553),(10.301,.201,5.824,.69),
                    (10.712,.222,10.25,.677),(10.961,.243,10.416,.915),(11.226,.234,10.677,1.136),
                    (11.691,.892,9.219,.48)]:
        f.box(0,d*.42,z,w,d,h,trim)
    f.box(0,.442,9.859,5.416,.392,.82,grey)
    for i,c in enumerate('堂學華清'):
        sign(c,f.xyz((i-1.5)*1.128,.661,9.84),1.546,'#262322',f.az,.026)
    for s in (-1,1):f.box(3.711*s,.171,12.123,1.554,.562,.592,trim)
    # Flat, clipped crown. A square roof aligned to the main wings
    # would oversail the diagonal entrance and conceal the stone attic.
    f.box(0,-3.77,11.605,9.287,7.339,.892,trim)
    f.box(0,.345,11.998,9.402,.679,.172,trim)
    f.box(0,.237,11.337,10.431,1.672,.211,trim)
    for j in range(21):f.box(.393*(j-10),.735,10.999,.171,.556,.191,grey)
    c=mat(roof,.695,0,.382)
    tile=mat('#a85940',.639,0,.29)
    for j in range(4):
        a=j*pi/2
        def pt(w,t):
            dz=12.021+2.633*t
            size=4.018-1.719*t
            return f.xyz(size*(w*cos(a)+sin(a)),size*(cos(a)-w*sin(a))-4.413,dz)
        quad(pt(-1.,0.),pt(1.,0.),pt(1.,1.),pt(-1.,1.),c)
        for k in range(43):cyl(pt(k/21-1.,0.),pt(k/21-1.,1.),.054,tile,6)
        for k in range(19):cyl(pt(-1.,k/18.),pt(1.,k/18.),.019,tile,6)
    f.box(0,-4.413,14.69,4.811,4.811,.127,'#673523')
    f.box(0,-4.413,14.832,4.707,4.707,.157,roof)
    f.box(0,-4.413,14.927,4.885,4.885,.063,'#543428')
    for k in range(21):
        a=pi*k/20
        f.rod((0,-.504,12.539),(.455*cos(a),-.504,12.539+.446*sin(a)),.043,'#4f342b',6)
        if k<20:
            a1=a+pi/20
            f.rod((.547*cos(a),-.504,12.539+.538*sin(a)),
                  (.547*cos(a1),-.504,12.539+.538*sin(a1)),.112,grey,8)
    f.rod((0,-4.413,14.927),(0,-4.413,21.217),.043,'#4b473b',12)
    ball(f.xyz(0,-4.413,21.24),(.084,.084,.086),'#8a745b')
    # One level line of fieldstone continues past the south-facing windows.
    block(58.482,69.145,127.176,136.444,-.158,.091,paved('#9b9488','#b2a089',.714,.407,.004,.5))
    for i in range(12):
        x=68.88+7.81*i
        tree(x,124.116+sin(i*1.814),12.519+2.11*cos(i*1.412),
             'pine' if i%5==0 else 'locust',.011)
    for j in range(15):
        if j%4:bike(59.027,142.173+j*1.347,.135*cos(j),.003)
    finish('Tsinghua Xuetang · bevelled corner and red hipped roofs')

def east_court():
    red=fired('#a16047')
    grey=fired('#756d5e')
    # Ancillary low gable between the grey brick wings and the red building.
    facades(87.807,176.357,29.167,10.187,5.222,grey,'#9b4930',2.558,1,skip=[3],tiles=True)
    f=Front(73.221,176.357,-pi/2)
    for s in (-1,1):f.put(sash('scholar',1.532,3.064,3,2),s*2.781,.042,.788)
    f.put(door('dark',1.53,3.841),0,.028,.292)
    f.box(0,.232,3.043,1.671,.076,.582,'#ddd1bf')
    label('部方同',f.xyz(0,.284,3.034),.354,'#352f2a',f.az,.019)
    run(72.49,176.357,.006,2.231,2,.145,.383,-pi/2)
    face([f.xyz(x,.017,z)for x,z in ((-5.122,5.19),(5.122,5.19),(0,8.142))],grey)
    for s in (-1,1):
        a=f.xyz(s*5.513,.42,5.371);b=f.xyz(0,.42,8.251)
        beam(a,b,.651,.207,'#6b5142')
        quad(a,b,f.xyz(0,-5.873,8.251),f.xyz(s*5.513,-5.873,5.371),'#974f35')
    facades(120.717,177.068,34.82,15.296,11.081,grey,'#92442c',3.615,2)
    # Brick academic building facing the court beyond Ton Fang Hall.
    _,_,_,w=facades(92.148,195.147,46.73,12.564,12.221,red,'#735d50',3.74,3)
    block(59.399,68.778,168.304,234.588,-.128,.144,grass())
    for x in [60.052,67.649]:
        for j in range(8):
            y=171.19+8.139*j
            if j in (2,5):continue
            tree(x,y,10.994+3.379*cos(3.513*j),'pine' if j%2 else 'cypress',.142)
    block(59.407,76.633,172.651,175.989,-.133,.197,ground('road'))
    block(59.841,94.014,202.88,224.973,-.195,.152,grass())
    for j in range(3):
        clipped((59.932,180.119+19.876*j),(59.932,195.193+19.876*j),.14,.794,.844)
    # Long projecting wing and east-west return of the Hydraulic Engineering building.
    roof='#75645a'
    _,_,_,f=facades(74.675,273.571,20.419,57.175,13.92,red,roof,4.73,3,skip=[3],tiles=True)
    for i in range(-6,7):
        u=4.176*i
        if i==0:continue
        for j in range(3):
            f.put(sash('stone',2.358,2.383,3,(i+j)%5),u,.036,1.884+j*4.101)
        f.box(u+1.827,.158,6.948,.728,.553,13.522,red)
    f.put(arch(3.475,5.261,.309,'brick'),0,.043,1.331)
    f.put(door('dark',2.844,3.432),0,.348,1.338)
    f.put(sash('stone',3.207,2.602,4,1),0,.094,10.008)
    run(60.566,273.57,.008,10.661,8,.166,.387,-pi/2)
    block(63.579,64.577,268.253,278.919,.033,1.337,granite('#b4a797'))
    block(59.475,62.76,267.316,279.865,-.066,.005,ground('road'))
    facades(117.886,292.991,66.297,18.512,13.91,red,roof,4.742,3)
    facades(160.006,274.571,19.657,56.425,13.952,red,roof,4.696,3)
    for x in (63.16,90.784):
        for j in range(5):
            y=245.343+j*8.448
            if x<75 and y>267:continue
            tree(x,y,15.242-1.98*sin(j),'pine' if j%3==0 else 'locust',-.055)
    for x in (73.492,86.042,99.953):
        for y in (209.291,222.374,231.638):
            tree(x,y,10.182+sin(x-y)*3.251,'plane' if y<230 else 'gold',-.059)
    finish('East court · Ton Fang Hall and Hydraulic Engineering west wing')

def far_edge():
    # Beyond the stream: the splayed old reading room entrance and the
    # south elevation of Yifu Library are visible in gaps between trees.
    from distance import wing
    red=fired('#9e6349')
    roof='#75604f'
    block(-234.,267.,326.,538.,-1.191,-.065,grass())
    block(-214.,179.,327.03,332.35,-.133,.012,asphalt())
    block(-218.,229.,345.514,351.887,-.132,.012,asphalt())
    block(-218.,203.,333.273,344.821,-.134,-.029,glass('#374535',.195))
    for a in (-19.483,53.011):
        block(a-4.644,a+4.642,331.249,348.201,-.226,.093,ground('road'))
        for s in (-1,1):
            wall((a+s*4.498,331.384),(a+s*4.498,348.208),.616,.302)
    facades(-43.348,408.131,54.549,18.324,16.328,red,roof,5.952,3,spacing=3.38)
    for a in (-65.922,-23.931):
        wing((a,414.111),(a,464.218),12.56,5,red)
    wing((-66.81,458.994),(-22.472,458.994),13.885,5,red)
    facades(50.481,426.704,54.728,14.621,12.892,red,roof,4.526,2,spacing=3.584)
    facades(102.172,382.79,14.567,65.928,12.943,red,roof,4.631,2,spacing=3.73)
    facades(109.551,376.894,29.612,15.726,12.793,red,roof,4.59,2,spacing=3.462)
    wing((129.665,375.612),(129.665,417.24),13.227,4,red)
    f=Front(89.91,413.61,-pi/4)
    f.box(0,-7.245,7.371,18.815,15.231,14.826,red)
    for j in range(-2,3):
        f.put(arch(2.438,7.437,.235,'light'),3.431*j,.49,1.917)
    for u in (-9.424,9.424):
        beam(f.xyz(u,.7,14.779),f.xyz(0,.7,18.781),.487,.264,'#94816d')
        quad(f.xyz(u,.58,14.779),f.xyz(0,.58,18.781),f.xyz(0,-14.859,18.781),f.xyz(u,-14.859,14.779),roof)
    face([f.xyz(u,.233,z) for u,z in ((-9.421,14.779),(9.421,14.779),(0,18.781))],red)
    wing((-15.602,468.565),(64.495,468.565),14.742,4,red)
    wing((52.156,434.635),(52.156,464.664),13.547,4,red)
    wing((-72.816,495.009),(14.631,495.009),15.677,5,'#b19a84')
    # A broken line of willows at the bends in the stream. These remain
    # behind the side buildings, not across the sightline to the portico.
    rng=random.Random(10857);U=rng.uniform
    for j in range(27):
        x=-96+j*8.619
        if min(abs(x-a) for a in (-19.483,53.011))<5.86:continue
        for y in (332.229,345.078):
            tree(x+U(-1.11,1.081),y,U(10.811,17.245),'willow' if j%3 else 'locust',-.011)
    for j in range(51):
        x=U(-86.,86.);y=U(353,393.)
        if -27<x<-12 or 43<x<57:continue
        tree(x,y,U(9.51,19.142),rng.choice(['pine','pine','plane','locust','gold','green']),-.057)
    # On the western edge are wooded slopes and the walls of the Gongzi Ting precinct.
    for j in range(48):
        x=U(-68,-22);y=U(266.38,325.181)
        tree(x,y,U(8.161,17.698),rng.choice(['locust','pine','gold','cypress','green']),-.059)
    for y in [178.87,199.86,237.24]:
        block(-159.084,-66.47,y,y+9.026,-.078,4.307,brick('#766559'))
        hips(-112.775,y+4.513,92.614,9.026,4.552,2.576,'#5f5954',1.076)
    for i in range(15):
        x=-47.179-U(0,9.131);y=115.92+8.742*i
        tree(x,y,U(11.01,16.838),'pine' if i%3 else 'locust',-.064)
    # At eye level the roads frame slivers of the west track, the
    # gymnasium beyond it, and the old student halls north of the track.
    # North-facing gaps between the building groups pick up the student
    # blocks beyond the library, and the foreground tree line along the track.
    for x0,x1,y,depth,storeys in [
        (-268.,-208.,605.,15.,3),(-74.,-13.,580.,14.,4),
        (-173.,-108.,647.,32.,4),(-232.,-158.,728.,15.,5),(-158.,-123.,728.,14.,5),
        (-122.,-49.,728.5,16.,5),(14.,129.,641.,21.,5),(14.,127.,701.,14.,5),
        (206.,285.,654.,17.,6),(193.,276.,719.,16.,6)]:
        wing((x0,y),(x1,y),depth,storeys,'#998470')
    for x,y0,y1 in [(-233.,675.,715.),(-47.,675.,718.),(-312.,567.,627.)]:
        wing((x,y0),(x,y1),13.,4,'#9b8776')
    for y in (362.41,396.28,501.63):
        for i in range(10):
            x=-186.72+9.232*i
            if y>370 and -192<x<-101:continue
            tree(x,y+U(-1.2,1.75),U(11.81,16.93),'pine' if i%2 else 'green',.031)
    wing((-234.,358.),(-232.,391.),26.,4,'#8a6655')
    wing((-223.,430.),(-223.,491.),34.,3,'#8c604e')
    wing((-264.,431.),(-227.,431.),12.,3,'#956557')
    wing((-262.,572.),(-208.,572.),14.,4,'#8c5a47')
    wing((-183.,575.),(-97.,575.),14.,4,'#8a5745')
    wing((15.,572.),(61.,572.),15.,5,'#a38d7c')
    wing((82.,572.),(128.,572.),15.,5,'#ad9984')
    wing((181.,371.),(181.,419.),22.,4,'#9b7661')
    wing((201.,380.),(201.,418.),14.,3,'#956652')
    block(-192.,-101.,383.,547.,-.188,.064,grass())
    for y in (369.,552.):
        for j in range(14):
            x=-208.+8.84*j
            tree(x+U(-1.1,1.1),y+U(-2.1,2.1),U(12.8,18.8),'locust' if j%3 else 'pine',-.01)
    for x in (-95.,-198.,154.):
        for j in range(17):
            y=368.+10.361*j
            tree(x+U(-1.84,1.51),y+U(-1.37,1.45),U(11.3,17.4),'plane' if j%3 else 'pine',.0)
    for x in [-113.,-101.,-82.,-67.,-51.,-38.,-24.,-14.,-4.,8.,21.,32.,44.,58.,67.,85.,96.]:
        y=357.+U(-1.7,2.3)
        for j in range(4):
            bush(x+2.641*j,y+U(-1.,1.),U(3.2,5.718),U(1.07,2.21),-.009)
    finish('North stream and library buildings · distant elevations')

def side_streets():
    # Low pavilions west of the gate, the old engineering court to its east.
    for y in (-.277,22.1):
        block(-99.48,-63.168,y-5.148,y+5.148,-.121,4.246,brick('#817062'))
        hips(-81.327,y,36.31,10.3,4.51,2.489,'#70665c')
        f=Front(-63.168,y,pi/2)
        for j in range(-1,2):f.put(sash('dark',1.77,2.074,2,j%3),j*3.213,.025,1.254)
    for y in (15.891,37.481):block(-91.883,-39.677,y-2.534,y+2.518,-.128,.015,ground('road'))
    facades(82.414,13.84,82.127,19.417,11.48,brick('#a16b53'),'#756358',4.19,3)
    facades(73.613,47.23,63.484,15.875,9.69,brick('#9f704e'),'#795b4d',3.143,2)
    # Across the bridge are the low residential courts and the more distant
    # slab blocks visible above the tree line looking south from the steps.
    from distance import wing
    block(-196.,185.,-320.,-85.,-.371,.052,grass())
    wing((-85.,-111.),(-15.,-111.),14.,3,'#a88a73')
    wing((19.,-107.),(86.,-107.),14.,3,'#a4876d')
    for y in [-155.,-195.,-235.,-278.]:
        for x in (-123.,-53.,19.,86.):
            wing((x,y),(x+54.,y),13.5,5,'#ad9e90')
    for i in range(3):
        wing((-20.+i*54.,-248.),(3.+i*54.,-248.),17.,10,'#b5a799')
    for i in range(7):
        tree(-129.156+i*12.478,102.453,15.38+sin(i)*1.936,'plane',-.032)
        tree(-126.398+i*12.478,124.787,14.61+cos(i)*2.235,'locust',-.032)
    for s in [-1,1]:
        wing((s*180.,77.),(s*180.,151.),11.6,3,'#847460')
        wing((s*154.,-33.),(s*154.,16.),12.4,3,'#a0896d')
    for i in range(6):
        x=-42.447-i*9.771
        tree(x,11.134,13.32+2.262*cos(i),'plane' if i%3 else 'pine',.019)
    for s in (-1,1):
        for i in range(9):
            x=s*(24.67+6.796*i)
            tree(x,-58.64-11.91*sin(i*.647),14.459+2.125*sin(i*3.686),'locust' if i%3 else 'pine',.16)
    finish('Old Gate · side streets and engineering court')

def perimeter():
    second()
    science()
    west_stairs()
    xuetang()
    east_court()
    far_edge()
    side_streets()
    southeast()

def marker_stone(x,y):
    # The 1954 alumni drawing is dimensioned 3 by 1.8 by .6 metres.
    # The top falls from left to right and a smaller shoulder rises again.
    bed=granite('#877665',.61)
    face_mat=granite('#b5a692',.663)
    rough=granite('#887869',.787)
    block(x-1.31,x+1.31,y-.332,y+.331,.019,.139,bed)
    path=[(-1.029,.133),(1.055,.133),(1.131,.272),(1.293,.355),(1.356,.472),
          (1.342,.614),(1.498,.692),(1.445,.809),(1.464,.913),(1.311,1.017),
          (1.04,1.195),(.947,1.36),(.736,1.49),(.509,1.472),(.327,1.424),
          (.115,1.489),(-.089,1.561),(-.315,1.717),(-.474,1.791),(-.608,1.822),
          (-.891,1.704),(-1.109,1.529),(-1.274,1.33),(-1.316,1.198),(-1.433,1.098),
          (-1.461,.923),(-1.498,.849),(-1.408,.622),(-1.255,.561),(-1.172,.474)]
    rnd=random.Random(1954);U=rnd.uniform
    n=len(path)
    verts=[]
    for i,(t,d) in enumerate([(.927,-.294),(1.,-.182),(.992,.193),(.917,.318)]):
        for u,z in path:
            v=U(-.026,.026) if i else 0.
            verts.append((x+u*t+v,y+d+(v if i else 0.),.907+(z-.907)*t))
    mesh(verts,[tuple(range(n)),tuple(range(n*4-1,n*3-1,-1))],face_mat)
    mesh(verts,[(n*k+j,n*(k+1)+j,n*(k+1)+(j+1)%n,n*k+(j+1)%n)
                for k in range(3)for j in range(n)],rough)
    for i in range(31):
        u,z=path[i%n]
        if z<.3:continue
        ball((x+u*.993,y+U(-.174,.136),.91+(z-.91)*.983),
             (U(.034,.105),U(.059,.129),U(.03,.076)),rough,7)
    for j,line in enumerate(['自强不息','厚德载物']):
        for i,letter in enumerate(line):
            sign(letter,(x+(i-1.5)*.312-.211+j*.146,y-.302,1.071-j*.32),.699,'#352d28',0,.009)
    for j,line in enumerate(['一九五四届毕业五十周年立石','二零零四年四月']):
        sign(line,(x+.386,y-.299,.527-j*.081),.164,'#6b5b49',0,.007)

def southeast():
    # The small engineering court lies across the road southeast of the
    # lawn. The motto stone faces south across a footpath here.
    wallcoat=fired('#976e52')
    facades(117.27,75.94,50.6,21.085,11.3,wallcoat,'#6e6051',3.73,2,spacing=3.177)
    front,_,north,_=facades(74.641,70.784,21.7,20.812,14.16,fired('#937e69'),'#6a635b',3.193,3,skip=[2])
    for t in range(-3,4):
        for j in range(3):
            if t==0 and j==0:continue
            north.put(sash('stone',1.76,2.813,3,(t+j)%5),t*3.053,.02,1.628+j*4.24)
    north.put(door('dark',2.034,3.6),0,.027,.83)
    north.box(0,.163,4.772,3.619,.433,.55,granite('#b5987d'))
    for u in (-1.392,1.392):
        north.box(u,.133,2.894,.447,.276,4.204,granite('#a9886b'))
    run(74.641,83.256,.02,4.412,5,.162,.367,pi)
    block(61.17,142.808,81.188,92.675,-.231,.019,ground('road'))
    block(84.98,91.974,57.424,86.889,-.128,.017,ground('road'))
    block(53.863,84.19,92.617,119.19,-.077,.113,grass())
    block(84.008,149.07,92.688,119.243,-.14,.115,grass())
    block(59.081,63.7,79.443,127.569,-.08,.122,ground('road'))
    # A diagonal path runs past the marker, then bends towards the Xuetang.
    m=paved('#a4927e','#b1a48e',.718,.516,.009,.5)
    path=[(81.911,92.413),(81.753,97.481),(82.294,101.751),(84.665,106.11),
          (86.942,110.518),(89.83,113.524),(94.951,116.482),(98.416,119.631)]
    for (a,b),(c,d) in zip(path,path[1:]):lintel((a,b),(c,d),.002,.127,1.951,m)
    marker_stone(78.376,93.351)
    for j in range(2):
        for i in range(11):
            if i in (3,8):continue
            bike(82.57+i*.824,82.733+j*7.326,pi/2+sin(i*37.47+j)*.168,.021)
    for j in range(7):
        tree(65.298+j*6.011,101.662+sin(j*4.71)*4.342,13.622+2.153*sin(j*2.811),
             'plane' if j in (2,3,6) else 'pine',.115)
    # A marker in a stone frame stands near either southern corner.
    # No title has been inferred from the small, partly obscured inscriptions.
    for s in (-1,1):
        x=A+s*25.426
        y=121.21
        stone=granite('#b1a18e',.632)
        cap(x,y,.022,2.334,.789,.211,.017,stone)
        cap(x,y,.201,2.19,.589,.206,.022,stone)
        cap(x,y,.381,2.047,.406,1.341,.012,stone)
        box((x,y-.211,1.086),(1.624,.021,.961),granite('#c8b99d'))
        for j in range(5):
            n=(12,5,7,16,10)[j]
            for k in range(n):
                w=.09 if j in (1,2) else .054
                box((x+(k-(n-1)*.5)*w*1.29,y-.225,1.391-j*.152),
                    (w*.73,.006,w*.827),'#9b8055')
        for u in (-.853,.853):box((x+u,y-.224,1.091),(.041,.049,1.089),stone)
        for z in (.56,1.625):box((x,y-.225,z),(1.742,.046,.048),stone)
    finish('Southeast walk · 1954 commemorative stone and engineering court')
