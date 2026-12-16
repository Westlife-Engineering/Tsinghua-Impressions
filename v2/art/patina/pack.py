"""Optional offline build of the two CC0 shader data maps.
Pass a directory with original Poly Haven JPGs. The .png files are sufficient to render.
"""
from pathlib import Path
import sys
import numpy as np
from PIL import Image

def granite(data):
    # Grab 3 x 3 actual pieces inside the joints, cropping out the scanner's
    # original tile layout. Feather a 42 pixel overlap in both axes.
    output=np.zeros((2048,2048),np.float32)
    weights=np.zeros_like(output)
    w=np.clip(np.minimum(np.arange(724),np.arange(724)[::-1])/42,0,1).astype('f')
    ww=w[:,None]*w[None,:]
    for j,y in enumerate((0,1638,3277)):
        for i,x in enumerate((392,2029,2849)):
            rows=(np.arange(724)+j*683)%2048
            cols=(np.arange(724)+i*683)%2048
            idx=np.ix_(rows,cols)
            output[idx]+=data[y+49:y+773,x+47:x+771]*ww
            weights[idx]+=ww
    return output/weights

def pack(name,source,size,pixels):
    channels=[]
    for role in ('diff','rough','disp'):
        raw=Path(sys.argv[1])/(source+'_'+role+'_'+size+'.jpg')
        with Image.open(raw) as image:
            data=np.array(image.convert('L'),dtype='f')
        if name=='feldspar':data=granite(data)
        data=np.array(Image.fromarray(data).resize((pixels,pixels),Image.Resampling.LANCZOS))
        # Store three scalar fields, centred so the artist's stone colour
        # and calibrated mean roughness stay independent of the source hue.
        result=(data-np.mean(data))*(46/np.std(data))+127.5
        channels.append(np.clip(np.rint(result),0,255).astype('uint8'))
    Image.fromarray(np.stack(channels,axis=-1)).save(Path(__file__).with_name(name+'.png'))

if __name__=='__main__':
    pack('feldspar','granite_tile_04','4k',1536)
    pack('render','red_plaster_weathered','2k',1024)
