"""Neighbourhood façades around the gate and the Great Lawn.

All windows are in wall coordinates.  X runs along the façade seen from
outdoors, and the positive offset points out from it.
"""
from studio import *
from grove import prototype
from heritage_detail import cap,lathe,carving,arc,relief
from heritage_site import run,wall,paved,lamp,line
from surfaces import sett,glazing,granite,ground
from qingju import parked

class Front:
    def __init__(self,x,y,az=0):
        self.x,self.y=x,y
        self.az=az
        self.c,self.s=cos(az),sin(az)
    def xyz(self,x,d,z):
        return (self.x+x*self.c+d*self.s,self.y+x*self.s-d*self.c,z)
    def box(self,x,d,z,w,b,h,m):
        box(self.xyz(x,d,z),(w,b,h),m,self.az)
    def put(self,me,x,d,z,s=(1,1,1)):
        place(me,self.xyz(x,d,z),self.az,s)
    def rod(self,a,b,r,m,n=9):
        cyl(self.xyz(*a),self.xyz(*b),r,m,n)
    def text(self,text,x,d,z,h,m):
        return sign(text,self.xyz(x,d,z),h,m,self.az,.004)

@prototype
def sash(kind,w,h,cols,variant):
    frame=mat({'first':'#3b3634','scholar':'#4b3329','west':'#544034',
               'stone':'#433932','dark':'#332b28','white':'#d3c4ac'}.get(kind,'#4d4440'),.41,.29,.48)
    trim=granite('#c9bca9' if kind in ['first','white','scholar'] else '#988a7c')
    a=Front(0,0)
    light=('#655c51','#222322','#372e28','#2a2924','#1e2221')[variant%5]
    a.box(0,.019,h/2,w,.052,h,light)
    if not variant%3:
        a.box(.13*w,.052,h*.76,.68*w,.031,.42*h,'#b3a894')
        for j in range(5):a.box(w*(.37-j*.128),.076,h*.77,.044,.028,.39*h,'#8f8274')
    a.box(0,.109,h/2,w,.019,h,glazing('#475665',.127,.30,.124,.021))
    a.box(0,.153 if kind=='first' else .122,-.059,w+.104,.347,.129,trim)
    for j in range(cols+1):
        u=w*(j/cols-.5)
        a.box(u,.142,h/2,.053 if j in (0,cols) else .044,.093,h+.023,frame)
    for v in ([.0,.57,.87,1.] if kind in ['stone','scholar','west'] else [.0,.74,1.]):
        a.box(0,.157,h*v,w,.093,.062,frame)
    if kind=='scholar':
        a.box(0,.108,h+.073,w+.33,.316,.15,trim)
        for k in range(3):a.box(0,.157+.014*k,h+.135+k*.036,w+.58+k*.12,.27,.044,trim)
    if kind in ('west','stone'):
        for k in range(6):
            a.box(w*((k+.5)/6-.5),.091,h+.104,w/6-.018,.206,.22,brick('#92503f',.14,.08))
    if kind=='first':
        a.box(0,.098,h+.04,w+.14,.27,.066,granite('#c5b69e'))
        for s in (-1,1):a.box(s*(w*.5+.041),.041,h/2,.064,.13,h,trim)

@prototype
def door(kind,w,h):
    f=Front(0,0)
    metal=mat('#3a302e',.39,.33,.46);steel=mat('#b4afa3',.27,.78,.17)
    f.box(0,.025,h/2,w,.062,h,'#1f1e1c')
    f.box(0,.115,h/2,w,.036,h,glazing('#4c6062',.207,.31,.11,.017))
    for i in range(2):
        s=2*i-1
        for u in (0.,.465,.5):f.box(u*w*s,.168,h/2,.063,.087,h,metal)
        f.box(.24*w*s,.181,.173,.45*w,.07,.31,metal)
        f.box(.24*w*s,.161,.627,.45*w,.052,.105,'#675b50')
        for z in (.78,1.44):f.rod((s*.101,.186,z),(s*.101,.248,z),.017,steel)
        f.rod((s*.101,.248,.72),(s*.101,.248,1.5),.019,steel)
    for v in (.023,.73,.90,.988):
        f.box(0,.178,v*h,w,.092,.079,metal)
    if kind=='side':
        f.box(0,.196,.72*h,w+.272,.269,.123,metal)
    f.box(0,.115,h+.06,w+.174,.29,.148,granite('#b5aca0'))

def hips(x,y,w,d,eave,rise,colour,over=.64,tiles=False):
    """Simple hipped roof with a ridge along the long side."""
    roof=mat(colour,.68,.028,.64)
    lip=mat('#58473b',.61,.12,.34)
    z=eave
    az=0 if w>d else pi/2
    f=Front(x,y,az)
    a=max(w,d)*.5+over
    b=min(w,d)*.5+over
    h=z+rise
    ridge=a-b
    box((x,y,z-.08),(w+2*over,d+2*over,.16),roof)
    box((x,y,z-.20),(w+1.19*over,d+1.19*over,.112),lip)
    box((x,y,z-.31),(w+.68*over,d+.68*over,.129),roof)
    for s in (-1,1):
        p,q=f.xyz(-a,s*b,z),f.xyz(a,s*b,z)
        u,v=f.xyz(-ridge,0,h),f.xyz(ridge,0,h)
        quad(p,q,v,u,roof)
        face([f.xyz(s*a,-b,z),f.xyz(s*a,b,z),f.xyz(s*ridge,0,h)],roof)
        for k in (-1,1):cyl(f.xyz(k*a,s*b,z),f.xyz(k*ridge,0,h),.117,lip,10)
        f.box(0,s*b,z-.015,2*a,.137,.156,lip)
        f.box(s*a,0,z-.015,.14,2*b,.16,lip)
        if tiles:
            n=round(2*a/.231)
            for j in range(n):
                t=((j+.5)/n-.5)*2*a
                dtop=max(0,abs(t)-ridge)
                f.rod((t,s*b,z),(t,s*dtop,h-dtop*rise/b),.041,roof,6)
            n=round(2*b/.23)
            for j in range(n):
                t=((j+.5)/n-.5)*2*b
                f.rod((s*a,t,z),(s*(ridge+abs(t)),t,h-abs(t)*rise/b),.042,roof,6)
    cyl(f.xyz(-ridge,0,h),f.xyz(ridge,0,h),.141,lip,12)

def hall_one():
    """A three-storey plaster façade above a jointed grey stone dado."""
    x,y=-22.46,51.94
    w,d=14.68,61.88
    plaster=granite('#cbb8a4',.198)
    skirt=sett('#969597',.842,.442,.5,'xy',.0098,.116)
    x0=x+w*.5
    faces=[Front(x0,y,pi/2), Front(x-w*.5,y,-pi/2),Front(x,y-d*.5),Front(x,y+d*.5,pi)]
    box((x,y,6.23),(w,d,12.71),plaster)
    # Fill the wall BETWEEN adjacent openings. The VR view of the eastern
    # entrance shows plane reveals in the full-depth plaster, with a thin
    # projecting belt at each floor and a continuous jointed stone base.
    for z,k,t,m in [(1.548,.758,.087,granite('#999697')),
                    (4.238,.764,.071,granite('#ae9d89')),(8.115,.736,.074,plaster),
                    (11.901,.758,.132,plaster),(12.14,.827,.209,plaster)]:
        if z>1.55:box((x,y,z),(w+k,d+k,t),m)
    hips(x,y,w,d,12.71,3.53,'#69625c',.8,True)
    for k,f in enumerate(faces):
        n=21 if k<2 else 5
        edge=(d if k<2 else w)*.5+.309
        def fill(a,b,z0,z1,m=plaster,depth=.307):
            if b-a>.003:f.box((b+a)*.5,depth*.494,(z0+z1)*.5,b-a,depth*1.012,z1-z0,m)
        for j in range(3):
            z=[1.59,4.788,8.662][j]
            height=2.336 if j==0 else 2.279
            z1=[4.778,8.652,12.481][j]
            a=1.194 if j==0 else 1.59
            span=2.858 if k<2 else 2.688
            xs=[(i-(n-1)*.5)*span for i in range(n)]
            doors=(k<2 and j==0)
            left=-edge
            for i,u in enumerate(xs):
                if doors and abs(u)<3.51:continue
                f.put(sash('first',a,height,3 if j else 2,(i+3*j+k)%5),u,.017 if j==0 else .001,z)
                right=u-a*.5
                if doors and left<0<right:
                    fill(left,-2.343,z,z+height)
                    fill(-.575,.575,z,z+height)
                    fill(2.343,right,z,z+height)
                else:
                    fill(left,right,z,z+height)
                left=u+a*.5
            fill(left,edge,z,z+height)
            fill(-edge,edge,z+height,z1+.011)
        if k>=2:fill(-edge,edge,-.061,1.59,skirt,.343)
        else:
            for a,b in [(-edge,-2.342),(-.576,.576),(2.342,edge)]:
                fill(a,b,-.061,1.59,skirt,.343)
        if k>=2:fill(-edge,edge,12.481,12.591)
        else:fill(-edge,edge,12.481,12.587)
        for m in [-1,1]:
            u=m*(d*.5-1.18 if k<2 else w*.5-.51)
            f.rod((u,.413,.109),(u,.413,12.524),.067,'#756f65',10)
            for i in range(6):f.box(u,.387,.52+2.14*i,.163,.211,.042,'#7d756a')
        if k>=2:continue
        for m in (-1,1):
            f.put(door('first',1.783,3.31),m*1.477,.07,.542)
            f.box(m*3.09,.394,3.176,.106,.215,.352,'#514338')
            f.rod((m*3.09,.524,2.843),(m*3.09,.524,3.119),.087,'#d5c6ad')
            for z,r in [(2.868,.118),(3.129,.143),(3.163,.087)]:
                f.rod((m*3.09,.524,z),(m*3.09,.524,z+.033),r,'#393330',6)
            for d1 in (-1,1):
                f.rod((m*3.09+d1*.094,.538,2.859),(m*3.09+d1*.101,.538,3.173),.009,'#342b29')
            f.rod((m*1.472,1.337,3.972),(m*1.472,1.337,4.003),.111,'#a19182',20)
        f.box(0,.902,4.111,7.352,2.007,.228,plaster)
        f.box(0,.939,4.235,7.442,2.031,.05,granite('#927c6c'))
        f.box(-3.16,.348,2.312,.918,.23,.529,mat('#8b4e2a',.43,.19,.41))
        f.text('第一教室楼',-3.16,.471,2.364,.427,'#372016')
        f.text('First Teaching Building',-3.16,.469,2.209,.169,'#412617')
        f.box(-3.16,.467,2.274,.721,.009,.009,'#513224')
        for i in (-1,1):
            f.box(i*1.477,.324,1.564,1.627,.028,.092,'#431443')
            for j in (-1,1):
                f.box(i*1.477+j*.452,.339,1.561,.497,.009,.021,'#94809c')
            f.box(i*1.477-i*.316,.284,1.746,.166,.032,.219,'#ccc5b8')
        if k==0:
            f.box(2.852,.353,2.082,.421,.136,.65,'#7b7269')
            f.box(2.852,.43,2.073,.363,.02,.508,'#d4d5d1')
            f.box(2.852,.456,2.25,.341,.014,.08,'#344867')
            f.box(2.852,.354,2.537,.433,.142,.238,'#43392f')
            f.box(2.852,.459,2.071,.013,.016,.426,'#806963')
            f.box(2.852,.459,2.013,.363,.016,.012,'#756452')
            for i in range(4):
                for j in range(6):
                    f.box(2.759+.182*(i%2),.462,1.961-j*.019+.193*(i//2),.123-.013*(j%3),.011,.006,'#83776b')
            f.box(0,.568,1.394,.312,.039,.219,'#573d34')
            f.rod((0,.562,.535),(0,.562,1.368),.018,'#766449')
            f.rod((0,.562,.534),(0,.562,.583),.126,'#806343',18)
            for j in (-1,1):
                for i in range(4):f.box((i-1.5)*.061,.597,1.394+j*.034,.039,.008,.031,'#d2bfa9')
        else:
            block(x-w*.5-2.,x-w*.5,y-3.61,y+3.61,-.06,.544,granite('#a79888'))
            run(x-w*.5-3.36,y,0,7.22,3,.181,.454,-pi/2)
    # West annex visible from the path to the old student buildings.
    block(-33.1,-29.71,36,66.9,-.062,4.72,plaster)
    hips(-31.45,51.45,3.45,31.21,4.88,1.13,'#777167',.41)
    f=Front(-33.1,51.45,-pi/2)
    for i in range(10):f.put(sash('first',1.4,2.,3,i%3),(i-4.5)*2.86,.011,1.55)
    finish('First Teaching Building · paired door and stone skirt')

def lodges():
    """Single-storey buildings either side of the gate with splayed inner corners."""
    base=sett('#b9ac9b',.853,.387,.5,'xy',.007,.103)
    masonry=sett('#a99986',.743,.31,.5,'xy',.006,.093)
    band=granite('#756b61',.23)
    for side in (-1,1):
        a=15.46 if side<0 else 17.12
        b=13.32 if side<0 else 15.82
        end=43.62 if side<0 else 35.46
        s=side
        t=3.04
        outline=[(s*a,1.72),(s*(a+7.35),1.72),(s*(a+7.35),b-6.19),
                 (s*end,b-6.19),(s*end,b),(s*(a+t),b),(s*a,b-t)]
        if s<0:outline.reverse()
        slab(outline,-.138,1.73,base)
        slab(outline,1.72,4.62,masonry)
        hips(s*(a+3.675),(b+1.72)/2,7.35,b-1.72,4.91,1.69,'#656258',.64,True)
        hips(s*((end+a+3.25)/2),b-3.095,end-a-3.25,6.19,4.86,1.47,'#666256',.55,True)
        u,v=s*(a+t/2),b-t/2
        az=pi+side*pi/4
        f=Front(u,v,az)
        f.put(door('side',1.52,3.06),0,0,.94)
        f.box(0,.202,4.132,2.02,.487,.168,band)
        f.box(0,.583,.463,3.974,1.174,.95,base)
        p=f.xyz(0,3.135,0)
        run(*p,4.18,6,.157,.335,az)
        for i in (-1,1):
            f.box(i*1.928,.022,3.016,.307,.179,2.53,band)
        east=Front(s*a,(b-t+1.72)/2,-s*pi/2)
        north=Front(s*(a+t+end)/2,b,pi)
        for g,d in [(east,b-t-1.72),(north,end-a-t),(f,t*sqrt(2))]:
            for z,h,ext in [(1.74,.123,.109),(4.42,.122,.13),(4.539,.081,.223)]:
                if g==f and z<2:continue
                g.box(0,ext*.27,z,d,ext,h,band)
            if g==f:continue
            n=max(1,round(d/3.))
            for j in range(n):g.put(sash('dark',1.337,1.818,2,j%4),d*((j+.5)/n-.5),.005,2.015)
        # A separate stair and broad walk between the lodge and the teaching block.
        x=13.57 if s<0 else 14.07
        run(s*x,b+3.14,.003,5.15,4,.143,.332,-s*pi/2)
        block(s*(x+1.312),s*(end+4.2),b+.53,b+5.74,-.065,.575,granite('#968c7f'))
        for off in (.65,5.61):
            wall((s*21.02,b+off),(s*(end+4.),b+off),.77,.278)
        for i in range(6):
            left=s*(21.21+2.89*i)
            if abs(left)>end:break
            if s<0 and i<2:continue
            bike(left,b+4.693,pi/2,.58)
    finish('Gate lodges and east-west passage')
