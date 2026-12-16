"""Offline command line for the three sets. See BUILD.md for full and short examples."""
from pathlib import Path
from argparse import ArgumentParser
from subprocess import run
import os, sys

from timeline import TAKES, EXPOSURES, LENGTH
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MODES = ['render','pack','view','score','print','encode','all']


def main():
    ap=ArgumentParser(description=__doc__)
    ap.add_argument('action',choices=MODES)
    ap.add_argument('shot',nargs='?',choices=list(TAKES),help='required with view, optional for render or pack')
    ap.add_argument('--work',type=Path,default=ROOT/'work'/'second')
    ap.add_argument('--blender',default=os.environ.get('BLENDER','blender'))
    ap.add_argument('--python',default=sys.executable,help='post-processing Python executable or launcher')
    ap.add_argument('--device',default=os.environ.get('DEVICE','CPU'),help='CPU, CUDA, HIP, METAL, OPTIX, ...')
    ap.add_argument('--threads',type=int,default=4)
    ap.add_argument('--workers',type=int,default=3,help='post-processing processes')
    ap.add_argument('--start',type=int,default=0,help='local frame in the shot')
    ap.add_argument('--end',type=int,help='exclusive local end')
    ap.add_argument('--stations',nargs='+',metavar='VIEW',help='named views defined by the set module')
    ap.add_argument('--packed',action='store_true',help='start from a previously packed shot')
    ap.add_argument('--draft',action='store_true',help='independent 960x540 / 8 spp workspace')
    ap.add_argument('--samples',type=int,help='override samples per pixel')
    ap.add_argument('--width',type=int,choices=(960,1920,3840),help='print or encode only this width')
    opt=ap.parse_args()
    mode=opt.action
    if mode=='view' and not opt.shot:ap.error('view needs a shot to select its district and lighting')
    if mode=='all' and opt.shot:ap.error('all expects a complete timeline')
    if (opt.start!=0 or opt.end is not None) and (mode!='render' or not opt.shot):
        ap.error('frame ranges require render and a single shot')
    if opt.packed and mode not in ('all','render'):ap.error('use --packed only for render or all')
    if opt.samples is not None and opt.samples<1:ap.error('use at least one sample')
    work=opt.work.resolve()/('draft' if opt.draft else 'production')
    raw=work/'camera'
    packs=work/'sets'
    for p in (work,raw,packs):p.mkdir(exist_ok=True,parents=True)
    widths=[opt.width] if opt.width else ([960] if opt.draft else [1920,3840])
    if opt.draft and widths!=[960]:ap.error('the draft has its own native 960px print')
    if 960 in widths and not opt.draft:ap.error('use --draft to export at 960')
    def execute(*args,env=None):
        a=list(map(str,args))
        print(' '.join(a),flush=True)
        run(a,cwd=ROOT,env=env,check=True)
    if mode in ('pack','view','render','all'):
        for shot in ([opt.shot] if opt.shot else TAKES):
            shutter,spp=EXPOSURES[shot]
            n=TAKES[shot][1]
            stop=n if opt.end is None else opt.end
            if not 0<=opt.start<stop<=n:ap.error(f'choose a range within [0,{n}) for {shot}')
            env=os.environ.copy()
            for key in ('SAVE_BLEND','SOURCE_BLEND','DISTRIBUTE','MOTION','SECTION','BLOCKOUT','MODULE'):
                env.pop(key,None)
            out=packs if mode=='pack' else work/'views' if mode=='view' else raw
            env.update(DEVICE=opt.device, OUT=str(out), SHUTTER=str(shutter),
                       SPP=str(opt.samples or (8 if opt.draft else spp)),
                       PCT='50' if opt.draft else '200', DEPTH='8' if opt.draft else '16',
                       PREFILTER='FAST',TREES='full',UNDERSTORY='1',PATINA='1')
            cmd=[opt.blender,'--background','--factory-startup','--disable-autoexec']
            if opt.packed:
                blend=packs/(shot+'.blend')
                if not blend.is_file():raise FileNotFoundError(blend)
                cmd.append(blend)
                env['SOURCE_BLEND']='1'
            cmd+=['-t',opt.threads,'--python-exit-code',5,'-P',ROOT/'device.py',
                  '-P',HERE/'film.py','--',shot]
            if mode=='pack':
                env['SAVE_BLEND']='1'
            elif mode=='view':
                cmd+=['--views']+(opt.stations or [])
            else:
                if all((raw/f'{shot}_{i:04d}.png').exists() for i in range(opt.start,stop)):continue
                cmd+=['--frames',opt.start,stop,1]
            execute(*cmd,env=env)
    score=work/'Impressions.wav'
    if mode in ('score','all'):
        execute(opt.python,HERE/'soundtrack.py',score,'--stems')
    for width in widths:
        images=work/f'print-{width}'
        if mode in ('print','all'):
            execute(opt.python,HERE/'printfilm.py',raw,images,'--width',width,'--workers',opt.workers)
        if mode in ('encode','all'):
            if not score.is_file():raise FileNotFoundError(score)
            name='Tsinghua-Impressions-II'
            kind={960:'draft',1920:'preview',3840:'master'}[width]
            file=work/(name+{960:'-draft.mp4',1920:'.mp4',3840:'-4K.mov'}[width])
            execute('bash',HERE/'encode.sh',images,score,file,kind,
                    env=dict(os.environ,PYTHON=opt.python,THREADS=str(opt.threads)))
            print(file,LENGTH,'frames',flush=True)


if __name__=='__main__':main()
