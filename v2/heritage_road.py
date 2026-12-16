"""Paint and aggregate at the crossing, and the signs at the two main openings."""
from studio import *
from surfaces import ground,vec,tint,photo
from patina import operation,offset,fade

@lru_cache(None)
def painted(surface):
    # Mix the markings into one continuous layer over the road. One sample at
    # the centre of a diamond still sees exactly one paint surface.
    gate=surface=='road'
    ma=ground(surface).copy()
    ma.name='Junction · '+('concrete apron' if gate else 'Qinghua Road asphalt')
    nt=ma.node_tree
    bs=nt.nodes.get('Principled BSDF')
    old=bs.inputs[0].links[0].from_node
    rough=photo(nt,'gravel_concrete_02',vec(nt,None,(.54,.55,.5)))
    grit=ramp(nt,rough,(.43,.421,.439,1),(1.42,1.39,1.35,1),.051,.399)
    speck=noise_tex(nt,81.,3)
    stone=ramp(nt,speck,(.51,.5,.51,1),(1.61,1.59,1.57,1),.29,.691)
    col=tint(nt,tint(nt,old,stone,.33 if gate else .612),grit,.319 if gate else .597)
    coord=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    x=(coord,0);y=(coord,1)
    def op(k,*v):return operation(nt,k,*v)
    def dist(p):return op('ABSOLUTE',p)
    def high(a,b):return op('MAXIMUM',a,b)
    def low(a,b):return op('MINIMUM',a,b)
    def clip(a,b,c):return low(fade(nt,a,b-.008,b),fade(nt,a,c+.008,c))
    def stripe(d,hw):return fade(nt,d,hw+.006,hw-.006)
    if not gate:
        # The long edges run parallel to the belts. Two sets of diagonals
        # share the same vertices along the top and bottom border.
        u=offset(nt,x,1.,.117)
        v=offset(nt,y,1.,6.322)
        edge=stripe(low(dist(v),dist(offset(nt,v,1.,4.19))),.061)
        px=op('PINGPONG',op('ADD',u,offset(nt,v,1.041,0.)),1.091)
        py=op('PINGPONG',op('SUBTRACT',u,offset(nt,v,1.041,0.)),1.091)
        pattern=high(edge,stripe(low(px,py),.083))
        mask=low(clip(x,-8.883,8.644),low(clip(y,-10.569,-6.266),pattern))
        colour='#d6b267'
    else:
        # A V ending in a single centre line. Clip the tips analytically to
        # the outside stripes so there are no protruding ends on the road.
        u=dist(x)
        v=offset(nt,y,-1.,13.898)
        boundary=op('SUBTRACT',v,offset(nt,u,1.844,0.))
        outer=low(stripe(dist(boundary),.121),clip(y,3.581,13.892))
        a=op('SUBTRACT',offset(nt,v,1.,-.692),offset(nt,u,.55,0.))
        inner=stripe(op('PINGPONG',a,.6725),.11)
        inner=low(inner,low(clip(a,-.218,6.971),low(clip(boundary,0.,12.),clip(y,3.581,13.802))))
        centre=low(stripe(u,.063),clip(y,13.805,23.594))
        mask=high(high(inner,outer),centre)
        colour='#e8e2d3'
    scrub=fade(nt,noise_tex(nt,4.21,5),.235,.477)
    flake=fade(nt,noise_tex(nt,43.1,3),.31,.453)
    wear=offset(nt,low(scrub,flake),.69,.294)
    top=tint(nt,stone,colour)
    top=tint(nt,top,grit,.39)
    join(nt,tint(nt,col,top,op('MULTIPLY',mask,wear),'MIX'),bs)
    n=join(nt,rough,node(nt,'Bump',Strength=.28,Distance=.005),0,'Height')
    join(nt,bs.inputs['Normal'].links[0].from_node,n,0,'Normal')
    join(nt,n,bs,0,'Normal')
    return ma

def notice(s):
    """The two freestanding displays at the side openings are visible from
    both directions. The lettering is below the resolution of the walks.
    Layout, colour fields and silhouettes only, with no dated announcements.
    """
    from heritage_blocks import Front
    f=Front(-12.41,23.211,1.117) if s<0 else Front(13.834,23.183,-.284)
    frame=mat('#59483e',.343,.61,.465)
    shadow=mat('#2a2929',.308,.51,.254)
    edge=mat('#ad9d87',.306,.651,.271)
    w,h=(2.468,1.637) if s<0 else (1.719,1.759)
    mid=1.657;top=mid+h/2
    for a in (-1,1):
        u=a*(w*.5+.087)
        f.box(u,0,.541+top*.31,.106,.11,top-.18,frame)
        f.box(u,0,.433,.207,.19,.182,frame)
        f.box(u,0,top+.044,.15,.154,.135,edge)
        for z in (mid-h*.437,mid+h*.429):f.box(u*.957,.015,z,.162,.092,.058,shadow)
    f.box(0,0,mid,w,.108,h,shadow)
    f.box(0,.003,top+.063,w+.41,.351,.069,frame)
    f.box(0,.007,top+.108,w+.31,.261,.031,edge)
    rng=random.Random(1978+s);U=rng.uniform
    stock='#e4d8bd'
    for signum in (-1,1):
        f.box(0,.056*signum,mid,w-.098,.012,h-.138,stock)
        for a in (-1,1):
            f.box(a*(w/2-.027),signum*.058,mid,.062,.047,h,edge)
            f.box(0,signum*.059,mid+a*(h/2-.029),w-.048,.044,.062,edge)
    def graphic(x,y,width,height,c,d=.071):
        f.box(x*w,d,mid+y*h,width*w,.003,height*h,c)
    def strokes(x,y,width,count,h=.0094,ink='#75614d',d=.073):
        for j in range(count):
            a=x+(.013 if j%5==0 else .0)
            end=x+width*U(.46 if j%5==4 else .927,1.)
            while a<end-.011:
                b=min(end,a+U(.011,.057))
                graphic((a+b)*.5,y-.024*j,b-a,h*U(.77,1.14),ink,d)
                a=b+U(.001,.007)
    def inset(x,y,width,height,mode):
        # A small illustration of the campus architecture, red-brown on warm paper.
        m='#6b3827' if mode else '#943c29';n='#e8d5af'
        def field(u,z,w,h,c,d):graphic(x+u*width,y+z*height,w*width,h*height,c,d)
        field(0,0,1.,1.,'#be8465' if mode else '#c38363',.075)
        field(0,.213,1.,.574,'#dab492',.077)
        field(.02,-.154,.773,.501,m,.08)
        for i in (-1,1):
            field(i*.248,-.124,.209,.473,'#a06954',.082)
            for j in range(6):field(i*(.145+j*.035),-.112,.013,.372,m,.086)
        field(0,.176,.341,.191,m,.084)
        for j in range(12):
            field(0,.265+.012*j,.295*sqrt(1-(j/12.)**2),.013,m,.084)
        field(0,-.108,.331,.478,n,.086)
        field(0,.145,.392,.062,n,.088)
        for a in (-1,0,1):
            field(.092*a,-.178,.064,.307,m,.091)
            field(.092*a,.043,.053,.07,m,.091)
        for i in range(3):field(0,-.353-.031*i,.324+.031*i,.016,n,.092)
    graphic(0,.357,.915,.145,'#85241a' if s>0 else '#751c28')
    for j in range(12):
        a=-.334+j*.059
        graphic(a,.354,.037,U(.023,.062),'#cf9a67',.078)
        graphic(a+.004,.368,.026,.011,'#f2d699',.083)
    if s<0:
        inset(-.254,.093,.381,.317,0)
        inset(.271,-.227,.332,.277,1)
        strokes(-.021,.246,.452,10)
        strokes(-.441,-.108,.504,12)
    else:
        inset(.002,.087,.848,.329,1)
        for j in range(2):strokes(-.416+.424*j,-.121,.393,11)
    for i in range(3):
        graphic(0,-.408+.017*i,.896,.008,'#9a4b3e')
        graphic(-.292+.274*i,.27,.242,.006,'#a77e67')
    # The other side appears behind the circular planter on the reverse walk.
    f.box(0,-.076,mid+.328*h,.883*w,.006,.143*h,'#862f2f')
    for j in (-1,0,1):
        f.box(w*j*.29,-.073,mid+.102*h,.252*w,.008,.237*h,'#a96550')
        strokes(j*.29-.121,-.062,.251,13,d=-.074)

def cycle_sign(x,y):
    from heritage_blocks import Front
    f=Front(x,y,pi/2)
    edge=mat('#ababa7',.317,.716,.262)
    f.rod((0,0,.019),(0,0,1.977),.032,edge)
    f.box(0,.038,1.683,.549,.053,.692,edge)
    f.box(0,.068,1.683,.521,.012,.665,'#173473')
    m='#e5e9ea'
    for s in (-1,1):
        f.box(.251*s,.078,1.683,.006,.006,.636,m)
        f.box(0,.078,1.683+.32*s,.506,.006,.006,m)
        points=[(s*.072+.046*cos(t*pi/10),.081,1.663+.046*sin(t*pi/10))for t in range(21)]
        for a,b in zip(points,points[1:]):f.rod(a,b,.004,m,5)
    for a,b in [((-.072,1.663),(-.027,1.731)),((-.072,1.663),(.002,1.663)),
                ((-.027,1.731),(.002,1.663)),((-.033,1.717),(.051,1.717)),
                ((.002,1.663),(.051,1.717)),((.072,1.663),(.043,1.746)),
                ((.043,1.746),(.067,1.748)),((-.042,1.732),(-.019,1.732))]:
        f.rod((a[0],.083,a[1]),(b[0],.083,b[1]),.004,m,5)
    f.box(0,.077,1.591,.489,.007,.007,m)
    f.text('P',-.075,.081,1.858,.737,m)
    f.text('自行车存放处',0,.081,1.512,.221,m)
