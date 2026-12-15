"""Print timing and two-line end card. Run on the PNG sequences, before H.264."""
from pathlib import Path
import sys,os,time
import cv2 as cv
import numpy as np
from PIL import Image,ImageFont,ImageDraw
cv.setNumThreads(1)
ROOT=Path(__file__).resolve().parent
width,height=1920,1080
shape=(height,width)
y,x=np.mgrid[-1:1:height*1j,-1:1:width*1j].astype('f')
distance=(x*.82)**2+(y*.69)**2
window=1-.087*distance**1.65
black=np.dstack([9+12*np.exp(-3*distance),7+8*np.exp(-3*distance),10+12*np.exp(-3*distance)]).astype('f')
def smooth(v):
    v=max(0,min(1,v))
    return v*v*(3-2*v)
def typeset(path,text,px,gap,mid,brush=False):
    s=3
    font=ImageFont.truetype(str(ROOT/'fonts'/path),px*s)
    if not brush:font.set_variation_by_axes([500])
    canvas=Image.new('L',(width*s,height*s));pen=ImageDraw.Draw(canvas)
    lens=[font.getlength(c) for c in text]
    left=(width*s-sum(lens)-gap*s*(len(lens)-1))/2
    for i,c in enumerate(text):
        dy=[0,2,1,-1][i] if brush else 0
        pen.text((left,(mid+dy)*s),c,anchor='lm',font=font,fill=255)
        left+=lens[i]+gap*s
    x0,y0,x1,y1=canvas.getbbox()
    layer=Image.new('L',canvas.size)
    layer.paste(canvas,((width*s-x0-x1)//2,(2*s*mid-y0-y1)//2))
    return (np.array(layer.resize((width,height),Image.Resampling.LANCZOS),dtype='f')/255)[:,:,None]
def plates():
    cn=typeset('Ma.ttf','清华印象',148,31,478,True)
    en=typeset('CG.ttf','Tsinghua Impressions',55,5.5,627)
    return cn,en
def endcard(frame,cn,en):
    u=frame/24
    bg=black+cn*np.array([201,218,229],dtype='f')*smooth((u-.035)/.80)
    bg+=en*np.array([127,169,195],dtype='f')*smooth((u-.39)/.76)
    return cv.convertScaleAbs(bg,alpha=smooth((3.98-u)/.71))
def grade(frame):
    # Local glints and sky scatter. The gamma-encoded input is Blender's AgX print.
    thumb=cv.resize(frame,(480,270),interpolation=cv.INTER_AREA).astype('f')
    l=cv.cvtColor(thumb,cv.COLOR_BGR2GRAY)
    high=np.clip(l-151,0,104)
    scatter=cv.GaussianBlur(high,(0,0),19)*.27+cv.GaussianBlur(high,(0,0),3)*.17
    haze=cv.resize(scatter,(width,height),interpolation=cv.INTER_LINEAR)
    out=[]
    for i,channel in enumerate(cv.split(frame)):
        curve=np.interp(np.arange(256),[0,17,52,108,174,212,255],
                      [[11,24,60,115,174,206,248],[8,21,58,115,180,214,251],[6,18,55,116,184,218,255]][i]).astype('f')
        v=cv.LUT(channel,curve)
        v=cv.multiply(v,window)
        v=cv.add(v,haze*(1-v/275)*[.93,1.,1.11][i])
        out.append(cv.convertScaleAbs(v))
    return cv.merge(out)
def edit(src,dst,live=False):
    dst.mkdir(parents=True,exist_ok=True)
    playlist=[(s,i) for s,n in [('gate',384),('library',108),('ride',300),('rohm',180)] for i in range(n)]
    def put(i,f):
        tmp=dst/('w%04d.png'%i)
        if not cv.imwrite(str(tmp),f,[cv.IMWRITE_PNG_COMPRESSION,1]):raise IOError(str(tmp))
        tmp.replace(dst/('%04d.png'%i))
    cn,en=plates()
    for i in range(96):put(len(playlist)+i,endcard(i,cn,en))
    pending={i:src/(s+'_%04d.png'%f) for i,(s,f) in enumerate(playlist) if not (dst/('%04d.png'%i)).exists()}
    while pending:
        for i,path in list(pending.items()):
            if not path.is_file() or live and time.time()-path.stat().st_mtime<2:continue
            still=cv.imread(str(path))
            if still is None or still.shape!=(height,width,3):raise ValueError(path)
            frame=grade(still)
            if i>=953:
                a=smooth((i-953)/19)
                frame=cv.addWeighted(frame,1-a,black,a,0,dtype=cv.CV_8U)
            put(i,frame)
            del pending[i]
            if len(pending)%48==0:print(len(pending),'image frames pending',flush=True)
        if pending:
            if not live:raise FileNotFoundError(next(iter(pending.values())))
            time.sleep(5)
if __name__=='__main__':edit(Path(sys.argv[1]),Path(sys.argv[2]),'--live' in sys.argv)
