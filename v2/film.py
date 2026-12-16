"""blender -b ... -P v2/film.py -- shot [fractions | --frames start end step | --views keys...]"""
import sys, os, importlib, time, json
from pathlib import Path
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder))
from studio import *
from timeline import *
os.environ.setdefault('TREES','full')
os.environ.setdefault('UNDERSTORY','1')
os.environ.setdefault('PATINA','1')
args=sys.argv[sys.argv.index('--')+1:]
shot=args.pop(0)
os.environ['PARK_DETAIL']='1' if shot=='ride' else '0'
saved=os.getenv('SOURCE_BLEND')
views='--views' in args
animation='--frames' in args
bake=os.getenv('SAVE_BLEND')
out=Path(os.environ.get('OUT',root/'work'/'tests')).resolve()
out.mkdir(parents=True,exist_ok=True)
default,duration=TAKES.get(shot,(shot,120))
name=os.getenv('MODULE',default)
cam_log=[]
def pose(u):
    cam=sc.camera
    cam.data.shift_x=cam.data.shift_y=0
    module.camera(shot,max(0,min(1,u)))
    from cinematography import focus
    focus(shot,u)
def bake_camera():
    cam=sc.camera
    sc.frame_start=-1
    sc.frame_end=duration
    sc.frame_set(0)
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
    prior=None
    for f in range(-1,duration+1):
        # Continue the velocity beyond the edit point. Clamping to the first
        # or last frame holds the camera still for half of the exposure.
        if f==-1 or f==duration:
            def snapshot(j):
                pose(j/(duration-1))
                return (cam.location.copy(),cam.rotation_quaternion.copy(),cam.data.lens,
                        cam.data.shift_y,cam.data.dof.focus_distance)
            a,b=(0,1) if f<0 else (duration-1,duration-2)
            p,q,l,s,d=snapshot(a)
            P,Q,L,S,D=snapshot(b)
            cam.location=2*p-P
            cam.rotation_quaternion=(q @ Q.inverted()) @ q
            cam.data.lens=2*l-L
            cam.data.shift_y=2*s-S
            cam.data.dof.focus_distance=2*d-D
        else:pose(f/(duration-1))
        if prior is not None and cam.rotation_quaternion.dot(prior)<0:
            cam.rotation_quaternion.negate()
        prior=cam.rotation_quaternion.copy()
        for obj,paths in ((cam,('location','rotation_quaternion')),(cam.data,('lens','shift_x','shift_y','dof.focus_distance'))):
            for prop in paths:obj.keyframe_insert(data_path=prop,frame=f)
    sc.frame_set(0)
if not saved:
    setup()
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.use_denoising=os.getenv('DENOISE','1')!='0'
sc.cycles.denoiser='OPENIMAGEDENOISE'
sc.cycles.denoising_use_gpu=False
sc.cycles.denoising_prefilter=os.getenv('PREFILTER','ACCURATE')
sc.cycles.samples=int(os.getenv('SPP',20 if animation or bake else 4))
sc.render.resolution_percentage=int(os.getenv('PCT',100 if animation or bake else 40))
sc.render.image_settings.color_depth=os.getenv('DEPTH','8')
sc.render.use_motion_blur=(animation or bool(bake) or bool(os.getenv('MOTION'))) and float(os.getenv('SHUTTER','.38'))>0
sc.render.motion_blur_shutter=float(os.getenv('SHUTTER','.38'))
sc.cycles.filter_width=float(os.getenv('FILTER','1.5'))
sc.cycles.use_animated_seed=os.getenv('ANIMSEED')=='1'
sc.render.use_persistent_data=True
sc.render.fps=24
if not saved:
    module=importlib.import_module(name)
    module.build()
    finish(name)
    if animation or bake or (os.getenv('MOTION') and not views):bake_camera()
    if os.getenv("PATINA","1")!="0":
        from patina import treat
        treat(shot)
    grow(shot)
    if os.getenv('AZ'):
        a=radians(float(os.environ['AZ']))
        sun((-sin(a),-cos(a),tan(radians(float(os.getenv('ALT','31'))))))
    sc.view_settings.exposure+=float(os.getenv('EV','0'))
    sc.view_settings.look=os.getenv("AGX",sc.view_settings.look)
    if float(os.getenv("AIR","0.093"))>0:
        from daylight import aerial
        aerial(sc,float(os.getenv("AIR","0.093")))
    print('Built',shot,len(bpy.data.objects),'objects,',sum(len(me.polygons) for me in bpy.data.meshes),'unique faces',flush=True)
    if bake:
        bpy.ops.file.pack_all()
        bpy.ops.wm.save_as_mainfile(filepath=str(out/(shot+'.blend')),compress=True)
        if not args:sys.exit(0)
if views:
    stations=module.views()
    keys=args[1:] or list(stations.keys())
elif animation:keys=range(*map(int,args[1:]))
else:keys=list(map(float,args)) or [0.]
def shoot(key):
    if views:
        sc.camera.data.shift_y=0
        look(*stations[key]);tag=str(key)
    elif animation:
        sc.frame_set(key)
        tag='%04d'%key
    else:
        if saved or os.getenv('MOTION'):
            sc.frame_set(round(key*(duration-1)))
        else:pose(key)
        tag='%g'%key
    path=out/(shot+'_'+tag+'.png')
    if animation and path.exists():return
    lock=None
    if animation and 'DISTRIBUTE' in os.environ:
        lock=path.with_suffix('.lock')
        try:lock.touch(exist_ok=False)
        except FileExistsError:return
    try:
        if animation and path.exists():return
        cam=sc.camera
        print('Exposure',path.name,tuple(round(v,3) for v in cam.location),round(cam.data.lens,2),flush=True)
        tmp=path.with_suffix('.%d.part.png'%os.getpid())
        sc.render.filepath=str(tmp)
        start=time.monotonic()
        bpy.ops.render.render(write_still=True)
        tmp.replace(path)
        print('Wrote',path.name,'%.2fs'%(time.monotonic()-start),flush=True)
    finally:
        if lock is not None:lock.unlink(missing_ok=True)
for key in keys:shoot(key)
