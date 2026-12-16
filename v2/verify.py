"""Verify the downloadable edition from a clean checkout. Decodes all published media."""
import base64,hashlib,io,json,struct,subprocess,sys
from pathlib import Path
import cv2 as cv,numpy as np
from PIL import Image
from timeline import FPS,LENGTH,LIVE
from stills import takes

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent

def require(ok,message):
    if not ok:raise ValueError(message)

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def check_sources():
    lines=(ROOT/'SHA256SUMS').read_text().splitlines()
    for line in lines:
        want,p=line.split('  ',1)
        require(digest(ROOT/p)==want,p)
    print(len(lines),'file hashes OK')
    require(digest(ROOT/'Tsinghua-Impressions.mp4')=='b118bed356e30ea04a9272aa26c745349c6f3ffdea254ae8ddb84b946092a5b3','First edition changed')

def check_gallery():
    prints=0
    for s,f,name in takes():
        with Image.open(HERE/'stills'/(name+'.jpg')) as frame:
            require(frame.size==(3840,2160),name)
            frame.load()
            prints+=1
    html=(HERE/'Tsinghua-Walk.html').read_text(encoding='utf8')
    plates,_=json.JSONDecoder().raw_decode(html.split('const plates=',1)[1])
    order=[(k,j+1) for k,v in [('historic',30),('teaching',49),('electronics',21)] for j in range(v)]
    require([(p['set'],p['frame']) for p in plates]==order,'Station order')
    for p in plates:
        with Image.open(io.BytesIO(base64.b64decode(p['jpeg'],validate=True))) as pic:
            require(pic.size==(1440,810),p['view'])
            pic.load()
    print(prints,'photographs and',len(plates),'stations OK')

def header(path):
    # The shipped MP4 uses version-0 timing boxes. Limit the walk to moov and its timing boxes.
    times=[];edits=[]
    def parse(data):
        i=0
        while i+8<=len(data):
            length,key=struct.unpack_from('>I4s',data,i)
            if length<8 or i+length>len(data):raise ValueError('Invalid MP4 box '+str(key))
            val=data[i+8:i+length]
            if key in [b'moov',b'trak',b'mdia',b'edts']:parse(val)
            elif key in [b'mvhd',b'mdhd']:
                require(val[0]==0,'Unsupported timing header')
                times.append(struct.unpack_from('>II',val,12))
            elif key==b'elst':
                edits.append(struct.unpack_from('>Ii',val,8))
            i+=length
    parse(memoryview(path.read_bytes()))
    require(times[0]==(48000,48000*LENGTH//FPS),times)
    require(len(edits)==2 and all(e[0]==times[0][1] for e in edits),edits)
    print('MP4 edit lengths and start offsets',edits,'at',times[0][0],'ticks/s')

def check_preview():
    path=HERE/'Tsinghua-Impressions-II.mp4'
    header(path)
    cv.setNumThreads(2)
    v=cv.VideoCapture(str(path),cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,4])
    require(v.isOpened() and abs(v.get(cv.CAP_PROP_FPS)-FPS)<1e-5,'Expected 24 fps')
    prev=None
    for i in range(LENGTH):
        ok,image=v.read()
        require(ok and image.shape==(1080,1920,3),f'Frame {i}')
        require(abs(v.get(cv.CAP_PROP_POS_MSEC)-1000*i/FPS)<.1,f'Presentation timestamp {i}')
        small=cv.resize(image,(96,54),interpolation=cv.INTER_AREA)
        if i and i<LIVE:require(not np.array_equal(small,prev),f'Repeated frame {i}')
        prev=small
    require(not v.read()[0],'Unexpected extra frames')
    require(small.mean()<4,'Last frame should be black')
    v.release()
    data=subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(path),
                                 '-map','0:a:0','-ac','2','-ar','48000','-f','f32le','-'])
    pcm=np.frombuffer(data,dtype='<f4').reshape(-1,2)
    n=48000*LENGTH//FPS
    require(n<=len(pcm)<n+1024,'Audio duration')
    require(np.isfinite(pcm).all() and .01<abs(pcm).max()<1.,'Peak')
    require(abs(pcm[n-2400:]).max()<.003,'Sound tail')
    print(LENGTH,'HD frames at',FPS,'fps and',n,'stereo samples +',len(pcm)-n,'samples of AAC padding')

if __name__=='__main__':
    check_preview()
    check_gallery()
    if '--media-only' not in sys.argv:check_sources()
