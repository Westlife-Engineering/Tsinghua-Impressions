"""blender -b -t 4 -P shoot.py -- scene [preview seconds ... | --frames start stop step]"""
import sys,os,importlib,time
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from studio import *
args=sys.argv[sys.argv.index('--')+1:]
name=args.pop(0)
scene=importlib.import_module(name)
setup()
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.use_denoising=True
sc.cycles.denoiser='OPENIMAGEDENOISE'
final='--frames' in args
out=Path(os.getenv('OUT',str(here.parent/'tmp'))).resolve()
out.mkdir(parents=True,exist_ok=True)
sc.render.resolution_percentage=int(os.getenv('PCT',100 if final else 42))
target={'gate':10,'library':8,'ride':14,'rohm':10}
sc.cycles.samples=int(os.getenv('SPP',target[name] if final else 3))
if name=='ride' and final:sc.cycles.denoising_prefilter='FAST'
scene.build()
finish()
print('Set ready',name,len(bpy.data.objects),flush=True)
# Bake evaluated poses. Extra keys isolate the two cuts from the shutter.
if final or os.getenv('SAVE_BLEND'):
    cam=sc.camera
    sc.frame_start=0
    sc.frame_end={'gate':383,'library':107,'ride':299,'rohm':179}[name]
    cuts={'gate':[216],'ride':[180]}.get(name,[])
    sc.render.use_motion_blur=True
    sc.render.motion_blur_shutter=.42 if name=='ride' else .35
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
    for f in sorted(list(range(sc.frame_end+1))+[c-u for c in cuts for u in (.55,.45)]):
        scene.camera((ceil(f) if f%1 and f%1>.5 else f)/24)
        cam.keyframe_insert(data_path='location',frame=f)
        cam.keyframe_insert(data_path='rotation_quaternion',frame=f)
        cam.data.keyframe_insert(data_path='lens',frame=f)
        cam.data.keyframe_insert(data_path='shift_y',frame=f)
    sc.frame_set(0)
if os.getenv('SAVE_BLEND'):
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(out/(name+'.blend')),compress=True)
if final:
    times=[f/24 for f in range(*map(int,args[1:]))]
else:times=list(map(float,args)) or [0.]
for t in times:
    path=out/(name+('_%04d'%round(t*24) if final else '_%g'%t)+'.png')
    if final and path.exists():continue
    if final and os.getenv('DISTRIBUTE'):
        lock=path.with_suffix('.lock')
        try:lock.touch(exist_ok=False)
        except FileExistsError:continue
        if path.exists():
            lock.unlink()
            continue
    if final:sc.frame_set(round(t*24))
    else:scene.camera(t)
    print('Camera',t,tuple(sc.camera.location),flush=True)
    sc.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
    if final and os.getenv('DISTRIBUTE'):lock.unlink()
