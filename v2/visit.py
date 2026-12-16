"""Build self-contained, navigable Blender scenes, separate from the moving cameras.
blender -b --factory-startup -P v2/visit.py -- teaching work/tour
"""
import os,sys,importlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from studio import *
from timeline import TAKES

ROUTES={
    'historic':('gate', '''gateFront gateThroat gateBack westOpening crossWest notice
        firstDoor firstHall rideNorth crossing xuetang second dialFront dialPlate dialBack
        lawnSW reverse science steps hallFront westStairs class48 motto balcony doors
        neck sideWest hallBack hydraulic quadrangle'''),
    'teaching':('ride', '''intersection parking canosteps gable upper landing doorOnLeft
        slope southwest lawn portal south laboratory fourthcorner fourth north
        lookWest lookEast ridefront thirdroad reversepark westapproach stairBack
        thirdturn bridge3 courtwalk gate35 basement brickfloor thirdin thirdout
        southstair rear3 northlane sixfull sixacross bclink oldtrees bridgeA sixfront
        sixstairs halfB sixgate sixhall sixout downB bevel east6 lectureplan'''),
    'electronics':('rohm', '''south street november rock stone letters rockback
        returns parking entry landing inside foyer back ramp plaque east
        trees bridge court west''')
}

def build(region,out):
    shot,order=ROUTES[region]
    keys=order.split()
    os.environ.update(TREES='full',UNDERSTORY='1',PATINA='1',WIND='0',FLUTTER='0',VISITING='1',PARK_DETAIL='1')
    for key in ('SECTION','MODULE','BLOCKOUT'):
        os.environ.pop(key,None)
    module=importlib.import_module(TAKES[shot][0])
    setup()
    sc=bpy.context.scene
    sc.unit_settings.system='METRIC'
    sc.unit_settings.scale_length=1
    points=module.views()
    if region=='teaching':
        points.update(
            lookEast=((7.61,-77.2,1.67),(33.,-77.,4.2),22.5),
            lookWest=((7.61,-77.2,1.67),(-29.,-76.,5.4),22.5),
            stairBack=((32.56,-45.23,4.12),(10.,-45.42,1.13),21.5),
            halfB=((143.51,-13.7,2.96),(149.74,-13.7,4.21),21.3),
            downB=((146.98,-13.53,4.14),(132.,-12.6,-2.17),21.9),
            doorOnLeft=((22.96,111.81,5.98),(37.45,107.15,6.52),22.8))
    assert all(k in points for k in keys),set(keys)-points.keys()
    module.build()
    if region=='teaching':
        import westwalk
        westwalk.build()
    finish(region)
    import patina,canopy
    patina.treat('library' if region=='teaching' else shot)
    canopy.stations=[points[k][0][:2] for k in keys]
    grow(shot)
    from daylight import aerial
    aerial(sc,.093)
    temp=sc.camera
    sc.render.engine='CYCLES'
    sc.cycles.device='CPU'
    sc.cycles.samples=24
    sc.cycles.use_denoising=True
    sc.cycles.denoising_use_gpu=False
    sc.cycles.denoising_prefilter='FAST'
    sc.render.use_motion_blur=False
    sc.render.resolution_percentage=100
    sc.render.image_settings.color_depth='16'
    sc.render.fps=24
    sc.frame_start=1
    sc.frame_end=len(keys)
    deck=bpy.data.collections.new('Viewpoints')
    sc.collection.children.link(deck)
    index=[]
    for n,key in enumerate(keys,1):
        name=f'{n:02d}   {key}'
        data=bpy.data.cameras.new(name)
        c=bpy.data.objects.new(name,data)
        deck.objects.link(c)
        sc.camera=c
        data.clip_start=.038
        data.clip_end=1650.
        data.display_size=.16
        look(*points[key])
        tag=sc.timeline_markers.new(name,frame=n)
        tag.camera=c
        index.append((n,key,*points[key]))
    bpy.data.objects.remove(temp,do_unlink=True)
    sc.frame_set(1)
    sc.name=region.capitalize()
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type!='VIEW_3D':continue
            space=area.spaces.active
            space.clip_end=1850
            space.overlay.show_overlays=False
            space.shading.color_type='MATERIAL'
            space.shading.show_cavity=True
            space.region_3d.view_perspective='CAMERA'
    for o in bpy.context.selected_objects:o.select_set(False)
    bpy.context.view_layer.objects.active=sc.camera
    sc.camera.select_set(True)
    out.mkdir(exist_ok=True,parents=True)
    with (out/(region+'.tsv')).open('w',encoding='utf8') as f:
        print('frame','view','east','north','height','target_e','target_n','target_h','mm',sep='\t',file=f)
        for n,k,p,q,v in index:print(n,k,*p,*q,v,sep='\t',file=f)
    sc.render.filepath='//frames/'
    print('STATIONS',region,len(index),sc.camera.name,len(bpy.data.objects),flush=True)
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(out/(region+'.blend')),compress=True)

if __name__=='__main__':
    region,dest=sys.argv[sys.argv.index('--')+1:]
    build(region,Path(dest).resolve())
