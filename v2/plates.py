"""Render the still cameras of a visit.py scene. Use after loading a single .blend."""
from pathlib import Path
import sys,os,bpy

dest,*frames=sys.argv[sys.argv.index('--')+1:]
scene=bpy.context.scene
region=scene.name.lower()
folder=Path(dest).resolve()/region
folder.mkdir(parents=True,exist_ok=True)
scene.render.resolution_percentage=75
scene.render.image_settings.color_depth='16'
scene.cycles.samples=int(os.environ.get('SPP',20))
scene.cycles.denoising_prefilter='ACCURATE'
scene.cycles.use_denoising=True
scene.cycles.denoising_use_gpu=False
scene.render.use_persistent_data=True
for n in range(*map(int,frames)) if frames else range(1,scene.frame_end+1):
    assert 1<=n<=scene.frame_end
    scene.frame_set(n)
    assert scene.camera.name.startswith('%02d'%n)
    dst=folder/('%02d.png'%n)
    if dst.exists():continue
    stage=dst.with_suffix('.part.png')
    scene.render.filepath=str(stage)
    bpy.ops.render.render(write_still=True)
    stage.replace(dst)
    print('Saved plate',region,n,scene.camera.name,flush=True)
