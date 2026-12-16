"""Finishes for the second edition. Run after studio.finish and before planting.
Materials are local copies on named architectural meshes, never shared with the site.
"""
import os
from math import pi
import bpy
from studio import here, rgb, node, join, ramp, noise_tex, base, mat, block, finish
from surfaces import vec, tint, granite, sett


def operation(nt, kind, *values, clamp=False):
    result=node(nt,'Math')
    result.operation=kind
    result.use_clamp=clamp
    for idx,arg in enumerate(values):
        if isinstance(arg,(int,float)):result.inputs[idx].default_value=arg
        elif isinstance(arg,tuple):join(nt,arg[0],result,arg[1],idx)
        else:join(nt,arg,result,0,idx)
    return result


def offset(nt,x,a,b):
    return operation(nt,'MULTIPLY_ADD',x,a,b)


def fade(nt,x,a,b):
    return operation(nt,'MULTIPLY_ADD',x,1/(b-a),-a/(b-a),clamp=True)


def source(nt,socket):
    if socket.is_linked:return socket.links[0].from_node
    n=node(nt,'RGB')
    n.outputs[0].default_value=socket.default_value
    return n


def grain(nt,slug,scale):
    # Object metres, with box projection at corners. Scalar RGB fields, not sRGB.
    uv=vec(nt,None,scale)
    tex=join(nt,uv,node(nt,'TexImage'))
    tex.image=bpy.data.images.load(str(here/'art'/'patina'/(slug+'.png')),check_existing=True)
    tex.image.colorspace_settings.name='Non-Color'
    tex.projection='BOX'
    tex.projection_blend=.19
    return join(nt,tex,node(nt,'SeparateXYZ'))


def relief(nt,bs,data,depth):
    prior=bs.inputs['Normal']
    b=join(nt,data,node(nt,'Bump',Distance=depth,Strength=.42),2,'Height')
    if prior.is_linked:nt.links.new(prior.links[0].from_socket,b.inputs['Normal'])
    join(nt,b,bs,0,'Normal')


def rain(nt,scale=1):
    v=vec(nt,None,(7.1*scale,7.7*scale,.54*scale))
    run=join(nt,v,node(nt,'TexNoise',Scale=1,Detail=3.6,Roughness=.56))
    return fade(nt,run,.493,.24)


def material(m,name):
    cp=m.copy()
    cp.name='Finish | '+name+' | '+m.name
    return cp


def mineral(m,kind):
    cp=material(m,kind)
    nt=cp.node_tree
    bs=nt.nodes.get('Principled BSDF')
    brick=next((n for n in nt.nodes if n.type=='TEX_BRICK'),None)
    paint=kind=='veneer'
    tread=kind=='tread'
    floor=kind=='threshold'
    skirt=kind=='skirt'
    # Width and depth of the joints are independent of the aggregate map.
    if kind=='wing' and brick:
        brick.inputs[3].default_value=rgb('#422f2c')
        brick.inputs['Mortar Size'].default_value=.0064
        brick.inputs['Mortar Smooth'].default_value=.31
    if paint:
        # At 25-50 m the 6 mm painted lines subtend a fraction of a pixel.
        # Avoid a noisy second relief at that scale.
        b=bs.inputs['Normal'].links[0].from_node
        b.inputs['Strength'].default_value=.12
        brick.inputs[3].default_value=rgb('#c7a49a',.72)
        # The 870 mm upright bands on the wing returns span exactly three
        # rows. Reset the vertical origin at each band so that the end joints
        # meet both edges. Leave the horizontal coursing unchanged.
        uv=brick.inputs[0].links[0].from_node
        axis=uv.inputs[0].links[0]
        if axis.from_socket.name=='Z':
            z=(axis.from_node,2)
            level=operation(nt,'FLOOR',offset(nt,z,1/3.92,-8.392/3.92))
            foot=operation(nt,'MAXIMUM',offset(nt,level,3.92,8.41),4.71)
            crown=operation(nt,'GREATER_THAN',z,44.75)
            foot=operation(nt,'MAXIMUM',foot,offset(nt,crown,44.784,0))
            coord=operation(nt,'SUBTRACT',z,foot)
            join(nt,coord,uv)
    col=source(nt,bs.inputs[0])
    data=grain(nt,'render' if paint else 'feldspar',.345 if paint else .715)
    gain=.34 if paint else .59 if kind=='arc' else .702
    colour=ramp(nt,data,(1-gain,1-gain,1-gain*.92,1),(1+gain,1+gain,1+gain*.97,1),0,1)
    col=tint(nt,col,colour)
    rough=.36 if floor else .63 if tread else .76 if paint else .68
    rough=offset(nt,(data,1),.46,rough-.23)
    # Warm sediment collects just under the copings. Scale/height follow
    # each facade, leaving dry gaps between the individual traces.
    xyz=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    if kind in ('wing','arc','humanities','veneer','skirt'):
        z=(xyz,2)
        wet=rain(nt,.69 if paint else 1)
        top={'wing':22.71,'arc':22.71,'humanities':21.6,'veneer':45.45,'skirt':4.89}[kind]
        band=fade(nt,z,top-2.58,top)
        if paint:
            # A line of drip edges under each of the horizontal strips.
            phase=operation(nt,'FRACT',offset(nt,z,-1/3.92,8.41/3.92))
            band=operation(nt,'MAXIMUM',band,fade(nt,phase,.29,0))
        if skirt:
            # West flights rise one landing every 4.56 m, towards -Y.
            rise=fade(nt,(xyz,1),135.50,118.62)
            base_z=offset(nt,rise,4.22,.13)
            dirt=fade(nt,operation(nt,'SUBTRACT',z,base_z),.48,.025)
            band=operation(nt,'MAXIMUM',band,dirt)
            col=tint(nt,col,(.62,.57,.54,1),dirt)
        weight=operation(nt,'MULTIPLY',wet,offset(nt,band,.60,.37))
        col=tint(nt,col,(.56,.54,.505,1),weight)
        rough=operation(nt,'ADD',rough,offset(nt,weight,.11,0))
        if paint:
            # Clusters where the brick-effect coating weathers together.
            cloud=noise_tex(nt,.215,4)
            col=tint(nt,col,ramp(nt,cloud,(.73,.69,.69,1),(1.16,1.14,1.125,1),.274,.694))
        elif kind!='humanities':
            col=tint(nt,col,(.94,.968,1.025,1))
    elif tread or floor:
        # Wear depends on where people can walk. Behind the edge strips and
        # near the cheek of each flight more dust survives.
        x=(xyz,0)
        strip=operation(nt,'MINIMUM',fade(nt,x,19.62,22.56),fade(nt,x,29.16,25.92)) if tread else 1.
        wear=operation(nt,'MULTIPLY',strip,fade(nt,noise_tex(nt,.94,4),.207,.676))
        rough=operation(nt,'SUBTRACT',rough,offset(nt,wear,.16 if tread else .085,0))
        col=tint(nt,col,(1.196,1.221,1.246,1),wear)
        if tread:
            edge=operation(nt,'MINIMUM',fade(nt,x,19.72,20.4),fade(nt,x,29.02,28.4))
            col=tint(nt,col,(.737,.699,.666,1),offset(nt,edge,-1,1))
    join(nt,col,bs)
    join(nt,rough,bs,0,'Roughness')
    relief(nt,bs,data,.00068 if paint else .00044 if floor else .0016)
    return cp


def brushing(m):
    cp=material(m,'brushed')
    nt=cp.node_tree
    bs=nt.nodes.get('Principled BSDF')
    col=source(nt,bs.inputs[0])
    a=join(nt,vec(nt,None,(5.,5.,379.)),node(nt,'TexNoise',Scale=1,Detail=2))
    blown=rain(nt,1.9)
    if m.name.startswith('#b19356'):
        # Brass plaques are cleaner than the weathered door frame.
        blown=offset(nt,blown,.39,0)
        a=offset(nt,a,.79,.105)
    b=offset(nt,a,.34,bs.inputs['Roughness'].default_value-.152)
    join(nt,operation(nt,'ADD',b,offset(nt,blown,.115,0)),bs,0,'Roughness')
    col=tint(nt,col,(.68,.60,.51,1),blown)
    join(nt,tint(nt,col,ramp(nt,a,(.73,.70,.74,1),(1.25,1.26,1.27,1))),bs)
    return cp


def glass(m,kind):
    # The panels are thin transparent closures with coated specular reflection.
    # Use the same coating from either side. Inverted IOR on a reversed quad
    # would turn the whole door into a mirror at ordinary viewing angles.
    cp=material(m,kind)
    nt=cp.node_tree
    clear=next(n for n in nt.nodes if n.type=='BSDF_TRANSPARENT')
    surface=next(n for n in nt.nodes if n.type in ('BSDF_PRINCIPLED','BSDF_ANISOTROPIC','BSDF_GLOSSY'))
    mix=next(n for n in nt.nodes if n.type=='MIX_SHADER')
    coating={'library':.146,'partition':.086,'office':.126,'rotunda':.185,'arc glass':.156,'wing glass':.149}[kind]
    geom=node(nt,'NewGeometry')
    cos=join(nt,geom,node(nt,'VectorMath'),'Normal')
    cos.operation='DOT_PRODUCT'
    join(nt,geom,cos,'Incoming',1)
    glancing=offset(nt,operation(nt,'ABSOLUTE',(cos,'Value')),-1.,1.)
    power=operation(nt,'POWER',glancing,5.)
    refl=offset(nt,power,1-coating,coating)
    join(nt,refl,mix)
    clarity={'library':(.805,.885,.863),'rotunda':(.695,.811,.808),
             'partition':(.868,.928,.949),'office':(.748,.865,.887)}
    if kind in clarity:
        clear.inputs['Color'].default_value=(*clarity[kind],1.)
    elif kind=='arc glass':
        c=clear.inputs['Color'].default_value
        c[:3]=[min(v*1.27,.97) for v in c[:3]]
    else:
        c=clear.inputs['Color'].default_value
        c[:3]=[min(v*1.11,.97) for v in c[:3]]
    # Vary haze, retaining moving specular reflections of the actual site.
    mist=rain(nt,.34)
    rough=surface.inputs['Roughness'].default_value
    join(nt,offset(nt,mist,.032,rough*.84),surface,0,'Roughness')
    if kind=='arc glass':
        # Pane flex is zero on the mullions, reaches a few mm in the middle.
        # Radians from world south repeat every pi/42, with 3.05 m high glass.
        xyz=join(nt,geom,node(nt,'SeparateXYZ'),'Position')
        theta=operation(nt,'ARCTAN2',(xyz,0),offset(nt,(xyz,1),-1,0))
        u=operation(nt,'FRACT',offset(nt,theta,42/pi,0))
        v=operation(nt,'FRACT',offset(nt,(xyz,2),1/3.92,-9.23/3.92))
        width=operation(nt,'SINE',offset(nt,u,pi,0))
        height=operation(nt,'SINE',offset(nt,v,pi*3.92/3.05,0))
        flex=operation(nt,'MULTIPLY',width,height)
        prior=surface.inputs['Normal']
        b=join(nt,flex,node(nt,'Bump',Distance=.0043,Strength=.73),0,'Height')
        nt.links.new(prior.links[0].from_socket,b.inputs['Normal'])
        join(nt,b,surface,0,'Normal')
    return cp


def plinth():
    # Four upright plinth courses, read from Cano's north-west view and
    # the 2023 reverse angle inside the entrance recess.
    from botta import WEST,FRONT,P,STEP,DECK
    from reading import BASE,COURSE
    shades=[granite(c,.275,.73) for c in ('#b99180','#bf9984','#b99886','#bf9e8c','#b5907f')]
    for i in range(4):
        high=134.80 if i==0 else FRONT-P*i
        low=117.25 if i==3 else FRONT-P*(i+1)
        z=BASE-(22-4*i)*COURSE
        n=round((high-low)/.47)
        for j in range(n):
            a=low+(high-low)*j/n
            b=low+(high-low)*(j+1)/n
            block(WEST-.010,WEST+.018,a+.004,b-.004,.13+i*STEP*8-.052,z-.004,shades[(11*j+3*i)%5])
    for j in range(10):
        a=WEST+.467*j
        block(a+.004,a+.463,117.183,117.212,DECK-.003,DECK+2*COURSE-.004,shades[(13*j+3)%5])
    return finish('Library | upright granite plinth')


def cut_edges(me,prefixes,radius,xmax=40):
    # Static engineering detail only on thick cut pieces near the path.
    # No render-time bevel nodes, distant facade tessellation or animated LOD.
    import bmesh
    ids={i for i,m in enumerate(me.materials) if m.name.startswith(prefixes)}
    bm=bmesh.new()
    bm.from_mesh(me)
    bm.normal_update()
    verts={v for v in bm.verts if v.co.x<xmax and len(v.link_edges)==3 and
           all(f.material_index in ids for f in v.link_faces) and
           all(e.calc_length()>radius*4 for e in v.link_edges)}
    edges=[e for e in bm.edges if e.is_manifold and e.verts[0] in verts and e.verts[1] in verts
           and 1.49<e.calc_face_angle()<1.66]
    if edges:
        bmesh.ops.bevel(bm,geom=edges,offset=radius,segments=1,affect='EDGES',clamp_overlap=False)
        bm.to_mesh(me)
        me.update()
    bm.free()


def apply(me,rules,cache):
    for i,m in enumerate(me.materials):
        for match,kind in rules:
            if not m.name.startswith(match):continue
            key=m,kind
            if key not in cache:
                if kind in ('ceramic','grip','dado','step','rail','column'):new=used(m,kind)
                elif kind=='dial':new=dial(m)
                elif kind in ('lime','blue brick','bush hammered'):new=gateway(m,kind)
                elif kind=='brushed':new=brushing(m)
                elif kind in ('library','partition','office','rotunda','arc glass','wing glass'):
                    new=glass(m,kind)
                elif kind=='threshold':
                    new=mineral(sett('#737576',.644,.644,0,'z',.0029,.112),kind)
                else:new=mineral(m,kind)
                cache[key]=new
            me.materials[i]=cache[key]
            break


def library(cache,close):
    if not bpy.data.meshes.get('Stacks | T bays, service court, cleft and roof plant'):return
    plinth()
    for me in list(bpy.data.meshes):
        n=me.name
        if n.startswith('West | four flights'):
            if close:cut_edges(me,('Thermal finish',),.0037)
            apply(me,[('Thermal finish','tread'),('Cut stone z #8c8782','tread')],cache)
        elif n.startswith('Library | upright'):
            if close:cut_edges(me,('Thermal finish',),.0027)
            apply(me,[('Thermal finish','skirt')],cache)
        elif n.startswith('Stacks | T bays'):
            if close:cut_edges(me,('Cut stone',),.0058)
            apply(me,[('Cut stone','wing'),('Insulated glass','library')],cache)
        elif n.startswith('West entrance |'):
            if close:cut_edges(me,('#b99555','#252426'),.0016)
            apply(me,[('Thermal finish #515152','threshold'),('#b99555','brushed'),
                      ('Insulated glass','library')],cache)
        elif n.startswith('Rotunda | pink'):
            # Dark recess visible between the 56 true courses. The chamfers
            # previously bounced the same pink as the whole front surface.
            seam=mat('#63544e',.78)
            slot=len(me.materials)
            me.materials.append(seam)
            stone={k for k,m in enumerate(me.materials) if m.name.startswith('Thermal finish')}
            for p in me.polygons:
                if p.material_index not in stone:continue
                # Back-to-front edge of a chamfer is 6-10 mm. A few slivers
                # beside the windows have small area but are face stone.
                a,b=p.vertices[0],p.vertices[3]
                if (me.vertices[a].co-me.vertices[b].co).length<.017:
                    p.material_index=slot
            apply(me,[('Thermal finish','arc')],cache)
        elif n.startswith(('Rotunda | window','Arcade | columns')):
            apply(me,[('Cut stone','wing'),('Insulated glass','rotunda')],cache)
        elif n.startswith(('Humanities | angled','Humanities | south screen')):
            apply(me,[(('Cut stone vx #b','Cut stone vy #b'),'humanities'),
                      ('Insulated glass #6b7874','library'),('Insulated glass','office')],cache)


def rohm(cache):
    for me in list(bpy.data.meshes):
        if me.name.startswith(('Rohm · east wing','Rohm · south wing')):
            apply(me,[('Painted masonry','veneer'),('Insulated glazing','wing glass')],cache)
        elif me.name.startswith('Rohm · department and building plaques'):
            apply(me,[('#b19356','brushed')],cache)
        elif me.name.startswith('Rohm · round granite columns and canopy'):
            soften(me,.157)
            apply(me,[('Thermal finish #d4d1c8','column')],cache)
        elif me.name.startswith(('Rohm · street curtain','Rohm · court curtain')):
            apply(me,[('Insulated glazing #b','arc glass')],cache)


def soften(me,angle):
    # Keep crisp shoulders on lathed returns while shading the continuous
    # 7-14 sided pencil rolls as carved curves. Adds no new triangles.
    import numpy as np
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=bool))
    me.set_sharp_from_angle(angle=angle)


def dial(m):
    from heritage import A,D
    cp=material(m,'carved marble')
    nt=cp.node_tree
    bs=nt.nodes.get('Principled BSDF')
    col=source(nt,bs.inputs[0])
    pos=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    x=offset(nt,(pos,0),1,-A)
    y=offset(nt,(pos,1),1,-D)
    z=offset(nt,(pos,2),1,-1.009)
    engraving=m.name.startswith('Sundial · register')
    # Vary the exposed stone and friable white outer layer separately.
    a=join(nt,vec(nt,None,(112.,124.,39.)),node(nt,'TexNoise',Scale=1.,Detail=4,Roughness=.69))
    pits=fade(nt,a,.507,.292)
    streak=rain(nt,6.7)
    dry=noise_tex(nt,16.4,3)
    stains=fade(nt,dry,.595,.279)
    wear=operation(nt,'ADD',offset(nt,stains,.42,0),offset(nt,streak,.53,0))
    exposure=operation(nt,'ADD',wear,offset(nt,pits,.77,0),clamp=True)
    if engraving:
        # Loss in the middle of the oval. Faint scratches run up the exposed
        # stone. The inlay's own roughness/metallic mix stays in place.
        axis=operation(nt,'MINIMUM',operation(nt,'ABSOLUTE',x),operation(nt,'ABSOLUTE',y))
        radial=operation(nt,'ADD',operation(nt,'POWER',axis,2),operation(nt,'POWER',offset(nt,z,.8,.017),2))
        middle=fade(nt,radial,.021,.002)
        rub=join(nt,vec(nt,None,(269.,291.,83.)),node(nt,'TexNoise',Scale=1.,Detail=3,Roughness=.67))
        erosion=operation(nt,'MULTIPLY',fade(nt,rub,.66,.409),middle)
        col=tint(nt,col,(.451,.49,.505,1),erosion)
        wear=operation(nt,'ADD',offset(nt,exposure,.55,0),offset(nt,pits,.4,0),clamp=True)
        shine=next(k for k in nt.nodes if k.type=='ATTRIBUTE')
        gold=fade(nt,shine,.25,.75)
        # Pale gilt kept in the recess. Small interruptions in the gilding
        # use a fixed 3-D field, never frame noise.
        gilding=ramp(nt,noise_tex(nt,53.,4),'#806229','#f2d577',.32,.64)
        col=tint(nt,col,gilding,operation(nt,'MULTIPLY',gold,.73),'MIX')
        exposure=operation(nt,'MULTIPLY',wear,offset(nt,gold,-.53,1))
    col=tint(nt,col,(.394,.411,.391,1),exposure)
    col=tint(nt,col,(.933,.999,1.037,1))
    if not m.name.startswith(('Sundial · plate','Sundial · foot')):
        # A narrow crack crosses both the south oval and its carved lip.
        # Project only within the south face, avoiding a duplicate on the back.
        uv=node(nt,'CombineXYZ')
        join(nt,offset(nt,x,1/.56,.5),uv,0,0)
        join(nt,offset(nt,z,1/.56,.5),uv,0,1)
        tex=join(nt,uv,node(nt,'TexImage'))
        tex.image=bpy.data.images.load(str(here/'art'/'patina'/'fissure.png'),check_existing=True)
        tex.image.colorspace_settings.name='Non-Color'
        tex.extension='CLIP'
        crack=operation(nt,'MULTIPLY',tex,fade(nt,y,-.163,-.205))
        col=tint(nt,col,(.116,.097,.092,1),crack)
        b=join(nt,crack,node(nt,'Bump',Distance=.00085,Strength=.63),0,'Height')
        b.invert=True
        nt.links.new(bs.inputs['Normal'].links[0].from_socket,b.inputs['Normal'])
        join(nt,b,bs,0,'Normal')
    join(nt,col,bs)
    return cp


def gateway(m,kind):
    cp=material(m,kind)
    nt=cp.node_tree
    bs=nt.nodes.get('Principled BSDF')
    col=source(nt,bs.inputs[0])
    brick=kind=='blue brick'
    granite=kind=='bush hammered'
    data=grain(nt,'feldspar' if granite else 'render',1.67 if granite else .84)
    if brick:
        b=next(n for n in nt.nodes if n.type=='TEX_BRICK')
        b.inputs[1].default_value=rgb('#514e4c',.80)
        b.inputs[2].default_value=rgb('#726f6b',1.07)
        b.inputs[3].default_value=rgb('#c3bdb3',.67)
        b.inputs['Mortar Size'].default_value=.0058
        b.inputs['Mortar Smooth'].default_value=.42
        speck=ramp(nt,data,(.50,.47,.456,1),(1.46,1.46,1.48,1),.22,.731)
        col=tint(nt,col,speck)
    else:
        gain=.326 if granite else .166
        col=tint(nt,col,ramp(nt,data,(1-gain,1-gain,1-gain,1),(1+gain,1+gain,1+gain,1),.11,.89))
    pos=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    height=(pos,2)
    base=fade(nt,height,.427,.049)
    drip=rain(nt,1.76)
    splash=fade(nt,noise_tex(nt,11.4,3),.615,.27)
    col=tint(nt,col,(.49,.408,.332,1),operation(nt,'MULTIPLY',base,splash))
    cap=fade(nt,height,2.713,2.235) if granite else fade(nt,height,7.86,9.036)
    if not granite and not brick:
        under=operation(nt,'MINIMUM',fade(nt,height,5.34,6.55),fade(nt,height,6.62,6.49))
        cap=operation(nt,'MAXIMUM',cap,under)
    factor=offset(nt,cap,.22 if granite else .41,.24 if granite else .13)
    col=tint(nt,col,(.417,.381,.338,1),operation(nt,'MULTIPLY',drip,factor))
    relief(nt,bs,data,.0018 if granite else .0012 if brick else .00054)
    join(nt,offset(nt,(data,1),.416,.526),bs,0,'Roughness')
    join(nt,col,bs)
    return cp


def oxide(me):
    # Narrow runoff underneath the iron pin. Replace the solid strip by a
    # feathered oxide wash, varying with the stone and distance to the pin.
    index=next((j for j,m in enumerate(me.materials) if m.name.startswith('#855b45')),None)
    if index is None:return
    cp,nt,bs=base('Finish | chain runoff','#8c4d25',.81,0)
    me.materials[index]=cp
    data=me.attributes.new('pin_offset','FLOAT','POINT').data
    for poly in me.polygons:
        if poly.material_index!=index or len(poly.vertices)!=4:continue
        x=poly.center.x
        for j in poly.vertices:
            v=me.vertices[j]
            dx=v.co.x-x
            data[j].value=1. if dx>0 else -1.
            v.co.x=x+dx*3.34
    attr=node(nt,'Attribute')
    attr.attribute_name='pin_offset'
    v=join(nt,vec(nt,None,(94.,17.,12.)),node(nt,'TexNoise',Scale=1.,Detail=4))
    shift=offset(nt,v,.737,-.365)
    d=operation(nt,'ABSOLUTE',operation(nt,'ADD',attr,shift))
    wet=fade(nt,d,.796,.054)
    grain=noise_tex(nt,163.,2.4)
    strength=operation(nt,'MULTIPLY',wet,fade(nt,grain,.247,.745))
    xyz=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    fadeout=fade(nt,(xyz,2),.139,.235)
    strength=operation(nt,'MULTIPLY',strength,fadeout)
    mix=join(nt,strength,node(nt,'MixShader'))
    join(nt,node(nt,'BsdfTransparent'),mix,0,1)
    join(nt,bs,mix,0,2)
    join(nt,mix,nt.nodes.get('Material Output'))
    me.update()


def south_face(me):
    # The small projecting line formerly used for this crack is superseded
    # by the continuous height map across the relief and centre.
    import bmesh
    bm=bmesh.new()
    bm.from_mesh(me)
    marks={i for i,m in enumerate(me.materials) if m.name.startswith('#716956')}
    small=[v for v in bm.verts if 1.125<v.co.z<1.17 and v.link_faces and
           all(f.material_index in marks for f in v.link_faces)]
    if small:
        bmesh.ops.delete(bm,geom=small,context='VERTS')
        bm.to_mesh(me)
        me.update()
    bm.free()
    soften(me,1.018)


def history(cache):
    for me in list(bpy.data.meshes):
        if me.name.startswith('Second Gate · limestone'):
            soften(me,.228)
            apply(me,[('Gate · white stone','lime'),('#d4cfc6','lime'),
                      ('Running bond','blue brick'),('Bush hammered granite','bush hammered')],cache)
        elif me.name.startswith('Gate · granite posts'):
            oxide(me)
            apply(me,[('Bush hammered granite','bush hammered')],cache)
        elif me.name.startswith(('Class of 1920 ·','Sundial engraving ','Equatorial dial ·')):
            if me.name.startswith('Class of 1920 ·'):south_face(me)
            apply(me,[('Sundial ·','dial')],cache)


def used(m,kind):
    cp=material(m,kind)
    nt=cp.node_tree
    bs=nt.nodes.get('Principled BSDF')
    col=source(nt,bs.inputs[0])
    xyz=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    x,y,z=(xyz,0),(xyz,1),(xyz,2)
    if kind=='ceramic':
        # Polished light porcelain visible beyond the entrance mat (6B).
        p=noise_tex(nt,7.25,3)
        join(nt,offset(nt,p,.325,.143),bs,0,'Roughness')
        bs.inputs['Coat Weight'].default_value=.22
        bs.inputs['Coat Roughness'].default_value=.24
        col=tint(nt,col,(.975,1.,1.048,1))
    elif kind=='grip':
        # Brushed door pulls. Finger polish sits below the purple safety band.
        a=join(nt,vec(nt,None,(72.,68.,308.)),node(nt,'TexNoise',Scale=1,Detail=2))
        hand=operation(nt,'MINIMUM',fade(nt,z,3.41,3.658),fade(nt,z,3.927,3.754))
        dust=offset(nt,a,.265,.146)
        join(nt,operation(nt,'SUBTRACT',dust,offset(nt,hand,.129,0)),bs,0,'Roughness')
        col=tint(nt,col,(1.27,1.26,1.255,1),hand)
    elif kind=='rail':
        # Follow the slope on both runs. The top bar is polished by hands,
        # whereas the thinner bars carry patinated paint and settled dust.
        rise=operation(nt,'ADD',fade(nt,x,140.694,142.865),fade(nt,x,144.029,146.294))
        dz=operation(nt,'SUBTRACT',z,offset(nt,rise,1.16,.33))
        worn=fade(nt,dz,.828,.895)
        flakes=fade(nt,noise_tex(nt,92.,3),.54,.67)
        touch=operation(nt,'MULTIPLY',worn,fade(nt,noise_tex(nt,2.76,3),.212,.62))
        col=tint(nt,col,(.451,.37,.279,1),operation(nt,'MULTIPLY',flakes,touch),'MIX')
        col=tint(nt,col,(1.24,1.20,1.16,1),touch)
        join(nt,offset(nt,touch,-.207,.428),bs,0,'Roughness')
    elif kind=='column':
        # Splash against the granite just above the separate metal collar.
        mask=fade(nt,z,1.613,1.127)
        streak=operation(nt,'MULTIPLY',mask,rain(nt,2.5))
        low=offset(nt,mask,.233,.018)
        data=grain(nt,'feldspar',1.042)
        col=tint(nt,col,ramp(nt,data,(.67,.67,.69,1),(1.28,1.28,1.27,1)))
        col=tint(nt,col,(.326,.308,.263,1),operation(nt,'ADD',low,offset(nt,streak,.64,0)))
        rough=offset(nt,(data,1),.292,.301)
        join(nt,operation(nt,'ADD',rough,offset(nt,mask,.275,0)),bs,0,'Roughness')
        relief(nt,bs,data,.00058)
    elif kind=='step':
        # Walked centre and collected dirt beside the stringers.
        centre=operation(nt,'ABSOLUTE',offset(nt,y,1,13.715))
        edge=fade(nt,centre,1.28,1.704)
        chan=grain(nt,'feldspar',.863)
        warm=tint(nt,col,ramp(nt,chan,(.693,.677,.668,1),(1.286,1.294,1.318,1)))
        col=tint(nt,warm,(.521,.478,.456,1),operation(nt,'MULTIPLY',edge,fade(nt,noise_tex(nt,3.81,4),.665,.226)))
        join(nt,operation(nt,'ADD',offset(nt,(chan,1),.372,.304),offset(nt,edge,.228,0)),bs,0,'Roughness')
    elif kind=='dado':
        chan=grain(nt,'render',.72)
        rub=fade(nt,z,3.582,2.68)
        col=tint(nt,col,ramp(nt,chan,(.71,.692,.661,1),(1.138,1.156,1.161,1)),rub)
        join(nt,offset(nt,(chan,1),.42,.251),bs,0,'Roughness')
    join(nt,col,bs)
    return cp


def school(cache):
    for me in list(bpy.data.meshes):
        n=me.name
        if n.startswith('Sixth · west stair'):
            apply(me,[('Insulated glass','partition'),('#9a9187','grip'),
                      ('#644844','brushed'),('Cut stone z #c7c4b9','ceramic'),
                      ('Cut stone y #c8bda5','dado')],cache)
        elif n=='Sixth · stair nosings and balustrades':
            apply(me,[('#6a5046','rail'),(('Patina · Thermal finish','Cut stone z #c4b9ac'),'step')],cache)
        elif n.startswith('Third · west entrance'):
            apply(me,[('Insulated glass #8d999e','partition'),('Insulated glass #718798','office')],cache)
        elif n.startswith('Third · III and its'):
            apply(me,[('Insulated glass #8d9a9f','partition')],cache)


def treat(shot):
    if os.getenv('PATINA','1')=='0':return
    cache={}
    if shot in ('rohm','marker'):rohm(cache)
    elif shot in ('gate','hall','dial'):history(cache)
    else:
        library(cache,shot=='library')
        school(cache)
    print('Architectural finishes',shot,len(cache),'local materials',flush=True)
