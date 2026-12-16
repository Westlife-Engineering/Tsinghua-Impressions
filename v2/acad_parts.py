"""Metric building parts shared by the Third and Sixth."""
from studio import *

# Relative datums, in metres.
PAVE=.13
DECK=2.47
WEST=DECK+.56
COURT=-.62
B1=PAVE+2.4
B_X=138.
B_Y=-15.7
B_DOOR=148.35
B_STAIR=140.63
B_CENTRE=-13.715
B_RUN=5.72
THIRD_START=24.0
THIRD_END=31.1
RNG=random.Random(618453)
def mix(a,b,k):return (1-k)*a+k*b
def lim(t):return min(1.,max(0.,t))
def blend(t):
    t=lim(t)
    return t*t*(3.-2.*t)
def hand(x,y,z,w,d,h,matl):
    box((x,y,z+h*.5),(w,d,h),matl)
def extrude(points,lo,hi,m):
    pts=list(points)
    if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(pts,pts[1:]+pts[:1]))<0:pts.reverse()
    slab(pts,lo,hi,m)

class Bay:
    """Local x runs left to right as seen outside. Positive y goes inside."""
    def __init__(self,a,b):
        self.x,self.y=a
        dx,dy=b[0]-self.x,b[1]-self.y
        self.w=hypot(dx,dy)
        self.c=dx/self.w; self.s=dy/self.w
        self.r=atan2(dy,dx)
    def p(self,x,y,z):
        return (self.x+self.c*x-self.s*y,self.y+self.s*x+self.c*y,z)
    def b(self,x,y,z,w,d,h,m):
        box(self.p(x,y,z),(w,d,h),m,self.r)
    def q(self,l,r,u,v,b,t,m):
        self.b(.5*(l+r),.5*(u+v),.5*(b+t),abs(r-l),abs(v-u),abs(t-b),m)
    def pipe(self,p,q,r,m,n=10):
        cyl(self.p(*p),self.p(*q),r,m,n)
    def text(self,string,x,y,z,h,m,depth=.02):
        return label(string,self.p(x,y,z),h,m,self.r,depth)

@lru_cache(None)
def metal():
    return mat('#56514c',.34,.63,.09)
@lru_cache(None)
def glazing(c=0):
    return glass(['#25313e','#202636','#303938','#344555','#364253','#4b4941'][c])
def frame(wall,x,dep,z,w,h,n=3,m=None,split=.73,c=None,th=.065):
    m=m or metal()
    wall.b(x,dep+.044,z,w,.058,h,c or glazing())
    for j in range(n+1):
        wall.b(x+w*(j/n-.5),dep,z,th,.105,h+.024,m)
    for q in [-.5,.5]+([split-.5] if split else []):
        wall.b(x,dep-.003,z+h*q,w+.035,.114,th,m)

def rail(p,q,h=1.,width=.045,m='#695c53',spacing=1.16,bars=4):
    x0,y0,z0=p;x1,y1,z1=q
    n=max(1,round(hypot(x0-x1,y0-y1)/spacing))
    for i in range(n+1):
        a=i/n;x=mix(x0,x1,a);y=mix(y0,y1,a);z=mix(z0,z1,a)
        box((x,y,z+h/2),(width,width,h),m)
    for i in range(1,bars+1):
        dz=h*i/bars
        cyl((x0,y0,z0+dz),(x1,y1,z1+dz),width*(.72 if i==bars else .32),m,10)

def stairheight(d,length,rise,n,landing):
    """Two flights. Run includes a short central landing."""
    run=(length-landing)*.5
    def lift(q):
        # Average the body trajectory over part of a stride at both landings.
        radius=.33
        def shoulder(x):
            if x<=-radius:return 0.
            if x>=radius:return x
            return (x+radius)**2/(4*radius)
        return (shoulder(q)-shoulder(q-run))/run
    d+=.5*run/n
    return rise*.5*(lift(d)+lift(d-run-landing))

def stairs(w,lo,hi,z0,z1,n,landing=0.,m='#b5aca4',base=None):
    """Rise along a Bay's x axis. n is the number of risers per flight."""
    flights=2 if landing else 1
    run=(w.w-landing)/flights
    step=run/n;rise=(z1-z0)/(flights*n)
    for f in range(flights):
        for i in range(n):
            x=f*(run+landing)+step*i;z=z0+rise*(1+i+f*n)
            w.q(x,x+step,lo,hi,base if base is not None else z0-.04,z,m)
        if f==0 and landing:w.q(run,run+landing,lo,hi,base if base is not None else z0-.04,z,'#afa397')

from surfaces import ground,granite,sett,glow
from surfaces import glazing as clearpane

def profile(w,poly,lo,hi,m):
    """Sweep an (x,z) outline along the local y axis."""
    pt=list(poly)
    if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(pt,pt[1:]+pt[:1]))<0:
        pt.reverse()
    n=len(pt)
    mesh([w.p(x,y,z) for y in [lo,hi] for x,z in pt],
        [tuple(range(n)),tuple(reversed(range(n,2*n)))]+
        [(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],m)

def strip(w,p,q,height,width,material):
    beam(w.p(*p),w.p(*q),width,height,material)

def tread(w,x,end,y0,y1,z,h,m,divisions=1,joint=.005,lip=.016):
    """Cut stone with a small nosing and rebate above the riser."""
    q=.009
    poly=[(x,z-h-.002),(end,z-h-.002),(end,z-.001),(end-.001,z),
          (x-lip+q,z),(x-lip,z-q),(x-lip,z-.032),(x-lip+.008,z-.04),(x,z-.04)]
    for j in range(divisions):
        a=mix(y0,y1,j/divisions);b=mix(y0,y1,(j+1)/divisions)
        profile(w,poly,a+joint*.5,b-joint*.5,m)

def mandarin(w,txt,x,y,z,size,matl,depth=.011):
    return sign(txt,w.p(x,y,z),size/.329,matl,w.r,depth)

def side_window(w,x,y,z,width,height,col,m):
    """Two small reveals and a drip edge around a fixed window."""
    w.q(x-width/2,x+width/2,y+.12,y+.17,z-height/2,z+height/2,'#332b28')
    for k in [-1,1]:
        w.b(x+k*(width*.5+.02),y+.055,z,.052,.23,height+.07,col)
        w.b(x,y+.055,z+k*(height*.5+.02),width+.09,.23,.05,col)
    frame(w,x,y+.048,z,width,height,1,m,0,glazing(1),.041)

def tilt_leaf(w,x,y,length,angle):
    return Bay(w.p(x,y,0)[:2],w.p(x+length*cos(angle),y+length*sin(angle),0)[:2])

def entry(w,x,y,z,width,height,leaves=4,m=None,band=None,pane=None,angle=0.,copy=False):
    """Full-height glazing and pairs of leaves in a recessed door frame."""
    m=m or mat('#493737',.32,.57,.13)
    pane=pane or clearpane('#93a0ab',.22,.17,.036,.004)
    steel=mat('#9a9187',.225,.86,.05)
    g=width/leaves;low=min(2.22,height*.8)
    w.b(x,y,z+.026,width,.136,.052,steel)
    for k in [-1,1]:
        w.b(x+k*width*.5,y,z+height*.5,.09,.134,height+.014,m)
    for a in [low,height]:
        w.b(x,y,z+a,width,.134,.096,m)
        w.b(x,y-.068,z+a-.032,width,.005,.006,'#211d1f')
    for j in range(1,leaves):
        if j%2==leaves//2%2:
            w.b(x+g*(j-leaves*.5),y,z+.5*(height+low),.092,.115,height-low,m)
    w.b(x,y+.02,z+.5*(height+low),width-.056,.011,height-low,pane)
    for j in range(leaves):
        left=x+g*(j-leaves*.5)
        sign=1 if j%2==0 else -1
        q=angle if j in (leaves//2-1,leaves//2) else 0.
        anchor=left if sign>0 else left+g
        if not q:
            a=tilt_leaf(w,left,y,g,0.)
        elif j==leaves//2-1:
            a=tilt_leaf(w,left,y,g,q)
        else:
            a=tilt_leaf(w,left+g*(1-cos(q)),y+g*sin(q),g,-q)
        a.b(g/2,.0,z+low*.51,g-.052,.012,low-.126,pane)
        for k in [-1,1]:
            a.b(g*.5+k*(g*.5-.03),0,z+low*.5,.054,.072,low-.065,m)
        for dz,h in [(.081,.104),(low-.079,.058)]:
            a.b(g/2,0,z+dz,g-.088,.071,h,m)
        if band:
            a.b(g/2,-.009,z+1.246,g-.102,.004,.091,band)
            for k in (0,1):
                a.b(g/2,-.011,z+1.206+k*.079,g-.101,.003,.003,'#c7b9d0')
            if copy and j in (0,leaves-1):
                r=g*.5-.248
                a.pipe((r,-.013,z+1.247),(r,-.014,z+1.247),.029,'#e7dbc8',24)
                a.pipe((r,-.0141,z+1.247),(r,-.0144,z+1.247),.0256,band,24)
                for k in range(16):
                    u=r+.021*cos(k*pi/8);v=z+1.247+.021*sin(k*pi/8)
                    a.b(u,-.015,v,.002,.0006,.003,'#ede3d3')
                for i,l in enumerate('清华'):
                    mandarin(a,l,r-.0075+.015*i,-.015,z+1.247,.012,'#efe4cf',.0006)
                label('严谨勤奋  求实创新',a.p(g*.5+.017,-.014,z+1.247),.049,'#ece8dd',a.r,.001)
        for k in (-1,1):
            u=g-.093 if j==leaves//2-1 or j==0 else .093
            a.pipe((u,k*.094,z+.812),(u,k*.094,z+1.535),.017,steel,12)
            for h in (.964,1.394):
                a.pipe((u,0,z+h),(u,k*.092,z+h),.014,steel)
                a.pipe((u,k*.023,z+h),(u,k*.032,z+h),.026,m,12)
        for h in (.24,low-.32):
            a.pipe((.031 if j%2==0 else g-.031,-.039,z+h),
                (.031 if j%2==0 else g-.031,-.039,z+h+.111),.012,steel,8)

@lru_cache(None)
def aged(source,streak=.6,dirt=.55):
    """Fine stone grain, larger stains and slow, mainly vertical, rain streaks."""
    if os.getenv('ACA_WEATHER')=='off':return source
    from surfaces import photo,vec,tint
    ma=source.copy();ma.name='Patina · '+source.name
    nt=ma.node_tree;bs=nt.nodes.get('Principled BSDF')
    original=bs.inputs['Base Color'].links[0].from_node
    scratch=photo(nt,'concrete_floor_02',vec(nt,None,(.432,.468,.216)),boxmap=True)
    worn=ramp(nt,scratch,(.53,.492,.442,1),(1.43,1.372,1.33,1),.018,.264)
    col=tint(nt,original,worn,.39*dirt)
    vertical=join(nt,vec(nt,None,(5.482,5.692,.593)),node(nt,'TexNoise',Scale=1.087,Detail=4.2,Roughness=.544))
    stains=ramp(nt,vertical,(.496,.463,.418,1),(1.094,1.078,1.062,1),.239,.488)
    col=tint(nt,col,stains,.671*streak)
    erratic=ramp(nt,noise_tex(nt,2.59,4),(.56,.49,.41,1),(1.179,1.162,1.156,1),.251,.657)
    dry=tint(nt,col,erratic,.429*dirt)
    speckle=noise_tex(nt,192.,1.5)
    join(nt,tint(nt,dry,ramp(nt,speckle,(.377,.355,.324,1),(1.56,1.55,1.51,1),.352,.649),dirt*.56),bs)
    # The original mortar relief remains underneath the fine surface pitting.
    if bs.inputs['Normal'].is_linked:
        fine=node(nt,'Bump',Distance=.000813,Strength=.267)
        join(nt,speckle,fine,0,'Height')
        nt.links.new(bs.inputs['Normal'].links[0].from_socket,fine.inputs['Normal'])
        join(nt,fine,bs,0,'Normal')
    return ma

def finish_rounded(name,radius=.0038,steps=2):
    """Catch grazing light at small radii while preserving jambs, joints and labels."""
    me=finish(name)
    if not me or os.getenv('ACA_EDGES')=='off':return me
    import bmesh
    bm=bmesh.new()
    bm.from_mesh(me)
    bm.normal_update()
    allowed={v for v in bm.verts if len(v.link_edges)==3 and
             min(e.calc_length() for e in v.link_edges)>radius*3.18}
    edges=[e for e in bm.edges if e.is_manifold and e.verts[0] in allowed
           and e.verts[1] in allowed and 1.49<e.calc_face_angle()<1.651]
    if edges:
        bmesh.ops.bevel(bm,geom=edges,offset=radius,segments=steps,
                        profile=.5,affect='EDGES',clamp_overlap=False)
        bm.to_mesh(me);me.update()
    bm.free()
    return me
