"""The Class of 1920 sundial at the south end of the lawn.

The carving is modelled on all four faces.  A swept, varying-width V cutter
makes actual depressions in the stone. Its vertex mask controls the gilt.
"""
from studio import *
from mathutils import Matrix
from heritage_blocks import Front
from heritage_detail import cap,lathe,carving,curved
from surfaces import granite,tint,vec,sett

@lru_cache(None)
def marble(kind='main'):
    lo,hi={
        'main':('#837e72','#d3d0c6'),
        'fresh':('#999181','#dfddd0'),
        'register':('#7e7971','#d3d1c9'),
        'recess':('#6d675f','#ada797'),
        'foot':('#827f77','#bbb6ae'),
        'plate':('#a6a092','#dedcd3')
    }[kind]
    ma,nt,bs=base('Sundial · '+kind,hi,.65,.028)
    pos=vec(nt,None,(1.62,1.76,.55))
    a=join(nt,pos,node(nt,'TexNoise',Scale=3.7,Detail=5,Roughness=.63,Distortion=.225))
    tone=ramp(nt,a,lo,hi,.24,.531)
    band=join(nt,vec(nt,None,(.55,.65,2.56)),node(nt,'TexNoise',Scale=2.67,Detail=5))
    b=ramp(nt,band,(.81,.788,.743,1),(1.,1.,1.03,1),.36,.425)
    grain=noise_tex(nt,143.,4)
    grit=ramp(nt,grain,(.3,.282,.26,1),(1.09,1.076,1.05,1),.207,.422)
    out=tint(nt,tint(nt,tone,b,.69),grit,.82)
    if kind=='register':
        attr=node(nt,'Attribute');attr.attribute_name='inlay'
        mask=ramp(nt,attr,(0,0,0,1),(1,1,1,1),.106,.62)
        gol=ramp(nt,noise_tex(nt,58.,3),'#917341','#e6c875',.27,.659)
        out=tint(nt,out,gol,mask,'MIX')
        m=node(nt,'Math');m.operation='MULTIPLY';m.inputs[1].default_value=.164
        join(nt,mask,m);join(nt,m,bs,0,'Metallic')
        r=ramp(nt,attr,(.721,)*3+(1,),(.516,)*3+(1,),.16,.67)
        join(nt,r,bs,0,'Roughness')
    join(nt,out,bs)
    bump(nt,bs,grain,.451,.0017)
    return ma

def glyphs(side):
    """Hand-drawn strokes in a 100-unit character square, Y descending."""
    if side==0:
        xing=[[(32,6),(26,13),(16,22),(6,26)],[(34,27),(27,36),(15,45),(3,51)],
              [(23,42),(23,92)],[(53,14),(86,10)],[(39,40),(65,36),(96,34)],
              [(75,35),(73,71),(71,89),(66,92),(54,84)]]
        sheng=[[(14,13),(15,34),(14,59),(11,77),(4,90)],[(14,14),(34,11),(34,88),(31,92),(23,85)],
               [(15,36),(31,33)],[(14,57),(31,55)],[(45,12),(52,22)],[(63,4),(60,25),(53,42),(38,58)],
               [(85,7),(73,22)],[(43,29),(87,24)],[(39,43),(94,38)],[(72,30),(82,44),(97,55)],
               [(43,66),(80,60),(77,78),(72,89),(64,83)],[(61,51),(58,71),(51,83),(39,93)]]
        yu=[[(28,5),(36,16)],[(6,32),(48,24)],[(26,30),(20,52),(12,70),(2,81)],
            [(21,47),(41,42),(39,64),(32,82),(21,74)],[(67,8),(62,27),(53,44),(45,51)],
            [(66,12),(75,27),(86,39),(97,45)],[(59,51),(76,62)],[(51,74),(71,82),(85,92)]]
        yan=[[(43,4),(55,14)],[(4,27),(31,24),(71,20),(95,19)],[(25,40),(76,35)],[(25,55),(73,49)],
             [(23,68),(28,93)],[(26,68),(75,63),(70,84)],[(26,90),(75,85)]]
        for col,row,paths in [(1,1,xing),(1,-1,sheng),(-1,1,yu),(-1,-1,yan)]:
            for path in paths:
                yield [(col*.048+(x-50)*.000861,row*.058+(50-y)*.000933) for x,y in path],.00497
    elif side==3:
        geng=[[(44,3),(53,11)],[(19,17),(83,13)],[(19,16),(17,50),(12,72),(3,85)],
              [(29,32),(79,27),(74,58)],[(15,48),(96,41)],[(28,63),(77,57)],[(53,23),(51,57),(45,76),(31,89),(19,93)],
              [(47,66),(62,76),(81,88),(94,90)]]
        shen=[[(12,29),(17,65)],[(13,28),(81,21),(87,25),(79,64)],[(22,45),(78,40)],
              [(17,64),(81,59)],[(48,6),(49,96)]]
        ji=[[(27,5),(9,30),(22,32)],[(38,18),(14,52),(34,47)],[(31,42),(41,54)],
            [(12,67),(6,80)],[(23,61),(24,76)],[(33,59),(39,71)],
            [(43,20),(80,12),(68,39),(89,34),(78,59),(65,77),(47,91)],
            [(55,20),(50,52),(42,73),(30,87)],[(53,38),(60,56),(73,72),(86,83),(96,86)]]
        li=[[(43,8),(55,21)],[(18,36),(80,30)],[(26,48),(38,67)],[(69,42),(54,79)],
            [(6,85),(52,81),(94,80)]]
        for k,paths in enumerate([geng,shen,ji,li]):
            for path in paths:yield [((x-50)*.000757,(1.5-k)*.073+(50-y)*.000743) for x,y in path],.00413
    else:
        abc={
            'A':[[(0,98),(29,2),(62,98)],[(10,70),(52,70)]],
            'B':[[(3,98),(3,2),(26,2),(42,6),(48,13),(50,23),(47,36),(38,43),(22,48),(4,48)],
                 [(21,48),(42,52),(52,62),(54,75),(49,87),(37,95),(21,98),(3,98)]],
            'C':[[(54,11),(43,4),(28,2),(15,8),(6,22),(2,40),(3,65),(9,84),(19,94),(33,98),(45,95),(55,87)]],
            'E':[[(52,2),(3,2),(3,98),(54,98)],[(4,48),(42,48)]],
            'F':[[(3,98),(3,2),(57,2)],[(3,47),(43,47)]],
            'L':[[(4,2),(4,98),(53,98)]],
            'N':[[(3,98),(3,2),(57,98),(57,2)]],
            'O':[[(30+29*cos(k*pi/16),50+48*sin(k*pi/16)) for k in range(33)]],
            'R':[[(3,98),(3,2),(26,2),(43,5),(52,15),(53,28),(49,43),(40,50),(27,53),(4,53)],
                 [(22,53),(59,98)]],
            'S':[[(52,12),(43,4),(29,2),(16,5),(8,15),(8,29),(15,39),(44,57),(52,68),(53,82),(46,93),(32,98),(16,96),(4,87)]],
            'T':[[(0,2),(60,2)],[(30,2),(30,98)]],
            'V':[[(1,2),(29,98),(60,2)]],
            '1':[[(11,11),(32,2),(32,98)]],
            '9':[[(50,39),(43,55),(30,62),(17,59),(7,47),(6,25),(12,9),(28,2),(43,6),(51,20),(52,40),(44,63),(26,87),(11,98)]],
            '2':[[(5,21),(13,8),(29,2),(43,6),(52,16),(53,30),(47,45),(7,97),(55,97)]]}
        abc['0']=abc['O']
        rows=[('CLASS',.057,.057),('1920',-.057,.057)] if side==1 else [
              ('FACTA',.074,.055),('NON',.0,.033),('VERBA',-.071,.052)]
        for txt,zc,h in rows:
            for k,c in enumerate(txt):
                for path in abc[c]:
                    yield [((x-30+(k-(len(txt)-1)/2)*76)*h/100,zc+(50-y)*h/100.) for x,y in path],.00163

def carved_oval(side,origin,H,V,Q):
    """Carve intersecting strokes by uniting their tapered distance fields."""
    import numpy as np
    nx,ny=(245,291) if side in (0,3) else (255,277)
    s,t=np.meshgrid(np.linspace(-1.,1.,nx),np.linspace(-1.,1.,ny))
    u=.139*s*np.sqrt(1.-.5*t*t)
    v=.173*t*np.sqrt(1.-.5*s*s)
    depth=np.zeros_like(u)
    body=np.zeros_like(u)
    for path,r in glyphs(side):
        lo,hi=np.array(path).min(axis=0)-r*2,np.array(path).max(axis=0)+r*2
        idx=np.nonzero((u>=lo[0])&(u<=hi[0])&(v>=lo[1])&(v<=hi[1]))
        x,y=u[idx],v[idx]
        value=body[idx].copy()
        cut=depth[idx].copy()
        for k,((a,b),(c,d)) in enumerate(zip(path,path[1:])):
            f=np.clip(((x-a)*(c-a)+(y-b)*(d-b))/max(1e-9,(c-a)**2+(d-b)**2),0.,1.)
            dist=np.hypot(x-a-f*(c-a),y-b-f*(d-b))
            if side in (0,3):
                rad=r*(1.08-.44*np.maximum(1-3*f,0)*(k==0)-.26*np.maximum(3*f-2,0)*(k==len(path)-2))
            else:rad=r
            value=np.maximum(value,np.clip((rad-dist)/.0011+.35,0.,1.))
            cut=np.maximum(cut,np.maximum(0.,rad*1.11-dist)*.686)
        body[idx]=value;depth[idx]=cut
    q=.0034*(1.-(u/.139)**2-(v/.173)**2)-depth
    points=(np.array(origin)+np.asarray(H)*u[...,None]+np.asarray(V)*v[...,None]+np.asarray(Q)*q[...,None])
    me=bpy.data.meshes.new('Sundial engraving '+str(side))
    k=np.arange(ny*nx,dtype=np.int32).reshape(ny,nx)[:-1,:-1].ravel()
    ids=np.stack([k,k+1,k+nx+1,k+nx],axis=1).ravel().astype('i')
    me.vertices.add(nx*ny);me.vertices.foreach_set('co',points.astype('f').ravel())
    me.loops.add(len(ids));me.loops.foreach_set('vertex_index',ids)
    me.polygons.add(len(k));me.polygons.foreach_set('loop_start',np.arange(0,len(ids),4,dtype='i'))
    me.polygons.foreach_set('use_smooth',np.ones(len(k),dtype=bool))
    me.materials.append(marble('register'))
    me.update()
    # The recesses catch light, but the upper edge of each stroke has
    # lost more gilt than its centre. Keep this wear fixed to the carving.
    patina=.659+.133*np.sin(u*76.+v*17.)*np.cos(v*57.)+.065*np.sin(v*231.-u*83.)
    body*=patina*np.clip(.59+depth*166.,.58,1.)
    me.attributes.new('inlay','FLOAT','POINT').data.foreach_set('value',body.ravel().astype('f'))
    place(me,(0,0,0))

def quarter(x,y,side):
    f=Front(x,y,side*pi/2)
    a,b=f.c,f.s
    H=Vector((a,b,0));out=Vector((b,-a,0))
    V=(Vector((0,0,1))-out*.181).normalized()
    Q=H.cross(V)
    base=marble();fresh=marble('fresh');aged=marble('recess')
    z0=1.009
    o=Vector(f.xyz(0,.281,z0))
    def oval(rx,rz,d):
        return [o+H*(rx*c)+V*(rz*s)+Q*d for c,s in ring(96)]
    def profile(rows,m):
        pts=[p for row in rows for p in oval(*row)]
        mesh(pts,[(i*96+j,i*96+(j+1)%96,(i+1)*96+(j+1)%96,(i+1)*96+j)
            for i in range(len(rows)-1) for j in range(96)],m)
    profile([(.169,.194,-.087),(.158,.187,-.023),(.15,.183,-.006),
             (.144,.179,-.002),(.139,.173,.0),(.135,.169,-.002)],base)
    carving(oval(.142,.176,-.0015),.0029,aged,8,True)
    carving(oval(.147,.181,-.0046),.0047,fresh,9,True)
    carved_oval(side,o,H,V,Q)
    def width(z):
        return .185+.123*max(0,(1.36-z)/.686)**2.0
    def p(u,z,ext):
        return f.xyz(u,width(z)+ext,z)
    def stroke(pts,r,m=fresh):
        # Rounded, eroded ends turn into the relief. A flat end cap is
        # particularly obvious at the tips next to the Chinese inscription.
        radii=list(r) if isinstance(r,list) else [r]*len(pts)
        curve=[Vector(p(*v))for v in pts]
        for start in (0,-1):
            i=1 if start==0 else -2
            v=curve[start];radius=radii[start]
            t=(v-curve[i]).normalized()
            idx=0 if start==0 else len(curve)
            ext=[v+radius*(t*sin(a)-Q*.275*(1-cos(a))) for a in (.457,.919,1.248,1.551)]
            taper=[radius*cos(a) for a in (.457,.919,1.248,1.551)]
            curve[idx:idx]=ext[::-1] if start==0 else ext
            radii[idx:idx]=taper[::-1] if start==0 else taper
        curved(curve,radii,m)
    def leaf(s):
        # Folded marble leaf that flanks the top of the cartouche. Sculpt
        # the rib and both cavities into one cross section.
        verts=[]
        guide=[(.142,1.292,.002,.012),(.133,1.268,.008,.023),(.125,1.228,.012,.028),
                (.118,1.191,.019,.034),(.119,1.166,.019,.038),(.126,1.147,.016,.043),
                (.139,1.132,.014,.048),(.149,1.126,.009,.05),(.157,1.119,.004,.04),
                (.161,1.116,.001,.021)]
        for i,(u,z,w,r) in enumerate(guide):
            a=guide[max(0,i-1)];b=guide[min(len(guide)-1,i+1)]
            u0,v0=a[1]-b[1],b[0]-a[0]
            L=hypot(u0,v0);u0/=L;v0/=L
            for x,d in ((-1,-.31),(-.73,.23),(-.43,.032),(-.19,.183),(0,.536),
                        (.19,.221),(.33,.047),(.71,.263),(1.,-.38),(0.,-1.316)):
                verts.append(p(s*(u+w*x*u0),z+w*x*v0,r+w*d))
        mesh(verts,[(10*i+j,10*i+(j+1)%10,10*i+10+(j+1)%10,10*i+10+j)
                    for i in range(len(guide)-1)for j in range(10)],base)
    def cushion(u,z,ext,rx,rz,d,m):
        pos=Vector(p(u,z,ext))
        if side%2:ball(pos,(d,rx,rz),m,20)
        else:ball(pos,(rx,d,rz),m,20)
    for s in (-1,1):
        # Paired pencil rolls tracing the curved cant of each corner.
        heights=[.744+j*.025 for j in range(26)]
        for delta,off,r,m in [(-.024,-.016,.044,base),(-.045,.011,.012,fresh),(-.057,.012,.004,aged)]:
            carving([p(s*(width(z)+delta),z,off) for z in heights],r,m,14)
        stroke([(s*.242,.743,.032),(s*.248,.861,.022),(s*.196,1.028,.016),(s*.162,1.201,.029),
                (s*.156,1.285,.026),(s*.124,1.323,.042),(s*.092,1.313,.054),
                (s*.073,1.305,.061),(s*.056,1.311,.061),(s*.052,1.325,.053),
                (s*.058,1.334,.046),(s*.064,1.333,.038),(s*.067,1.329,.021)],
               [.023,.022,.016,.024,.021,.021,.019,.017,.014,.01,.008,.005,.002])
        # A volute at the foot and a second, smaller pair below the slab.
        for u,z,r,extra in [(.208,.763,.065,.052),(.056,1.331,.042,.039)]:
            cushion(s*u,z,extra-.028,r*1.101,r*1.086,.041,base)
            curve=[];radii=[]
            for j in range(62):
                t=j/61
                theta=(.766+2.32*t)*pi
                l=r*(1.-.83*t)
                curve.append(p(s*(u+l*cos(theta)),z+l*sin(theta),extra+.012*t))
                radii.append(r*(.263-.134*t))
            carving(curve,radii,fresh,18)
            for i in (0,-1):
                R=radii[i]
                ball(curve[i],(R,R,R*.964),fresh,16)
            cushion(s*u,z,extra+.015,r*.446,r*.44,r*.248,base)
        # Central acanthus under the capital, with a deep channel on each side.
        stroke([(s*.005,1.204,.031),(s*.051,1.215,.033),(s*.083,1.244,.043),
                (s*.071,1.289,.046),(s*.096,1.315,.025)],
               [.014,.019,.016,.012,.013],base)
        stroke([(s*.059,1.186,.004),(s*.076,1.207,.031),(s*.089,1.234,.024),
                (s*.085,1.256,.017),(s*.068,1.287,.031)],[.004,.01,.012,.014,.003])
        leaf(s)
        stroke([(s*.141,1.282,.007),(s*.124,1.242,.011),(s*.109,1.173,.029),
                (s*.117,1.146,.038),(s*.143,1.126,.044)],[.003,.007,.008,.007,.002],base)
        stroke([(s*.145,1.288,.019),(s*.129,1.235,.031),(s*.108,1.171,.034),
                (s*.132,1.141,.029)],[.0017,.0045,.0047,.0019],base)
        # Upper lip of the lower petals folds around the seal.
        stroke([(s*.042,.749,.041),(s*.124,.811,.062),(s*.161,.871,.068),
                (s*.16,.959,.069),(s*.145,1.003,.067),(s*.129,1.012,.064),
                (s*.12,.997,.059),(s*.133,.997,.063)],[.005,.011,.012,.008,.007,.004,.004,.003])
        stroke([(s*.067,.732,.041),(s*.122,.795,.053),(s*.167,.862,.058),
                (s*.163,.937,.067),(s*.158,.989,.066)],
               [.004,.011,.008,.004,.003],base)
        # Fold the short outer leaf back into the backing instead of
        # leaving a detached end in front of the sloping marble.
        stroke([(s*.103,.766,.067),(s*.112,.758,.073),(s*.131,.772,.074),
                (s*.133,.798,.061),(s*.192,.878,.035),(s*.192,.918,.036),
                (s*.184,.941,.032),(s*.172,.956,.023),(s*.159,.953,.005),
                (s*.152,.943,-.009)],
               [.004,.009,.01,.014,.015,.011,.008,.007,.005,.001])
        stroke([(s*.214,.822,.031),(s*.174,.857,.049),(s*.183,.918,.038),
                (s*.178,.937,.026),(s*.163,.939,.004),(s*.16,.927,-.006)],
               [.007,.016,.011,.008,.004,.002],base)
        stroke([(s*.201,.894,.003),(s*.204,.924,.009),(s*.197,.984,.008),
                (s*.184,1.036,.008),(s*.177,1.067,-.007)],
               [.01,.014,.013,.012,.004],base)
        cushion(s*.161,.824,.042,.009,.011,.012,base)
        cushion(s*.049,.775,.036,.023,.023,.021,fresh)
        # Old chips in the upper cornice.
        for j in range(5):
            f.box(s*(.037+.033*j),.21,.434,.004,.013,.036,aged)
    cushion(0,.775,.047,.026,.027,.024,fresh)
    cushion(0,1.258,.027,.064,.047,.037,base)
    for i in range(-3,4):
        t=i/3
        stroke([(.045*t,1.221,.031),(.054*t,1.246,.061-.023*t*t),(.045*t,1.285,.057-.017*t*t),
                (.033*t,1.304,.033)],[.004,.008,.006,.003],fresh)
    for j in range(9):
        u=(j-4)*.024
        stroke([(u-.008,.706,.023),(u-.009,.725,.037),(u,.731,.042),
                (u+.008,.727,.04),(u+.01,.711,.037),(u+.015,.709,.031)],.0048)
    for j in range(13):
        u=(j-6)*.0578
        cushion_center=f.xyz(u,.389,.216)
        shape=(.022,.013,.032) if side%2==0 else (.013,.022,.032)
        ball(cushion_center,shape,base,12)
        for zz in (.211,.355):
            path=[f.xyz(u+xx,.39,zz+dy) for xx,dy in [(-.026,.032),(-.023,-.012),
                     (-.019,-.023),(0,-.031),(.019,-.023),(.023,-.012),(.026,.032)]]
            carving(path,.0049,fresh,7)
    for j in range(38):
        u=(j-18.5)*.0203
        f.box(u,.404,.445,.0026,.003,.061,aged)

def shaft(x,y):
    main=marble();fresh=marble('fresh');foot=marble('foot')
    profile=[(.09,.419,.007),(.107,.417,.006),(.119,.405,.007),(.143,.399,.005),
             (.164,.397,.005),(.174,.387,.005),(.185,.386,.005),(.235,.386,.005),
             (.252,.383,.006),(.268,.37,.005),(.279,.366,.006),(.334,.366,.005),
             (.344,.385,.005),(.375,.392,.009),(.392,.391,.009),(.404,.399,.007),
             (.482,.401,.006),(.495,.393,.008),(.495,.33,.053),(.506,.318,.049),
             (.608,.319,.056),(.628,.312,.056),(.66,.304,.054),(.687,.303,.062),
             (.695,.305,.061),(.714,.322,.077),(.743,.32,.065),(.768,.302,.042)]
    for j in range(17):
        z=.79+.0371*j;w=.185+.123*max(0,(1.36-z)/.686)**2.0
        profile.append((z,w,.032))
    pts=[]
    for z,w,c in profile:
        for a,b in [(-w+c,-w),(w-c,-w),(w,-w+c),(w,w-c),(w-c,w),(-w+c,w),(-w,w-c),(-w,-w+c)]:
            pts.append((x+a,y+b,z))
    for i in range(len(profile)-1):
        m=foot if i in (0,2,4,8,9,10,13,18) else fresh if i in (1,3,12,14,16,17,21) else main
        mesh(pts[8*i:8*i+16],[(j,(j+1)%8,(j+1)%8+8,j+8) for j in range(8)],m)
    cap(x,y,1.373,.379,.379,.021,.004,marble('recess'))
    cap(x,y,1.389,.397,.397,.084,.0038,fresh)
    # Narrow veining and fissures, each drawn only on the side that bears it.
    cracks=[(0,[(-.041,.216,.489),(-.032,.209,.467),(-.026,.21,.423)]),
            (0,[(-.24,.319,.556),(-.24,.321,.524),(-.251,.321,.514),(-.261,.32,.498)]),
            (0,[(-.163,.221,1.158),(-.151,.227,1.145),(-.143,.224,1.133)]),
            (3,[(.066,.199,1.471),(.081,.201,1.46),(.076,.199,1.438),(.082,.199,1.404)])]
    for i,row in cracks:
        f=Front(x,y,i*pi/2)
        carving([f.xyz(*q) for q in row],.0013,'#716956',6)
    for i in range(4):quarter(x,y,i)
    finish('Class of 1920 · marble supports, volutes and beads')

def dialplate(x,y):
    stone=marble('plate')
    shadow=marble('recess')
    steel=mat('#91867c',.34,.71,.53)
    brass=mat('#a3865a',.46,.55,.51)
    incised=mat('#655f55',.82,0,.45)
    altitude=radians(40);az=radians(3.8)
    n=Vector((sin(az),cos(az),0))
    axis=Vector((0,0,sin(altitude)))+n*cos(altitude)
    up=Vector((0,0,cos(altitude)))-n*sin(altitude)
    # When reading from the north, the viewer's right hand is west.
    right=Vector((-cos(az),sin(az),0))
    ctr=Vector((x,y,1.609))
    def coord(r,u,t):return ctr+r*right+u*up+t*axis
    lathe(x,y,[(1.472,.133),(1.484,.127),(1.49,.108),(1.503,.096),(1.539,.079),(1.56,.065)],stone,42)
    for j in range(19):
        a=tau*j/19
        path=[(x+r*cos(a),y+r*sin(a),z) for z,r in [(1.483,.123),(1.494,.103),(1.51,.093),(1.535,.075)]]
        carving(path,[.004,.006,.008,.006],stone,8)
    for j in (-1,1):
        base=coord(.114*j,-.106,.015)
        cyl(base-axis*.024,base+axis*.022,.026,stone,24)
        c=base+axis*.023
        carving([c+.02*(right*cos(t)+up*sin(t))*(1-.071*t) for t in [k*.23 for k in range(45)]],
                .0028,stone,7)
    for z,t,r1,r2 in [(-.026,-.022,.151,.158),(-.022,.022,.158,.158),(.022,.028,.158,.153)]:
        cyl(ctr+z*axis,ctr+t*axis,r1,stone,112,r2)
    for s in (-1,1):
        o=ctr+axis*(.028 if s>0 else -.026)
        cyl(o,o+axis*s*.003,.0116 if s<0 else .0081,brass,12)
        cyl(o+axis*s*.003,o+axis*s*.005,.0067,steel,14)
    o=ctr+axis*.02807
    for r in [.094,.106,.127]:
        carving([o+right*(r*c)+up*(r*s) for c,s in ring(120)],.000503,incised,6,True)
    for j in range(24):
        a=j*tau/24
        radial=up*cos(a)+right*sin(a)
        d=.127 if j%2 else .106
        cyl(o+.094*radial,o+d*radial,.00051,incised,6)
        if j%2:continue
        across=right*cos(a)-up*sin(a)
        glyph=label('子丑寅卯辰巳午未申酉戌亥'[j//2],o+radial*.1164,.0165,incised,0,.00061)
        glyph.rotation_mode='QUATERNION'
        glyph.rotation_quaternion=Matrix((across,radial,axis)).transposed().to_quaternion()
    cyl(ctr-axis*.151,ctr+axis*.177,.00234,steel,16)
    cyl(ctr+axis*.177,ctr+axis*.208,.00234,steel,16,.00019)
    cyl(ctr-axis*.151,ctr-axis*.164,.00234,steel,16,.00026)
    finish('Equatorial dial · north-facing hour ring and polar gnomon')

def sundial(x,y):
    shaft(x,y)
    dialplate(x,y)
    # Broad flush-set slabs at the rim of the grass. Each has an eased joint.
    stone=granite('#918778',.467)
    block(x-2.094,x+2.094,y-.592,y+2.114,.0,.091,'#564e47')
    for i in range(6):
        for j in range(3):
            u=x+(i-2.5)*.698
            q=y-.592+(j+.5)*.902
            cap(u,q,.011,.696,.899,.082,.002,stone)
    for s in [-1,1]:
        a=x+s*1.505;b=y-.245
        cyl((a,b,.092),(a,b,.096),.125,'#463b34',36)
        cyl((a,b,.096),(a,b,.097),.112,mat('#96764b',.57,.36,.67),36)
    finish('Sundial · grey stone platform')
