"""Stereo miniature for piano, flute, strings, wind and freewheel. 48 kHz."""
from pathlib import Path
import sys
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
from functools import lru_cache
sr=48000
length=44.5
n=int(sr*length)
t=np.arange(n)/sr
rng=np.random.default_rng(1924)
noise=rng.standard_normal
root=Path(__file__).resolve().parent
music=np.zeros((n,2))
field=np.zeros_like(music)
def filt(x,lo,hi):
    return sosfilt(butter(3,[lo,hi],btype='bandpass',fs=sr,output='sos'),x,axis=0)
def rms(x):return np.mean(x*x)**.5
def norm(x):return x/(rms(x)+1e-12)
def attack(u):return np.sin(np.clip(u,0,1)*np.pi*.5)**2
def panmix(track,x,start,level,pan=0):
    k=int(start*sr)
    if k<0:x=x[-k:];k=0
    if k>=n:return
    x=x[:n-k]
    track[k:k+len(x)]+=level*x[:,None]*np.sqrt([1-pan,1+pan])
@lru_cache(None)
def sample(inst,midi):
    files=[(int(f.stem.split('-')[1]),f) for f in (root/'samples').glob(inst+'-*.wav')]
    mid,f=min(files,key=lambda p:(abs(p[0]-midi),p[0]))
    rate,y=wavfile.read(f)
    y=y.astype(float)
    x=np.interp(np.arange(0,len(y)-1,2**((midi-mid)/12)*rate/sr),np.arange(len(y)),y)
    x=filt(x,38,5200 if inst=='key' else 9200)
    return x/rms(x[:int(sr*(.27 if inst=='key' else 1.25))])
def note(inst,midi,start,duration,level,pan=0):
    a,r,lead={'key':(.002,.36,.011),'flute':(.046,.132,.046),'violin':(.30,.43,.19),'cello':(.21,.38,.14)}[inst]
    if inst=='key' and midi<55:r=.6
    x=sample(inst,midi)[:int((duration+r+lead)*sr)]
    u=np.arange(len(x))/sr
    x=x*attack(u/a)*attack((len(x)/sr-u)/r)
    panmix(music,x,start-lead+rng.normal(0,.009),level,pan)
# Scale degrees from Tsinghua's published staff, in E flat. 8 = upper tonic.
# Rhythm in quarter notes. The first two slurred notes are paired eighths.
phrases=[
'1 1/ 3/ 5 5','6 8/ 6/ 5 5','3 3 5/ 3/ 1','0 1/ 3/ 5-',
'6 6 6/ 8/ 5','3 2 3/ 2/ 1','2 5 5/ +/ 5','6 6 7/ 6/ 5',
'8. 8/ 6 8','5. 6/ 5-','6. 6/ 5 3','2 2/ 3/ 5-',
'1. 1/ 1 3','2 3/ 2/ 1-','6. 6/ 5 3','2 3/ 2/ 1-',
'8 8- r','6 6- r','5 5 6 5','2 3/ 2/ 1-']
scale=dict(zip('012345678+',[60,63,65,67,68,70,72,74,75,69]))
# Independent bass line, open piano voicings and sustained inner parts.
harmony=[
[39,46,55,62,67],[36,43,51,58,63],[43,50,55,58,63],[41,48,56,63,67],
[44,51,60,63,67],[39,46,55,58,65],[34,41,50,56,62],[46,53,60,62,68],
[36,43,51,55,62],[43,50,55,58,63],[44,51,56,60,63],[46,53,58,62,65],
[39,46,55,58,65],[41,48,56,60,63],[44,51,55,60,63],[46,53,56,62,65],
[36,43,51,58,63],[44,51,56,63,67],[46,53,60,62,65],[39,46,55,58,65]]
marks=[.49,2.43,4.39,6.33,8.32,10.23,12.13,14.08,16.10,
       18.29,20.49,22.54,24.61,26.65,28.72,30.82,33.05,35.12,37.23,39.37,42.38]
for i,(line,ch) in enumerate(zip(phrases,harmony)):
    start=marks[i];beat=(marks[i+1]-start)/4
    q=0
    for token in line.split():
        dur=1 if len(token)==1 else {'/':.5,'-':2,'.':1.5}[token[1]]
        if token!='r':
            m=scale[token[0]]
            gain=(1 if q==0 else .76 if dur<1 else .91)*rng.uniform(.93,1.03)
            onset=start+q*beat
            note('key',m,onset,dur*beat+.21 if i!=19 or q<2 else 3.1,gain*.45,-.025)
            if 4<=i<=11 or 14<=i<19:
                note('flute',m,onset,dur*beat*.91,.204*gain,.24)
            if i in [8,9,16,17,18]:
                note('key',m+12,onset+.023,dur*beat+.54,.089*gain,.31)
        q+=dur
    assert q==4
    if i==19:
        ch=[46,53,56,62,65]
    patt=[0,1,2,3,1,2,4,3] if 6<=i<=15 else [0,None,1,2,None,3,4,None]
    for j,k in enumerate(patt):
        if k is None or (i==19 and j>=4):continue
        gain=[.206,.136,.115,.111,.089][k]
        note('key',ch[k],start+j*beat/2,1.45 if k==0 else .83,gain*rng.uniform(.82,1.08),-.31+.07*k)
    if i>=1:
        d=beat*(4 if i!=19 else 1.94)
        note('cello',ch[0]+(12 if ch[0]<39 else 0),start,d,.115 if i<7 else .167,.35)
        note('violin',ch[2],start+.038,d,.066 if i<4 else .105,-.4)
        if i>=7:note('violin',ch[3],start+.13,d*.91,.082,-.24)
end=marks[19]+(marks[20]-marks[19])*.5
for i,m in enumerate([39,46,55,63,67,70,77,82]):
    note('key',m,end-.14+.066*i,3.4,.24*(.79**i),-.27+i*.079)
for inst,m,v,p in [('cello',39,.178,.32),('violin',58,.068,-.33),('violin',67,.089,-.19)]:
    note(inst,m,end,2.36,v,p)
note('key',75,end+.95,1.89,.087,.13)
# Crossfeed and an original diffuse stereo impulse, short wooden early reflections.
wet=np.zeros_like(music)
for ch in range(2):
    u=np.arange(sr*3)/sr
    ir=noise(len(u))*np.exp(-u*3.35)*attack((u-.029)/.042)
    ir=filt(ir,120,6600);ir/=np.linalg.norm(ir)
    for dt,wt in [(.021,.36),(.042,.33),(.071,.27),(.109,.19)]:ir[int((dt+rng.uniform(0,.009))*sr)]+=wt
    wet[:,ch]=fftconvolve(.72*music[:,ch]+.28*music[:,1-ch],ir)[:n]
music=norm(music+.31*wet)
music*=1-.61*attack((t[:,None]-41.23)/1.77)
# Air, dry leaves and the low rolling sound of two tyres.
swells=np.interp(t,[0,2,4,7.5,9,12,15,18,21,26,30,33,36,40.5,44.5],[.42,.69,.23,.87,.51,.27,.4,.88,.65,.53,.8,.3,.69,.39,0])
ride=attack((t-19.96)/.94)*attack((33.38-t)/.82)
def slow(hz):
    x=np.linspace(0,length,int(length*hz)+1)
    return np.interp(t,x,rng.uniform(.2,1,len(x)))
for ch in range(2):
    air=.17*norm(filt(noise(n),85,411))+.11*norm(filt(noise(n),640,2300))
    leaves=.22*norm(filt(noise(n),2500,10000))*slow(13)*slow(4)
    field[:,ch]+=swells*(.69*air+.78*leaves)*(.49+slow(.89))
    field[:,ch]+=ride*(.148*norm(filt(noise(n),91,377))+.06*norm(filt(noise(n),850,4120)))*(.8+.22*np.cos(16.7*t)+.28*slow(5))
for _ in range(2450):
    s=rng.uniform(0,41)
    u=np.arange(rng.integers(750,4500))/sr
    v=filt(noise(len(u)),rng.uniform(1150,4300),rng.uniform(5700,12900))
    panmix(field,v*attack(u/.006)*np.exp(-u*56),s,.23*swells[int(s*sr)],rng.uniform(-.96,.96))
# Sole and grit. Reflections lengthen slightly below the arch.
for k in range(16):
    s=.36+k*.541+rng.uniform(-.021,.021)
    u=np.arange(12500)/sr
    step=(norm(filt(noise(len(u)),100,305))*.22+filt(noise(len(u)),1100,4400)*.18)*np.exp(-u*24)*attack(u/.016)
    panmix(field,step,s,.75,(-1)**k*.38)
    if 5<s<8:panmix(field,step,s+.075,.24,0)
for s in (20.8,23.4,26.95,28.1,30.6,32.46):
    u=np.arange(6400)/sr
    thud=norm(filt(noise(len(u)),100,330))*attack(u/.007)*np.exp(-u*33)
    for d in (0,.19):panmix(field,thud,s+d,.26,.14)
for start,d in [(21.08,1.5),(24.2,.73),(26.33,1.61),(31.41,1.36)]:
    s=start
    while s<start+d:
        u=np.arange(850)/sr
        tick=np.sin(2*np.pi*2600*u)*np.exp(-u*420)+filt(noise(len(u)),1700,8500)*np.exp(-u*270)
        panmix(field,tick,s,.38*rng.uniform(.56,1.11),.19)
        s+=rng.uniform(.023,.026)*(1+.135*(s-start))
# A distant double bicycle bell, modal synthesis.
for s,v in ((20.41,.29),(20.55,.149)):
    u=np.arange(73500)/sr
    ring=sum(w*np.sin(2*np.pi*hz*u)*np.exp(-decay*u) for hz,w,decay in [(1562,1,3.64),(1570,.52,3.98),(3490,.26,6),(4862,.19,7.7)])
    panmix(field,ring*attack(u/.002),s,v,-.47)
# The dry rattle changes side as the trees pass the lens.
for s,p in [(2.31,-.82),(6.73,.77),(15.37,-.63),(21.76,-.87),(24.06,.89),(27.55,-.6),(30.93,.76),(35.61,-.72),(39.98,.71)]:
    for _ in range(32):
        u=np.arange(rng.integers(2200,6900))/sr
        scratch=filt(noise(len(u)),rng.uniform(800,2100),rng.uniform(3900,11100))
        panmix(field,scratch*attack(u/.014)*np.exp(-33*u),s+rng.normal(0,.27),rng.uniform(.045,.18),p)
music*=(1-.18*ride-.11*attack((t-5.1)/.87)*attack((9.24-t)/.89))[:,None]
stereo=(music+field*1.03)*attack((length-.08-t[:,None])/1.66)*attack(t[:,None]/.32)
stereo=np.tanh(stereo*.162)*.95
print('Programme peak and RMS dB',20*np.log10([abs(stereo).max(),rms(stereo)]))
print('Field to score dB',20*np.log10(rms(field)/rms(music)))
wavfile.write(sys.argv[1],sr,(stereo*32767).astype(np.int16))
