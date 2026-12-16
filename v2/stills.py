"""Short exposures of the moving set. Use with the packed scenes produced by render.py."""
from argparse import ArgumentParser
from pathlib import Path
from subprocess import run
import sys,os
from timeline import START

FRAMES={
 'gate':[7,88,133],'dial':[14,64],'hall':[15],
 'turn':[14],'library':[101],'courtview':[9],'ride':[21,92],
 'third':[29],'court':[43],'bfront':[16],'six':[41],'return':[13],
 'marker':[18],'rohm':[128]}
HERE=Path(__file__).resolve().parent
SPP=88

def takes():
    for shot,marks in FRAMES.items():
        for i in marks:yield shot,i,f'{shot}_{i:04d}'

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('sets',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('paper',type=Path)
    p.add_argument('--blender',default=os.environ.get('BLENDER','blender'))
    p.add_argument('--device',default=os.environ.get('DEVICE','CPU'))
    p.add_argument('--threads',default='4')
    p.add_argument('--grade-only',action='store_true')
    p.add_argument('--take',choices=FRAMES)
    opt=p.parse_args()
    raw=opt.work.resolve()/'raw'
    printdir=opt.work.resolve()/'prints'
    for f in (raw,printdir,opt.paper):f.mkdir(parents=True,exist_ok=True)
    for shot,f,stem in takes():
        if opt.take and shot!=opt.take:continue
        src=raw/(stem+'.png')
        if not src.is_file() and not opt.grade_only:
            run([opt.blender,'--background','--factory-startup','--disable-autoexec',
                 str(opt.sets.resolve()/(shot+'.blend')),'-t',opt.threads,'--python-exit-code','5',
                 '-P',str(HERE.parent/'device.py'),'-P',str(HERE/'film.py'),'--',shot,'--frames',str(f),str(f+1),'1'],
                check=True,env=dict(os.environ,DEVICE=opt.device,OUT=str(raw),SOURCE_BLEND='1',
                              SHUTTER='0',SPP=str(SPP),PCT='200',PREFILTER='ACCURATE',DEPTH='16'))
        from printfilm import read,chemistry,cv
        img=chemistry(read(src),START[shot]+f,3840,grain=.39)
        assert cv.imwrite(str(printdir/src.name),img,[cv.IMWRITE_PNG_COMPRESSION,3])
        out=opt.paper/(stem+'.jpg')
        ok=cv.imwrite(str(out),cv.convertScaleAbs(img,alpha=1/257.),[cv.IMWRITE_JPEG_QUALITY,95,
                           cv.IMWRITE_JPEG_SAMPLING_FACTOR,cv.IMWRITE_JPEG_SAMPLING_FACTOR_444])
        if not ok:raise IOError(out)
        print(out,flush=True)
if __name__=='__main__':main()
