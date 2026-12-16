"""Colour timing in display space after AgX. Make independent 16-bit RGB frames for mastering."""
from pathlib import Path
from functools import lru_cache
import argparse,os,sys,time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import cv2 as cv
from PIL import Image,ImageDraw,ImageFont
from timeline import TAKES,START,LIVE,CARD,LENGTH,FPS
HOME=Path(__file__).resolve().parent.parent
cv.setNumThreads(1)
def hermite(x):
    q=min(1,max(0,x))
    return q*q*(3-2*q)
@lru_cache(None)
def optics(width):
    h=width*9//16
    x=np.linspace(-1,1,width,dtype='f')[None,:]
    y=np.linspace(-1,1,h,dtype='f')[:,None]
    d=.67*x*x+.43*y*y
    field=1.-.064*d**1.51
    # Fade the dark corners towards a deep aubergine. The title has its own unlit field.
    bg=np.empty((h,width,3),dtype='f')
    light=np.exp(-2.08*d)
    bg[:,:,0]=13.+8.*light
    bg[:,:,1]=6.+6.*light
    bg[:,:,2]=11.+7.1*light
    return field,bg
@lru_cache(None)
def curves():
    # Neutral highlights, gentle separation of colours towards evening. BGR units below are on a 0..255 scale.
    values=[0,8,20,45,79,132,187,218,243,255]
    ends=([5.5,12.2,25.,50.8,84.1,135.,186.,216.,241.1,252.],
          [4.6,11.4,24.3,50.9,85.2,137.,191.,220.1,243.4,253.8],
          [4.4,10.9,23.6,50.4,85.1,138.,193.,223.,246.2,254.4])
    u=np.linspace(0,255,65536)
    return [np.interp(u,values,r).astype('f') for r in ends]
def read(src):
    a=cv.imread(str(src),cv.IMREAD_UNCHANGED)
    if a is None or a.ndim!=3 or a.shape[2]!=3:
        raise ValueError('Missing RGB image '+str(src))
    if a.dtype==np.uint8:return a.astype(np.uint16)*257
    return a
def reduce(a,width,method='glass'):
    if a.shape[1]==width:return a
    h=width*9//16
    if method=='glass' and a.shape[1]==width*2:
        # The roll-off at Nyquist is important for the sun breakers, spokes and glints.
        a=cv.GaussianBlur(a,(3,3),.535,borderType=cv.BORDER_REFLECT_101)
    filt=cv.INTER_LANCZOS4 if method=='lanczos' or a.shape[1]<width else cv.INTER_AREA
    return cv.resize(a,(width,h),interpolation=filt)
def chemistry(a,index,width,amount=1.,grain=.62):
    field,_=optics(width);h,w=field.shape
    a=reduce(a,w)
    if amount==0:return a
    # Two spatial extents of highlight scatter. Avoid diffuse veiling of the entire frame.
    small=cv.resize(a,(480,270),interpolation=cv.INTER_AREA)
    grey=cv.cvtColor(small,cv.COLOR_BGR2GRAY).astype('f')/257
    br=np.maximum(0,grey-151)
    sf=cv.GaussianBlur(br,(0,0),3.1)*.055+cv.GaussianBlur(br,(0,0),14.7)*.096
    glow=cv.resize(sf,(w,h),interpolation=cv.INTER_LINEAR)
    rng=np.random.default_rng(781233+index)
    # Very fine neutral grain is strongest in the midtones.
    noise=rng.standard_normal((h,w),dtype='f')*grain
    out=[]
    for i,(component,c) in enumerate(zip(cv.split(a),curves())):
        v=c[component]
        if index<TAKES['gate'][1]:
            # Pull up the shade very gradually on the passage into the trees.
            gain=hermite((index-43)/67)*.402
            v+=v*gain*np.maximum(1.-v/202.,0.)**1.34
        v*=field
        v+=glow*(1.-v/276.)*(.947,1.,1.158)[i]
        v+=noise*(.418+.0072*v-.000028*v*v)
        if amount!=1.:
            v=v*amount+(1.-amount)/257*component
        out.append(np.uint16(np.clip(v*257.+.5,0.,65535.)))
    return cv.merge(out)

def title_line(width,text,font_name,px,gap,cy,weight):
    h=width*9//16
    size=3
    s=size*width/1920
    font=ImageFont.truetype(str(HOME/'fonts'/font_name),round(px*s))
    if weight:font.set_variation_by_axes([weight])
    canvas=Image.new('L',(width*size,h*size))
    pen=ImageDraw.Draw(canvas)
    advances=[font.getlength(c) for c in text]
    x=(width*size-sum(advances)-gap*s*(len(text)-1))*.5
    for j,c in enumerate(text):
        v=0 if weight else [-1.,1.5,0.,-.5][j]
        pen.text((x,(cy+v)*s),c,font=font,fill=255,anchor='lm')
        x+=advances[j]+gap*s
    a,b,c,d=canvas.getbbox()
    centred=Image.new('L',canvas.size)
    centred.paste(canvas,(round((width*size-a-c)*.5),round(cy*s-(b+d)*.5)))
    return (np.asarray(centred.resize((width,h),Image.Resampling.LANCZOS),dtype='f')/255)[:,:,None]
@lru_cache(None)
def titles(width):
    cn=title_line(width,'清华印象','Ma.ttf',156,29,467,0)
    en=title_line(width,'Tsinghua Impressions','CG.ttf',59,4.8,626,505)
    return cn*np.array((208.,225.,238.),dtype='f'),en*np.array((141.,176.,202.),dtype='f')
def card(frame,width):
    t=frame/FPS*96/CARD
    cn,en=titles(width)
    _,bg=optics(width)
    result=bg+hermite((t-.04)/.704)*cn+hermite((t-.32)/.83)*en
    result*=hermite((CARD-1-frame)/(CARD*.185))
    return np.uint16(np.clip(result*257.+.5,0.,65535.))
def picture(src,i,width,amount=1.):
    if i>=LIVE:return card(i-LIVE,width)
    f=chemistry(read(src),i,width,amount)
    dissolve=hermite((i-LIVE+20)/20)
    if dissolve:
        _,bg=optics(width)
        f=cv.addWeighted(f,1-dissolve,bg,257*dissolve,0,dtype=cv.CV_16U)
    return f
def task(job):
    src,dst,index,width=job
    a=picture(src,index,width)
    stage=dst.with_suffix('.tmp.png')
    if not cv.imwrite(str(stage),a,[cv.IMWRITE_PNG_COMPRESSION,2]):
        raise IOError(stage)
    stage.replace(dst)
    return index
def timeline(src,dst,width):
    for shot,(_,duration) in TAKES.items():
        for f in range(duration):
            i=START[shot]+f
            yield src/f'{shot}_{f:04d}.png',dst/f'{i:04d}.png',i,width
    for j in range(CARD):
        i=LIVE+j
        yield None,dst/f'{i:04d}.png',i,width
def edit(src,dst,width,workers,live=False):
    dst.mkdir(parents=True,exist_ok=True)
    pending=[u for u in timeline(src,dst,width) if not u[1].exists()]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        while pending:
            ready=[q for q in pending if q[0] is None or q[0].is_file()]
            if not ready:
                if not live:raise FileNotFoundError(pending[0][0])
                time.sleep(3.)
                continue
            for i in pool.map(task,ready,chunksize=2):
                if i%48==0:print('Printed',i,flush=True)
            pending=[q for q in pending if not q[1].exists()]
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('src',type=Path)
    ap.add_argument('dst',type=Path)
    ap.add_argument('--width',type=int,default=1920)
    ap.add_argument('--workers',type=int,default=4)
    ap.add_argument('--live',action='store_true')
    args=ap.parse_args()
    edit(**vars(args))
