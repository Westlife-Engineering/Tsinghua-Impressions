"""Full-stream delivery check. Uses Python 3.9+ (stdlib) and FFmpeg."""
import array, hashlib, re, subprocess, sys
from pathlib import Path

path=Path(sys.argv[1])
def run(*args):
    return subprocess.run(['ffmpeg','-hide_banner','-nostdin','-xerror','-threads','4','-i',str(path),*args],
                          stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
frames=run('-map','0:v:0','-vf','scale=96:54:flags=area,format=gray,showinfo','-fps_mode','passthrough',
           '-c:v','rawvideo','-threads','1','-f','rawvideo','-')
report=frames.stderr.decode('utf-8','replace')
assert re.search(r'Video: h264.*1920x1080.*24 fps',report)
assert re.search(r'Audio: aac.*48000 Hz, stereo',report)
pts=[float(v) for v in re.findall(r'pts_time:\s*([0-9.e+-]+)',report)]
assert len(pts)==1068 and max(abs(t-i/24) for i,t in enumerate(pts))<.0001
size=96*54
assert len(frames.stdout)==size*1068
pictures=[frames.stdout[i:i+size] for i in range(0,len(frames.stdout),size)]
assert len(set(pictures[:972]))==972
for f,im in enumerate(pictures[:952]):
    assert max(im)-min(im)>50,(f,'low contrast')
title=pictures[1018]
assert max(title)>100 and sum(title)/size<40
assert max(pictures[-1])<17
pcm=run('-map','0:a:0','-f','s16le','-acodec','pcm_s16le','-')
samples=array.array('h',pcm.stdout)
if sys.byteorder!='little':samples.byteswap()
assert abs(len(samples)/96000-44.5)<.022
peak=max(map(abs,samples))
assert 4096<peak<32767
assert all(max(samples[i:i+96000])>100 for i in range(0,43*96000,96000))
assert samples[0:96000:2]!=samples[1:96000:2]
print(path.name,path.stat().st_size,'bytes')
print('1920 x 1080 | 1068 frames | 24 fps | 44.5 s | 48 kHz stereo | peak',peak,'/32768')
print('SHA-256',hashlib.sha256(path.read_bytes()).hexdigest())
