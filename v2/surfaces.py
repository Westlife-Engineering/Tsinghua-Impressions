"""Metric stone, concrete, street and glazing shaders. All maps are local."""
from studio import *

@lru_cache(None)
def load_map(slug,slot='diff'):
    p=next((here/'art').glob(slug+'_'+slot+'_*jpg'))
    im=bpy.data.images.load(str(p),check_existing=True)
    if slot!='diff':im.colorspace_settings.name='Non-Color'
    return im
def vec(nt,xyz,scale=1,offset=None):
    src=node(nt,'VectorMath');src.operation='MULTIPLY'
    if xyz is None:join(nt,node(nt,'TexCoord'),src,'Object')
    else:join(nt,xyz,src)
    src.inputs[1].default_value=scale if isinstance(scale,(tuple,list)) else (scale,)*3
    if offset is not None:
        src=join(nt,src,node(nt,'VectorMath'));src.operation='ADD';src.inputs[1].default_value=offset
    return src
def photo(nt,slug,uv,slot='diff',boxmap=False):
    a=join(nt,uv,node(nt,'TexImage'));a.image=load_map(slug,slot)
    if boxmap:a.projection='BOX';a.projection_blend=.28
    return a
def tint(nt,a,col,fac=1,mode='MULTIPLY'):
    b=node(nt,'MixRGB');b.blend_type=mode
    if isinstance(fac,(int,float)):b.inputs[0].default_value=fac
    else:join(nt,fac,b,0,0)
    join(nt,a,b,0,1)
    if isinstance(col,(str,tuple,list)):b.inputs[2].default_value=rgb(col)
    else:join(nt,col,b,0,2)
    return b
def ground_normal(nt,bs,uv,slug,fac=.28):
    # Add the small world-space relief to the actual bank normal, also on sloping lawns.
    n=photo(nt,slug,uv,'nor_gl')
    scaled=vec(nt,n,(2*fac,2*fac,2*fac),(-fac,-fac,-2*fac))
    blend=join(nt,scaled,node(nt,'VectorMath'));blend.operation='ADD'
    join(nt,node(nt,'NewGeometry'),blend,'Normal',1)
    normal=join(nt,blend,node(nt,'VectorMath'));normal.operation='NORMALIZE'
    join(nt,normal,bs,0,'Normal')

@lru_cache(None)
def ground(kind='road'):
    slug,size,colour,strength,weight={
        'road':('brushed_concrete',4.73,'#96958f',.31,.35),
        'tarmac':('asphalt_02',5.3,'#666565',.39,.40),
        'lawn':('grass_ground',3.72,'#74783e',.85,.73),
        'soil':('withered_grass',2.4,'#8d7252',.67,.82),
        'aggregate':('gravel_concrete_02',2.71,'#a09d99',.59,.64),
        'cracks':('cracked_concrete_02',4.24,'#858183',.39,.4),
    }[kind]
    ma,nt,bs=base(kind,colour,.82,0)
    uv=vec(nt,None,1/size)
    grain=photo(nt,slug,uv)
    plain=join(nt,grain,node(nt,'RGBToBW'))
    lo=rgb(colour,.49 if kind=='lawn' else .69)
    hi=rgb(colour,1.41)
    level={'lawn':.129,'soil':.30,'road':.139,'tarmac':.11,'aggregate':.21,'cracks':.087}[kind]
    remapped=ramp(nt,plain,lo,hi,.015,level*2.2)
    if kind=='lawn':
        a=ramp(nt,noise_tex(nt,.18,5),(1.13,1.21,.69,1),(.68,.81,.56,1),.28,.72)
        dry=photo(nt,'withered_grass',vec(nt,None,.151))
        mix=ramp(nt,noise_tex(nt,.32,5),(.04,.04,.04,1),(.56,.56,.56,1),.31,.76)
        out=tint(nt,tint(nt,remapped,a),tint(nt,dry,(.89,.88,.44,1)),mix,'MIX')
    else:
        clouds=ramp(nt,noise_tex(nt,.32,5),(.75,.72,.71,1),(1.18,1.2,1.22,1),.26,.72)
        patina=photo(nt,'concrete_floor_02',vec(nt,None,(.146,.128,.16)))
        mod=ramp(nt,patina,(.65,.64,.61,1),(1.34,1.32,1.28,1),.03,.33)
        out=tint(nt,tint(nt,remapped,clouds,.6),mod,weight)
        if kind=='road':
            crack=photo(nt,'cracked_concrete_02',vec(nt,None,(.1,.137,.1)))
            flaking=ramp(nt,noise_tex(nt,.45,6),(.01,.01,.01,1),(.76,.76,.76,1),.46,.79)
            out=tint(nt,out,ramp(nt,crack,(.41,.37,.36,1),(1.15,1.19,1.2,1),.009,.113),flaking)
    rough=ramp(nt,plain,(.68,.68,.68,1),(.93,.93,.93,1),.04,.29)
    join(nt,rough,bs,0,'Roughness')
    # The road edge and vertical retaining faces use a box projection.
    geom=join(nt,node(nt,'NewGeometry'),node(nt,'SeparateXYZ'),'True Normal')
    vert=join(nt,geom,node(nt,'Math'),2);vert.operation='LESS_THAN';vert.inputs[1].default_value=.45
    side=photo(nt,slug,uv,boxmap=True)
    side=ramp(nt,side,lo,hi,.011,level*2.2)
    join(nt,tint(nt,out,side,vert,'MIX'),bs)
    ground_normal(nt,bs,uv,slug,strength)
    return ma

@lru_cache(None)
def glazing(tint='#456372',reflection=.24,transmission=.34,rough=.045,wave=.014):
    """Thin solar-control glass. Separate neutral reflection, depth and tint."""
    ma,nt,bs=base('Insulated glass '+tint,tint,rough,1.)
    bs.inputs['Base Color'].default_value=(.82,.91,.94,1)
    warp=noise_tex(nt,.71,2.4)
    bump(nt,bs,warp,.57,wave)
    clear=node(nt,'BsdfTransparent',Color=rgb(tint,transmission/.113))
    fres=node(nt,'Fresnel',IOR=1.51)
    sw=node(nt,'Math');sw.operation='MULTIPLY_ADD'
    join(nt,fres,sw)
    sw.inputs[1].default_value=1.-reflection
    sw.inputs[2].default_value=reflection
    mix=join(nt,sw,node(nt,'MixShader'))
    join(nt,clear,mix,0,1);join(nt,bs,mix,0,2)
    join(nt,mix,nt.nodes.get('Material Output'))
    return ma
@lru_cache(None)
def glow(col,energy=1):
    ma,nt,bs=base('Light '+col,col,.55,0)
    bs.inputs['Emission Color'].default_value=rgb(col)
    bs.inputs['Emission Strength'].default_value=energy
    return ma

@lru_cache(None)
def granite(colour,grain=.3,matte=.72):
    ma,nt,bs=base('Thermal finish '+colour,colour,matte,0)
    tex=photo(nt,'gravel_concrete_02',vec(nt,None,.82),boxmap=True)
    mix=ramp(nt,tex,rgb(colour,1-grain),rgb(colour,1+grain),.025,.389)
    mottling=ramp(nt,noise_tex(nt,1.82,4),(.78,.78,.74,1),(1.13,1.16,1.16,1),.29,.73)
    join(nt,tint(nt,mix,mottling,.72),bs)
    bump(nt,bs,tex,.26,.003)
    return ma

@lru_cache(None)
def sett(colour='#988b84',width=.95,height=.272,offset=.5,wall='x',gap=.0048,variance=.123,origin=0.,height0=0.):
    """Coursed stone cut to size, retaining a constant course height around corners."""
    ma,nt,bs=base('Cut stone '+wall+' '+colour,colour,.70,0)
    tex=photo(nt,'gravel_concrete_02',vec(nt,None,1.36),boxmap=True)
    v=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    uv=node(nt,'CombineXYZ')
    if wall in ('x','y','z','vx','vy'):
        index={'x':(0,2),'y':(1,2),'z':(0,1),'vx':(2,0),'vy':(2,1)}[wall]
        join(nt,v,uv,index[0],0)
        join(nt,v,uv,index[1],1)
    else:
        a=node(nt,'Math');a.operation='ADD'
        join(nt,v,a,0,0);join(nt,v,a,1,1)
        join(nt,a,uv);join(nt,v,uv,2,1)
    tc=vec(nt,uv,1.,(-origin,-height0,0.))
    b=node(nt,'TexBrick',Scale=1,Brick_Width=width,Row_Height=height,Mortar_Size=gap,Mortar_Smooth=.48)
    b.offset=offset
    b.offset_frequency=2
    for i,fac in enumerate([1-variance,1+variance,.23],1):b.inputs[i].default_value=rgb(colour,fac)
    join(nt,tc,b)
    chips=ramp(nt,tex,(.67,.68,.68,1),(1.39,1.39,1.34,1),.017,.4)
    out=tint(nt,b,chips,.57)
    grime=ramp(nt,noise_tex(nt,.67,4),(.84,.83,.79,1),(1.12,1.115,1.08,1),.28,.72)
    join(nt,tint(nt,out,grime,.51),bs)
    normal=join(nt,b,node(nt,'Bump',Strength=.53,Distance=.003),1,'Height')
    normal.invert=True
    fleck=join(nt,tex,node(nt,'Bump',Strength=.18,Distance=.0026),0,'Height')
    join(nt,normal,fleck,0,'Normal')
    join(nt,fleck,bs,0,'Normal')
    return ma
