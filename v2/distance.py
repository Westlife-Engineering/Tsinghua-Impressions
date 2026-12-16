"""Cross streets and background masses in the sightlines beyond the core survey.
The outer shells follow roof plans, not surveyed elevations. Use only from a distance.
"""
from studio import *

def wing(a,b,width,floors,m,roof='#8d8b86',height=3.25):
    p,q=Vector(a),Vector(b)
    u=(q-p).normalized()
    n=Vector((-u.y,u.x))
    h=height*floors
    g=glass('#43515a',.14)
    lintel(p,q,-.25,h,width,m)
    lintel(p-u*.12,q+u*.12,h,h+.42,width+.34,roof)
    for s in (-1,1):
        for v in (0,1):
            if v:
                a=p if s<0 else q
                r=a-n*(width*.5)+s*u*.013
                t=r+width*n
            else:
                r=p+n*width*.5*s+n*.016*s
                t=r+q-p
            for k in range(floors):
                z=k*height
                lintel(r,t,z+.93,z+height-.66,.063,g)
            count=max(2,round((t-r).length/3.8))
            for i in range(count+1):
                v0=r.lerp(t,i/count)
                box((*v0,h*.48),(.74,.74,h*.95),m,atan2(u.y,u.x))

def north():
    # Shifted and splayed blocks after the row of parallel dormitory buildings.
    wall='#bbb1a1';rose='#af8b78';grey='#c5bfb2'
    wing((71,337),(148,337),17,5,wall)
    wing((79,305),(149,305),17,5,wall)
    wing((140,308),(140,335),15,5,wall)
    wing((-39,362),(-39,401),17,5,grey)
    wing((-104,398),(-40,398),16,4,wall)
    wing((-103,347),(-36,347),17,4,wall)
    wing((-100,430),(-46,430),17,5,rose)
    for s in (-1,1):
        for d in (-1,1):
            wing((-72+s*26,430),(-72+s*37,430+d*25),15,5,rose)
    wing((20,357),(33,379),14,4,grey)
    wing((33,379),(65,379),16,4,grey)
    wing((34,379),(19,399),15,4,grey)
    for k in range(3):
        x=75-k*32;y=445+k*26
        wing((x,y),(x+48,y),12,5,wall)
    wing((-124,493),(-41,493),19,5,grey)
    for y in [536,573,608]:
        wing((-123,y),(-67,y),15,6,'#a89278')
    for y in [549,603]:
        for i in range(5):
            x=5+44*i
            if i==0 and y<600:continue
            a=y if i%2==0 else y-21
            b=y if i%2 else y-21
            wing((x,a),(x+44,b),18,7,rose,'#746863')
    wing((-116,717),(-82,717),23,6,grey)
    wing((-82,717),(-36,760),23,6,grey)
    for i in range(13):
        a=.9+i*.332
        wing((69+28*cos(a),724+28*sin(a)),(69+28*cos(a+.342),724+28*sin(a+.342)),17,4,'#a58a71')
    for y in [324,471,510,669,788]:
        block(-123,188,y,y+7,-.06,.0181,asphalt())
    wing((-57,846),(-24,846),16,6,rose)
    wing((-11,838),(71,838),16,6,rose)
    finish('Dormitory district | beyond the junction')
def south():
    block(-455,615,-262,-240,-.1,.018,asphalt())
    for y in [-231,-271]:
        for x in range(-171,254,11):
            if abs(x-17)>10:tree(x,y,14+3*sin(.03*x),'plane')
    wing((-63,-214),(-19,-214),17,2,'#b2a08b')
    for j in range(5):
        wing((-109,-301-j*16),(-18,-307-j*16),12,2,'#877b6c')
    for x in [47,108,163]:
        wing((x,-397),(x+50,-397),33,5,'#c3b9a9')
    wing((52,-450),(52,-403),21,4,'#baa992')
    wing((-67,-515),(73,-515),21,4,'#aca190')
    finish('Other side of the main east-west avenue')
def court(x,y):
    block(x-9,x+9,y-18,y+18,-.08,.102,'#436868')
    block(x-5.5,x+5.5,y-12,y+12,.102,.116,'#475e81')
    for t in (-1,1):
        block(x-5.51,x+5.51,y+t*12-.04,y+t*12+.04,.115,.121,'#c6c6bc')
        block(x+t*5.5-.04,x+t*5.5+.04,y-12,y+12,.115,.12,'#c6c6bc')
    for u in [-6,6]:cyl((x+u,y,.09),(x+u,y,1.13),.067,'#515352',6)
    block(x-6,x+6,y-.022,y+.022,.87,1.03,'#acada8')
def east():
    r=random.Random(65931)
    block(231,612,-4,4,-.08,.021,asphalt())
    for x in [280,500]:
        for i in [-9,9]:
            for y in [60,96,132]:court(x+i,y)
        for i in [-19,19]:
            for j in range(22):
                y=41+j*5.2
                cyl((x+i,y,.03),(x+i,y,4.16),.057,'#343f38',6)
            for j in [.23,1.7,4.1]:
                cyl((x+i,41,j),(x+i,150.2,j),.057,'#343f38',6)
    for x in [249,256,305,320,468]:
        for y in range(15,151,10):
            tree(x+r.uniform(-1.,1.),y,r.uniform(10,16),'locust')
    glass1=glass('#5c737c',.11)
    block(349,445,52,139,-.31,16,'#b8b5aa')
    block(362,430,50.92,52.5,1.,13.83,glass1)
    block(353,440,47.,52,8.,9.16,'#adaca6')
    block(366,428,41,52,-.06,1.36,'#afa89b')
    for i in range(13):block(362+i*5.6,362.63+i*5.6,50.1,52.,1.,15.1,'#aaa397')
    for i in range(36):
        a=pi*i/36;b=pi*(i+1)/36
        def roof(t):return (397-49.6*cos(t),16+12.4*sin(t))
        (x,z),(u,v)=roof(a),roof(b)
        quad((x,47,z),(x,143,z),(u,143,v),(u,47,v),'#cbc6b9')
        quad((x,47,15),(u,47,15),(u,47,v),(x,47,z),glass1 if i%2 else '#a6a295')
        cyl((x,47,z),(x,143,z),.134,'#797671',6)
        cyl((x,47,z),(u,47,v),.29,'#e0dbcd',6)
    block(335,458,6,57,-.088,.075,'#a9a292')
    # Intermittent lawn with trees at the edges and in groups visible in the winter orthophoto.
    for x,y,k in [(263,-36,13),(315,-70,7),(308,-19,15),(369,-15,10),(356,-73,9),(413,-40,16),(419,-81,14)]:
        for j in range(k):
            tree(x+r.uniform(-21,21),y+r.uniform(-16,9),r.uniform(7,15),r.choice(['plane','pine','locust','green']))
    for y in [-112,-6]:
        for x in range(249,435,11):tree(x,y,r.uniform(12,17),'locust')
    wall='#b39579'
    wing((455,-94),(455,-19),17,4,wall)
    wing((455,-14),(518,-14),15,4,wall)
    wing((520,-40),(520,-83),17,4,wall)
    wing((455,-85),(520,-85),17,4,wall)
    wing((457,-136),(522,-136),20,4,'#aa8b74')
    block(240,575,-121,-114,-.06,.004,asphalt())
    wing((557,-8),(618,-8),15,3,'#987563')
    # Along the eastern approach to the sports ground, the tree line is
    # broken by courts and gates. Keep the open sky between the buildings.
    block(612.,797.,-4.,4.,-.08,.021,asphalt())
    for j in range(37):
        x=245.4+j*9.52
        if j in (2,8,11,12,17,24,26,30,34):continue
        tree(x,7.28+r.uniform(-.8,1.),r.uniform(9.8,15.7),r.choice(['plane','poplar']))
    for a,b,ht in [((666,82),(670,180),5),((757,115),(759,194),7),
                  ((790,-51),(790,21),4),((761,36),(763,114),5),((682,-61),(738,-58),5)]:
        wing(a,b,17,ht,r.choice(['#b2aaa3','#a8927e','#bbb9b1']))
    finish('East of Xinmin Road | courts, gym and engineering physics')
def build():
    north();south();east()
