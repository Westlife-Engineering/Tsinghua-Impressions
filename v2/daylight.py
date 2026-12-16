"""Light from the SW. Separate the small hard sun from the broad radiance of the sky."""
from studio import *

SKIES={'autumn':('autumn_field_puresky_2k.hdr',29.2),
       'clouds':('kloofendal_38d_partly_cloudy_puresky_2k.hdr',38.0)}

def daylight(scene,key):
    path,theta=SKIES['autumn' if key=='november' else key]
    az=radians(float(os.getenv('AZ','34')))
    h=radians(float(os.getenv('ALT',theta)))
    sun((-sin(az),-cos(az),tan(h)))
    la=bpy.data.objects['Afternoon'].data
    la.energy=float(os.getenv('SUN','5.91'))
    la.color=(1,.823,.625)
    la.angle=radians(float(os.getenv('DISK','.82')))
    scene.view_settings.exposure=-.399
    nt=scene.world.node_tree
    nt.nodes.clear()
    output=nt.nodes.new('ShaderNodeOutputWorld')
    bg=node(nt,'Background',Strength=float(os.getenv('SKYGAIN','3.15')))
    tc=node(nt,'TexCoord')
    # Rotate the measured solar azimuth (u=0.6) to afternoon in the local frame.
    mapping=join(nt,tc,node(nt,'Mapping',Rotation=(0,0,pi/2+az-radians(36))),'Generated')
    env=join(nt,mapping,node(nt,'TexEnvironment'))
    env.image=bpy.data.images.load(str(here/'art'/path),check_existing=True)
    if key=='november':
        # Align both sun discs. A vertical stretch of direction rather than a roll leaves the horizon level.
        zscale=tan(radians(38.))/tan(radians(theta))
        tc2=node(nt,'VectorMath');tc2.operation='MULTIPLY'
        join(nt,mapping,tc2);tc2.inputs[1].default_value=(1.,1.,zscale)
        clouds=join(nt,tc2,node(nt,'TexEnvironment'))
        clouds.image=bpy.data.images.load(str(here/'art'/SKIES['clouds'][0]),check_existing=True)
        blend=node(nt,'MixRGB')
        join(nt,env,blend,0,1);join(nt,clouds,blend,0,2)
        blend.inputs[0].default_value=float(os.getenv('CLOUD','0.58'))
        env=blend
    # Preserve hotspots for the lens / glossy reflections, light the scene with the sun + a clipped sky.
    limit=join(nt,env,node(nt,'VectorMath'))
    limit.operation='MINIMUM'
    limit.inputs[1].default_value=(1.68,1.67,1.65)
    spec=join(nt,env,node(nt,'VectorMath'))
    spec.operation='MINIMUM'
    spec.inputs[1].default_value=(17,16,15)
    rays=node(nt,'LightPath')
    vis=node(nt,'Math');vis.operation='MAXIMUM'
    join(nt,rays,vis,'Is Camera Ray');join(nt,rays,vis,'Is Glossy Ray',1)
    mix=join(nt,vis,node(nt,'MixRGB'))
    join(nt,limit,mix,0,1)
    join(nt,spec,mix,0,2)
    join(nt,mix,bg)
    join(nt,bg,output)
    scene.cycles.max_bounces=5
    scene.cycles.glossy_bounces=2
    scene.cycles.transparent_max_bounces=5
    scene.cycles.diffuse_bounces=2
    scene.cycles.transmission_bounces=2
    scene.cycles.sample_clamp_indirect=3
    scene.cycles.sample_clamp_direct=14
    scene.world.cycles.sampling_method='MANUAL'
    scene.world.cycles.sample_map_resolution=512

def aerial(scene,density):
    """Short-range aerial perspective. Cycles' sample-filtered Mist includes the motion shutter."""
    scene.view_layers[0].use_pass_mist=True
    mist=scene.world.mist_settings
    mist.falloff='LINEAR';mist.start=1.4;mist.depth=345.
    scene.render.use_compositing=True
    scene.render.compositor_device='CPU'
    g=bpy.data.node_groups.new('Aerial perspective','CompositorNodeTree')
    scene.compositing_node_group=g
    g.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    source=g.nodes.new('CompositorNodeRLayers')
    final=g.nodes.new('NodeGroupOutput')
    fac=g.nodes.new('ShaderNodeMath');fac.operation='MULTIPLY'
    g.links.new(source.outputs['Mist'],fac.inputs[0]);fac.inputs[1].default_value=density
    mix=g.nodes.new('ShaderNodeMix');mix.data_type='RGBA'
    g.links.new(fac.outputs[0],mix.inputs[0])
    g.links.new(source.outputs['Image'],mix.inputs[6])
    mix.inputs[7].default_value=(.601,.756,.984,1.)
    g.links.new(mix.outputs[2],final.inputs[0])
    source.location=(-680,0);fac.location=(-430,190);mix.location=(-190,0)
    final.location=(60,0)
