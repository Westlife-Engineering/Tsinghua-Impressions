"""Bake original fracture height data. XY in metres on the south sundial face.
The sketch follows relative positions observed in the 2024 close views. No
reference images are read or needed. The engraved letters stay in the mesh.
"""
import random
from pathlib import Path
from math import hypot
from PIL import Image,ImageDraw,ImageFilter


def main():
    rng=random.Random(5481)
    n=3072
    im=Image.new('L',(n,n),0)
    draw=ImageDraw.Draw(im)
    def sub(a,b):
        x,y=a
        u,v=b
        length=hypot(u-x,v-y)
        if length<.0014:return [a,b]
        f=rng.uniform(.35,.65)
        err=rng.uniform(-.156,.156)
        if length>.015:err*=.42
        c=(x+(u-x)*f-(v-y)*err,y+(v-y)*f+(u-x)*err)
        return sub(a,c)[:-1]+sub(c,b)
    def trace(points,size):
        for a,b in zip(points,points[1:]):
            pairs=sub(a,b)
            for (x,y),(u,v) in zip(pairs,pairs[1:]):
                w=rng.uniform(.72,1.21)*size
                d=255 if rng.random()>.14 else 171
                draw.line([(n*(.5+p/.56),n*(.5-q/.56)) for p,q in [(x,y),(u,v)]],d,max(1,round(n*w/.56)))
                if rng.random()<.105:
                    r=rng.uniform(.19,1.76)*n*w/.56
                    px=n*(.5+x/.56)
                    py=n*(.5-y/.56)
                    draw.ellipse((px-r,py-r*.52,px+r,py+r*.52),rng.randint(147,247))
    trace([(-.243,.043),(-.219,.034),(-.201,.032),(-.175,.022),(-.163,.022),
           (-.156,.017),(-.137,.024),(-.118,.041)],.0016)
    trace([(-.118,.041),(-.115,.05),(-.111,.061),(-.105,.069),(-.101,.081),
           (-.083,.098),(-.074,.113),(-.052,.131),(-.032,.129),(-.021,.141),
           (.015,.141),(.061,.146),(.082,.131),(.103,.123)],.00074)
    trace([(-.234,-.039),(-.212,-.048),(-.192,-.045),(-.177,-.047),
           (-.161,-.029),(-.146,-.025),(-.134,-.013),(-.119,.012)],.00083)
    trace([(-.159,-.029),(-.149,-.042),(-.13,-.046),(-.11,-.068)],.00057)
    trace([(-.16,.02),(-.157,-.008),(-.16,-.027)],.00055)
    trace([(.147,.131),(.165,.113),(.166,.096)],.00048)
    im=im.filter(ImageFilter.GaussianBlur(1.26)).resize((1024,1024),Image.Resampling.LANCZOS)
    im.save(Path(__file__).with_name('fissure.png'))


if __name__=='__main__':main()
