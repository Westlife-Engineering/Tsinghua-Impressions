"""Vegetation placement and fast spatial proxies."""
from studio import *
def proxies(plants):
    tones=dict(gold='#d8a647',amber='#a75432',pine='#263f31',cypress='#2d5237',
               poplar='#9c994e',green='#6a752f',plane='#9f732c',maple='#b54723',willow='#808534',locust='#999844')
    for x,y,z,h,k,w in plants:
        if k=='bush':
            ball((x,y,z+h*.43),(w*.5,w*.5,h*.55),'#687939',6)
            continue
        r=h*(.126 if k in ('cypress','poplar') else .20 if k in ('gold','pine') else .30)
        cyl((x,y,z-.12),(x,y,z+h*.90),h*.016,'#5a5045',8,.05)
        ball((x,y,z+h*.735),(r,r,h*.27),tones.get(k,'#6d7632'),8)
    finish('Tree envelopes')

from arbour import forms,generate,breeze,DATA
from timeline import TAKES

@lru_cache(None)
def grown(asset):
    with bpy.data.libraries.load(str(DATA/(asset+'.blend')),link=False) as (src,dst):
        dst.objects=src.objects
    ob=dst.objects[0]
    result=ob.data,ob.dimensions.z
    bpy.data.objects.remove(ob,do_unlink=True)
    return result

stations=None

def cameras(shot):
    if stations is not None:return stations
    # Fixed shot-wide LOD from the union of camera positions, including during a turn.
    sc=bpy.context.scene
    if shot not in TAKES:return [(0.,0.)]
    c=sc.camera
    old=c.location.copy(),c.rotation_quaternion.copy(),c.data.lens,c.data.shift_y
    import importlib
    module=importlib.import_module(TAKES[shot][0])
    route=[]
    for t in [0,.25,.5,.75,1]:
        module.camera(shot,t)
        route.append(tuple(c.location[:2]))
    c.location,c.rotation_quaternion,c.data.lens,c.data.shift_y=old
    return route

def motion(objects,xy,dist,h,rigid,phase,flex,n_frames,group):
    # Small rotations of branch sectors around a common stem. Geometry and cast shadows move together.
    x,y=xy
    if dist>65 or os.getenv('WIND')=='0' or not flex:return
    max_bend=flex*float(os.getenv('WIND','1.'))/(h**.41)
    for o in objects:
        if o is None:continue
        base=o.rotation_euler.z
        for tick in range(-5,n_frames+9,4 if dist<24 else 7):
            sec=tick/24.
            gust=breeze(sec,x+sin(group)*1.72,y+cos(group)*1.46)
            fast=sin(7.71*sec+phase+group*2.)+.41*sin(11.67*sec-.441*group+phase)
            pulse=gust+fast*(.173 if not rigid else .053)
            across=.218*sin(3.61*sec-.317*x+.415*y+phase)
            # Euler XYZ. Express the prevailing ENE wind in the instance's own frame.
            east=.75*cos(base)+.65*sin(base)
            north=.65*cos(base)-.75*sin(base)
            o.rotation_euler.x=-max_bend*(north*pulse-east*across)
            o.rotation_euler.y=max_bend*(east*pulse+north*across)
            o.rotation_euler.z=base+max_bend*.473*(fast*.241+across)
            o.keyframe_insert(data_path='rotation_euler',frame=tick)
        o.rotation_euler.z=base

def flutter(o,phase,n_frames):
    # In addition to the common drift of a whole tree a blade rocks on its petiole.
    import numpy as np
    if not o or o.data.shape_keys or os.getenv('WIND')=='0' or os.getenv('FLUTTER','1')=='0':return
    me=o.data
    base=o.shape_key_add(name='Rest')
    co=np.empty(len(me.vertices)*3,dtype='f')
    me.vertices.foreach_get('co',co)
    co=co.reshape((-1,3))
    flex=me.attributes.get('hinge')
    if not flex:return
    delta=np.empty(co.size,dtype='f')
    flex.data.foreach_get('vector',delta)
    delta=delta.reshape((-1,3))
    for h in [0,1]:
        wind=o.shape_key_add(name='Rustle %d'%h,from_mix=False)
        wind.slider_min=-1;wind.slider_max=1
        alt=np.cos(co[:,0]*3.111+co[:,1]*1.764-co[:,2]*5.738+h*pi*.5)
        wind.data.foreach_set('co',(co+delta*alt[:,None]).ravel())
        for tick in range(-4,n_frames+9,2):
            t=tick/24.
            wind.value=float(os.getenv('WIND','1'))*(.49*sin(t*9.71+phase+h*pi*.5)+.21*sin(t*13.29+phase+h*2.3)+.21*sin(t*6.32-h*2.4))
            wind.keyframe_insert(data_path='value',frame=tick)
    me.attributes.remove(flex)
def populate(plants,shot):
    mode=os.getenv('TREES','proxy')
    if mode=='none':return
    if mode=='proxy':return proxies(plants)
    sc=bpy.context.scene
    route=cameras(shot);length=TAKES.get(shot,(None,120))[1]
    frequencies={}
    for x,y,z,h,kind,w in plants:
        seed=round(x*171.8)+round(y*2931.41)+round(h*95)
        R=random.Random(seed)
        dist=min(hypot(x-a,y-b) for a,b in route)
        if kind not in forms:kind='green'
        lod=2 if dist<19.+.29*h else 1 if dist<64.+.35*h else 0
        if mode=='study':lod=min(lod,1)
        if os.getenv('LOD') is not None:lod=int(os.environ['LOD'])
        if not lod:
            kind={'pagoda':'green','sapling':'green','sparse':'gold','ginkgo':'gold','crooked':'pine','amber':'plane','locust':'plane','maple':'plane','willow':'plane'}.get(kind,kind)
        angle=R.uniform(0,tau)
        if kind=='crooked':angle=0
        if kind=='sparse':angle=0 if x<31.75 else pi
        sx=R.uniform(.906,1.122);sy=R.uniform(.88,1.07)
        phase=R.random()*tau
        pos=(x,y,z)
        special=mode!='custom' and (kind in ('green','sapling') and h<10 or kind=='pine' and h<13)
        if mode=='hybrid':special=kind in ('green','pine')
        if special and (mode=='hybrid' or (dist<48 and R.random()<.53)):
            con=kind=='pine'
            base,scale=grown('pine_sapling_medium' if con else 'tree_small_02')
            q=h/scale
            if kind=='sapling':sx*=.601;sy*=.607
            unit=place(base,(x,y,z-.046),angle,(sx*q,sy*q,q))
            motion([unit],pos[:2],dist,h,True,phase,.0084,length,0.)
            continue
        age=R.uniform(.04,.99)
        if kind=='poplar':
            num=(2,4,5)[lod]
            variant=(seed%5)%num
            sx*=R.uniform(.84,1.078);sy*=R.uniform(.87,1.09)
        else:
            num=(1,2,3)[lod]
            variant=(seed%3)%num
        if kind in ('crooked','pagoda','willow'):variant=0
        stem,outer,height,branch=generate(kind,variant,lod)
        if (kind,variant,lod) not in frequencies:
            print('Plant',kind,variant,lod,len(stem.polygons)+sum(len(m.polygons) for pair in outer for m in pair if m),flush=True)
        frequencies[kind,variant,lod]=1
        factor=h/height;scale=(factor*sx,factor*sy,factor)
        if kind=='pine' and 52<x<108 and -51<y<-30:
            from third import pine_clearance
            stem,outer=pine_clearance(x,y,z,angle,scale,stem,outer)
        trunk=place(stem,pos,angle,scale)
        flex=.0278 if kind in ('poplar','locust','gold','sparse','plane','green') else .021
        if kind=='willow':flex=.0431
        # Small displacement of the rooted tree. Secondary sway about the stem
        # stays below the branch diameter at its attachment.
        drift=flex*.719
        motion([trunk],pos[:2],dist,h,True,phase,drift,length,0.)
        for j,pair in enumerate(outer):
            objects=[place(m,pos,angle,scale) for m in pair if m]
            for o in objects:o.color=(age,age,age,1.)
            motion(objects,pos[:2],dist,h,True,phase,drift,length,0.)
            if lod==2 and dist<18 and pair[1] and not kind in ('pine','crooked','cypress'):
                flutter(objects[-1],phase+1.358*j,length)
    sc.frame_set(sc.frame_current)
