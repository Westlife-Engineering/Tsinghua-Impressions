"""Optional Cycles device selection for a factory-startup, headless Blender."""
import bpy,os
kind=os.getenv('DEVICE','CPU').upper()
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.device='CPU'
if kind!='CPU':
    prefs=bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type=kind
    prefs.get_devices()
    for device in prefs.devices:
        device.use=(device.type==kind)
    if not any(d.use for d in prefs.devices):
        raise SystemError('Requested Cycles device unavailable: '+kind)
    scene.cycles.device='GPU'
scene.cycles.denoising_use_gpu=False
