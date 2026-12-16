"""Raised forecourt and the lower red-brick court at the Third Building."""
from acad_parts import *
from grove import prototype
from third_front import framecoat

@lru_cache(None)
def paving(colour='#aaa49b'):
    return aged(sett(colour,.945,.4725,.5,'z',.0042,.118,31.1,-36.75),.074,.784)

@lru_cache(None)
def clay(edge,kind='wall'):
    """Vitrified paving, fired facing brick and weathered light mortar."""
    from surfaces import tint,vec
    from patina import operation,offset,fade
    floor=kind=='floor'
    seat=kind=='seat'
    colour='#956963' if floor else '#905f50' if seat else '#8d5547'
    w,h=(.239,.058) if floor else (.24,.074) if seat else (.241,.067)
    gap=.0033 if floor or seat else .004
    ma=aged(sett(colour,w,h,.5,edge,gap,.38,0.,0. if floor or seat else DECK+.225),
            .086 if floor or seat else .566,.91).copy()
    ma.name='Third · fired clay '+kind+' '+edge
    nt=ma.node_tree;bs=nt.nodes.get('Principled BSDF')
    tex=next(n for n in nt.nodes if n.type=='TEX_BRICK')
    tex.inputs[1].default_value=rgb('#845e58' if floor else '#804f42')
    tex.inputs[2].default_value=rgb('#ab786e' if floor else '#a56653')
    tex.inputs[3].default_value=rgb('#5b4745' if floor else '#715148' if seat else '#765d51')
    pos=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    if edge=='arc':
        # Unwrap the entire half drum as one run. The atan seam faces the opening.
        angle=operation(nt,'ARCTAN2',offset(nt,(pos,1),1,-NICHE_Y),offset(nt,(pos,0),-1,NICHE_X))
        uv=node(nt,'CombineXYZ')
        join(nt,offset(nt,angle,NICHE_R+.142,0),uv)
        join(nt,offset(nt,(pos,2),1,-DECK-.225),uv,0,1)
        join(nt,uv,tex)
    # Pale mineral bloom and darkened, splash-prone joints near the soil.
    existing=bs.inputs[0].links[0].from_node
    broad=noise_tex(nt,.92,4)
    pores=noise_tex(nt,21.6,4)
    stains=operation(nt,'MULTIPLY',fade(nt,broad,.54,.714),fade(nt,pores,.25,.636))
    faded=tint(nt,existing,'#ccb6a0',offset(nt,stains,.62 if floor else .48,0),'MIX')
    low=fade(nt,(pos,2),COURT+.71,COURT+.01)
    fine=fade(nt,pores,.76,.319)
    grime=operation(nt,'MULTIPLY',fine,low if not floor else fade(nt,broad,.529,.261))
    join(nt,tint(nt,faded,(.52,.54,.58,1),grime),bs)
    join(nt,offset(nt,pores,.31,.43 if floor or seat else .54),bs,0,'Roughness')
    return ma

def brickwall(edge='wrap'):
    return clay(edge)

NICHE_X=32.802
NICHE_Y=-66.741
NICHE_R=1.776

def niche():
    x=NICHE_X;y=NICHE_Y;r=NICHE_R
    def sweep(rad,angle):
        return x+rad*cos(angle),y+rad*sin(angle)
    # The curved shell shares vertices along the full arc, including at the crown.
    n=72
    arc=[pi*.5+pi*i/n for i in range(n+1)]
    pts=[(*sweep(r+d,a),z) for a in arc for d,z in
         [(-.142,COURT),(.142,COURT),(.142,5.367),(-.142,5.367)]]
    sides=[(4*j+k,4*j+(k+1)%4,4*j+(k+1)%4+4,4*j+k+4)
           for j in range(n) for k in range(4)]
    mesh(pts,[tuple(reversed(f)) for f in sides],brickwall('arc'))
    for k in [-1,1]:
        v=y+k*r
        block(x,x+.842,v-.142,v+.142,COURT,5.361,brickwall('x'))
        block(x+.842,x+.919,v-.141,v+.141,COURT,5.33,clay('y','seat'))
        block(x+.772,x+.794,v-k*.183,v-k*.132,COURT,5.34,mat('#684739',.61,.24))
    # Light coping on a flash of dark metal with a small overhang and drip.
    def hood(d,lo,hi,m):
        shape=[(x+.919,y+r+d)]+[sweep(r+d,a) for a in arc]+[(x+.919,y-r-d)]
        extrude(shape,lo,hi,m)
    hood(.172,5.333,5.365,mat('#786d62',.48,.53))
    hood(.197,5.362,5.482,aged(granite('#c4b59f',.492),.713,.84))
    hood(.189,5.479,5.514,granite('#9d9180',.364))
    hood(.167,5.511,5.527,aged(granite('#938675',.474),.476,.95))
    block(x+.779,x+.915,y-r-.161,y+r+.161,5.49,5.964,sett('#afa69b',.719,.468,0,'y',.0025,.119,y-r-.18,5.489))
    block(x+.761,x+.928,y-r-.187,y+r+.187,5.956,5.988,mat('#aaa192',.417,.414))
    finish_rounded('Third · courtyard niche and capstone',.0042,1)

@lru_cache(None)
def walnut():
    from surfaces import vec
    ma,nt,bs=base('Third · weathered walnut seat strips','#9a6042',.543,.026)
    n=join(nt,vec(nt,None,(64.,1.782,43.)),node(nt,'TexNoise',Scale=1.4,Detail=5.,Roughness=.552))
    join(nt,ramp(nt,n,'#794734','#b47e56',.239,.746),bs)
    bump(nt,bs,n,.141,.0016)
    return ma

@prototype
def manhole(size):
    iron=mat('#805741',.65,.663,.581)
    dark=mat('#574840',.684,.641,.535)
    cyl((0,0,-.043),(0,0,.002),.389,granite('#b7b1a0'),36)
    cyl((0,0,0),(0,0,.006),.372,dark,36)
    cyl((0,0,.005),(0,0,.008),.352,iron,36)
    for j in range(31):
        a=tau*j/31
        for i in range(3):
            r=.174+i*.057
            box((r*cos(a),r*sin(a),.009),(.042,.011,.004),dark,a+.946)
    for y in (-.329,.329):
        cyl((0,y,.006),(0,y,.01),.015,dark,10)
    cyl((0,0,.008),(0,0,.011),.12,dark,28)
    cyl((0,0,.011),(0,0,.014),.105,iron,28)

@prototype
def bowl_lamp(kind):
    m=mat('#494b42',.35,.697,.22)
    cyl((0,0,0),(0,0,.151),.148,m,12,.103)
    cyl((0,0,.118),(0,0,3.58),.084,m,14,.057)
    cyl((0,0,3.49),(0,0,3.608),.143,m,12,.232)
    cyl((0,0,3.605),(0,0,3.873),.207,glow('#d4c8b2',.14),8,.386)
    for a in ring(8):
        cyl((a[0]*.213,a[1]*.213,3.605),(a[0]*.394,a[1]*.394,3.873),.013,m,7)
    cyl((0,0,3.866),(0,0,3.908),.422,m,8)
    cyl((0,0,3.908),(0,0,3.945),.413,m,8,.079)

def screen(a,b,z,h=1.058):
    """Stacked zigzag courses in front of the planted and sunken areas."""
    w=Bay(a,b)
    w.q(0,w.w,-.124,.124,z-.21,z+.116,brickwall())
    w.q(0,w.w,-.124,.124,z+h-.177,z+h-.026,brickwall())
    w.q(-.01,w.w+.01,-.137,.137,z+h-.033,z+h,clay('z','seat'))
    w.q(0,w.w,-.116,.116,z+.5*h-.066,z+.5*h-.014,brickwall())
    for x in (.054,w.w-.054):w.b(x,0,z+.45*h,.115,.248,h-.18,brickwall())
    n=max(1,round((w.w-.234)/.354));step=(w.w-.234)/n
    bricks=[mat(col,.733,0,.59) for col in ['#875243','#945845','#9d6453','#995e50','#74493b']]
    for i in range(n):
        x=.117+i*step
        for j in (0,1):
            lo=z+(.115 if not j else h*.5-.022)
            hi=z+(.5*h-.053 if not j else h-.166)
            for k in range(2):
                p=w.p(x+k*step*.5,0,lo if k==j else hi)
                q=w.p(x+(k+1)*step*.5,0,hi if k==j else lo)
                beam(p,q,.218,.062,RNG.choice(bricks))

def benches(p,q):
    w=Bay(p,q)
    matbar=mat('#524b45',.349,.68,.21)
    w.q(0,w.w,-.32,.39,DECK-.048,DECK+.341,brickwall())
    w.q(0,w.w,-.34,.406,DECK+.341,DECK+.391,clay('z','seat'))
    w.q(0,w.w,-.344,.398,DECK+.306,DECK+.337,mat('#5d4034',.714,0,.662))
    n=max(1,round(w.w/3.507))
    for i in range(n):
        x=w.w*(i+.5)/n
        for j in range(5):
            w.b(x,.255-j*.112,DECK+.497,w.w/n-.527,.102,.071,walnut())
        for k in (-1,1):
            w.b(x+k*(.5*w.w/n-.561),.04,DECK+.423,.083,.489,.09,matbar)
    n=max(2,round(w.w/1.572))
    for i in range(n+1):
        x=w.w*i/n
        w.b(x,-.238,DECK+.795,.034,.043,.832,matbar)
        w.b(x,-.238,DECK+.409,.071,.069,.046,matbar)
    w.b(w.w*.5,-.238,DECK+1.187,w.w+.02,.054,.044,matbar)
    for h in (.649,.816,.981):
        w.pipe((0,-.238,DECK+h),(w.w,-.238,DECK+h),.008,matbar,8)

def outer_flights():
    m=aged(granite('#a3998e',.542),.119,.762)
    n=Bay((THIRD_START,-43.83),(THIRD_END,-43.83))
    # Upper and lower flights have a short rest between them.
    for w,lo,count,pad in [(n,7.08,9,.94),
            (Bay((50.77,-99.65),(50.77,-93.8)),3.43,7,1.03)]:
        step=(w.w-pad)/(2*count);r=(DECK-PAVE)/(2*count)
        for j in range(2):
            for i in range(count):
                x=i*step+j*(count*step+pad);z=PAVE+r*(i+1+j*count)
                w.q(x+.002,x+step+.001,-lo,lo,PAVE-.04,z-.065,granite('#7d7772'))
                tread(w,x,x+step,-lo,lo,z,r+.011,m,round(lo*2/1.516),.004,.011)
            if j==0:
                w.q(count*step,count*step+pad,-lo,lo,PAVE-.041,z-.012,m)
                w.q(count*step,count*step+pad,-lo,lo,z-.015,z,paving('#a79d90'))
    # Low granite cheek and the masonry lantern at the northern landing.
    ret=sett('#aaa394',.947,.456,0,'x',.004,.109)
    block(23.93,31.46,-36.744,-36.357,.08,DECK+.36,ret)
    block(23.89,31.53,-36.796,-36.278,DECK+.336,DECK+.443,granite('#bcb4a6'))
    x=30.485;y=-36.552
    for z,d,h in [(0,.369,.096),(.096,.309,.121),(.217,.255,.868),(1.085,.336,.106),(1.191,.242,.132),(1.323,.139,.061)]:
        hand(x,y,DECK+.443+z,d,d,h,granite('#c5bcad'))
    block(30.82,39.32,-36.638,-34.6,DECK-.035,DECK+.105,grass())
    block(30.92,39.42,-36.707,-36.619,DECK-.064,DECK+.164,granite('#a89f92'))
    block(23.64,31.11,-51.22,-50.903,.0,DECK+.689,brickwall('x'))
    # South stair sides. Retaining course and perforated wall above the upper flight.
    for x in (47.195,54.348):
        block(x-.126,x+.126,-99.655,-93.781,.04,DECK-.011,brickwall('y'))
        screen((x,-99.653),(x,-92.296),DECK)
    # The lower corners have a short second stretch facing the door.
    screen((47.195,-92.296),(42.173,-92.296),DECK)
    finish_rounded('Third · broad eastern climb and secondary south stair',.0047,1)

@lru_cache(None)
def membrane():
    from surfaces import tint,vec
    from patina import operation,offset,fade
    # Dust gathers in the lee of each weld and washes toward the perimeter.
    ma=aged(granite('#918e86',.465,.703),.167,.886).copy()
    nt=ma.node_tree;bs=nt.nodes.get('Principled BSDF')
    pos=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    width=1.082
    t=operation(nt,'FRACT',offset(nt,(pos,0),1/width,-31.713/width))
    stripe=operation(nt,'MINIMUM',t,offset(nt,t,-1,1))
    coast=fade(nt,(pos,1),-74.33,-72.913)
    dust=fade(nt,stripe,.137,.008)
    depth=operation(nt,'MAXIMUM',dust,coast)
    dirt=join(nt,vec(nt,None,(8.,1.34,1.)),node(nt,'TexNoise',Scale=1,Detail=4))
    rough=operation(nt,'MULTIPLY',depth,fade(nt,dirt,.25,.68))
    join(nt,tint(nt,bs.inputs[0].links[0].from_node,(.44,.412,.384,1),rough),bs)
    return ma

def drainage():
    # Welded roofing, reversible edge flashing and a slotted rainwater channel.
    pewter=mat('#938e83',.485,.51,.421)
    dark=mat('#504d49',.616,.39,.415)
    iron=mat('#6a6a65',.462,.523,.336)
    block(31.132,41.48,-93.81,-72.939,2.354,2.402,membrane())
    for i in range(10):
        xx=31.713+1.082*i
        split=-79.188-.713*((3*i+1)%5)
        for a,b in ((-93.8,split), (split+.018,-72.935)):
            block(xx-.021,xx+.021,a,b,2.395,2.413,mat('#807c73',.645,.089,.56))
        block(max(xx-1.08,31.23),xx,split,split+.021,2.395,2.409,mat('#827e75',.698,.177,.443))
    block(31.081,31.255,-93.915,-72.565,2.354,2.496,granite('#8d897e'))
    block(31.116,41.541,-72.748,-72.561,2.374,2.502,granite('#918b80'))
    for i in range(8):
        xx=31.111+i*1.305
        block(xx,xx+1.302,-72.765,-72.541,2.497,2.517,pewter)
        block(xx,xx+1.302,-72.568,-72.541,2.449,2.514,pewter)
    block(31.251,41.44,-72.953,-72.741,2.372,2.383,dark)
    for y in (-72.945,-72.757):
        block(31.251,41.44,y-.009,y+.009,2.373,2.411,pewter)
    for i in range(208):
        xx=31.267+.049*i
        block(xx,xx+.021,-72.942,-72.76,2.386,2.404,iron)
    for xx in (31.48,36.53,41.02):
        block(xx-.151,xx+.151,-72.95,-72.751,2.401,2.42,pewter)
        for xp in (xx-.114,xx+.114):
            cyl((xp,-72.85,2.412),(xp,-72.85,2.433),.012,iron,6)
    # Three square hoppers at the folded edge of the northern fascia.
    for xx in (31.413,36.49,41.054):
        block(xx-.068,xx+.068,-72.558,-72.412,2.021,2.405,pewter)
        cyl((xx,-72.486,COURT+.11),(xx,-72.486,2.131),.058,pewter,16)
        for z in (COURT+.285,1.671):
            cyl((xx,-72.486,z),(xx,-72.486,z+.056),.067,iron,16)
            block(xx-.035,xx+.035,-72.605,-72.485,z,z+.048,iron)
        cyl((xx,-72.486,COURT+.17),(xx,-72.336,COURT+.092),.061,pewter,16)
    if undergrowth():
        litter(35.374,-73.188,3.25,.343,27,2.401)
        litter(40.836,-76.507,.483,5.168,42,2.401)
        litter(31.741,-73.611,.613,1.213,16,2.401)
    finish_rounded('Third · folded roof edge and drain',.0031,1)

def lower_building():
    # Brick court, tiled seating and wood-clad one-storey wing.
    floor=clay('z','floor')
    block(22.,41.558,-94.03,-50.902,-1.073,COURT,floor)
    block(22.04,30.92,-93.98,-51.11,COURT-.13,1.863,'#3b3028')
    block(31.09,41.542,-93.886,-72.59,COURT-.092,2.376,brickwall('wrap'))
    for a,b,x1 in [(-94.214,-68.712,31.975),(-68.712,-64.74,30.912),(-64.74,-51.125,31.975)]:
        block(21.965,x1,a,b,1.836,1.97,granite('#a49680'))
        block(22.01,x1-.012,a,b,1.968,2.018,ground('aggregate'))
    finish('Third · low wing')
    drainage()
    # Raised grey strips on the roof follow the measured long axis.
    for j in (0,1):
        lo=-93.698 if j==0 else -70.49
        hi=-73.28 if j==0 else -51.72
        for i in range(6):
            x=22.984+1.383*i
            beam((x,lo,2.132),(x,hi,2.132),1.363,.051,mat('#7c8487',.37,.485,.311))
            beam((x-.681,lo,2.167),(x-.681,hi,2.167),.044,.044,mat('#a9afaf',.342,.64))
            for k in range(7):
                y=mix(lo,hi,k/6)
                block(x-.681,x+.681,y-.014,y+.014,2.131,2.179,'#a7a6a0')
        for k in range(5):
            y=mix(lo,hi,(k+.5)/5)
            block(22.51,30.494,y-.062,y+.062,2.01,2.122,'#625d59')
    # Timber battens and dark windows turn round onto the west path.
    wood=[mat(k,.62,.025,.292) for k in ['#ad6a34','#b97f48','#c08046','#be7a43']]
    m=framecoat()
    for w,side in [(Bay((21.956,-51.23),(21.956,-93.909)),0),
                   (Bay((30.976,-93.909),(30.976,-51.23)),1)]:
        for j in range(18):
            x=w.w*(j+.5)/18
            if (j in (1,3,4,5,8,11,12,13,14) if not side else j in (8,9,12,13)):
                frame(w,x,-.072,.902,2.167,1.285,3,m,.786,glazing(j%5))
                w.b(x,-.051,.211,2.244,.14,.141,walnut())
            else:
                for i in range(19):
                    w.b(x+w.w/18*((i+.5)/19-.5),-.044,.604,.119,.121,2.454,RNG.choice(wood))
        w.q(0,w.w,-.11,.051,1.645,1.867,walnut())
        # The projecting fascia stops at either jamb of the niche.
        left=NICHE_Y-w.y-1.995
        right=NICHE_Y-w.y+1.995
        for lo,hi in ([(0,left),(right,w.w)] if side else [(0,w.w)]):
            w.q(lo,hi,-.328,.076,1.772,1.865,'#7e6c59')
        for u in range(22):
            centre=.365+u*1.983
            if not side or centre<left or centre>right:
                w.b(centre,-.26,1.75,.067,.466,.133,m)
    finish('Third · timber facade')
    niche()
    # Continuous low drainage slots and a few in-ground lights.
    for x in [34.912,40.57]:
        block(x-.036,x+.036,-72.381,-61.12,COURT-.01,COURT+.006,'#433e3c')
    for y in [-71.929,-63.435]:
        block(31.41,41.42,y-.045,y+.045,COURT-.003,COURT+.004,'#57443a')
    for x in [34.912,40.57]:
        for side in (-1,1):
            block(x+side*.036-.006,x+side*.036+.006,-72.379,-61.12,COURT-.003,COURT+.009,mat('#797368',.51,.45))
        for j in range(120):
            y=-72.361+j*.094
            block(x-.034,x+.034,y,y+.012,COURT+.004,COURT+.009,mat('#625954',.51,.4))
    for y in (-68.541,-69.034,-69.547):
        cyl((35.28,y,COURT),(35.28,y,COURT+.021),.082,glow('#d8c9b7',.22),18)
    finish('Third · floor drains and inset lights')

def upper_screen():
    # The end toward the wide stair rounds into the long return. Carry both
    # zigzag courses and their narrow top rail round this bend without posts.
    west=(37.025,-51.254);elbow=(43.424,-52.954);south=(43.424,-69.584)
    a=Bay(west,elbow);b=Bay(elbow,south)
    materials=[mat(col,.743,0,.57) for col in ('#875243','#945845','#9d6453','#995e50','#74493b')]
    railcoat=mat('#544f49',.375,.578,.209)
    start=a.p(a.w-1.146,0,0)[:2];end=b.p(1.146,0,0)[:2]
    def point(t):
        if t<=a.w-1.146:return a.p(t,0,0)[:2]
        if t>=a.w+1.146:return b.p(t-a.w,0,0)[:2]
        s=(t-a.w+1.146)/2.292
        return tuple((1-s)**2*l+2*s*(1-s)*m+s*s*r for l,m,r in zip(start,elbow,end))
    centres=[];v=DECK
    for offset,w in [(0,a),(a.w,b)]:
        n=round((w.w-.234)/.354)
        for i in range(n):
            t0=offset+i*w.w/n
            t1=offset+(i+1)*w.w/n
            p,q=point(t0),point(t1)
            centres.append(p)
            for j in range(2):
                low=v+(.1 if not j else .518)
                high=v+(.464 if not j else .892)
                m=point((t0+t1)*.5)
                for k,(l,r) in enumerate([(p,m),(m,q)]):
                    beam((*l,low if k==j else high),(*r,high if k==j else low),.214,.062,RNG.choice(materials))
            if i%5==0:
                box((*p,v+1.114),(.042,.042,.141),railcoat)
    centres.append(south)
    box((*south,v+1.114),(.042,.042,.141),railcoat)
    # Use one shared mitre at each bend so the coping never doubles back.
    axes=[Bay(centres[max(0,i-1)],centres[min(len(centres)-1,i+1)]) for i in range(len(centres))]
    for z0,z1,depth,m in [(-.167,.108,.245,brickwall()),(.457,.519,.241,brickwall()),
                    (.883,.995,.25,brickwall()),(.994,1.058,.271,clay('z','seat')),
                    (1.167,1.213,.062,railcoat)]:
        sections=[]
        for (x,y),w in zip(centres,axes):
            sections.extend((x-w.s*d,y+w.c*d,v+h) for d,h in
                [(-depth*.5,z0),(depth*.5,z0),(depth*.5,z1),(-depth*.5,z1)])
        last=len(sections)-4
        sides=[(j+k,j+(k+1)%4,j+(k+1)%4+4,j+k+4)
               for j in range(0,last,4) for k in range(4)]
        mesh(sections,sides+[(3,2,1,0),tuple(range(last,last+4))],m)
    for p in (west,south):
        box((*p,v+.5),(.108,.25,.987),brickwall())
    screen(south,(41.575,-69.584),DECK)
    # Inner planter is set back from the openwork screen.
    bed=[(41.514,-69.424),(43.298,-69.424),(43.298,-54.063),
         (43.216,-53.57),(43.011,-53.316),(42.566,-53.005),(41.514,-52.85)]
    extrude(bed,DECK-.24,DECK+.558,brickwall('y'))
    extrude(bed,DECK+.555,DECK+.599,grass())
    for y in (-54.411,-56.782,-59.164,-61.776,-64.024,-66.531,-68.342):
        bush(42.475,y,RNG.uniform(1.385,1.79),RNG.uniform(.459,.809),DECK+.58)

def tiering():
    rise=DECK-COURT
    # The short seating terraces go down to the red-brick floor.
    for i in range(7):
        x0=35.641;x1=41.566
        lo=-62.964+i*1.45
        hi=lo+1.45
        z=COURT+rise*(i+1)/7
        block(x0,x1,lo,hi,COURT-.048,z-.043,brickwall('x'))
        block(x0,x1,lo-.026,hi,z-.059,z,clay('z','seat'))
        block(x0,x1,lo-.008,lo+.048,z-.051,z+.003,walnut())
    for lo,hi in [(31.49,35.635)]:
        w=Bay((.5*(lo+hi),-63.726),(.5*(lo+hi),-52.815))
        w_half=(hi-lo)*.5
        step=(w.w-1.727)/24
        for f in range(2):
            for j in range(12):
                u=step*(f*12+j)+1.727*f
                v=u+step+(1.727 if not f and j==11 else 0)
                z=COURT+rise*(f*12+j+1)/24
                w.q(u,v,-w_half,w_half,COURT-.035,z-.021,brickwall('x'))
                w.q(u-.016,v,-w_half,w_half,z-.024,z,clay('z','seat'))
    block(31.52,41.557,-52.819,-50.94,COURT-.12,DECK-.182,brickwall('x'))
    # Planting over the lower courtyard. Leave room for the top landing.
    block(31.153,33.018,-51.45,-50.892,DECK-.27,DECK+.612,brickwall('x'))
    block(21.978,31.69,-52.182,-50.98,1.789,DECK+.608,brickwall('x'))
    for i in range(6):
        x=23.089+i*1.753
        bush(x,-51.578,1.96,1.185,DECK+.421)
    block(31.51,41.543,-52.822,-51.19,DECK-.203,DECK,paving())
    upper_screen()
    block(41.369,41.568,-69.63,-52.646,COURT-.058,DECK+.104,brickwall('y'))
    block(41.349,41.552,-69.64,-52.63,DECK+.076,DECK+.128,clay('z','seat'))
    benches((41.774,-69.584),(41.774,-92.296))
    finish_rounded('Third · seating steps, brick lattice and terrace benches',.0043,1)

def court():
    p=paving()
    block(31.1,111.68,-51.19,-30.8,-.195,DECK,p)
    block(41.54,56.8,-93.8,-51.19,-.13,DECK,p)
    block(54.15,111.58,-97.37,-51.19,-.07,DECK-.01,p)
    block(32.12,111.4,-31.04,-13.67,-.03,DECK-.03,grass())
    block(24.025,32.12,-36.557,-13.68,-.24,DECK-.05,grass())
    block(31.04,32.4,-36.78,-30.73,-.035,DECK-.021,p)
    # Small, darker forecourt in front of the four upper treads.
    block(42.176,50.01,-82.284,-66.118,DECK-.031,DECK+.003,paving('#908882'))
    block(41.31,41.565,-72.69,-51.19,COURT,DECK-.006,brickwall('y'))
    block(41.332,41.562,-72.69,-69.58,COURT,DECK+.117,brickwall('y'))
    for x,y in [(38.091,-39.773),(47.371,-52.623),(48.631,-74.143),(46.391,-88.418),(60.672,-44.325)]:
        place(manhole(1),(x,y,DECK+.001),x*.26)
    for x,y in [(23.809,-51.463),(32.424,-36.396),(50.84,-92.013),(60.791,-49.61),(73.1,-34.23)]:
        place(bowl_lamp(1),(x,y,DECK-.04))
    if undergrowth():
        litter(48.592,-62.817,3.24,2.422,35,DECK)
        litter(45.576,-54.568,2.51,3.917,26,DECK)
        litter(47.593,-84.814,3.524,4.21,28,DECK)
    outer_flights()
    lower_building()
    tiering()
