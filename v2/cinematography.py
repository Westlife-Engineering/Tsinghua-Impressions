"""Focus marks in metres, 36 mm gate. Aperture values reflect focus tolerances in each move."""
from studio import *

# Each row has aperture, followed by one or more focus pulls (fraction, metres).
FOCUS = {
    'gate': (7.1, (0,16.),(.28,9.6),(.46,4.6),(.526,3.68),(.62,7.8),(.83,22.)),
    # Begin on the gilded recess rather than on the central axis of the stone.
    # Pull past it toward the wider relief as the lawn enters the frame.
    'dial': (11.,(0,1.048),(.05,1.094),(.10,1.163),(.16,1.274),(.21,1.387),
             (.30,1.627),(.35,1.792),(.40,2.06),(.45,2.384),(.48,2.55),
             (.50,2.62),(.79,3.45),(1.,3.98)),
    'hall': (5.6,(0,81.),(1,61.)),
    'turn': (6.3,(0,29.),(1.,20.)),
    'library': (7.1,(0,18.),(.48,17.),(.75,12.),(1,8.63)),
    'courtview': (5.6,(0,41.),(1,36.)),
    'ride': (5.6,(0,17.),(.69,13.),(1.,15.)),
    'third': (7.1,(0,13.),(1,8.2)),
    'court': (7.1,(0,12.),(1,15.)),
    'bfront': (5.6,(0,28.),(1.,26.)),
    'six': (6.3,(0,11.),(.71,5.),(1.,3.7)),
    'return': (6.3,(0,20.),(1,29.)),
    'marker': (4.0,(0,3.52),(1,4.64)),
    'rohm': (5.6,(0,36.),(1.,41.)),
}
def focus(shot,u):
    cam=bpy.context.scene.camera.data
    cam.dof.use_dof=os.getenv('OPTICS','1')!='0'
    if not cam.dof.use_dof:return
    f,*samples=FOCUS.get(shot,(8.,(0,20.)))
    cam.dof.aperture_fstop=f*float(os.getenv('FSTOP_SCALE','1.'))
    cam.dof.aperture_blades=9;cam.dof.aperture_rotation=.32
    a,d=samples[0]
    for b,q in samples[1:]:
        if u<b:
            t=max(0.,(u-a)/(b-a))
            d=d+(q-d)*t
            break
        a,d=b,q
    cam.dof.focus_distance=d
