"""Planting at eye level and below. Geometry in metres, shot-local LOD.

A batch holds one botanical material. Mesh prototype transforms vary while
the samples stay rooted in the same places for the whole take, including
the shutter interval. See research/understory.md for references and data.
"""
from functools import lru_cache
from math import cos, sin, atan2, hypot, pi, tau, ceil, floor, sqrt
import os
import random
import time

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import numpy as np

from studio import base, node, join, ramp, here, place
from surfaces import tint

DATA = here/'assets'/'understory'
HEDGES, DRIFTS = [], []

def hedge(p, q, z0, z1, width, *unused):
    HEDGES.append((p, q, z0, z1, width))

def litter(x, y, sx, sy, count, z=.012):
    DRIFTS.append((x, y, sx, sy, count, z))


def _array(items, prop, size, kind=np.float32):
    out = np.empty((len(items), size), kind)
    items.foreach_get(prop, out.ravel())
    return out


def _mesh(name, v, f, material, uv=None, colour=None, smooth=True):
    """Triangles. UVs can be per vertex or per corner."""
    me = bpy.data.meshes.new(name)
    v = np.asarray(v, np.float32).reshape(-1, 3)
    f = np.asarray(f, np.int32).reshape(-1, 3)
    me.vertices.add(len(v))
    me.vertices.foreach_set('co', v.ravel())
    me.loops.add(f.size)
    me.loops.foreach_set('vertex_index', f.ravel())
    me.polygons.add(len(f))
    me.polygons.foreach_set('loop_start', np.arange(0, f.size, 3, dtype=np.int32))
    if smooth:
        me.polygons.foreach_set('use_smooth', np.ones(len(f), np.bool_))
    if uv is not None:
        u = np.asarray(uv, np.float32).reshape(-1, 2)
        if len(u) == len(v):
            u = u[f]
        layer = me.uv_layers.new(name='Atlas')
        layer.data.foreach_set('uv', u.ravel())
    if colour is not None:
        c = np.ones((len(v), 4), np.float32)
        c[:, :3] = np.asarray(colour, np.float32).reshape(-1, 3)
        attr = me.color_attributes.new(name='Age', type='FLOAT_COLOR', domain='POINT')
        attr.data.foreach_set('color', c.ravel())
    me.materials.append(material)
    me.update()
    return me


def _image(nt, filename, data=False):
    folder = here/'art'/'twigs' if filename in ('LeafSet009_Color.jpg','LeafSet027_Color.jpg') else DATA
    im = bpy.data.images.load(str(folder/filename), check_existing=True)
    if data:
        im.colorspace_settings.name = 'Non-Color'
    tex = node(nt, 'TexImage')
    tex.image = im
    return tex


def _thin(nt, bs, col, scatter, alpha=None):
    """A little diffuse transmission without caustics or a glass volume."""
    join(nt, col, bs)
    bs.inputs['Specular IOR Level'].default_value = .26
    output = bs
    if scatter:
        out = node(nt, 'MixShader')
        out.inputs[0].default_value = scatter
        join(nt, bs, out, 0, 1)
        join(nt, join(nt, col, node(nt, 'BsdfTranslucent')), out, 0, 2)
        output = out
    if alpha:
        cut = join(nt, alpha, node(nt, 'Math'))
        cut.operation = 'GREATER_THAN'
        cut.inputs[1].default_value = .445
        cover = join(nt, cut, node(nt, 'MixShader'))
        join(nt, node(nt, 'BsdfTransparent'), cover, 0, 1)
        join(nt, output, cover, 0, 2)
        output = cover
    join(nt, output, nt.nodes.get('Material Output'))


GRASS = 'grass_medium_01'
TUFT = 'grass_medium_02'
BERMUDA = 'grass_bermuda_01'
HERB = 'weed_plant_02'
SPRIG = 'shrub_04'
WAND = 'shrub_02'
WOOD = 'dry_branches_medium_01'
ROOT = 'root_cluster_01'
SCRUB = 'searsia_lucida'


@lru_cache(None)
def _foliage(slug, mode='scan'):
    fallen = slug.startswith('LeafSet')
    woody = slug in (ROOT, WOOD)
    blades = slug in (GRASS, TUFT, BERMUDA)
    m, nt, bs = base('Planting · '+slug+' '+mode, '#7c8148',
                     .8 if woody else .65 if fallen or blades else .49, 0)
    age = node(nt, 'VertexColor')
    age.layer_name = 'Age'
    if slug in ('meadow', 'stems', 'fan'):
        col = age
        if slug == 'meadow':
            world = node(nt, 'NewGeometry')
            signal = join(nt, world, node(nt,'TexNoise', Scale=.573,Detail=5.), 'Position')
            group = ramp(nt,signal,(.7,.84,.72,1.),(1.43,1.23,.95,1.),.27,.73)
            col = tint(nt,age,group)
        if slug == 'fan':
            # Slight mottling in the ginkgo lamina.
            tex = join(nt, node(nt, 'TexCoord'), node(nt, 'TexNoise', Scale=82, Detail=4), 'Object')
            col = tint(nt, age, ramp(nt, tex, (.52, .38, .31, 1), (1.1, 1.1, 1.01, 1)))
        _thin(nt, bs, col, .09 if slug == 'meadow' else 0)
        return m
    tex = _image(nt, slug+('_Color.jpg' if fallen else '_diff_1k.jpg'))
    alpha = None
    if not woody and mode != 'clipped':
        alpha = _image(nt, slug+('_Opacity.jpg' if fallen else '_alpha_1k.png'), True)
    if not blades:
        normal = _image(nt, slug+('_NormalGL.jpg' if fallen else '_nor_gl_1k.jpg'), True)
        norm = join(nt, normal, node(nt, 'NormalMap', Strength=.63 if woody else .42), 0, 'Color')
        join(nt, norm, bs, 0, 'Normal')
    if mode in ('clipped', 'fallen'):
        col = tint(nt, tex, age)
    else:
        variation = join(nt, node(nt, 'ObjectInfo'), node(nt, 'Math'), 'Random')
        variation.operation = 'MULTIPLY_ADD'
        variation.inputs[1].default_value = .78
        variation.inputs[2].default_value = .09
        if slug in (GRASS, TUFT):
            dry = _image(nt, slug+'_dry_diff_1k.jpg')
            col = tint(nt, tex, dry, variation, 'MIX')
            col = tint(nt, col, (1.47, 1.37, .99, 1))
        elif woody:
            col = tex
        else:
            green = (.66, .88, .54, 1) if not blades else (1.26, 1.44, 1.1, 1)
            old = (1.42, .88, .57, 1) if not blades else (2.16, 1.4, .77, 1)
            col = tint(nt, tex, ramp(nt, variation, green, old, .19, .84))
    _thin(nt, bs, col, 0 if woody else .07 if fallen else .17, alpha)
    return m


@lru_cache(None)
def _scan(slug, part):
    with np.load(DATA/(slug+'.npz'), allow_pickle=False) as src:
        return src[part+'_v'], src[part+'_f'], src[part+'_t']


@lru_cache(None)
def _plant(slug, part):
    v, f, t = _scan(slug, part)
    if slug == ROOT:
        # The donor grew on a steep bank. Subtract the broad bank shape,
        # retaining the radial ridges, then bury every open boundary edge.
        v = v.copy()
        x,y,h = v.T
        basis = np.stack((np.ones(len(x)),x,y,x*y,x*x,y*y,x*x*y,x*y*y,y**3,x**3),1)
        h -= basis@np.linalg.lstsq(basis,h,rcond=None)[0]
        edges = np.sort(f[:,[0,1,1,2,2,0]].reshape(-1,2),1)
        unique,count = np.unique(edges,axis=0,return_counts=True)
        edge = np.unique(unique[count==1])
        h[edge] = np.minimum(h[edge],-.135)
        y += .36
        # Leave the inside of the pit to the whitewashed structural roots.
        rim = np.clip((np.hypot(x,y)-1.19)/.61,0.,1.)
        h[:] = h*rim*rim*(3.-2.*rim) - .048*(1.-rim)
    return _mesh(slug+' '+part, v, f, _foliage(slug), t)


def _faces(n, w, faces):
    return (w*np.arange(n, dtype=np.int32)[:, None, None]+
            np.array(faces, np.int32)[None, :, :]).reshape(-1, 3)


def _unit(v):
    return v / np.maximum(.000001, np.linalg.norm(v, axis=1, keepdims=True))


def _angles(a, h=0):
    return np.column_stack((np.cos(a), np.sin(a), np.broadcast_to(h, a.shape)))


def _stems(a, b, r, col):
    """Tapered three-sided rods from root to bud."""
    along = _unit(b-a)
    u = _unit(np.cross(along, [.17, 1., 0.]))
    v = np.cross(along, u)
    sides = np.array([u, -.5*u+.8660254*v, -.5*u-.8660254*v]).transpose(1, 0, 2)
    s = sides * np.asarray(r).reshape(-1, 1, 1)
    p = np.concatenate((a[:, None, :]+s, b[:, None, :]+s*.47), 1)
    f = _faces(len(p), 6, [(0,1,4), (0,4,3), (1,2,5), (1,5,4), (2,0,3), (2,3,5)])
    return p.reshape(-1, 3), f, np.repeat(col, 6, 0)


# Pixels inside the opaque outline at each of nine positions along the midrib.
# Sheared shoots use actual leaf geometry, avoiding layer upon layer of alpha.
_VEINS = np.load(DATA/'shrub_04_veins.npy', allow_pickle=False)


def _blades(lod, p, direction, side, length, width, rng):
    n = len(p)
    indices = ([0,1,3,4,5,7,8], [0,2,4,6,8], [0,2,5,8], [0,4,8])[lod]
    strips = _VEINS[rng.integers(len(_VEINS),size=n)][:,indices]
    u0, u1, y = strips.transpose(2,0,1)
    cen = (u0+u1)*.5
    y0 = y[:,:1]
    f = (y-y0)/(y[:,-1:]-y0)
    # Off-centre tips, rolled sides and a pitched fold in the lamina.
    normal = np.cross(side,direction)
    width = width/np.maximum(1e-4,np.max(u1-u0,axis=1)[:,None])
    bend = length*rng.uniform(-.07,.28,(n,1))
    skew = rng.uniform(-.58,.58,(n,1))
    reach = f*length
    sweep = (cen-cen[:,:1])*width + f*f*skew*length*.23
    rise = 4*f*(1-f)*bend
    rise[:, -1] -= length[:,0]*.067
    v, t, triangles = [], [], []
    def point(j, u, scale):
        pos = (p + direction*reach[:,j:j+1] + side*(sweep[:,j:j+1]+(u-cen[:,j:j+1])*width*scale)
               + normal*(rise[:,j:j+1] + .102*skew*scale*reach[:,j:j+1]))
        v.append(pos)
        t.append(np.column_stack((u, y[:,j])))
    point(0,cen[:,0:1],0)
    for j in range(1,len(indices)-1):
        point(j,u0[:,j:j+1],2)
        point(j,u1[:,j:j+1],2)
        k = 2*j
        if j == 1:
            triangles.append((0,1,2))
        else:
            triangles.extend(((k-3,k-1,k-2),(k-2,k-1,k)))
    point(len(indices)-1,cen[:,-1:],0)
    triangles.append((len(v)-3,len(v)-1,len(v)-2))
    return np.stack(v,1), _faces(n,len(v),triangles), np.stack(t,1)


@lru_cache(None)
def _pruned(style, lod, variant):
    """Open branch framework, paired leaves and a few tips above the shear line.

    A module of a long hedge has foliage on four sides, including both ends.
    A few centimetres of overlap break the seams between adjacent modules.
    """
    rng = np.random.default_rng(1031 + variant*131 + lod*781 + 71*(style=='hedge'))
    U = rng.uniform
    rows = (4, 3, 2, 2)[lod]
    count = (1650, 840, 363, 119)[lod]
    if style == 'hedge':
        count = int(count*1.25)
    n = count
    a = U(0,tau,n)
    if style == 'hedge':
        # A variable radius shoulder joining the sheared top to the sides.
        ends = U(-1., 1., (n,3))
        which = rng.choice(3, n, p=(.23,.23,.54))
        ends[np.arange(n),which] = np.sign(ends[np.arange(n),which])
        ends[:,2] = np.where(which==2, 1., ends[:,2])
        normal = _unit(np.sign(ends)*np.abs(ends)**5)
        ends /= np.sum(np.abs(ends)**8,axis=1,keepdims=True)**.125
    else:
        z = U(-.79, 1., n)
        ends = _angles(a)*np.sqrt(1-z*z)[:,None]
        ends[:,2] = z
        normal = _unit(ends*[1,1,1.5])
        ends[:, :2] *= (1.03+.065*np.sin(5*a+variant)+.034*np.sin(3*a-variant))[:,None]
        ends[:, 2] += .066*np.sin(5*a+.5*np.cos(7*z))
    ends *= [.795,.795,.348]
    ends[:,2] += .457
    # Terminal shoots and coloured seasonal clusters reach the outer surface.
    ends += normal*U(-.086, .038, (n,1))
    ends[:,2] += .023*np.sin(ends[:,0]*8+variant)*np.cos(ends[:,1]*9)
    ends[U(0,1,n) < .035,2] += .054
    tips = ends.copy()
    dirs = _unit(normal + _angles(U(0,tau,n),U(.38,1.41,n))*.66)
    starts = ends - dirs*U(.087,.217,(n,1))
    stalks = []
    # A finite number of old forks carry the younger sprays. Do not
    # connect every branch directly to the centre of a notional ball.
    base = starts*[.72,.72,.54]
    base += U(-.091,.091,(n,3))
    base[:,2] = np.maximum(.011,base[:,2])
    # Group nearby shoot bases before placing the tapered primary wood.
    grids = np.floor((base+[.82,.82,0])*6.).astype(int)
    buckets, cluster = np.unique(grids,axis=0,return_inverse=True)
    branches = buckets/6. - [.82,.82,0] + U(.028,.14,buckets.shape)
    branches[:,2] *= .81
    bases = branches[cluster]
    stemcol = np.array([.096,.064,.032])*U(.38,1.46,(n,1))
    stalks.append(_stems(bases,starts,U(.0018,.0042,n),stemcol))
    if lod < 2:
        stalks.append(_stems(starts,tips,U(.0011,.0024,n),stemcol))
    nbranch = len(branches)
    joints = branches*[.62,.62,.53]+U(-.082,.082,branches.shape)
    joints[:,2] = np.maximum(.014,joints[:,2])
    stalks.append(_stems(joints,branches,U(.006,.012,nbranch),stemcol[:nbranch]))
    old = np.floor((joints[:,:2]+.8)*3.5)/3.5-.66
    roots = np.column_stack((old,np.full(nbranch,-.061)))
    stalks.append(_stems(roots,joints,U(.011,.025,nbranch),stemcol[:nbranch]))
    # Each node gives a pair of opposite blades. Phyllotaxis rotates by 90°.
    k = 2*rows
    n = count*k
    row = np.repeat(np.arange(rows), 2)
    f = np.tile((row+.82)/rows,count)[:,None]
    p = np.repeat(starts,k,0)*(1.-f)+np.repeat(tips,k,0)*f
    phi = (np.repeat(a,k) + np.tile(row*1.571 + np.arange(k)*pi,count)+U(-.49,.49,n))
    shoot = np.repeat(dirs,k,0)
    length = U(.039,.073,(n,1))*(.91,1.21,1.72,2.61)[lod]*(1.25-.28*f)
    blade = _unit(_angles(phi,U(-.78,.46,n))+.66*shoot)
    side = _unit(np.cross(blade, _angles(phi+.8, 2.1)))
    narrow = U(.184,.324,(n,1))
    v, fcs, t = _blades(lod, p, blade, side, length, length*narrow, rng)
    red = np.repeat(U(0,1,count)<(.036+.018*(variant%3)),k)
    colour = np.repeat(np.array([[.59, .81, .39]]),n,0)
    colour[red] = (1.23,.68,.318)
    colour *= np.repeat(U(.74,1.26,count),k)[:,None]*U(.72,1.27,(n,1))*(.66+f*.47)
    colour *= np.clip(p[:,2:]*.89+.53,.4,1.21)
    c = np.repeat(colour,v.shape[1],0)
    key = f'Trimmed {style} {lod} {variant}'
    leaves = _mesh(key, v, fcs, _foliage(SPRIG,'clipped'), t, c)
    wood = None
    if stalks:
        vs, fs, cs = [], [], []
        start = 0
        for w, f, c in stalks:
            vs.append(w)
            cs.append(c)
            fs.append(f+start)
            start += len(w)
        wood = _mesh(key+' twigs', np.concatenate(vs), np.concatenate(fs),
                     _foliage('stems'), colour=np.concatenate(cs))
    return leaves, wood


def _clip(p, az, w, d, h, style, lod, v):
    for me in _pruned(style,lod,v):
        if me:
            place(me,p,az,(w/1.736,d/1.736,h/.873))


class Terrain:
    """Find walkable surfaces and soil on the *actual* constructed site.

    Only the large, mostly horizontal triangles of the static civil works
    go into this small BVH. Raised islands win over the underlying paving,
    and different flights and grass terraces keep their own elevations.
    """
    def __init__(self):
        from studio import grass
        from surfaces import ground
        surfaces = {grass(): 1, ground('soil'): 2}
        points, labels = [], []
        for ob in bpy.context.scene.objects:
            if ob.type != 'MESH' or ob.location.length > .0001 or ob.scale[:] != (1.,1.,1.):
                continue
            mesh = ob.data
            if not len(mesh.polygons):
                continue
            z = _array(mesh.vertices, 'co', 3)
            if z[:,2].min() > 5.3 or z[:,2].max() < -.3:
                continue
            ii = _array(mesh.loop_triangles,'vertices',3,np.int32)
            pp = z[ii]
            cr = np.cross(pp[:,1]-pp[:,0],pp[:,2]-pp[:,0])
            ok = ((np.abs(cr[:,2]) > .023) & (cr[:,2]**2 > .62*np.sum(cr*cr,1)) &
                  (pp[:,:,2].min(1) < 5.3) & (pp[:,:,2].max(1) > -.36))
            if not ok.any():
                continue
            mm = np.array([surfaces.get(m,0) for m in mesh.materials] or [0], np.uint8)
            m = _array(mesh.loop_triangles, 'material_index',1,np.int32)
            labels.append(mm[m[ok,0]])
            points.append(pp[ok])
        xyz = np.concatenate(points).reshape(-1,3)
        which = np.arange(len(xyz),dtype=np.int32).reshape(-1,3)
        self.bvh = BVHTree.FromPolygons(xyz.tolist(), which.tolist(), all_triangles=True)
        self.labels = np.concatenate(labels)

    def sample(self, x, y, z, up=.054, down=.149):
        pt, norm, ix, dist = self.bvh.ray_cast((x,y,z+up),(0,0,-1),up+down)
        if pt is None:
            return None
        return pt, norm if norm.z > 0 else -norm, self.labels[ix]


# Crop windows of the individual fallen leaves. UVs originate at lower left.
_ATLAS = {
    'LeafSet006': [
        (.515,.682,.943,.894),(.036,.676,.501,.881),(.035,.382,.498,.575),
        (.532,.361,.935,.569),(.030,.081,.470,.280),(.513,.078,.953,.276)],
    'LeafSet009': [
        (.356,.526,.641,.965),(.024,.546,.309,.961),(.686,.527,.957,.947),
        (.373,.067,.617,.464),(.690,.056,.975,.456),(.022,.071,.314,.440)],
    'LeafSet027': [
        (.048,.681,.291,.983),(.368,.682,.633,.980),(.719,.677,.953,.969),
        (.709,.341,.961,.659),(.036,.350,.308,.645),(.388,.348,.614,.645),
        (.732,.002,.953,.329),(.046,.015,.285,.325),(.400,.013,.624,.319)]}


def _fallen_mesh(slug, pts, seed):
    """Curled laminae with low points touching the pavement."""
    rng = np.random.default_rng(seed)
    n = len(pts)
    U = lambda a,b: rng.uniform(a,b,(n,1))
    pts = np.asarray(pts)
    a = pts[:,3]
    axial = _angles(a)
    lateral = _angles(a+pi/2)
    size = pts[:,4:5]
    if slug == 'fan':
        # Separate lobes and stalk, including shallow splits in the margin.
        angles = np.linspace(-1.05,1.05,11)[None,:]*U(.65,1.28)
        r = size*rng.uniform(.49,.643,(n,11))
        r[:,5] *= U(.56,.91)[:,0]
        x = np.column_stack((-size*.48,-size*.48,-size*.061,-size*.061,
                             r*np.cos(angles)-size*.054))
        y = np.column_stack((-size*.015,size*.015,-size*.018,size*.018,r*np.sin(angles)))
        fcs = [(0,1,3),(3,2,0)]+[(i,i+1,2 if i<9 else 3) for i in range(4,14)]+[(2,9,3)]
        t = None
        gold = U(.48,1.15)
        colour = np.column_stack((gold,gold*U(.46,.87),gold*U(.019,.095)))
    else:
        cols, rows = 3, 5
        q = np.tile(np.linspace(-.5,.5,cols),rows)
        s = np.repeat(np.linspace(-.5,.5,rows),cols)
        width = {'LeafSet006':.46, 'LeafSet009':.67, 'LeafSet027':.85}[slug]
        x, y = size*s, width*size*q*U(.82,1.12)
        fcs = [(k,k+cols,k+1) for k in range(cols*(rows-1)) if k%cols<cols-1]
        fcs += [(a+1,b,b+1) for a,b,c in fcs]
        uv = np.column_stack((s+.5,q+.5) if slug=='LeafSet006' else (q+.5,s+.5))
        bounds = np.array(_ATLAS[slug])[rng.integers(0,len(_ATLAS[slug]),n)]
        t = bounds[:,None,:2] + uv*(bounds[:,None,2:]-bounds[:,None,:2])
        # Keep the texture's veins and blemishes while shifting the chlorophyll.
        grade = U(0,1)
        colour = np.column_stack((U(1.06,1.86), .40+grade*.58, U(.28,.82)))
        if slug=='LeafSet009':
            colour *= [1.56,.95,1.13]
        if slug=='LeafSet027':
            colour *= [.77,.88,1.]
    h = U(.03,.35)*x*x/size + U(-.16,.32)*np.abs(y)
    h += x*y/size*U(-.36,.36) + x*U(-.09,.09)
    h -= h.min(1,keepdims=True)
    v = pts[:,None,:3] + x[:,:,None]*axial[:,None,:] + y[:,:,None]*lateral[:,None,:]
    v[:,:,2] += h
    f = _faces(n,x.shape[1],fcs)
    return _mesh('Fallen · '+slug,v,f,_foliage(slug,'fallen'),t,
                 np.repeat(colour,x.shape[1],axis=0))


@lru_cache(None)
def _sward(lod, variant):
    """Mixed clipped and uncut blades on a patch of short grass.

    Each root carries several blades. Small, sparse patches and several
    rotations keep the near and middle distances from reading as a lawn grid.
    """
    rng = np.random.default_rng(813+variant*377+lod*31)
    count = (1310, 488, 217, 87, 184)[lod]
    k = 4
    n = count*k
    U = lambda a,b: rng.uniform(a,b,(n,1))
    extent = 2.18 if lod==4 else .77
    x, y = np.repeat(rng.uniform(-extent/2,extent/2,(count,2)),k,axis=0).T
    p = np.column_stack((x,y,np.full(n,-.0045)))
    p[:, :2] += rng.normal(0,.006,(n,2))
    a = (U(0,tau)+.6)[:,0]
    r = _angles(a)
    s = _angles(a+pi/2)
    height = U(.028,.07)*np.repeat(rng.uniform(.66,1.28,count),k)[:,None]
    height *= (1.,.98,1.,.96,.96)[lod]
    width = U(.00075,.00195)*(1.,1.39,2.17,2.91,3.62)[lod]
    bent = r*height*U(.28,1.0) + [1.,.5,0.]*height*.12
    tip = p + bent + [0.,0.,1.]*height
    base = p+s*width
    other = p-s*width
    age = np.repeat(rng.uniform(0,1,count),k)[:,None]
    dry = np.clip((age-.594)*2.26+U(-.17,.17),0.,1.)
    col = U(.69,1.31)*((1.-dry)*[.109,.173,.031]+dry*[.362,.248,.081])
    if lod == 4:
        col *= [1.18,1.17,1.18]
    if lod <= 1:
        mid = p+.32*bent+[0.,0.,.68]*height
        v = np.stack((base,other,mid-s*width*.79,mid+s*width*.79,tip),1)
        f = _faces(n,5,[(0,1,2),(0,2,3),(3,2,4)])
        c = col[:,None,:]*np.array([.56,.56,1.08,1.08,1.24])[None,:,None]
    else:
        v = np.stack((base,other,tip),1)
        f = _faces(n,3,[(0,1,2)])
        c = col[:,None,:]*np.array([.68,.68,1.27])[None,:,None]
    return _mesh('November grass',v,f,_foliage('meadow'),colour=c)


def _orient(ob, normal):
    if normal.z < .9998:
        q = Vector((0,0,1)).rotation_difference(normal)
        ob.rotation_euler = (q@ob.rotation_euler.to_quaternion()).to_euler()


def _tufts(rng, sample, wild=False, size=1.):
    pt,norm,kind = sample
    choice = rng.random()
    if wild and choice < .117:
        name,part = HERB,rng.choice('abcde')
    elif wild and choice < .374:
        name,part = TUFT,rng.choice('abcd')
        size *= .68
    elif choice < .71:
        name,part = GRASS,rng.choice(['small_b','small_a','mid_b','mid_c','large_b'])
    else:
        name,part = BERMUDA,rng.choice(['dead_b','seedling_a','seedling_b','medium_d','medium_c'])
    s = size*rng.uniform(.62,1.19)
    obj = place(_plant(name,part),pt-norm*.002,rng.uniform(0,tau),(s,s,s*(.81 if wild else .58)))
    _orient(obj,norm)
    return obj


# The entire take, including the reverse view, uses one static LOD envelope.
# A scene made from a named survey view uses that view's position instead.
def _survey(shot):
    import sys
    from timeline import TAKES
    if '--views' in sys.argv and shot in TAKES:
        module = sys.modules.get(os.getenv('MODULE',TAKES[shot][0]))
        if module and hasattr(module, 'views'):
            views = module.views()
            keys = sys.argv[sys.argv.index('--views')+1:]
            paths = [tuple(views[key][0][:2])*2 for key in keys if key in views]
            if paths:
                return paths
    from canopy import cameras
    route = cameras(shot)
    return [tuple(a)+tuple(b) for a,b in zip(route,route[1:])] or [(0.,0.,0.,0.)]


def _distance(x,y,paths):
    d = 1000.
    for a,b,c,e in paths:
        u,v = c-a,e-b
        t = max(0.,min(1.,((x-a)*u+(y-b)*v)/max(u*u+v*v,1.e-6)))
        d = min(d,hypot(x-a-t*u,y-b-t*v))
    return d


def _sway(obj, last, strength):
    """Wind acts on flexible upright shoots, with the root left at the origin."""
    from arbour import breeze
    strength *= float(os.getenv("WIND","1"))
    x,y,z = obj.location
    phase = .75*x+.65*y
    roll, pitch, az = obj.rotation_euler[:]
    # XYZ Euler tilt acts in local axes before each plant's random azimuth.
    east = .75*cos(az)+.65*sin(az)
    north = .65*cos(az)-.75*sin(az)
    for frame in range(-2,last+6,4):
        t = frame/24.
        force = breeze(t,x,y)
        pulse = (.89+.12*sin(8.3*t+phase))*strength*force
        obj.rotation_euler = (roll-north*pulse, pitch+east*pulse, az+.25*pulse)
        obj.keyframe_insert('rotation_euler',frame=frame)


@lru_cache(None)
def _canes(variant):
    """Lanceolate sprays above the brick planter on the upper landing."""
    rng = np.random.default_rng(17091+variant)
    U = rng.uniform
    n = 19
    roots = U(-.195,.195,(n,3))
    roots[:,2] = -.043
    foot = roots.copy()
    crown = U(-.286,.286,(n,3))
    crown[:,2] = U(.71,1.05,n)
    trunk = []
    blades = []
    for j in range(10):
        end = (1.-(j+1)*.1)*foot+(j+1)*.1*crown+U(-.013,.013,(n,3))
        bark = np.array([.21,.18,.06])*U(.45,1.14,(n,1))
        trunk.append(_stems(roots,end,(.0052-.00033*j)*U(.8,1.21,n),bark))
        roots = end
        if j < 2:
            continue
        # Each node feeds a slender side shoot, with alternating leaflets.
        angle = U(0,tau,n)+j*2.37
        spray = _angles(angle,U(.19,.92,n))*U(.141,.303,(n,1))
        spray *= 1.-max(j-7,0)*.239
        shoot = end+spray
        trunk.append(_stems(end,shoot,U(.001,.0021,n),bark))
        for i in (1,-1):
            point = shoot - spray*U(.07,.68,(n,1))
            axis = angle + i*U(.31,1.28,n)
            branch = _angles(axis,U(-.13,.69,n))*U(.095,.179,(n,1))
            trunk.append(_stems(point,point+branch,U(.0005,.00118,n),bark))
            for k in range(9):
                p = point + k/8.*branch
                phi = axis+(-1)**k*U(.21,1.31,n)
                blade = _angles(phi,U(-.29,.54,n))*U(.063,.144,(n,1))
                width = _angles(phi+pi/2,U(-.68,.61,n))*U(.006,.014,(n,1))
                tip = p+blade
                tip[:,2] -= U(.014,.078,n)
                mid = p+blade*.58
                near = p+blade*.26
                v = np.stack((p,near-width,near+width,mid-.83*width,mid+.83*width,tip),1)
                foliage = U(.68,1.4,(n,1))*np.array([.102,.156,.039])
                foliage *= .73+j*.048
                old = U(0.,1.,n)<.144
                foliage[old]*=[1.88,.83,.76]
                c = np.repeat(foliage,6,axis=0)
                blades.append((v.reshape(-1,3),_faces(n,6,[(0,1,2),(1,3,2),(2,3,4),(3,5,4)]),c))
    pieces = []
    for geom,name in ((trunk,'stems'),(blades,'meadow')):
        v,f,c = zip(*geom)
        offsets = np.cumsum([0]+list(map(len,v[:-1])))
        pieces.append(_mesh('Upper bed · '+name,np.concatenate(v),
                            np.concatenate([b+i for b,i in zip(f,offsets)]),
                            _foliage(name),colour=np.concatenate(c)))
    return tuple(pieces)


def _sway_grass(ob, last):
    """A bend proportional to squared height leaves the roots immobile."""
    from arbour import breeze
    if ob.data.shape_keys or os.getenv('WIND')=='0':
        return
    pts = _array(ob.data.vertices, 'co', 3)
    height = np.maximum(0.,pts[:,2])
    displacement = (height**2 * 1.48)[:,None]
    offset = np.column_stack((.74+.08*np.sin(pts[:,0]*8),
                              .65+.11*np.cos(pts[:,1]*9), -.127*np.ones(len(pts))))
    ob.shape_key_add(name='Rooted',from_mix=False)
    gust = ob.shape_key_add(name='Passing breeze',from_mix=False)
    gust.data.foreach_set('co',np.float32(pts+displacement*offset).ravel())
    gust.slider_max = 2.
    x,y = ob.location[:2]
    force = float(os.getenv('WIND','1'))
    for frame in range(-3,last+6,4):
        gust.value = max(0.,min(2.,force*breeze(frame/24.,x,y)))
        gust.keyframe_insert('value',frame=frame)


def _tumble(shot,ground):
    """One dry blade catching an eddy. Time in local frames, distance in m.

    The angular rate increases with the gust. A short hop, a little skid
    and a final half turn, with the lowest vertex checked at every frame.
    """
    from arbour import breeze
    events = {
        'gate': [(-1.66,8.38,.003,79,106,.94,.095,.105,'LeafSet006'),
                 (-.58,-4.31,.003,4,28,.57,.043,.079,'fan')],
        'ride': [(9.28,-69.58,0.,23,50,1.23,.173,.137,'LeafSet009'),
                 (8.76,-56.76,0.,71,98,.88,.078,.107,'LeafSet006')],
        'turn': [(8.72,143.19,.13,21,46,.72,.071,.114,'LeafSet009')],
        'library': [(29.68,112.34,4.35,79,105,.86,.086,.096,'LeafSet006')],
    }
    power = float(os.getenv('WIND','1'))
    if power <= 0.:
        return
    for i,(x,y,z,start,end,travel,lift,length,slug) in enumerate(events.get(shot,())):
        key = 1401+round(83*x-19*y)
        geo = _fallen_mesh(slug,[(0.,0.,0.,0.,length)],abs(key))
        obj = place(geo,(x,y,z))
        v = _array(geo.vertices,'co',3)
        frames = np.arange(start,end+1)
        t = (frames-start)/(end-start)
        gust = np.array([max(.18,breeze(f/24.,x,y)) for f in frames])
        u = np.cumsum(gust*np.sin(pi*t)**.65)
        u /= u[-1]
        for f,b in zip(frames,u):
            hop = max(0.,sin(1.75*pi*b))
            skip = max(0.,sin(2.35*pi*(b-.57))) if b>.57 else 0.
            xx = x+travel*(.841*b+.055*sin(tau*b))
            yy = y+travel*(.54*b+.073*sin(2.5*pi*b))
            hit = ground.sample(xx,yy,z,.035,.059)
            if not hit:
                hit = ground.sample(xx,yy,z,.08,.25)
            floor_z = hit[0].z if hit else z
            obj.rotation_euler = (1.33*hop-.61*skip,tau*b+.37*skip,
                                  1.85*sin(4.1*b)+2.34*b+.25*i)
            bottom = (v@np.asarray(obj.rotation_euler.to_matrix()[2])).min()
            rise = min(1.44,power)*lift*(hop+.26*skip)
            obj.location = (xx,yy,floor_z+.0012-bottom+rise)
            obj.keyframe_insert('location',frame=int(f))
            obj.keyframe_insert('rotation_euler',frame=int(f))


def _edging(points):
    """Individually seated tufts for broken ground near steps, kerbs and wells."""
    rng = np.random.default_rng(2342)
    n = 4*len(points)
    bases = np.repeat(np.asarray(points),4,axis=0)
    p = bases[:,:3] - [0.,0.,.004]
    U = lambda a,b: rng.uniform(a,b,(n,1))
    a = U(0,tau)[:,0]
    h = U(.026,.075)*bases[:,3:]
    s = _angles(a+pi/2)*U(.00187,.0046)
    p[:,:2] += rng.normal(0,.005,(n,2))
    tip = p + h*(_angles(a)*U(.17,1.)+[0.,0.,1.])
    v = np.stack((p-s,p+s,tip),1)
    f = _faces(n,3,[(0,1,2)])
    r = np.repeat(rng.uniform(0,1,(len(points),1)),4,axis=0)
    dry = np.clip((r-.55)*2.2+U(-.16,.16),0.,1.)
    col = U(.62,1.29)*((1.-dry)*[.109,.173,.031]+dry*[.362,.248,.081])
    c = col[:,None,:]*np.array([.48,.48,1.37])[None,:,None]
    return _mesh('Grass at the kerb',v,f,_foliage('meadow'),colour=c)


class Planting:
    def __init__(self,shot):
        from timeline import TAKES
        self.shot = shot
        self.last = TAKES.get(shot,(None,120))[1]
        self.paths = _survey(shot)
        self.ground = Terrain()
        self.leaves = {k:[] for k in (*_ATLAS,'fan')}
        self.rng = random.Random(27352)
        self.moving = 0
        self.swaying_grass = 0
        self.fringe = []
        self.tuft_count = 0

    def dist(self,x,y):
        return _distance(x,y,self.paths)

    def sway(self,ob,strength):
        if self.moving < 85 and os.getenv('WIND')!='0':
            _sway(ob,self.last,strength)
            self.moving += 1

    def blades(self,x0,x1,y0,y1,height,scale=1.,clip=None):
        """Project short grass onto a lawn or slope. Keep the kerbs free."""
        rng = self.rng
        U = rng.uniform
        nx,ny = ceil((x1-x0)/.746),ceil((y1-y0)/.746)
        px,py = (x1-x0)/nx,(y1-y0)/ny
        for j in range(ny):
            y = y0+py*(j+.5)
            for i in range(nx):
                x = x0+px*(i+.5)
                d = self.dist(x,y)
                if self.shot == 'hall':
                    # The lowest ray crosses the turf >15 m ahead of the lens.
                    # Earlier frames can see grass below the final camera.
                    if y<211.:
                        continue
                    d = max(d,14.)
                if d>39. or clip and not (clip(x,y) or clip(x+.36,y)):
                    continue
                z = height(x,y) if callable(height) else height
                sample = self.ground.sample(x,y,z,.12,.16)
                if not sample or sample[2] != 1:
                    if clip:
                        self.trim(x,y,height,scale,d,px,py)
                    continue
                pt,norm,kind = sample
                # Near discontinuities split the cell into tufts instead of
                # letting rectangular strips of grass hang above the stair.
                edge = False
                for u,v in ((-.46*px,-.46*py),(-.46*px,.46*py),(.46*px,.46*py),(.46*px,-.46*py)):
                    h = pt.z - (norm.x*u+norm.y*v)/norm.z
                    hit = self.ground.sample(x+u,y+v,h,.045,.046)
                    if not hit or hit[2] != 1 or abs(hit[0].z-h)>.014:
                        edge = True
                        break
                dd = d*U(.79,1.37)
                lod = 0 if dd < 6.4 else 1 if dd < 10.9 else 2 if dd < 17.8 else 3
                fade = 1.-max(0.,(dd-19.)/22.)
                if fade<.08:
                    continue
                height_scale = scale*U(.79,1.08)*fade
                if not edge:
                    turn = rng.randrange(4) if lod else 0
                    sx,sy = (px,py) if turn%2==0 else (py,px)
                    obj = place(_sward(lod,rng.randrange(5)),pt,pi*.5*turn,
                                (sx/.747,sy/.747,height_scale))
                    _orient(obj,norm)
                    # Animate a sparse layer. Animating the entire carpet
                    # makes the renderer duplicate heavy geometry at each tile.
                    if (lod<2 and rng.random()<.26 and self.swaying_grass<34
                            and os.getenv('WIND')!='0'):
                        ob = place(_sward(2,rng.randrange(5,9)),pt,0.,
                                   (px/.747,py/.747,1.13*height_scale))
                        _orient(ob,norm)
                        _sway_grass(ob,self.last)
                        self.swaying_grass += 1
                else:
                    self.trim(x,y,height,height_scale,d,px,py)
                count = (3,1,0,0)[lod] if not edge else (8,4,2,1)[lod]
                for n in range(count):
                    a,b = x+U(-.364,.364), y+U(-.364,.364)
                    z1 = height(a,b) if callable(height) else height
                    hit = self.ground.sample(a,b,z1,.065,.087)
                    if hit and hit[2]==1:
                        self.tuft(hit,False,scale*U(.6,.97))

    def trim(self,x,y,height,scale,d,px,py):
        count = 199 if d < 7. else 104 if d<12 else 58 if d<20 else 19
        if len(self.fringe)>23500:
            return
        rng = random.Random(round(x*331+y*481))
        for k in range(count):
            a,b = x+px*rng.uniform(-.5,.5), y+py*rng.uniform(-.5,.5)
            h = height(a,b) if callable(height) else height
            hit = self.ground.sample(a,b,h,.1,.12)
            if hit and hit[2]==1:
                self.fringe.append((a,b,hit[0].z,scale))

    def tuft(self,hit,wild,size):
        if self.tuft_count >= 2350:
            return
        ob = _tufts(self.rng,hit,wild,size)
        self.tuft_count += 1
        if self.rng.random() < .049 and self.dist(*hit[0][:2])<9:
            self.sway(ob,.057)

    def drop(self,x,y,z,species='mixed',size=1.,depth=.0,up=.055):
        hit = self.ground.sample(x,y,z,up,.16)
        if not hit:
            return
        p,norm,surface = hit
        rng = self.rng
        q = rng.random()
        if species in ('sparse','gold','fan'):
            tag = 'fan'
        elif species in ('plane','maple'):
            tag = 'LeafSet027' if q<.81 else 'LeafSet006'
        elif species == 'poplar':
            tag = 'LeafSet009' if q < .69 else 'LeafSet006'
        elif species == 'mixed':
            tag = 'LeafSet006' if q < .68 else 'LeafSet009' if q < .945 else 'LeafSet027'
        else:
            tag = 'LeafSet006'
        length = rng.uniform(.057,.139)*size
        if species in ('locust', 'sapling'):
            length *= .635
        # Sit just on top of short grass, avoiding the vertical faces of kerbs.
        lift = rng.uniform(.00035,.0012) + (.009 if surface==1 else 0.)
        lift += depth*rng.random()
        self.leaves[tag].append((x,y,p.z+lift,rng.uniform(0,tau),length))

    def drift(self,x,y,w,d,count,z,species='mixed',size=1.):
        rng = self.rng
        U = rng.uniform
        if self.dist(x,y)>.5*hypot(w,d)+51.:
            return
        # Windrows have small gaps and knots at their leeward side.
        for i in range(count):
            if i%7 == 0:
                u,v = U(-.46,.46)*w,U(-.46,.46)*d
            if rng.random() < .49:
                a,b = u+rng.gauss(0,min(.24,w*.14)),v+rng.gauss(0,min(.31,d*.14))
            else:
                a,b = U(-w,w)*.5,U(-d,d)*.5
            xx,yy = x+a,y+b
            if self.dist(xx,yy)>47.:
                continue
            self.drop(xx,yy,z,species,size,.0025)

    def finish_leaves(self):
        for j,(slug,points) in enumerate(self.leaves.items()):
            if points:
                place(_fallen_mesh(slug,points,51+j),(0,0,0))

    def roots(self,trees):
        for x,y,z,h,k,w in trees:
            d = self.dist(x,y)
            if d>30 or h<3.2:
                continue
            sample = self.ground.sample(x,y,z,.215,.219)
            if not sample or sample[2] == 0:
                continue
            rng = random.Random(round(x*1443+y*431))
            U = rng.uniform
            pt,norm,kind = sample
            if d < 20. and h>10. and k not in ('sparse','crooked'):
                r = min(.392,h*.019)
                obj = place(_plant(ROOT,'a'),pt-.007*norm,U(0,tau),(r,r,.165))
                _orient(obj,norm)
            if d<12. and h>10 and kind==2:
                # Tufts and small fallen twigs at the back of a tree well.
                local = random.Random(round(x*753+y*328))
                for i in range(19):
                    a = local.uniform(0,tau)
                    r = local.uniform(.52,.91)
                    hit = self.ground.sample(x+r*cos(a),y+r*sin(a),pt.z,.052,.082)
                    if hit and hit[2]==2:
                        if i in (0,15):
                            s = local.uniform(.184,.31)
                            part = local.choice('abc')
                            self.twig(hit,a,r,s,part)
                        elif self.tuft_count<2350:
                            _tufts(local, hit, True, local.uniform(.83,1.34))
                            self.tuft_count += 1
            radius = 1.29 if kind==1 else .94
            for j in range(65 if d<16. else 27):
                a = U(0,tau)
                r = radius*sqrt(U(.12,1.))
                u,v = x+r*cos(a),y+r*sin(a)
                hit = self.ground.sample(u,v,pt.z,.134,.164)
                if not hit or not hit[2]:
                    continue
                if j%3:
                    self.drop(u,v,hit[0].z,k if k not in ('cypress','pine') else 'mixed',.87)
                elif d<24. and j%6==0:
                    self.tuft(hit,True,.85)
                elif j<13 and d<18 and kind == 2:
                    s = U(.108,.26)
                    self.twig(hit,a,r,s,rng.choice('abc'))

    def twig(self,hit,a,r,s,part):
        # The long axis is tangent to the tree pit. Keep both ends in
        # the soil and avoid the whitewashed buttresses near the trunk.
        if r<.78:
            return
        pt,norm,kind = hit
        u,v = -.62*s*sin(a),.62*s*cos(a)
        for d in (-1,1):
            tip = self.ground.sample(pt.x+d*u,pt.y+d*v,pt.z,.05,.04)
            if not tip or tip[2]!=2 or abs(tip[0].z-pt.z)>.009:
                return
        ob = place(_plant(WOOD,part),pt,a,(s,s,s*.72))
        _orient(ob,norm)

    def verge(self,p,q):
        # A raised strip stands on the pavement. Close the exposed soil edge
        # at both junctions and set a few real blades along the outer return.
        from avenue import axis
        from studio import quad
        from surfaces import ground
        # The shared hedge API also serves horizontal lawns, diagonal
        # planters and narrow borders with their own ground construction.
        side = 1 if p[0]>axis(p[1]) else -1
        if q[1] <= p[1] or any(abs(x-axis(y)-side*6.85) > .001 for x,y in (p,q)):
            return
        z = .128 if side==1 else .127
        xy = lambda y,r: (axis(y)+side*r,y)
        a,b,c,d = (xy(y,r) for y,r in
                   ((p[1],5.84),(p[1],9.3),(q[1],9.3),(q[1],5.84)))
        for first,second in ((a,b),(b,c),(c,d),(d,a)):
            quad((*first,-.02),(*second,-.02),(*second,z),(*first,z),ground('soil'))
        rng = random.Random(round(p[0]*991+p[1]))
        ny = ceil((q[1]-p[1])/.73)
        step = (q[1]-p[1])/ny
        for i in range(ny):
            y = p[1]+(i+.5)*step
            x,_ = xy(y,7.)
            d = self.dist(x,y)
            if d>26.:
                continue
            for r in (6.248,7.49,8.18,8.84):
                x,_ = xy(y,r)
                sample = self.ground.sample(x,y,z,.036,.06)
                if not sample or sample[2]!=1:
                    continue
                far = 3 if d>12. or r==6.248 else 2
                place(_sward(far,rng.randrange(5)),(x,y,z),rng.choice((0.,pi)),
                      (.904,step/.747,rng.uniform(.72,1.09)))

    def screens(self):
        """Clipped borders with separate runs either side of a junction."""
        for p,q,z0,z1,width in HEDGES:
            if self.shot not in ('gate','dial','hall','rohm','marker'):
                self.verge(p,q)
            a,b = p
            dx,dy = q[0]-a,q[1]-b
            span = hypot(dx,dy)
            n = max(1,round(span/1.723))
            az = atan2(dy,dx)
            rng = random.Random(round(a*732+b*11))
            for i in range(n):
                x,y = a+dx*(i+.5)/n,b+dy*(i+.5)/n
                d = self.dist(x,y)
                lod = 0 if d<10. else 1 if d<22.5 else 2 if d<47. else 3
                v = rng.randrange((1,2,3,2)[lod])
                angle = az+rng.choice((0,pi))
                height = (z1-z0)*rng.uniform(.94,1.05)
                _clip((x,y,z0),angle,span/n*1.072,width,height,'hedge',lod,v)

    def shrubs(self,bushes):
        for x,y,z,h,k,w in bushes:
            rng = random.Random(round(x*321+y*115))
            d = self.dist(x,y)
            lod = 0 if d<9.4 else 1 if d<18. else 2 if d<43. else 3
            v = rng.randrange((1,2,3,2)[lod])
            az = rng.uniform(0,tau)
            narrow = 1.
            style = 'bush'
            if self.shot in ('rohm','marker') and w>1.8 and h<.68:
                style = 'hedge'
                if y<-25. and x<9:
                    narrow,az = .59,0.
                elif x>29. and y>-11.:
                    narrow,az = .59,pi/2
                else:
                    narrow,az = .62,-pi/4
            elif self.shot not in ('gate','dial','hall','rohm','marker'):
                if y < -4 and x<20:
                    style,az,narrow = 'hedge',.065,.96
                if 41.<x<44. and -70.<y<-53. or -51.7<y<-51.4 and 21.<x<33.:
                    # Thin, taller sprays growing out of the long red brick beds.
                    self.bed(x,y,z,w,h,d)
                    continue
                if y>90 and x>24 and h>.96:
                    if d<51:
                        self.shrub_scan(x,y,z,w,h)
                        continue
            _clip((x,y,z),az,w,w*narrow,h,style,lod,v)
            if d < 21:
                for i in range(11 if d<11 else 5):
                    a = rng.uniform(0,tau)
                    r = rng.uniform(.24,.50)*w
                    hit = self.ground.sample(x+r*cos(a),y+r*sin(a),z,.078,.08)
                    if hit and hit[2]:
                        self.tuft(hit,True,rng.uniform(.71,1.26))
            if d<13 and style=='bush':
                for i in range(11):
                    a = rng.uniform(0,tau)
                    r = rng.uniform(.16,.42)*w
                    pt = (x+r*cos(a),y+r*sin(a),z+h*.56)
                    s = h*rng.uniform(1.16,1.81)
                    ob = place(_plant(SPRIG,rng.choice('abcd')),pt,a,(s,s,s))
                    if i%5==0:
                        self.sway(ob,.079)

    def shrub_scan(self,x,y,z,w,h):
        rng = random.Random(round(x*349+y*78))
        for i in range(3):
            a = i*tau/3+rng.uniform(-.42,.42)
            r = w*.115
            scale = rng.uniform(.7,1.04)
            ob = place(_plant(SCRUB,'d'),(x+r*cos(a),y+r*sin(a),z),a,(w*.66,w*.67,h*.692*scale))
            if self.dist(x,y)<18.:
                self.sway(ob,.022)

    def bed(self,x,y,z,w,h,d):
        rng = random.Random(round(x*393+y*78))
        U = rng.uniform
        axial = x>39
        if d > 46.:
            _clip((x,y,z),0,w,w*.7,h,'bush',3,0)
            return
        for j in range(10 if d<23 else 4):
            a = U(0,tau)
            s = U(.64,.89)
            height = h*U(.79,1.15)*(1.25 if not axial else 1.12)
            dx,dy = U(-.336,.336),U(-1.1,1.1) if axial else U(-.77,.77)
            u,v = (dx,dy) if axial else (dy,dx)
            p = (x+u,y+v,z)
            for me in _canes(j%3):
                ob = place(me,p,a,(s,s,height))
                if j%3==0 and d<18.:
                    self.sway(ob,.031)
        for i in range(11 if d<19 else 4):
            dx = w*U(-.23,.23)
            dy = w*U(-.48,.48)
            u,v = (dx,dy) if axial else (dy,dx)
            a = U(0,tau)
            size = U(.37,.68)
            pt = (x+u,y+v,z)
            ob = place(_plant(WAND,rng.choice('abbd')),pt,a,(size,size,h*U(.73,1.24)))
            if i%4==0 and d<18.:
                self.sway(ob,.039)

    def long_lawn(self):
        # A shallow, telephoto view compresses the distance between the
        # sundial and the hall. Continue the grass line to the far kerb.
        from heritage import A, S, N
        rng = random.Random(17225)
        U = rng.uniform
        step = 2.15
        y0 = S+19.
        while y0+step < N:
            # Under the dial lens only the central wedge is visible.
            d = y0-S
            fade = min(1.,max(0.,(d-17.)/16.))*(1.-.79*(d/125.)**1.33)
            half = ceil(min(26.,.56*d+1.)/step)
            for i in range(-half,half):
                x = A+step*(i+.5)
                y = y0+step*.5
                if abs(x-A) > 26.42:
                    continue
                f = fade*U(.44,.72)*(1.+.16*sin(x*.75+y*.44))
                place(_sward(4,rng.randrange(5)),(x,y,.087),rng.randrange(4)*pi/2,
                      (1.,1.,f))
            y0 += step

    def quadrangle(self):
        from heritage import A,D,L,R,S,N
        from heritage_site import mound
        if self.shot == 'gate':
            self.blades(-12.52,-5.76,22.89,46.13,.36,1.14)
            self.blades(5.83,18.96,22.89,42.,mound,1.12)
            for sign in (-1,1):
                self.drift(7.14*sign,-5.14,5.4,1.23,51,.003,'fan',.94)
                self.drift(3.7*sign,-.6,1.7,4.71,31,.015,'mixed',.81)
                self.drift(7.9*sign,21.85,5.,2.6,89,.006,'locust',.86)
            self.drift(0.,-8.92,18.,5.7,72,.0,'fan',.82)
            return
        if self.shot=='dial':
            for x0,x1,y0 in [(A-2.093,A+2.093,D+2.114),(A-18.,A-2.093,S),(A+2.093,A+18.,S)]:
                self.blades(x0,x1,y0,S+39.,.087,.577)
            self.long_lawn()
            # A few wind-blown leaves at the stone corners. No flower border
            # around the permanent dial and no large drift in the open centre.
            for side in (-1,1):
                self.drift(A+side*2.11,D+1.16,.69,2.26,7,.087,'mixed',.82)
            self.drift(A,D+2.294,4.5,.31,8,.087,'mixed',.79)
            self.drift(A,D+6.3,23.,11.5,113,.087,'mixed',.86)
            self.drift(A,D-1.2,12.,1.34,12,.006,'mixed',.81)
            self.drop(A+.646,D+.103,.093,'locust',.75)
        if self.shot=='hall':
            self.blades(A-12.,A+26.,200.,N,.087,.602)
            self.drift(A+6.,N-25.,32.,42.,380,.087,'mixed',.75)
        for side in (L,R):
            self.drift(side,N-61.,4.,118.,765,.087,'plane')

    def avenue(self):
        import avenue
        rng = self.rng
        U = rng.uniform
        covered = set()
        for path in self.paths:
            low = max(-211.,min(path[1],path[3])-26.)
            high = min(315.,max(path[1],path[3])+42.)
            if min(path[0],path[2])-max(avenue.axis(low),avenue.axis(high))>39:
                continue
            for y0 in range(floor(low),ceil(high)):
                if y0 in covered:
                    continue
                covered.add(y0)
                for sign in (-1,1):
                    for j in range(6 if y0%3 else 11):
                        y = y0+U(0.,1.)
                        shoulder = abs(rng.gauss(.13,.25)) if j%4 else U(.16,2.38)
                        x = avenue.axis(y)+sign*(5.54-shoulder)
                        if self.dist(x,y)>40.:
                            continue
                        self.drop(x,y,.001,'poplar',U(.62,1.2))
                    if y0%4 == 1:
                        y = y0+U(0.,1.)
                        self.drift(avenue.axis(y)+sign*5.36,y,.36,.84,
                                   rng.randrange(11,26),0.,'poplar',.93)
                    for j in range(3):
                        y = y0+U(0.,1.)
                        x = avenue.axis(y)+sign*U(5.85,6.65)
                        if self.dist(x,y)>22.:
                            continue
                        hit = self.ground.sample(x,y,.13)
                        if hit and hit[2]:
                            self.tuft(hit,True,U(.78,1.28))
                if y0%3 != 0:
                    for i in range(4):
                        y = y0+U(0.,1.)
                        self.drop(avenue.axis(y)+U(-4.7,4.7),y,0.,'poplar',U(.72,1.07))

    def reading(self):
        import botta as b
        if self.shot in ('turn','library'):
            self.blades(4.8,b.WEST-b.STAIR,89.,b.FRONT,b.bankheight,1.,
                        lambda x,y:b.foot(y)+.1<x<b.edge(y))
            self.drift(30.,143.44,47.,2.51,319,.134,'poplar')
            self.drift(24.34,140.06,26.,5.81,133,.13,'poplar')
            self.drift(25.,135.81,13.,.48,62,.131,'poplar',.86)
            self.drift(17.5,145.35,22.,.79,93,.006,'poplar',.89)
            self.drift(24.8,116.6,10.31,3.67,49,b.DECK,'mixed',.87)
            for i in range(4):
                for j in range(8):
                    y = b.FRONT-i*b.P-(j+.53)*b.PITCH
                    z = .13+(i*8+j+1)*b.STEP
                    if j in (1,5,6) or self.rng.random()<.13:
                        self.drift(b.WEST-b.STAIR+.566,y,.387,.177,
                                   self.rng.randrange(2,6),z,'mixed',.77)
                    if self.rng.random()<.41:
                        self.drift(b.WEST-.72,y,.44,.19,3,z,'poplar',.82)
                    if self.rng.random()<.61:
                        x = self.rng.uniform(20.19,27.88)
                        self.drop(x,y,z,'mixed',.87)
            if self.shot=='turn':
                self.drift(3.,141.9,8.,1.15,102,.131,'poplar')
        if self.shot=='courtview':
            # Terrace height comes from ray intersections, retaining the lip.
            for j in range(4):
                def slope(x,y):
                    v = min(1.,(x-54.)**2/1322.)
                    a = 57.3+4.654*j+v*2.87*(1-j/4)+.38
                    h = (b.DECK-.13)/4.
                    return .13+j*h+.557+(y-a)*(h-.557)/(4.274-.7175*v)
                self.blades(19.35,59.,57.72+j*4.654,64.+j*4.654,slope,.99)
            self.drift(37.,56.71,34.,.6,123,.134,'mixed',.89)

    def lecture(self):
        from acad_parts import B_CENTRE,B_STAIR,DECK,PAVE
        # Every patch names a planted bed. Cull by the swept camera path
        # so optional views down the side streets keep the same planting.
        beds = [
            (50.25,55.35,-58.5,-53.,DECK+.105),
            (41.58,43.45,-69.47,-53.04,DECK+.599),
            (30.86,39.25,-36.58,-34.64,DECK+.105),
            (24.23,32.02,-36.55,-13.74,DECK-.05),
            (56.02,108.55,-50.89,-47.13,DECK+.054),
            (50.97,71.32,-35.66,-31.94,DECK+.054),
            (91.08,109.61,-35.66,-31.94,DECK+.054),
            (50.82,55.29,-65.87,-57.25,DECK+.095),
            (50.82,55.29,-93.53,-82.78,DECK+.095),
            (123.46,128.16,-23.27,-21.8,.189),
            (130.18,132.77,-23.27,-21.8,.189),
            (122.,136.56,-86.43,-26.37,.208)]
        for x0,x1 in ((26.5,51.3),(56.63,99.05),(103.05,111.11)):
            beds.append((x0,x1,-11.48,-5.1,1.554))
        for x0,x1,y0,y1,z in beds:
            if self.dist(.5*(x0+x1),.5*(y0+y1)) < 31.+.5*hypot(x1-x0,y1-y0):
                self.blades(x0,x1,y0,y1,z,.92)
        if self.shot in ('ride','third','court'):
            self.drift(54.3,-49.7,6.3,1.71,43,DECK,'locust',.84)
            self.drift(51.9,-54.3,4.75,10.,87,DECK,'locust')
            self.drift(41.,-48.95,20.,4.26,83,DECK,'mixed',.75)
            self.drift(42.08,-43.37,12.36,4.36,47,DECK,'mixed',.83)
            self.drift(46.8,-68.22,5.87,18.68,97,DECK,'locust')
            self.drift(28.1,-36.93,6.81,.41,63,DECK,'mixed')
            self.drift(21.,-43.,4.52,21.,83,PAVE,'poplar')
        if self.shot in ('bfront','six','return') or os.getenv('VISITING')=='1':
            self.drift(130.11,-85.05,12.51,3.06,326,.208,'fan',.92)
            self.drift(127.78,-87.33,13.02,1.81,75,PAVE,'fan',.86)
            self.drift(127.,-6.11,20.,1.03,83,PAVE,'mixed',.86)
            self.drift(128.,-11.26,17.,5.4,73,PAVE,'mixed',.89)
            self.drift(134.7,-17.33,5.16,.94,53,PAVE,'mixed',.85)
            self.drift(119.1,-3.72,7.83,.79,58,.001,'mixed')
            self.drift(138.2,-8.11,8.33,1.29,31,PAVE,'mixed',.81)
            # Only small, isolated leaves on the active route to B.
            for i in (0,2,4,7,9,13,14):
                x = B_STAIR+.285*(i%8)+3.44*(i//8)+.15
                y = B_CENTRE+(1.22 if i%2 else -1.33)
                self.drop(x,y,PAVE+.15+i*.15,'locust',.82)

    def electronics(self):
        from rohm_site import CURB,arc_xy
        rng = self.rng
        # The pair of ginkgos drops leaves onto the sliver of lawn
        # between the diagonal forecourt edge and the curved road kerb.
        # The sparse first layer is already in rohm_site. Retain areas of
        # short grass at the stone, with thicker drifts around the two trees.
        for i in range(16640):
            if i%4:
                x0,y0 = (28.5,-27.2) if i%2 else (35.58,-21.8)
                x = x0 + rng.gauss(.31,1.59)
                y = y0 + rng.gauss(.13,1.53)
                a = atan2(x-24.5,-18.5-y)
                r = hypot(x-24.5,y+18.5)
            else:
                a = rng.uniform(.002,1.568)
                r = CURB-.134-abs(rng.gauss(.0,.56))
                x,y = arc_xy(a,r)
            if not (.002 < a < 1.568 and r<CURB-.128 and x-y>53.84):
                continue
            bank = .64+.17*sin(4.3*x+1.8*y)+.22*cos(3.*y-1.1*x)+.08*sin(7.33*x-y)
            if rng.random() < bank:
                self.drop(x,y,.096,'fan',rng.uniform(.69,1.23),.016)
        self.blades(22.9,36.5,-30.51,-17.,.096,.83)
        self.blades(-23.,7.9,-26.21,-17.63,lambda x,y:.046+.077*(y+26.34),.84)
        self.blades(17.7,30.9,-10.63,12.,lambda x,y:.083+.051*(31-x),.83)
        for i in range(370):
            a = rng.uniform(.001,1.57)
            r = CURB+.11+abs(rng.gauss(.0,.46))
            self.drop(*arc_xy(a,r),-.023,'fan',rng.uniform(.57,1.))
        self.drift(25.31,-27.02,4.67,4.31,103,.0,'fan',.75)
        self.drift(16.34,-30.14,13.85,.28,71,0.,'fan',.75)


def populate(bushes,trees,shot):
    """Complete the ground layer after civil works and before the tree canopy."""
    start = time.monotonic()
    f0 = sum(len(m.polygons) for m in bpy.data.meshes)
    p = Planting(shot)
    visit=os.getenv('VISITING')=='1'
    if visit:
        # Cover the entire precinct in the navigable file. Do not interpolate
        # arbitrary paths between the end of one street and the next.
        from canopy import stations
        p.paths=[tuple(xy)*2 for xy in stations]
    p.screens()
    p.shrubs(bushes)
    p.roots(trees)
    for x,y,w,d,n,z in DRIFTS:
        p.drift(x,y,w,d,n,z,'mixed',.91)
    if shot in ('gate','dial','hall'):
        p.quadrangle()
        if visit:
            p.shot='dial'
            p.quadrangle()
            from heritage import A,N
            p.blades(A-12.,A+26.,200.,N,.087,.602)
            p.drift(A+6.,N-25.,32.,42.,380,.087,'mixed',.81)
            p.shot=shot
    elif shot in ('rohm','marker'):
        p.electronics()
    else:
        p.avenue()
        if visit:
            for k in ('turn','courtview'):
                p.shot=k
                p.reading()
            p.shot='ride'
            p.lecture()
            p.shot=shot
        elif shot in ('turn','library','courtview'):
            p.reading()
        else:
            p.lecture()
    if p.fringe:
        place(_edging(p.fringe),(0,0,0))
    p.finish_leaves()
    _tumble(shot,p.ground)
    HEDGES.clear()
    DRIFTS.clear()
    faces = sum(len(m.polygons) for m in bpy.data.meshes)-f0
    print('UNDERSTORY',shot,faces,'faces',sum(map(len,p.leaves.values())),'leaves',
          p.tuft_count,'tufts',p.moving,'in wind',round(time.monotonic()-start,2),'s',flush=True)
