"""Leaves, needles and bark for the wind-driven stand. One metric stem per tree."""
from studio import *
import numpy as np
from surfaces import vec,photo,tint
DATA=here/'art'/'twigs'

# Rectangles on 1K ambientCG scans. Origin top left. The UVs of each lamina follow its own curvature.
ATLAS={
 9:[(25,576,294,372),(27,43,287,419),(367,38,287,445),(384,551,246,401),(704,57,274,425),(710,559,286,405)],
 13:[(43,141,73,279),(193,85,76,323),(338,53,87,386),(513,60,88,382),(705,59,86,369),(885,47,91,412)],
 14:[(58,56,205,455),(64,556,242,426),(396,29,240,446),(416,541,233,446),(742,547,213,440),(747,52,216,417)],
 24:[(48,7,249,328),(53,692,231,319),(54,353,232,318),(392,691,238,324),(399,361,231,315),(400,4,225,326),(734,694,231,322),(736,348,229,329),(737,7,235,324)],
 27:[(39,366,273,298),(50,694,240,313),(51,19,245,305),(379,25,265,299),(400,367,226,298),(412,700,225,309),(728,351,253,322),(739,34,234,295),(752,689,222,331)],
 0:[(0,0,1024,1024)],-1:[(29,44,194,407)]
}

# base, shade, upper, late
palette={
 'poplar': (9, '#6d7537 #cec057 #e6d777 #9f9237 #b5a738'),
 'plane': (27,'#85712f #d08d3f #967121 #c48b47 #b9a355'),
 'amber': (27,'#96512e #c57632 #e79a41 #a45428 #c58137'),
 'maple': (27,'#b6482a #8b3821 #c8562a #a85a24 #d08529'),
 'locust': (14,'#657329 #8a8a35 #c0aa4f #979334 #475d29'),
 'green': (24,'#405523 #64702d #849033 #a39342 #707633'),
 'pagoda': (14,'#767731 #627434 #78802d #ad9735 #5d6125'),
 'willow': (13,'#7b812a #b6ae53 #788638 #9c9636 #c8b553'),
 'sapling': (24,'#767635 #ba8c34 #c19233 #847c29 #967536'),
 'gold': (0,'#ebad20 #f4c943 #efb428 #c88b14 #ffd754'),
 'sparse': (0,'#f4b432 #fed352 #c38b2e #ebb237 #c88f20'),
 'pine': (-1,'#213a20 #3e4927 #474e2a #666137 #3f5229'),
 'cypress': (-1,'#233820 #24331f #384a2a #2a4628 #485731')
}
palette['crooked']=palette['pine']
palette['ginkgo']=palette['gold']
palette['spruce']=palette['pine']

@lru_cache(None)
def texture(name,noncolour=False):
    im=bpy.data.images.load(str(DATA/name),check_existing=True)
    if noncolour:im.colorspace_settings.name='Non-Color'
    return im

@lru_cache(None)
def leaf_shader(species):
    atlas,tones=palette[species]
    ma,nt,bs=base('November | '+species,tones.split()[0],.64,0)
    bs.inputs['IOR'].default_value=1.38
    bs.inputs['Specular IOR Level'].default_value=.275
    uv=node(nt,'UVMap')
    info=node(nt,'ObjectInfo')
    mix=node(nt,'MixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1
    attr=node(nt,'Attribute');attr.attribute_name='Senescence'
    join(nt,attr,mix,0,1)
    colour=ramp(nt,info,'#f6f6ef','#e0cb9f',.1,.96)
    nt.links.new(info.outputs['Random'],colour.inputs[0])
    join(nt,colour,mix,0,2)
    if species in ('poplar','locust','plane','green','gold','sparse'):
        # Identical objects of different age share geometry but differ in chlorophyll loss.
        age=ramp(nt,info,(.63,.873,.617,1),(1.18,.793,.456,1),.04,.926)
        nt.links.new(info.outputs['Color'],age.inputs[0])
        if species=='poplar':
            age.color_ramp.elements[0].color=(.381,.578,.406,1)
            age.color_ramp.elements[1].color=(1.264,.802,.621,1)
            age.color_ramp.elements.new(.54).color=(1.152,1.06,.878,1)
        mix=tint(nt,mix,age,.86)
    if atlas==0:
        xy=join(nt,uv,node(nt,'SeparateXYZ'))
        x=node(nt,'Math');x.operation='SUBTRACT';join(nt,xy,x);x.inputs[1].default_value=.5
        radial=node(nt,'Math');radial.operation='ARCTAN2';join(nt,x,radial);join(nt,xy,radial,1,1)
        freq=node(nt,'Math');freq.operation='MULTIPLY';freq.inputs[1].default_value=164;join(nt,radial,freq)
        sine=node(nt,'Math');sine.operation='SINE';join(nt,freq,sine)
        grain=ramp(nt,sine,(.71,.63,.47,1),(1.14,1.06,.94,1),0,.9)
        depth=join(nt,xy,node(nt,'ValToRGB'),1)
        depth.color_ramp.elements[0].color=(.42,.59,.33,1)
        depth.color_ramp.elements[1].color=(1.22,1.12,.92,1)
        out=tint(nt,tint(nt,mix,grain,.6),depth)
        bump(nt,bs,grain,.19,.00026)
    else:
        t=join(nt,uv,node(nt,'TexImage'))
        t.image=texture('LeafSet%03d_Color.jpg'%atlas if atlas>0 else 'pine_tree_01_twig_diff_1k.png')
        avg=join(nt,t,node(nt,'RGBToBW'))
        mod=ramp(nt,avg,(.41,.35,.31,1),(1.41,1.35,1.24,1),.013,.39 if atlas in (14,9,24) else .24)
        out=tint(nt,mix,mod,.78 if atlas>0 else .59)
        if atlas<0:out=vec(nt,out,(1.52,1.63,1.44))
        bump(nt,bs,avg,.19,.0007)
    join(nt,out,bs)
    trans=node(nt,'BsdfTranslucent')
    plus=vec(nt,out,(1.57,1.46,.91))
    join(nt,plus,trans)
    duo=node(nt,'MixShader')
    duo.inputs[0].default_value=.304 if atlas>=0 else .265
    join(nt,bs,duo,0,1);join(nt,trans,duo,0,2)
    if atlas==-1:
        mask=join(nt,uv,node(nt,'TexImage'));mask.image=texture('pine_tree_01_twig_alpha_1k.png',True)
        fac=join(nt,mask,node(nt,'Math'));fac.operation='GREATER_THAN';fac.inputs[1].default_value=.22
        sw=join(nt,fac,node(nt,'MixShader'))
        join(nt,node(nt,'BsdfTransparent'),sw,0,1);join(nt,duo,sw,0,2);duo=sw
    join(nt,duo,nt.nodes.get('Material Output'))
    return ma

@lru_cache(None)
def timber(kind='grey',lime=False):
    slug,col,scale={
        'cherry':('chinese_hackberry_bark','#564841',.79),
        'lichen':('chinese_hackberry_bark','#766859',.66),
        'grey':('bark_willow_02','#64584b',.62),
        'acacia':('jolcham_oak_bark_01','#5c5049',.71),
        'pine':('pine_bark','#533c2b',.69)
    }[kind]
    ma,nt,bs=base('Bole | '+kind+(' | limewash' if lime else ''),col,.845,0)
    uv=join(nt,node(nt,'UVMap'),node(nt,'VectorMath'));uv.operation='SCALE';uv.inputs['Scale'].default_value=scale
    tex=photo(nt,slug,uv)
    norm=join(nt,photo(nt,slug,uv,'nor_gl'),node(nt,'NormalMap',Strength=.921),0,'Color')
    p=join(nt,tex,node(nt,'RGBToBW'))
    a=ramp(nt,p,rgb(col,.21),rgb(col,2.75),.004,.33 if kind in ('acacia','pine') else .426)
    pattern=ramp(nt,noise_tex(nt,2.84,4),(.38,.4,.36,1),(1.42,1.39,1.24,1),.258,.662)
    out=tint(nt,tint(nt,a,tex,.249,'MIX'),pattern,.563)
    if lime:
        # Long broken vertical ridges of mature poplar bark below the lower forks.
        xyz=vec(nt,uv,(4.3,.83,1.))
        ridges=join(nt,xyz,node(nt,'TexNoise',Scale=5.5,Detail=5.1,Roughness=.643,Distortion=.234))
        tears=ramp(nt,ridges,(.237,.23,.217,1),(1.22,1.18,1.14,1),.323,.469)
        out=tint(nt,out,tears,.76)
    if lime:
        # World height from the actual foot. A different lime edge and rub-through on every trunk.
        h=node(nt,'Math');h.operation='SUBTRACT'
        geom=join(nt,node(nt,'NewGeometry'),node(nt,'SeparateXYZ'),'Position')
        origin=join(nt,node(nt,'ObjectInfo'),node(nt,'SeparateXYZ'),'Location')
        join(nt,geom,h,2);join(nt,origin,h,2,1)
        wobble=join(nt,noise_tex(nt,3.94,4),node(nt,'Math'));wobble.operation='MULTIPLY_ADD'
        wobble.inputs[1].default_value=.356;wobble.inputs[2].default_value=-.17
        vary=node(nt,'ObjectInfo')
        delta=join(nt,vary,node(nt,'Math'),'Random');delta.operation='MULTIPLY_ADD'
        delta.inputs[1].default_value=.243;delta.inputs[2].default_value=-.126
        wave=join(nt,delta,node(nt,'Math'));wave.operation='ADD';join(nt,wobble,wave,0,1)
        line=join(nt,wave,node(nt,'Math'));line.operation='ADD';join(nt,h,line,0,1)
        lime0=ramp(nt,line,(.91,.91,.91,1),(0,0,0,1),.947,1.01)
        rub=ramp(nt,p,(.18,.18,.18,1),(.99,.99,.99,1),.018,.088)
        out=tint(nt,out,tint(nt,pattern,'#d6d1be'),tint(nt,lime0,rub),'MIX')
    join(nt,out,bs)
    flecks=join(nt,p,node(nt,'Bump',Strength=.44,Distance=.018),0,'Height')
    join(nt,norm,flecks,0,'Normal')
    if lime:
        ridge=join(nt,tears,node(nt,'Bump',Strength=.48,Distance=.009),0,'Height')
        join(nt,flecks,ridge,0,'Normal')
        flecks=ridge
    join(nt,flecks,bs,0,'Normal')
    return ma

# Three coordinates: chord, height along the blade, displacement of the margin.
# Use low-poly silhouettes in the middle distance. Medium and near silhouettes
# are triangulated around a lifted rib, using their actual textures rather than alpha cards.
OVAL=[(0,.02),(.32,.17),(.49,.43),(.436,.70),(.21,.91),(0,1),(-.19,.867),(-.38,.74),(-.476,.48),(-.37,.229)]
FAN=[(-.014,0),(.019,0),(.066,.292),(.46,.65),(.414,.822),(.29,.933),(.08,.99),(0,.76),(-.071,.987),(-.247,.952),(-.38,.87),(-.464,.699),(-.066,.28)]
LOBE=[(0,.02),(.048,.219),(.35,.235),(.275,.337),(.457,.545),(.20,.519),(.235,.79),(.103,.747),(0,.99),(-.092,.763),(-.192,.832),(-.206,.555),(-.463,.58),(-.31,.332),(-.371,.237),(-.08,.246)]
SPRIG=[(-.086,0),(.102,0),(.451,.222),(.496,.741),(.206,.982),(-.188,.982),(-.462,.767),(-.485,.282)]

def leaf_mesh(kind,tip_data,detail,seed):
    # Each point is a petiole. Build a folded, textured lamina on its own normal.
    if not tip_data:return None
    A,tones=palette[kind]
    rng=np.random.default_rng(seed)
    pal=np.asarray([rgb(s) for s in tones.split()],dtype='f')
    rows=np.asarray(tip_data,dtype='f')
    n=len(rows)
    start=rows[:,:3]
    theta,elev,roll,length,shade=rows[:,3:].T
    lateral=np.stack((np.cos(theta),np.sin(theta),np.zeros(n)),axis=1)
    along=np.stack((-np.sin(theta)*np.cos(elev),np.cos(theta)*np.cos(elev),np.sin(elev)),axis=1)
    up=np.cross(lateral,along)
    side=lateral*np.cos(roll)[:,None]+up*np.sin(roll)[:,None]
    normal=np.cross(side,along)
    wide={13:.254,0:.98,14:.57,9:.70,24:.77,27:.955,-1:.56}[A]
    if not detail and A!=-1:
        form=[(0,.035),(.4,.371),(.31,.788),(0,.984),(-.33,.765),(-.403,.432)]
        if A==0:form=[(0,.03),(.43,.65),(.31,.939),(-.11,.96),(-.406,.679)]
    elif A==0:form=FAN
    elif A==27:form=LOBE
    elif A==-1:form=SPRIG
    else:form=OVAL
    h=len(form);anchor=(0,.48)
    if detail:
        form=form+[anchor]
        tris=[[h,j,(j+1)%h] for j in range(h)]
    else:
        tris=[[0,j+1,j+2] for j in range(h-2)]
    h=len(form)
    x,y=np.asarray(form,dtype='f').T
    width=length*wide*rng.uniform(.85,1.16,n)
    sag=rng.uniform(-.19,.143,(n,1))
    chord=x[None,:]*width[:,None]
    mid=y[None,:]*length[:,None]
    disp=length[:,None]*(sag*y*y-.154*np.abs(x)[None,:]+.027*np.sin(9*y)[None,:]*x)
    pos=start[:,None,:]+chord[:,:,None]*side[:,None,:]+mid[:,:,None]*along[:,None,:]+disp[:,:,None]*normal[:,None,:]
    atlas=np.asarray(ATLAS[A]);ix=rng.integers(len(atlas),size=n)
    left,bottom,dx,dy=atlas[ix].T
    uv=np.zeros((n,h,2),dtype='f')
    xx=.5+x*.91
    yy=y
    if A==-1:xx=.5+x*1.04
    if A not in (0,-1):
        yy=.094+y*.864
        xx=.50+x*.802
    uv[:,:,0]=(left[:,None]+xx[None,:]*dx[:,None])/1024.
    uv[:,:,1]=1-(bottom[:,None]+(1-yy[None,:])*dy[:,None])/(512 if A==13 else 1024)
    f=(np.arange(n,dtype='i')[:,None,None]*h+np.asarray(tris,dtype='i')[None,:,:]).ravel()
    colours=pal[shade.astype('i')%5]
    colours[:,:3]*=rng.uniform(.65,1.26,(n,1)).astype('f')
    me=bpy.data.meshes.new(kind+' | individual leaves')
    me.vertices.add(n*h)
    me.vertices.foreach_set('co',np.asarray(pos,dtype='f').ravel())
    me.loops.add(len(f));me.loops.foreach_set('vertex_index',f)
    me.polygons.add(len(f)//3)
    me.polygons.foreach_set('loop_start',np.arange(0,len(f),3,dtype='i'))
    layer=me.uv_layers.new(name='Surface')
    layer.data.foreach_set('uv',uv.reshape(-1,2)[f].ravel())
    col=me.color_attributes.new(name='Senescence',type='BYTE_COLOR',domain='POINT')
    col.data.foreach_set('color',np.repeat(colours,h,axis=0).ravel())
    if detail and kind not in ('pine','crooked','cypress') and os.getenv('FLUTTER','1')!='0':
        flex=me.attributes.new(name='hinge',type='FLOAT_VECTOR',domain='POINT')
        delta=normal[:,None,:]*mid[:,:,None]*rng.uniform(-.29,.336,(n,1,1))
        flex.data.foreach_set('vector',np.asarray(delta,dtype='f').ravel())
    me.materials.append(leaf_shader(kind))
    me.update()
    return me
