"""Mong Man Wai Humanities Building. The west frontage swings towards the road."""
from studio import *
from surfaces import granite,sett,glazing,glow
from reading import curtain

X,Y=35.1,16.7
A=atan2(4.1,26.15)
W,D=26.47,29.28
H,S,G=21.6,8.24,.139

def absolute(x,y,z):
    return X+x*cos(A)-y*sin(A),Y+y*cos(A)+x*sin(A),z

def facade():
    frame=sett('#ba9885',1.67,.48,.5,'vy',.005,.135)
    edge=sett('#b99783',1.88,.52,.5,'vx',.005,.14)
    oak=sett('#a25926',2.54,.46,.5,'vy',.004,.14)
    glazing1=glazing('#748691',.25,.45,.038,.0065)
    metal=mat('#37373a',.34,.66)
    brass=mat('#be9554',.33,.82)
    # Upper reading rooms, with a reveal casting a different shadow at each opening.
    e0=D-2.04
    block(0,2.63,0,D,S,S+1.52,frame)
    block(0,2.63,0,D,H-1.08,H,frame)
    block(0,2.64,e0,D,S+1.52,H-1.08,frame)
    block(0,2.64,0,e0-6*3.376-1.96,S+1.52,H-1.08,frame)
    for i in range(7):
        b=e0-3.376*i;a=b-1.96
        if i<6:block(0,2.64,a-1.416,a,S+1.52,H-1.08,frame)
        for j in range(3):
            x=.35+j*.51
            block(x,x+.166,b-.148,b,S+1.52,H-1.08,edge)
        block(1.73,1.75,a,b,S+1.516,H-1.078,glazing1)
        for y in [a+.03,b-.03]:
            block(1.69,1.8,y-.03,y+.03,S+1.52,H-1.08,metal)
        for f in range(3):
            z=S+1.525+3.598*f
            block(1.78,1.88,a-.01,b,z,z+.78,'#494348')
            for h in (z,z+.77,z+3.41):
                block(1.66,1.79,a,b,h,h+.072,metal)
            block(2.05,2.28,a,b,z+3.07-i%3*.6,z+3.6,'#b5ae9e')
            block(3.99,4.13,a,b,z,z+3.6,'#47352f')
    # The portico is an asymmetric colonnade with a return on the south.
    block(.01,W,.02,D,S-.136,S,granite('#9f8e81'))
    block(2.65,W,.04,D-.02,H-.27,H,granite('#8c8782'))
    block(-.049,W+.04,-.052,D+.052,H,H+.108,metal)
    block(0,6.26,0,2.18,S-.53,S,frame)
    block(1.21,6.26,0,4.08,G,S-.11,frame)
    block(1.18,W-.16,2.32,D-4.19,G,.183,granite('#907d72'))
    for x in (3.96,11.91,19.87,26.19):
        block(x-.496,x+.496,D-3.36,D-2.37,G,S-.11,frame)
    curtain((5.91,24.36),(5.91,3.61),.178,S,18,8)
    curtain((26.55,24.36),(5.91,24.36),.18,S,16)
    for j in (0,1,2,5,6,7):
        v=6.854+2.27*j
        block(5.66,6.32,v-.451,v+.451,.183,S,oak)
    for j in range(3):
        z=.19+2.46*j
        block(9.7,9.9,3.99,23.14,z,z+2.46,'#594336' if j==0 else '#463e35')
        block(6.04,8.57,4,23.91,z+2.19,z+2.43,'#b9afa4')
    for i in range(12):
        y=.58+i*2.44
        for x in (1.,3.12,5.02):
            cyl((x,y,S-.18),(x,y,S-.12),.062,glow('#fff0db',1.8),10)
    for x in (6.98,8.13,13.56,18.58,23.67):
        block(x,x+.707,1.43,2.12,G,S,oak)
    curtain((6.24,1.93),(26.59,1.93),G,S,15)
    for s in (-1,1):
        y=0 if s<0 else D
        block(2.61,10.4,y,y-1.53*s,S,H,edge)
        block(9.96,W,y,y-.65*s,S,S+.865,edge)
        block(9.97,W,y,y-1.93*s,H-.46,H,edge)
        block(10.36,W,y-1.78*s,y-1.81*s,S,H,glazing1)
        for i in range(6):
            x=10.3+i*3.14
            block(x,x+.61,y-.53*s,y-1.84*s,S+.852,H-.44,edge)
            block(x+.58,x+.72,y-.59*s,y-1.73*s,S+.93,H-.48,edge)
            block(x,x+.064,y-.16*s,y-.224*s,S+.84,S+1.85,metal)
        for i in range(5):block(10,W,y-.16*s,y-.226*s,S+.93+i*.224,S+.982+i*.224,metal)
    # Name on the angled west face reads vertically from top to bottom.
    for i,c in enumerate('蒙民伟人文楼'):
        label(c,absolute(-.051,2.13,H-1.86-1.328*i),.914,brass,A-pi/2,.083)
    me=finish('Humanities | angled west face and portico',False)
    place(me,(X,Y,0),A)
def arcade():
    r=sett('#ba9784',1.64,.472,.5,'vx',.004,.102)
    o=sett('#bc641f',2.47,.61,0,'vx',.004,.103)
    light=glow('#ffdfbf',1.65)
    metal=mat('#343339',.34,.55)
    win=glazing('#5c707b',.29,.42,.033,.006)
    # The two roof planes meet above the eastern corridor of the skewed wing.
    south=20.67;north=49.81
    block(55.8,129.12,south,north,H-.294,H-.064,granite('#8c8782'))
    # Long stone fins on the library side. This bay sequence differs from the orange portal on the street.
    block(57.1,129.12,north-.87,north,H-.73,H,r)
    block(57.1,129.12,north-.441,north+.052,H,H+.089,metal)
    block(57.1,129.12,north-1.604,north,S-.03,S+.83,r)
    block(124.09,129.12,north-2.61,north,G,H,r)
    block(114.12,124.09,north-2.09,north,S,H,r)
    block(58.7,115.56,north-1.67,north-1.58,S+.81,H-.674,win)
    for j in range(19):
        x=59.91+2.964*j
        block(x-.522,x+.662,north-1.64,north,S+.818,H-.692,r)
        block(x+.639,x+.696,north-1.39,north-.248,S+.81,H-.694,edge_mat())
        block(x+.675,x+.738,north-1.652,north-1.511,S+.83,H-.701,metal)
        for k in range(3):
            z=S+.83+3.939*k
            if j==18:continue
            block(x+.69,x+2.455,north-1.964,north-1.677,z,z+1.3,'#3d383e')
            block(x+.681,x+2.455,north-1.652,north-1.487,z+1.161,z+1.261,metal)
            block(x+.676,x+2.424,north-1.926,north-1.885,z+2.59+j%4*.119,z+3.878,'#aa9787')
    for k in range(9):
        x=58.94+7.792*k
        block(x-.484,x+.484,north-3.59,north-2.61,G,S,r)
    for k in range(18):
        x=58.27+3.846*k
        block(x,x+1.43,north-4.21,north-3.91,G,S,o)
        block(x+1.41,x+3.846,north-4.41,north-4.26,G,S,win)
    for y,side in ((south,1),):
        def wall(a,b,d,e,z,t,m=r):
            block(a,b,y+d*side,y+e*side,z,t,m)
        wall(57.07,129.12,0,1.96,H-.75,H)
        wall(57.1,129.12,-.04,.42,H,H+.11,metal)
        wall(60.75,84,.007,1.77,S-.2,S+.61)
        wall(60.75,84,1.79,1.83,S,H,win)
        for j in range(8):
            u=60.49+j*3.10
            wall(u,u+.6,.45,1.87,S+.55,H-.746)
            wall(u+.06,u+.12,.12,.184,S+.52,S+1.7,metal)
            wall(u,u+.69,1.45,2.13,G,S,o)
        for j in range(6):wall(60.52,84,.11,.17,S+.68+.189*j,S+.725+.189*j,metal)
        wall(60.78,85,1.78,1.85,G,S,win)
        wall(83.08,84.63,0,2.23,S,H-.702)
        wall(84.58,91,1.84,1.98,G,H,win)
        wall(87.13,87.43,1.37,2.13,G,H-.731,metal)
        # Deep portal. Eight tall vertical bands and individual windows.
        wall(89.2,98.16,0,1.67,G,H)
        wall(120.01,129.12,0,1.84,G,H)
        wall(97.94,120.01,-.044,1.92,S-.24,S+.044,o)
        wall(120,120.2,.001,7.74,G,S,o)
        wall(97.66,98.17,.001,7.74,G,S,o)
        for j in range(8):
            a=98.1+2.739*j
            wall(a,a+1.739,1.21,1.28,S,H-.61,win)
            wall(a+1.35,a+2.745,.83,1.38,S,H-.61,o)
            for f in range(3):
                z=S+4.19*f
                for h in (z,z+1.12,z+1.97,z+3.86):wall(a,a+1.73,1.16,1.33,h,h+.082,metal)
                wall(a,a+1.73,1.31,1.34,z,z+1.94,'#343640')
                wall(a,a+1.73,1.93,1.98,z+1.94,z+3.9,'#706253')
        wall(98.07,120.11,.14,2.14,S-.058,S+.123,o)
        for x in range(64,84,3):
            beam((x,y+.83,H-.81),(x,y+1.13,H-2.214),.052,.086,metal)
        wall(56.9,84.21,.03,2.15,H-.921,H-.727,o)
        wall(56.9,84.21,-.042,.06,H-.742,H-.65,edge_mat())
        wall(60.71,83.73,.98,2.58,G+.61,G+.76,metal)
        for j in range(8):
            x=60.85+3.1*j
            wall(x,x+1.44,1.395,2.184,G,S-.087,o)
        for f in range(3):
            z=S+.42+f*4.13
            wall(57.6,89.32,1.87,2.21,z,z+1.25,'#433537')
            wall(57.6,89.32,1.76,1.94,z,z+.08,metal)
            wall(57.6,89.32,1.86,2.22,z+2.94,z+3.19,'#a79982')
    block(56,129.12,south+1.25,north-1.25,S-.119,S,edge_mat())
    block(126.67,129.1,south+.86,north-1.34,G,H,sett('#bb9885',1.68,.51,.5,'vy'))
    for a in (97.88,120.18):
        curtain((a,south+1.15),(a,north-1.15),G,S,22,9)
        for j in range(8):
            y=south+1.51+3.68*j
            block(a-.23,a+.162,y,y+.745,G,S,o)
    block(120.33,127.87,22.03,45.81,G,S,'#6e534a')
    for x in range(99,120,5):
        for j in range(13):
            y=21.75+j*2.25
            cyl((x,y,S-.165),(x,y,S-.11),.076,light,8)
    block(60.4,96.98,24.16,46.68,G,S,'#51413b')
    block(57,126.99,27.5,42.5,S+.32,H-.21,'#41352e')
    for i in range(7):
        x=65+i*3.31
        block(x,x+2.52,38,41.11,H-.13,H+1.09,'#8e8b82')
        for j in range(2):
            cyl((x+.66+j*1.17,39.56,H+1.06),(x+.66+j*1.17,39.56,H+1.16),.49,metal,12)
    finish('Humanities | south screen and eastern undercroft')
@lru_cache(None)
def edge_mat():return granite('#937a68')
def build():
    facade()
    arcade()
