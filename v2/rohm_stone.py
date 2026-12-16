"""Split gneiss memorial, with the lettering incised into the east-facing plane."""
from rohm_arch import *
from surfaces import photo,vec,tint
from mathutils.noise import noise

OX,OY=32.28,-25.13
WIDTH=1.434
ANGLE=radians(76.5)
LEAN=radians(6.42)
Z0=1.258

def ledge(u,d,z):
    x,y,_=se(u,d)
    return (x+OX,y+OY,z)

def marker(x,z,d=0.):
    """Coordinates in metres on the sloping face, d measured outwards."""
    q=(d*cos(LEAN)-(z-Z0)*tan(LEAN))
    c=ledge(1.732,.647,Z0)
    return (c[0]+x*cos(ANGLE)+q*sin(ANGLE),c[1]+x*sin(ANGLE)-q*cos(ANGLE),z+d*sin(LEAN))

def gneiss(faced=False):
    ma,nt,bs=base('Rohm · weathered gneiss','#918e87',.81,0)
    obj=vec(nt,None,1.)
    grain=vec(nt,obj,(6.14,6.51,2.88))
    # Soft folding distorts the vertical seams before mineral streaking.
    a=join(nt,obj,node(nt,'TexNoise',Scale=2.71,Detail=4.8,Roughness=.63))
    displaced=join(nt,grain,node(nt,'VectorMath'))
    displaced.operation='ADD'
    join(nt,vec(nt,a,1.46),displaced,0,1)
    f=join(nt,displaced,node(nt,'TexNoise',Scale=.76,Detail=6.45,Roughness=.592,Distortion=.32))
    palette=ramp(nt,f,'#696863','#d8d9d5',.29,.743)
    for p,col in [(.369,'#95948c'),(.449,'#aba9a3'),(.581,'#c3bfba'),(.642,'#cfcbc3')]:
        palette.color_ramp.elements.new(p).color=rgb(col)
    crease=join(nt,displaced,node(nt,'TexVoronoi',Scale=.864,Randomness=.886))
    crease.feature='DISTANCE_TO_EDGE'
    faults=ramp(nt,crease,(.41,.355,.315,1),(1.024,1.003,.988,1),.002,.057)
    base_colour=tint(nt,palette,faults,.17 if faced else .31)
    chips=photo(nt,'gravel_concrete_02',vec(nt,obj,1.66),boxmap=True)
    grained=tint(nt,base_colour,ramp(nt,chips,(.36,.361,.35,1),(1.64,1.59,1.51,1),.003,.341),.53 if faced else .68)
    fine=noise_tex(nt,164.38,3.5)
    contrast=ramp(nt,fine,(.28,.296,.33,1),(1.47,1.48,1.53,1),.307,.65)
    col=tint(nt,grained,contrast,.835)
    sep=join(nt,obj,node(nt,'SeparateXYZ'))
    tide=node(nt,'Math')
    tide.operation='MULTIPLY_ADD'
    join(nt,a,tide)
    tide.inputs[1].default_value=.34
    join(nt,sep,tide,2,2)
    damp=ramp(nt,tide,(.358,.328,.261,1),(1.003,1.008,1.033,1),.28,.586)
    join(nt,tint(nt,tint(nt,col,damp),((1.035,1.08,1.135,1) if faced else (1.01,1.012,1.,1))),bs)
    last=None
    for tex,amount,delta in [(f,.63,.020),(faults,.54,.011),(chips,.43,.008),(fine,.36,.004)]:
        rel=join(nt,tex,node(nt,'Bump',Strength=amount,Distance=delta*(.51 if faced else .79)),0,'Height')
        if last:join(nt,last,rel,0,'Normal')
        last=rel
    join(nt,last,bs,0,'Normal')
    return ma

def body(ma):
    # Perimeter, beginning just left of the inscription and ending at its right.
    # Each station gives the foot (u,d), top (u,d,z) and the outward bulge.
    base=-.096
    h=2.205
    def end(s,z):
        x,y,_=marker(s*WIDTH/2,z)
        return ((x-OX+y-OY)*SQ,(x-OX-y+OY)*SQ,z)
    def seam(s):
        return (*end(s,base)[:2],*end(s,h),0.)
    survey=[
        seam(-1),
        (1.082,.987,.973,.816,2.368,.11),
        (1.006,1.04,.898,.827,2.455,.029),
        (.932,.820,.837,.693,2.451,-.039),
        (.845,1.063,.787,.856,2.404,.072),
        (.782,1.016,.701,.878,2.474,.101),
        (.718,.948,.625,.771,2.466,.127),
        (.609,1.006,.537,.846,2.473,.026),
        (.484,1.088,.426,.825,2.508,.086),
        (.18,1.04,.079,.848,2.562,.017),
        (-.026,.954,-.063,.842,2.604,-.096),
        (-.157,1.122,-.266,.883,2.644,.003),
        (-.421,1.123,-.521,.936,2.777,.047),
        (-.872,1.096,-.886,.905,2.629,.028),
        (-1.18,1.048,-1.073,.827,2.556,.056),
        (-1.331,1.104,-1.312,.912,2.478,-.055),
        (-1.552,.843,-1.421,.838,2.438,.072),
        (-1.789,.946,-1.657,.796,2.392,.125),
        (-1.921,.941,-1.771,.775,2.283,.064),
        (-2.228,.872,-2.043,.668,2.146,.119),
        (-2.532,.621,-2.38,.463,1.722,.169),
        (-2.638,.206,-2.454,.126,1.518,.108),
        (-2.613,-.152,-2.467,-.158,1.306,.144),
        (-2.519,-.54,-2.363,-.483,1.721,.075),
        (-2.418,-.69,-2.21,-.614,1.882,.047),
        (-1.977,-.913,-1.941,-.748,2.109,.036),
        (-1.635,-.929,-1.509,-.883,2.326,.028),
        (-1.431,-1.031,-1.173,-.928,2.455,.083),
        (-.72,-1.074,-.573,-.881,2.532,.084),
        (-.37,-1.055,-.287,-.904,2.636,-.026),
        (-.188,-1.169,-.025,-.87,2.482,.063),
        (.312,-1.175,.272,-.866,2.329,.081),
        (.93,-1.057,.748,-.77,2.279,.062),
        (1.41,-1.063,1.342,-.792,2.363,.136),
        (1.97,-.816,1.756,-.621,2.324,.068),
        (2.344,-.627,2.041,-.476,2.198,.091),
        (2.526,-.213,2.196,-.165,2.031,.077),
        (2.563,.021,2.298,-.034,2.089,.041),
        seam(1),
    ]
    def rock(u,d,z):
        # A broad shear, two finer cuts and granular surface relief.
        n=lambda k:noise((u*5.1*k+5.6,d*4.7*k-2.81,z*1.96*k+12.93))
        return .053*n(.85)+.033*n(2.14)+.017*n(4.21)+.0067*n(9.86)
    def cut(t,v):return max(0,min(1,t/v))
    lines=[]
    for j,(a,b) in enumerate(zip(survey,survey[1:])):
        n=ceil(max(hypot(a[0]-b[0],a[1]-b[1]),hypot(a[2]-b[2],a[3]-b[3]))/.044)
        for k in range(n):
            lines.append(tuple(v+(w-v)*k/n for v,w in zip(a,b)))
    lines.append(survey[-1])
    # The inscription is a closed inset panel. Cap and side mesh meet along
    # its four edges. Irregular radially folded strands continue over the crest.
    ntop=27
    nside=59
    nw=len(lines)
    for t in series(33)[1:-1]:
        a,b=survey[-1],survey[0]
        lines.append(tuple(v+(w-v)*t for v,w in zip(a,b)))
    cols=len(lines)
    verts=[]
    faces=[]
    for j in range(nside+ntop+1):
        t=min(1,j/nside)
        f=max(0,(j-nside)/ntop)
        for k,(u0,d0,u1,d1,z1,b) in enumerate(lines):
            u=t*u1+(1-t)*u0
            d=t*d1+(1-t)*d0
            z=t*z1+(1-t)*base
            w=cut(min(k,nw-1-k),4) if k<nw else 0
            w=min(1,w+cut(f,.21))*(1-f)
            if f>0:
                a=pi*f*.499
                u=u*cos(a)-.325*(1-cos(a))
                d=d*cos(a)+.106*(1-cos(a))
                z=z+(2.70-z)*sin(a)
                z+=.041*sin(f*pi)
            d+=w*b*sin(t*pi)
            w*=cut(t,.18)
            if w>.0001:
                v=rock(u,d,z)*w
                dx=sin(3.12*u-1.3*z+2.71*d)
                dy=cos(.67*u+z-2.66*d)
                if d>.39 and u<-.95:
                    # An oblique fracture above the chamfer on the left foot.
                    d-=w*.373*exp(-27*(u+1.721-.26*z)**2-16*(z-.739+.126*u)**2)
                u+=v*(copysign(.47,u)+.266*dx)+.056*w*sin(3.72*z+1.824*u)
                d+=v*(copysign(1.,d)+.34*dy)
                z+=v*(.46+.286*dx+f*.59)
            verts.append(ledge(u,d,z))
            if j and (j>nside or k<nw-1):
                a=(j-1)*cols+k
                b=(j-1)*cols+(k+1)%cols
                if (j+2*k)%3:
                    faces.extend(((a,a+cols,b),(b,a+cols,b+cols)))
                else:
                    faces.extend(((a,a+cols,b+cols),(a,b+cols,b)))
    faces.append(tuple(reversed(range(len(verts)-cols,len(verts)))))
    mesh(verts,faces,ma)
    finish('Rohm · veined granite')
    return base,h

def inscription(ma,base,h):
    """Cut all glyphs in one planar Boolean, keeping their genuine counters."""
    ink=mat('#e31c33',.32,.022,.14)
    quad_front=[marker(x,z) for x,z in [(-WIDTH*.5,base),(WIDTH*.5,base),(WIDTH*.5,h),(-WIDTH*.5,h)]]
    quad_back=[marker(x,z,-.046) for x,z in [(-WIDTH*.5,base),(WIDTH*.5,base),(WIDTH*.5,h),(-WIDTH*.5,h)]]
    mesh(quad_back+quad_front,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],ma)
    panel=place(finish('Rohm · inscribed face',link=False),(0,0,0))
    glyphs=[]
    for i,c in enumerate('电子工程馆'):
        glyphs.append(label(c,marker(-.133,1.989-.292*i,.002),.322,ink,ANGLE,.016))
    for i,c in enumerate('清华罗姆'):
        glyphs.append(label(c,marker(.213,1.847-.232*i,.002),.195,ink,ANGLE,.016))
    for name,z in [('TSINGHUA-ROHM',.563),('ELECTRONIC ENGINEERING HALL',.454)]:
        glyphs.append(sign(name,marker(0,z,.002),.191,ink,ANGLE,.016))
    for g in glyphs:
        g.rotation_euler.x=pi/2-LEAN
        g.data.resolution_u=4
    graph=bpy.context.evaluated_depsgraph_get()
    for g in glyphs:
        evaluated=g.evaluated_get(graph)
        me=evaluated.to_mesh()
        mesh([g.matrix_world @ v.co for v in me.vertices],[tuple(poly.vertices) for poly in me.polygons],ink)
        evaluated.to_mesh_clear()
    for g in glyphs:
        cu=g.data
        bpy.data.objects.remove(g,do_unlink=True)
        bpy.data.curves.remove(cu)
    letters=place(finish('Rohm · type cutter',link=False),(0,0,0))
    mod=panel.modifiers.new('Recess painted glyphs','BOOLEAN')
    mod.operation='DIFFERENCE'
    mod.solver='EXACT'
    mod.material_mode='TRANSFER'
    mod.object=letters
    graph=bpy.context.evaluated_depsgraph_get()
    cut=bpy.data.meshes.new_from_object(panel.evaluated_get(graph),depsgraph=graph)
    cut.name='Rohm · engraved lettering'
    panel.modifiers.clear()
    before=panel.data
    panel.data=cut
    bpy.data.meshes.remove(before)
    cutter=letters.data
    bpy.data.objects.remove(letters,do_unlink=True)
    bpy.data.meshes.remove(cutter)

def outcrop():
    ma=gneiss()
    base,h=body(ma)
    inscription(gneiss(True),base,h)
    # Soft fill from the open street, just outside the close camera.
    light=bpy.data.lights.new("Rohm | street bounce","AREA")
    light.shape="DISK";light.size=5.2;light.energy=96
    o=bpy.data.objects.new(light.name,light)
    bpy.context.scene.collection.objects.link(o)
    o.location=marker(.58,3.18,3.06)
    o.rotation_euler=(Vector(marker(0,1.29))-o.location).to_track_quat("-Z","Y").to_euler()
    o.visible_glossy=False
