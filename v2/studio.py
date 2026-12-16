"""Shared metric construction kit for the second edition. Blender 5.2."""
import os,random,bpy
from math import *
from mathutils import Vector,Quaternion
from functools import lru_cache
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parent
import sys
sys.path.insert(1,str(root))
def rgb(c,s=1):
    if not isinstance(c,str):return c
    v=bytes.fromhex(c.lstrip('#'))
    return tuple(s*((x/255+.055)/1.055)**2.4 for x in v[:3])+(1.,)
def node(nt,typ,**kw):
    ob=nt.nodes.new('ShaderNode'+typ)
    for k,v in kw.items():ob.inputs[k.replace('_',' ')].default_value=v
    return ob
def join(nt,a,b,i=0,j=0):
    nt.links.new(a.outputs[i],b.inputs[j])
    return b
def ramp(nt,a,c1,c2,start=.2,end=.8):
    r=join(nt,a,node(nt,'ValToRGB'))
    for v,c,p in zip(r.color_ramp.elements,[c1,c2],[start,end]):
        v.color=rgb(c);v.position=p
    return r
def base(name,col,r,m):
    ma=bpy.data.materials.new(name);ma.use_nodes=True
    nt=ma.node_tree;bs=nt.nodes.get('Principled BSDF')
    ma.diffuse_color=bs.inputs[0].default_value=rgb(col)
    bs.inputs['Roughness'].default_value=r;bs.inputs['Metallic'].default_value=m
    return ma,nt,bs
def noise_tex(nt,f,det=4):
    return join(nt,node(nt,'TexCoord'),node(nt,'TexNoise',Scale=f,Detail=det,Roughness=.63),'Object')
def bump(nt,bs,a,amount=.25,d=.004):
    b=join(nt,a,node(nt,'Bump',Strength=amount,Distance=d),0,'Height')
    join(nt,b,bs,0,'Normal')
@lru_cache(None)
def mat(hexcolor,rough=.65,metal=0,noise=0):
    ma,nt,bs=base(str(hexcolor),hexcolor,rough,metal)
    if noise:
        a=noise_tex(nt,1.25,7)
        join(nt,ramp(nt,a,rgb(hexcolor,1-.32*noise),rgb(hexcolor,1+.21*noise),.29,.7),bs)
        bump(nt,bs,noise_tex(nt,40,3),.28*noise,.006)
    return ma
@lru_cache(None)
def glass(hexcolor='#394e59',rough=.085):
    ma,nt,bs=base('Glazing '+hexcolor,hexcolor,rough,.38)
    bs.inputs['Coat Weight'].default_value=.6
    bs.inputs['Coat Roughness'].default_value=rough
    bs.inputs['IOR'].default_value=1.95
    bump(nt,bs,noise_tex(nt,.43,1),.55,.027)
    return ma
@lru_cache(None)
def brick(hexcolor,w=.26,h=.072):
    ma,nt,bs=base('Running bond '+hexcolor,hexcolor,.8,0)
    v=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    uv=node(nt,'CombineXYZ')
    a=node(nt,'Math');a.operation='ADD'
    join(nt,v,a,0,0);join(nt,v,a,1,1)
    join(nt,a,uv);join(nt,v,uv,2,1)
    tex=node(nt,'TexBrick',Scale=1,Brick_Width=w,Row_Height=h,Mortar_Size=min(.006,h*.062),Mortar_Smooth=.55)
    tex.inputs[1].default_value=rgb(hexcolor,.62);tex.inputs[2].default_value=rgb(hexcolor,1.32)
    tex.inputs[3].default_value=rgb('#aa9988',.66)
    join(nt,uv,tex)
    a=node(nt,'MixRGB');a.blend_type='MULTIPLY';a.inputs[0].default_value=.49
    join(nt,tex,a,0,1);join(nt,ramp(nt,noise_tex(nt,3),(.34,.29,.24,1),(1.45,1.4,1.38,1)),a,0,2);join(nt,a,bs)
    b=join(nt,tex,node(nt,'Bump',Strength=.46,Distance=.005),1,'Height');b.invert=True
    join(nt,b,bs,0,'Normal')
    return ma
@lru_cache(None)
def asphalt():
    from surfaces import ground
    return ground("tarmac")

def stone(hexcolor='#aea79c'):return mat(hexcolor,.81,0,.73)
@lru_cache(None)
def grass():
    from surfaces import ground
    return ground("lawn")

V,F,I,M=[],[],[],{}
def mesh(verts,faces,m):
    k=len(V);V.extend(verts)
    F.extend([tuple(k+i for i in f) for f in faces]);I.extend([M.setdefault(m,len(M))]*len(faces))
def face(pts,m):
    F.append(tuple(range(len(V),len(V)+len(pts))));V.extend(pts);I.append(M.setdefault(m,len(M)))
def finish(name='Campus',link=True):
    if not V:return
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],F)
    for m in M:me.materials.append(mat(m) if isinstance(m,str) else m)
    me.polygons.foreach_set('material_index',I);me.update()
    V.clear();F.clear();M.clear();I.clear()
    if link:place(me,(0,0,0))
    return me
def place(me,p,rz=0,s=(1,1,1)):
    ob=bpy.data.objects.new(me.name,me);bpy.context.scene.collection.objects.link(ob)
    ob.location=p;ob.rotation_euler.z=rz;ob.scale=s
    return ob
_faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
_signs=[(-1,-1),(1,-1),(1,1),(-1,1)]
def box(p,size,m,rz=0):
    x,y,z=p;w,d,h=size;c=cos(rz)*.5;s=sin(rz)*.5
    mesh([(x+i*w*c-j*d*s,y+i*w*s+j*d*c,z+t*h) for t in (-.5,.5) for i,j in _signs],_faces,m)
def basis(a,b):
    v=(Vector(b)-Vector(a)).normalized()
    u=Vector((-v.y,v.x,0)).normalized() if abs(v.z)<.999999 else Vector((1,0,0))
    return u,v.cross(u)
def beam(a,b,w,d,m):
    u,v=basis(a,b)
    mesh([Vector(p)+i*w*.5*u+j*d*.5*v for p in (a,b) for i,j in _signs],_faces,m)
@lru_cache(None)
def ring(n):return [(cos(t*tau/n),sin(t*tau/n)) for t in range(n)]
def cyl(a,b,r,m,n=16,r2=None):
    u,v=basis(a,b)
    mesh([Vector(p)+R*(u*c+v*s) for p,R in ((a,r),(b,r if r2 is None else r2)) for c,s in ring(n)],
    [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
def ball(center,size,m,n=12):
    x,y,z=center;a,b,c=size
    q=n//2
    mesh([(x+a*co*sin(i*pi/q),y+b*si*sin(i*pi/q),z-c*cos(i*pi/q)) for i in range(q+1) for co,si in ring(n)],
     [(i*n+j,i*n+(j+1)%n,i*n+(j+1)%n+n,i*n+j+n) for i in range(q) for j in range(n)],m)
@lru_cache(None)
def font():return bpy.data.fonts.load(str(root/'fonts'/'Ma.ttf'))
def label(text,center,height,m,rz=0,depth=.025):
    cu=bpy.data.curves.new(text,'FONT');cu.body=text;cu.font=font();cu.align_x='CENTER';cu.align_y='CENTER'
    cu.size=height;cu.extrude=depth*.5;cu.resolution_u=5;cu.materials.append(mat(m) if isinstance(m,str) else m)
    ob=place(cu,center,rz);ob.rotation_euler.x=pi/2
    return ob
def look(eye,target,lens=32,roll=0,shift=None):
    if shift is not None:bpy.context.scene.camera.data.shift_y=shift
    cam=bpy.context.scene.camera;cam.location=eye;cam.data.lens=lens
    cam.rotation_mode='QUATERNION'
    cam.rotation_quaternion=(Vector(target)-Vector(eye)).to_track_quat('-Z','Y')@Quaternion((0,0,1),roll)
def sun(vec):
    bpy.data.objects['Afternoon'].rotation_euler=Vector(vec).to_track_quat('Z','Y').to_euler()
def setup():
    sc=bpy.context.scene
    for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
    sc.camera=place(bpy.data.cameras.new('November'),(0,0,0));sc.camera.data.clip_end=1400;sc.camera.data.clip_start=.045
    la=bpy.data.lights.new('Afternoon','SUN');la.energy=6.2;la.color=(1,.81,.58);la.angle=.022
    place(la,(0,0,55));sun((-.5,-.8,.72))
    wo=sc.world=bpy.data.worlds.new('Porcelain sky');wo.use_nodes=True;nt=wo.node_tree
    bg=nt.nodes.get('Background')
    tc=node(nt,'TexCoord');sep=join(nt,tc,node(nt,'SeparateXYZ'),'Normal')
    elev=node(nt,'Math');elev.operation='MULTIPLY';elev.inputs[1].default_value=-1;join(nt,sep,elev,2)
    sky=ramp(nt,elev,(1.65,1.84,2.12,1),(.085,.33,.91,1),0,.63)
    pt=sky.color_ramp.elements.new(.24);pt.color=(.32,.76,1.54,1)
    a=join(nt,tc,node(nt,'VectorMath'),'Normal');a.operation='MULTIPLY';a.inputs[1].default_value=(3.,3.,16.)
    nu=join(nt,a,node(nt,'TexNoise',Scale=2,Detail=6))
    vapour=ramp(nt,nu,(0,0,0,1),(.85,.8,.75,1),.54,.75)
    mix=node(nt,'MixRGB');mix.blend_type='ADD';mix.inputs[0].default_value=.62
    join(nt,sky,mix,0,1);join(nt,vapour,mix,0,2)
    dim=node(nt,'MixRGB');join(nt,node(nt,'LightPath'),dim,'Is Diffuse Ray');join(nt,mix,dim,0,1)
    dim.inputs[2].default_value=(.49,.63,.9,1)
    join(nt,dim,bg)
    sc.view_settings.look='AgX - Medium High Contrast'
    sc.view_settings.exposure=-.32
    sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=2;sc.cycles.sample_clamp_indirect=3
    sc.cycles.use_adaptive_sampling=False;sc.cycles.use_animated_seed=False
    sc.render.use_persistent_data=True
    sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.fps=24
    sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB';sc.render.image_settings.compression=12
    sky_choice=os.getenv('SKY','november')
    if sky_choice!='old':
        from daylight import daylight
        daylight(sc,sky_choice)
    random.seed(631)
from grove import bike,litter as _old_litter
def litter(*args,**kwargs):
    if undergrowth():
        import understory
        return understory.litter(*args,**kwargs)
    return _old_litter(*args,**kwargs)
# The seed stream for landscape assets must be independent of their LOD.
_plants=[]
def tree(x,y,h=12,kind='gold',z=0):
    _plants.append((x,y,z,h,kind,0))
def bush(x,y,w=2,h=1,z=0):
    _plants.append((x,y,z,h,'bush',w))
def undergrowth():
    value=os.getenv('UNDERSTORY','0')
    return value!='0' and os.getenv('TREES')!='none' and (here/'understory.py').is_file()
def grow(shot=''):
    if not _plants:return
    import canopy
    bushes=[plant for plant in _plants if plant[4]=='bush']
    trees=[plant for plant in _plants if plant[4]!='bush']
    if undergrowth():
        import understory
        understory.populate(bushes, trees, shot)
        finish('Shrubs and understory')
    elif bushes and os.getenv('TREES')!='none':
        canopy.proxies(bushes)
    canopy.populate(trees,shot)
    _plants.clear()
def slab(points,z0,z1,m):
    """Counter-clockwise footprint, arbitrary convex or concave outline."""
    n=len(points)
    mesh([(x,y,z) for z in (z0,z1) for x,y in points],
         [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
def block(x0,x1,y0,y1,z0,z1,m):
    box(((x0+x1)*.5,(y0+y1)*.5,(z0+z1)*.5),(abs(x1-x0),abs(y1-y0),abs(z1-z0)),m)
def quad(p,q,r,s,m):
    face((p,q,r,s),m)
def lintel(a,b,z0,z1,d,m):
    x,y=a;u,v=b
    box(((x+u)/2,(y+v)/2,(z0+z1)/2),(hypot(x-u,y-v),d,z1-z0),m,atan2(v-y,u-x))

@lru_cache(None)
def hei():
    return bpy.data.fonts.load(str(here/'art'/'Hei.otf'))
def sign(text,center,height,m,rz=0,depth=.008):
    ob=label(text,center,height,m,rz,depth)
    ob.data.font=hei()
    return ob
