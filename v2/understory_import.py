"""Optional, offline conversion of the nine Poly Haven CC0 Blender models.

The film reads the bundled arrays directly. To regenerate just the arrays
from the 1K .blend files and shrub_04_alpha_1k.png, use a new output folder.
See research/understory.md for authors, inputs and the command line.
"""
from pathlib import Path
import sys
import bpy
import numpy as np


PARTS = {
    'grass_medium_01': ('small_b', 'small_a', 'mid_b', 'mid_c', 'large_b'),
    'grass_medium_02': 'abcd',
    'grass_bermuda_01': ('dead_b', 'seedling_a', 'seedling_b', 'medium_d', 'medium_c'),
    'shrub_02': 'abd',
    'shrub_04': 'dcba',
    'weed_plant_02': 'edcba',
    'dry_branches_medium_01': 'cba',
    'searsia_lucida': 'd',
    'root_cluster_01': 'a',
}


def read(seq, key, dtype, size):
    a = np.empty((len(seq), size), dtype)
    seq.foreach_get(key, a.ravel())
    return a


def pack(source, dest, slug, parts):
    filename = source/(slug+'_1k.blend')
    with bpy.data.libraries.load(str(filename), link=False) as (src, dst):
        dst.objects = src.objects
    arrays = {}
    for obj in dst.objects:
        if obj.type != 'MESH' or not obj.data.uv_layers:
            continue
        if obj.name.endswith('_geo') or 'geometry_nodes' in obj.name or 'sphere' in obj.name.lower():
            continue
        part = obj.name[len(slug)+1:]
        if '_LOD' in part:
            part, level = part.rsplit('_LOD', 1)
            if level != ('1' if slug == 'shrub_02' else '2'):
                continue
        if slug == 'root_cluster_01':
            # The original surface carries far more detail than a tree pit.
            part = 'a'
            obj.modifiers.clear()
            bpy.context.scene.collection.objects.link(obj)
            bpy.context.view_layer.objects.active = obj
            dec = obj.modifiers.new('Root detail', 'DECIMATE')
            dec.ratio = .055
            bpy.ops.object.modifier_apply(modifier=dec.name)
        if part not in list(parts):
            continue
        me = obj.data
        me.calc_loop_triangles()
        verts = read(me.vertices, 'co', np.float32, 3)
        tri = read(me.loop_triangles, 'vertices', np.int32, 3)
        loops = read(me.loop_triangles, 'loops', np.int32, 3)
        corners = read(me.uv_layers.active.data, 'uv', np.float32, 2)[loops]
        if tri.max() >= 65536 or not np.isfinite(corners).all():
            raise ValueError(f'Unexpected mesh data in {obj.name}')
        arrays[part+'_v'] = verts
        arrays[part+'_f'] = tri.astype(np.uint16)
        arrays[part+'_t'] = corners
    ordered = {k: arrays[k] for part in parts for k in (part+'_v', part+'_f', part+'_t')}
    np.savez_compressed(dest/(slug+'.npz'), **ordered)


def extract_outline(source, dest):
    # Seven isolated leaves on the 1024 px atlas. The rectangles are in
    # image coordinates, and the sampled UVs use Blender's bottom-left origin.
    image = bpy.data.images.load(str(source/'shrub_04_alpha_1k.png'))
    image.colorspace_settings.name = 'Non-Color'
    pixels = np.empty(len(image.pixels), np.float32)
    image.pixels.foreach_get(pixels)
    mask = pixels.reshape(1024, 1024, -1)[::-1, :, 0] > 128/255
    leaves = []
    for x,y,w,h in ((135,103,94,224), (623,397,85,199), (443,412,104,231),
                    (242,657,93,280), (565,702,86,199), (385,717,105,232),
                    (55,739,94,225)):
        strips = []
        for q in (.06, .26, .388, .49, .634, .76, .855, .925, .989):
            row = np.flatnonzero(mask[y+int((1-q)*h), x:x+w])
            strips.append(((x+row[0]+1)/1024, (x+row[-1]-1)/1024, 1-(y+h*(1-q))/1024))
        leaves.append(strips)
    np.save(dest/'shrub_04_veins.npy', np.asarray(leaves, np.float32))


if __name__ == '__main__':
    source, dest = (Path(p).resolve() for p in sys.argv[sys.argv.index('--')+1:])
    dest.mkdir(parents=True, exist_ok=False)
    for slug, parts in PARTS.items():
        pack(source, dest, slug, parts)
    extract_outline(source, dest)
