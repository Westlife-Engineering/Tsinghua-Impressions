"""Small, original diagrams. Only building identifiers and directional signs are typeset.
Below legibility the ink is a broken halftone, never invented timetables or announcements.
"""
from studio import *
def panel(w,x,y,z,width,height,style=0):
    rng=random.Random(78011+style)
    cream=mat(['#f0efea','#e8dfd0','#dad9cf','#e8e4d4'][style%4],.79)
    blue=mat(('#645068','#5d5868','#50677a','#875949')[style%4],.63)
    fine=['#635955','#635f5b','#757066','#827b79']
    def boxline(u,v,dx,dy,c,r=.001):
        w.b(x+(u-.5)*width,y-r,z+(.5-v)*height,dx*width,r*.93,dy*height,c)
    boxline(.5,.5,1.,1.,cream,.00034)
    def ink(left,top,cols,rows,wid,dy):
        d=wid/cols
        for j in range(rows):
            n=cols if j!=rows-1 else rng.randint(cols//3,cols-1)
            for i in range(n):
                if rng.random()<.088:continue
                a=left+(i+.5)*d;b=top+j*dy
                boxline(a,b,d*rng.uniform(.34,.89),dy*rng.uniform(.23,.48),rng.choice(fine))
                if rng.random()<.37:
                    boxline(a,b+.24*dy,d*rng.uniform(.21,.8),dy*.097,rng.choice(fine))
    if style==0:
        ink(.071,.109,16,2,.844,.088)
        for i in range(4):
            boxline(.51,.326+.167*i,.847,.0053,blue)
            ink(.123,.39+.167*i,4,1,.291,.103)
            ink(.491,.39+.167*i,7,1,.411,.103)
        boxline(.463,.581,.005,.501,blue)
    elif style==1 or style==3:
        boxline(.493,.083,.748,.009,blue)
        ink(.062,.153,20,4,.888,.039)
        for col in range(2):
            start=.064+col*.46
            if style==3 and not col:
                boxline(.265,.515,.406,.34,'#a5aca8')
                for k in range(4):
                    boxline(.14+k*.086,.555,.047,.242,'#d9d2bd')
                    boxline(.14+k*.086,.475,.022,.071,blue)
                ink(start,.735,11,5,.395,.042)
            else:
                ink(start,.354,10,7,.39,.04)
                ink(start,.663,10,7,.39,.04)
    else:
        # Schematic of the lobby and wings, with two muted keys beneath.
        for a,b,dx,dy in [(.28,.178,.4,.083),(.407,.303,.061,.258),(.283,.458,.403,.088),(.667,.35,.313,.061),(.806,.343,.082,.32),(.571,.195,.233,.073)]:
            boxline(a,b,dx,dy,blue)
        for i in range(2):
            boxline(.131,.683+i*.137,.05,.055,['#956755',blue][i])
            ink(.216,.667+i*.137,14,2,.666,.059)
        boxline(.35,.28,.047,.039,'#b63c2f')

def hall_map(w,x,y,z,width,height,index=False):
    """Original small wayfinding diagram. Room order follows the published VR, level 1.
    Coloured boxes mark rooms and ribbons mark galleries. No unverified notice text.
    """
    from acad_parts import mandarin
    white='#e9e6dc'
    purple='#595569'
    cool='#618490'
    pale='#bbc1b8'
    grey='#6b6762'
    def p(u,v,d):return w.p(x+(u-.5)*width,y-d,z+(.5-v)*height)
    def square(u,v,dx,dy,c,d=.001):
        w.b(x+(u-.5)*width,y-d,z+(.5-v)*height,dx*width,.00024,dy*height,c)
    def mark(txt,u,v,h,c):
        mandarin(w,txt,x+(u-.5)*width,y-.00235,z+(.5-v)*height,height*h,c,.00015)
    def strip(u,v,a,b,size,c):
        # Draw an angled connection using a thin extruded quadrilateral.
        dx=(a-u)*width;dy=(b-v)*height
        D=hypot(dx,dy)
        r=size*height*.5
        s=dy*r/(D*width);t=-dx*r/(D*height)
        quad(p(u-s,v-t,.00067),p(a-s,b-t,.00067),p(a+s,b+t,.00067),p(u+s,v+t,.00067),c)
    square(.5,.5,1.,1.,white,.00033)
    if index:
        mark('一层教室',.50,.092,.107,purple)
        square(.50,.193,.878,.008,pale)
        for i,(a,b) in enumerate([('6B103','6B106'),('6B108','6B109'),('6B111','6B113')]):
            v=.336+i*.245
            mark(a,.25,v,.102,grey)
            square(.50,v,.071,.011,cool)
            mark(b,.75,v,.102,grey)
            square(.50,v+.117,.821,.004,pale)
        return
    square(.50,.138,.883,.004,pale)
    square(.495,.324,.742,.038,pale)
    strip(.166,.31,.384,.695,.035,pale)
    strip(.217,.776,.886,.309,.036,pale)
    for i,s in enumerate(['106','105','104','103']):
        u=.314+i*.122
        square(u,.234,.116,.117,cool)
        mark(s,u,.234,.047,white)
    for i,s in enumerate(['108','109']):
        u=.212+i*.073;v=.414+i*.112
        square(u,v,.107,.095,'#a27961')
        mark(s,u,v,.044,white)
    for i,s in enumerate(['111','112','113']):
        u=.488+.124*i;v=.52-.083*i
        square(u,v,.117,.108,purple,.00165)
        mark(s,u,v,.046,white)
    square(.137,.273,.047,.062,'#af4435',.00177)
    square(.149,.534,.005,.37,pale)
    mark('西',.075,.29,.052,grey)
    mark('东',.916,.31,.052,grey)
    square(.50,.816,.881,.006,pale)
    for i,(label,c) in enumerate([('6B103 – 106',cool),('6B108 – 109','#a27961'),('6B111 – 113',purple)]):
        square(.060+.305*i,.901,.037,.051,c)
        mark(label,.202+.305*i,.901,.037,grey)
