"""Other sides of the streets in the eastern teaching district, in the same coordinate system."""
from studio import *
from surfaces import ground,sett,granite,glazing
from qingju import parked
from reading import curtain

# Plane-relative helpers. Pairs of points run left to right as seen from the street.
def oriented(a,b,za,zb,depth,m,offset=0):
    ux=b[0]-a[0];uy=b[1]-a[1];length=hypot(ux,uy)
    x=(a[0]+b[0])/2+offset*uy/length
    y=(a[1]+b[1])/2-offset*ux/length
    box((x,y,(za+zb)*.5),(length,depth,zb-za),m,atan2(uy,ux))
def elevation(a,b,z0,h,n,m,post=None,trim=.39,light='#445061',floor=3.72,ac=False,pane=3):
    post=post or m
    L=Vector((*a,0));T=(Vector((*b,0))-L)/n
    rot=atan2(T.y,T.x)
    normal=Vector((sin(rot),-cos(rot),0))
    g=glass(light,.052)
    frame=mat('#353839',.39,.52);sill=granite('#9d9890')
    d=T.length
    def put(u,v,shift,q,t,dep,matl):
        p=L+T*((u+v)/2)+normal*shift
        box((p.x,p.y,(q+t)/2),((v-u)*d,dep,t-q),matl,rot)
    for f in range(h):
        z=z0+floor*f
        put(0,n,0,z,z+1.03,.41,m)
        put(0,n,0,z+floor-.46,z+floor,.41,m)
        # Suspended bands with a recessed sill and individual openable panes.
        put(0,n,.03,z+1.015,z+floor-.45,.122,g)
        for j in range(pane*n):
            u=j/pane
            put(u-.029/d,u+.029/d,.108,z+1.02,z+floor-.45,.092,frame)
        for level in (1.04,floor-1.073,floor-.47):
            put(0,n,.124,z+level-.03,z+level+.03,.072,frame)
        put(0,n,.211,z+.946,z+1.029,.291,sill)
        for j in range(n+1):
            put(max(0,j-trim/d*.5),min(n,j+trim/d*.5),.074,z,z+floor,.347,post)
            if j<n and ac and (f*7+j)%4 in [0,2]:
                x=j+.251
                put(x-.49/d,x+.49/d,.559,z+.612,z+1.266,.59,'#99988e')
                p=L+T*x+normal*.865+Vector((0,0,z+.934))
                cyl(p,p+normal*.026,.249,'#454647',12)
                for k in range(6):
                    put(x-.239/d,x+.239/d,.893,z+.718+k*.084,z+.739+k*.084,.015,'#c2bfb3')
    put(0,n,0,z0+floor*h,z0+floor*h+.34,.506,m)
    put(0,n,0,z0+floor*h+.33,z0+floor*h+.447,.699,'#616361')

def slab_roof(a,b,c,d,h):
    block(a-.16,b+.16,c-.16,d+.16,h-.27,h,granite('#888883'))
    for x in [a,b]:block(x-.192,x+.192,c,d,h,h+.34,'#a19c95')
    for y in [c,d]:block(a,b,y-.192,y+.192,h,h+.34,'#a19c95')

def apartment(x0,x1,y0,y1,floor,n,col,step=3.43,pane=3):
    m=stone(col)
    h=step*floor
    block(x0+.5,x1-.5,y0+.5,y1-.5,.01,h,'#3c3430')
    for a,b,num in [((x0,y0),(x1,y0),n),((x1,y1),(x0,y1),n),((x1,y0),(x1,y1),max(2,round((y1-y0)*.194))),((x0,y1),(x0,y0),max(2,round((y1-y0)*.194)))]:
        elevation(a,b,.06,floor,num,m,trim=1.32,light='#53616a',floor=step,pane=pane)
    slab_roof(x0,x1,y0,y1,h+.126)
    block(x0+1,x0+6.44,y0+2,y0+9,h,h+1.98,m)
    block(x0,x1,y0,y1,-.09,.41,'#817972')

def fourth():
    m=sett('#b9aa95',1.46,.89,.5,'xy',.004,.06)
    post=brick('#a67967')
    stone1=granite('#afaaa1')
    frame=mat('#373439',.29,.52)
    # Deep flat canopy across an angled corner, tall brick returns and five floors on the street.
    a=-25.21;b=-11.53;s=-101.68;n=-82.26
    elevation((b,-96.46),(b,n),.092,4,3,m,trim=.61,ac=True,pane=4,floor=3.96)
    elevation((b,-96.46),(b,n),15.94,1,8,m,trim=.52,pane=1,floor=3.56)
    elevation((a,n),(a,s),.12,5,5,m,trim=.69,floor=3.88)
    elevation((b,n),(a,n),.10,5,3,m,trim=.81,floor=3.88,ac=True)
    elevation((a,s),(-15.59,s),3.88,3,2,m,trim=.419,floor=3.96,pane=5)
    elevation((a,s),(-15.59,s),15.76,1,5,m,trim=.57,pane=1,floor=3.69)
    block(a+.44,b-.43,s+5.36,n-.36,.065,19.46,m)
    block(-16.16,b,s,-96.45,3.89,19.44,m)
    block(a,-16.13,s+.74,-96.33,3.95,19.43,'#63544c')
    block(-16.16,b,-96.55,-96.18,.03,4.17,m)
    for x in (b-.567,-16.31):
        block(x-.416,x+.416,s-.104,-96.38,.081,19.45,post)
    block(-16.8,-14.89,s-.28,s+.29,.063,15.89,post)
    block(-16.93,-14.86,s-.301,s+.88,15.81,19.46,m)
    for j,c in enumerate('第四教学楼'):
        label(c,(-15.905,s-.318,7.59-j*.58),.514,mat('#d7bd80',.37,.6),0,.049)
    block(a+1.04,-16.65,s+1.927,-96.232,.32,4.1,post)
    curtain((a+.19,s+.81),(-16.63,s+.81),.723,3.925,7,2)
    for j in range(4):
        margin=j*.366
        block(a-.25,b+.08,s-1.42+margin,s+1.93,.084,.249+j*.152,stone1)
    slab_roof(a,b,s,n,19.559)
    # West wing recedes from the intersection across the forecourt. Low link behind it.
    elevation((-60.43,-89.97),(-28.67,-89.97),.11,4,7,m,trim=.38,floor=3.89,pane=4,ac=True)
    elevation((-28.67,-89.97),(-28.67,-72.1),.11,4,5,m,post,.82,floor=3.89)
    elevation((-28.67,-72.1),(-60.43,-72.1),.11,4,7,m,trim=.980,floor=3.89,pane=4)
    block(-60.62,-29.21,-89.44,-72.64,.16,15.82,m)
    block(-30,-25.16,-89.31,-82.7,.126,11.98,post)
    slab_roof(-60.51,-28.67,-89.97,-72,15.82)
    block(-60,-4,-110.2,-72.34,-.03,.119,sett('#98958f',.46,.43,0,'z'))
    block(-60,-4,-111.2,-103.46,-.042,.123,ground('tarmac'))
    for i in range(7):
        x=-15.44-1.7*i
        cyl((x,-105.25,.12),(x,-105.25,.718),.192,'#9b352d',9,.11)
        for z in (.28,.53):
            cyl((x,-105.25,z),(x,-105.25,z+.091),.202-.13*(z-.121),'#d6cfb7',9,.187-.13*(z-.121))
    for x,y in ((-15.45,-78.11),(-31.6,-106.),(-39.44,-102.05),(-53.14,-99.19),(-12.45,-98.58)):
        if x>-13:continue
        tree(x,y,14.1,'locust',.118)
        block(x-1.46,x+1.46,y-1.42,y+1.42,.117,.164,ground('soil'))
    finish('Fourth | two wings and recessed entrance')

def west_laboratories():
    R=random.Random(3237)
    shell=sett('#aa9986',2.12,1.27,.5,'y',.004,.10)
    pane=glass('#434d4b',.137)
    wall=stone('#99988a')
    y0=-30.71;y1=57.69
    # Two levels of windows in the hydraulic model hall. Wall piers line up with the roof trusses.
    x=-18.62
    block(x-26.62,x-1.71,y0,y1,.07,10.82,wall)
    block(x-1.83,x-.116,y0,y1,.129,10.94,pane)
    for i in range(16):
        v=y0+(y1-y0)*i/15
        block(x-.33,x+.19,v-.324,v+.324,.042,10.98,shell)
        if i==15:break
        for j in range(1,5):
            q=v+5.895*j/5
            block(x-.181,x-.019,q-.039,q+.039,.726,10.21,'#474447')
        for z in (2.12,4.02,8.79):
            block(x-.161,x+.04,v,v+5.58,z,z+.085,'#575358')
    for a,b in ((.04,1.22),(4.12,7.39),(9.16,10.92)):
        block(x-.32,x,y0,y1,a,b,shell)
    for y in (-21.4,16.48,45.38):
        block(x-.13,x+.16,y-2.3,y+2.3,.24,4.04,'#514c4e')
        for k in range(4):
            block(x+.17,x+.192,y-2.15+k*1.11,y-1.14+k*1.11,.35,3.93,glass('#364044'))
        block(x,x+1.94,y-2.7,y+2.7,4.04,4.29,granite('#867b73'))
        block(x-.6,x+1.69,y-2.5,y+2.5,.06,.283,'#b2a79a')
    slab_roof(x-27.02,x+.106,y0-.13,y1+.13,10.904)
    for signum in (-1,1):
        u=x-13.51+signum*13.51
        quad((u,y0,11.02),(x-13.51,y0,12.22),(x-13.51,y1,12.22),(u,y1,11.02),granite('#7a7770'))
    for q in (y0,y1):
        face([(x-27,q,10.89),(x,q,10.89),(x-13.51,q,12.23)],shell)
    elevation((-60.5,-40.01),(-46.1,-40.01),.11,3,4,wall,pane=4)
    block(-60.51,-45.44,-39.74,56.41,0,11.36,wall)
    apartment(-48.69,-22.46,-54.01,-30.91,3,6,'#b5a790',3.65,4)
    apartment(-64.75,-44.42,55.48,67.55,2,4,'#beb2a6')
    # The group north of the laboratories has rust-red pitched roofs and a narrow side yard.
    for i,(lo,hi) in enumerate(((95.89,111.89),(122.2,130.62))):
        top=8.73 if not i else 6.87
        x0=-50.26 if not i else -59.68
        x1=-26.35
        elevation((x0,lo),(x1,lo),.136,2,8,wall,trim=.59,floor=top*.5)
        elevation((x1,lo),(x1,hi),.136,2,4,wall,trim=.68,floor=top*.5)
        block(x0,x1-.35,lo+.29,hi,0,top,wall)
        for y in (lo-.49,hi+.49):
            q=(lo+hi)*.5
            quad((x0-.316,y,top+.49),(x1+.316,y,top+.49),(x1+.316,q,top+2.42),(x0-.316,q,top+2.42),mat('#9c5344',.63,.07,.51))
        for x in (x0,x1):
            face([(x,lo,top),(x,hi,top),(x,q,top+2.43)],wall)
    block(-50.2,-22.18,93.07,138.41,-.01,.093,ground('aggregate'))
    block(-24.4,-7.52,80.9,90.,-.012,.06,ground('tarmac'))
    block(-50.2,-24.7,77.,95.88,.04,5.81,stone('#8a8578'))
    block(-50.31,-24.63,76.8,95.9,5.78,6.12,'#505660')
    for k in range(3):tree(-18.55-k*1.13,96.65+k*9.2,13.,'locust',.11)
    for j in range(18):
        y=-51.1+5.92*j
        block(-16.11,-12.53,y-1.41,y+1.41,.073,.142,ground('soil'))
        tree(-14.31,y,R.uniform(7.,12.3),'green',.14)
    for j in range(35):
        x=-22.12+R.uniform(.05,.42)
        y=-46.5+j*1.88
        if y<-31.7:bike(x,y,R.uniform(-.33,.41),.121)
        elif abs(y+21)>3.2:
            parked(-16.19+R.uniform(-.25,.1),y,.08+R.uniform(-.36,.31),.139,R.random()<.51,-.11)
    slab([(-20.63,y0),(-6.92,y0),(-10.96,y1),(-20.66,y1)],-.03,.136,sett('#9a9285',.28,.147,.5,'z',.0029,.11))
    block(-26,-9.09,-54.88,-30.63,-.03,.116,ground('aggregate'))
    # A transverse access and the teaching wing further west, beyond the watercourse.
    block(-132.45,-3.21,-68.41,-59.62,-.06,.027,asphalt())
    apartment(-103,-71,-59,-43,2,7,'#b4a68e')
    apartment(-104,-84,-111.03,-63.,2,4,'#c7b597')
    block(-84.98,-72.54,-85.6,-76.5,.03,9.53,brick('#905e4e'))
    cyl((-72.6,-81.06,.09),(-72.6,-81.06,8.82),3.57,glass('#3e464b'),24)
    for k,c in enumerate('第五教学楼'):label(c,(-71.87,-85.674,8.65-.57*k),.51,'#ccb374')
    block(-72.51,-70.4,-86.11,-83.98,.074,9.5,wall)
    block(-71.5,-39.46,-82.23,-77.65,-.031,.421,wall)
    for j in range(31):
        y=-149.+j*9.4
        x=-67.2+7.61*sin(y*.022)
        a=x+7.61*(sin((y+9.4)*.022)-sin(y*.022))
        quad((x-4.32,y,.015),(x+4.32,y,.015),(a+4.32,y+9.4,.015),(a-4.32,y+9.4,.015),glass('#4e5442'))
        if j%2:tree(x-5.72,y,13,'willow',0)
    finish('West | sediment laboratory and the crossing to the Fifth')

def dormitories():
    # Numbered tile-faced dormitory blocks beyond the east turn. Narrow north-south gap between pairs.
    R=random.Random(16131)
    for i in range(3):
        a=178.31+41.68*i
        for x0,x1,n in [(12.41,65.23,14),(73.5,148.17,19)]:
            apartment(x0,x1,a,a+16.84,5,n,'#bcb4a0',3.16,2)
            block(x0+.17,x1-.17,a-.29,a+.112,.132,1.04,brick('#845c46'))
            x=(x0+x1)/2
            block(x-3.38,x+3.38,a-1.37,a+.02,.08,3.28,brick('#906754'))
            block(x-1.67,x+1.67,a-1.46,a-1.29,.082,2.891,glass('#32383b'))
            block(x-2.51,x+2.51,a-3.08,a-1.34,2.82,3.05,granite('#a38972'))
            block(x-2.2,x+2.2,a-3.11,a-1.33,0,.199,'#958d81')
            for j in range(n):
                X=x0+(x1-x0)*(j+.5)/n
                if j%4==1 and abs(X-x)>4.1:tree(X,a-6.53,R.uniform(11,16.4),'locust',.11)
                if i>0 or abs(X-x)<4:continue
                for z in range(1,5):
                    if R.random()>.51:continue
                    block(X+.72,X+1.46,a-.64,a-.132,z*3.16+.52,z*3.16+1.08,'#b3b0a8')
                    cyl((X+1.09,a-.647,z*3.16+.794),(X+1.09,a-.675,z*3.16+.794),.219,'#696e6d',12)
            block(x0-2,x1+2,a-3.21,a-.12,-.04,.114,ground('road'))
        block(5.13,230.83,a-13.17,a-6.15,-.03,.052,asphalt())
    for j in range(30):
        x=12.73+3.461*j
        if j in [8,9,10,18,19,20]:continue
        bike(x,160.68,R.uniform(.9,1.5),.132)
    block(5.75,143.,155.1,163.63,-.022,.13,sett('#98968d',.43,.22,.5,'z',.0028,.108))
    for x in range(17,214,8):
        if x in (65,):continue
        block(x-1.216,x+1.216,155.56,157.94,.119,.148,ground('soil'))
        tree(x,156.69,R.uniform(12.,19.31),'plane',.144)
    apartment(-52.3,-29.74,164.3,196.6,3,4,'#b19d8c')
    apartment(-56.31,-28.,234.4,299.,5,6,'#c7b7a2')
    block(10,54,293,325,-.06,.055,ground('tarmac'))
    finish('Northeast | dormitories and transverse lanes')

def arts():
    # The stepped forecourt and auditorium give the southern end of the avenue a lower profile.
    tile=sett('#aa5536',1.11,.291,.5,'xy',.004,.082)
    side=sett('#944a35',1.11,.291,.5,'xy',.004,.086)
    stain=mat('#4b332a',.56,.41)
    pane=glass('#34404b',.072)
    deck=sett('#ab9685',1.04,.59,0,'z',.0031,.086)
    block(23.07,194.,-244,-112.32,-.03,.116,deck)
    block(74.4,176.,-151.8,-130.6,5.1,21.57,tile)
    for k in range(24):
        x=74.61+k*4.14
        block(x,x+1.53,-134.5,-130.66,.119,5.4,side)
        block(x+1.49,x+4.14,-131.58,-131.35,.119,5.26,pane)
        block(x+.77,x+1.78,-130.69,-130.45,10.44,18.95,pane)
        block(x+1.74,x+1.81,-130.46,-130.426,10.36,18.98,stain)
    block(75,172.5,-149.1,-135.6,.114,5.15,side)
    for i in range(5):
        x=94.13+i*15.84
        block(x-4.8,x+4.8,-146.3,-132.79,21.57,22.44,'#864536')
        block(x-4.44,x+4.44,-145.9,-133.16,22.44,22.56,pane)
    # Music hall, long side with folded terracotta fins, tall dark slit on the west.
    block(40.86,78.6,-164.22,-136.2,.111,22.67,tile)
    block(43.38,76.1,-164.6,-144.3,22.62,25.61,side)
    block(40.63,41.02,-160.31,-158.38,4.4,22.09,pane)
    block(39.96,40.89,-164.3,-160.3,3.31,23.74,side)
    block(39.97,79.15,-164.96,-160.9,4.23,23.76,tile)
    for i in range(13):
        x=46.13+2.449*i;y=-165.08
        face([(x,y,21.51),(x+1.96,y,21.51),(x+.34,y,17.63)],pane)
        face([(x,y,21.51),(x+.34,y,17.63),(x+.371,y,9.35)],stain)
        face([(x+.34,y,17.63),(x+1.96,y-.75,21.51),(x+.371,y,9.35)],side)
        beam((x+1.96,y,21.51),(x+1.96,y-.75,21.51),.081,.074,stain)
        if i%4!=2:block(x,x+2.01,-165.17,-164.96,4.31,8.29,pane)
    for j,c in enumerate('蒙民伟音乐厅'):
        label(c,(43.22,-165.02,19.07-.958*j),.82,mat('#e1bc79',.22,.65),0,.071)
    block(38.12,80.76,-171.67,-143.61,.127,4.31,tile)
    block(39.81,79.46,-171.78,-164.96,4.31,4.39,deck)
    for j in range(31):
        x=40.+j*1.27
        cyl((x,-171.62,4.39),(x,-171.62,5.55),.028,stain,7)
    cyl((40,-171.62,5.55),(78.12,-171.62,5.55),.045,stain,7)
    for y in (-137.7,-152.23):
        for j in range(11):
            block(45.24+j*2.49,45.51+j*2.49,y-2.54,y-.05,21.88,23.68,stain)
    block(45.06,74.81,-136.23,-136.14,3.76,4.19,'#74372b')
    for x in (42.2,46.7,72.,76.3):
        block(x,x+.693,-136.22,-136.11,4.21,19.13,pane)
    for i in range(26):
        block(45.62+i*.48,70.03,-221.62+i*.412,-171.65,.12,.26+.165*i,deck)
    block(68.,147.,-211.45,-151.8,.147,4.396,deck)
    for x,y in [(64.,-181.),(91.45,-206.71),(65.,-206.71),(91.45,-181.)]:
        block(x-.6,x+.6,y-.6,y+.6,3.9,10.91,tile)
        for p in (-.812,.812):
            for q in (-.812,.812):
                block(x+p-.04,x+p+.04,y+q-.04,y+q+.04,10.8,12.64,stain)
            block(x+p-.04,x+p+.04,y-.839,y+.839,12.56,12.65,stain)
            block(x-.839,x+.839,y+p-.04,y+p+.04,12.56,12.65,stain)
    # Arcs have a rhythmic pair of glazing bands. The oblique terracotta faces catch the afternoon sun.
    def point(a,z,r=30.6):return (132.57-r*cos(a),-185.92+r*sin(a),z)
    n=35
    for j in range(n):
        a=-1.59+3.18*j/n;b=a+3.18/n
        def rect(z,t,r,m):
            quad(point(a,z,r),point(b,z,r),point(b,t,r),point(a,t,r),m)
        rect(.12,24.38,29.93,pane)
        rect(.13,8.31,30.6,tile)
        rect(12.26,14.64,30.6,tile)
        rect(21.33,24.38,30.6,tile)
        e=a+.57*(b-a)
        for z,t in [(8.31,12.26),(14.64,21.33)]:
            l=point(a,(z+t)*.5);r=point(b,(z+t)*.5)
            top=point(e,t);bottom=point(e,z)
            for p,q in ((point(a,z),bottom),(point(a,t),top)):
                face([p,q,l],tile)
            for p,q in ((point(b,z),bottom),(point(b,t),top)):
                face([p,q,r],side)
            beam(point(e,z,30.01),point(e,t,30.01),.066,.063,stain)
    cyl((132.57,-185.92,24.29),(132.57,-185.92,24.52),30.68,stone('#887163'),80)
    block(132.61,187.,-226.66,-152.98,.122,24.44,side)
    curtain((100.97,-180.2),(100.97,-191.11),4.4,8.31,9,4)
    block(98,102,-191.13,-180.21,8.27,8.68,'#d0b089')
    for i in range(9):
        x=44.51+i*14.26
        tree(x,-119.68,11.68+1.76*(i%3),'locust',.11)
        block(x-1.63,x+1.63,-121.3,-118.07,.113,.164,ground('soil'))
    for i in range(12):
        tree(29.81,-125.4-i*8.97,10.4+i%2,'plane',.1)
    for i in range(7):
        tree(33.54+i*12.95,-128.19,7.6,'pine',.05)
    apartment(-73.51,-11.34,-155.77,-140.86,5,12,'#b2a392',3.57,3)
    apartment(-30.71,-11.06,-163.45,-155.88,5,5,'#ae947e',3.57,3)
    apartment(-92.11,-26.44,-180.82,-168.39,3,11,'#b89b84')
    for j in range(8):
        tree(-16.11-6.12*j,-114.-(j%3)*6.65,12.+j%4,'plane')
    finish('Southern profile | Tsinghua school history, music hall and theatre')

def civil():
    """West entrance facing the space between Wentu and MMW. The bridge leads east to Ho Sin Hang."""
    R=random.Random(6147)
    bronze=mat('#8f7545',.38,.62,.58)
    buff=sett('#b4a68f',1.73,.872,.5,'xy',.004,.063)
    steel=mat('#474846',.36,.64)
    brickwork=brick('#774735')
    concrete=sett('#b3b0a6',1.75,1.08,.5,'y',.004,.093)
    red=sett('#904932',1.85,.54,0,'vx',.004,.091)
    pane=glass('#526168',.052)
    pavement=sett('#aaa59b',.742,.395,.5,'z',.003,.093)
    # Hall dimensions and 4 storey lean-to from THAD. West wing receives sun through fixed vertical fins.
    block(152.78,188.78,65.5,135.5,.04,17.51,concrete)
    block(141.1,152.82,65.51,135.48,.08,14.72,brickwork)
    slab_roof(152.76,188.81,65.46,135.53,17.61)
    slab_roof(139.71,152.78,65.51,135.47,14.69)
    for x in range(153,190,3):
        block(x,x+.126,135.49,135.66,1.13,16.99,'#918e86')
    for j in range(4):
        x=154.06+9.33*j
        block(x,x+.717,135.4,135.62,4.39,13.56,pane)
    # West front, looking directly into its own court. Paired blades with backs and mullions.
    for lo,hi,n,height in ((65.51,135.47,49,14.71),(49.31,65.51,12,18.12)):
        block(140.48,141.1,lo,hi,.138,height,brickwork)
        block(140.21,140.51,lo,hi,3.58,height-.397,pane)
        for i in range(n+1):
            y=lo+(hi-lo)*i/n
            if 51.34<y<64.28:
                z0=7.42
            else:z0=3.44
            block(139.11,140.34,y-.061,y+.061,z0,height,steel)
            block(139.126,139.189,y-.082,y+.082,z0,height,bronze)
            for f in range(2,5 if height<15 else 6):
                if f*3.5-3.45<z0:continue
                y1=y+(hi-lo)/n*.887
                if i==n:continue
                z=f*3.5-3.34
                block(139.142,139.204,y+.069,y1,z+.112,z+3.142,glazing('#82774a',.114,.49,.092,.011))
                block(139.13,139.31,y,y1,z,z+.148,steel)
                block(139.18,139.35,y,y1,z+3.11,z+3.22,steel)
        for f in range(2 if height<15 else 3):
            z=6.84+f*3.5
            block(139.98,140.39,lo,hi,z,z+.32,steel)
    # Five floors over the south office. The right-hand return is inset for the second entrance.
    block(141.04,187.09,21.23,65.51,.157,17.97,brickwork)
    block(138.14,189.44,19.51,65.51,17.89,18.32,buff)
    for j in range(5):
        z=.71+j*3.50
        block(139.16,187.68,20.63,21.32,z,z+3.48,pane)
        block(139.,139.36,21.2,49.56,z,z+3.48,pane)
        block(188.19,188.35,21.2,65.41,z,z+3.48,pane)
        block(137.93,189.61,19.31,49.61,z+3.03,z+3.54,buff)
        block(186.82,189.61,49.61,65.49,z+3.03,z+3.54,buff)
        for i in range(28):
            x=138.61+1.84*i
            if x>177 and j<2:continue
            block(x,x+.132,19.43,20.89,z,z+3.06,red)
            block(x+.12,x+.182,20.82,20.91,z,z+3.06,steel)
        for i in range(24):
            y=21.15+1.85*i
            if y<48.39:block(138.06,139.28,y,y+.123,z,z+3.07,buff)
            block(188.13,189.51,y,y+.123,z,z+3.07,red)
    for j in range(6):
        block(137.78,190.05,15.68+j*.451,21.43,.114,.26+j*.138,granite('#a99c85'))
    # Two-storey glazed portal on the west side. Opening faces the rotunda and the northern face of MMW.
    block(137.55,140.56,51.06,53.14,.08,7.55,concrete)
    block(137.55,140.56,64.02,66.08,.08,7.55,concrete)
    block(137.55,140.56,53.03,64.12,6.24,7.55,concrete)
    block(137.17,140.41,53.11,64.08,5.87,6.26,steel)
    curtain((140.09,64.1),(140.09,53.01),.17,5.93,10,5)
    for j,c in enumerate('新土木馆'):
        label(c,(137.48,65.11,5.33-j*.906),.853,mat('#834330',.38,.52),-pi/2,.095)
    # Outdoor bridge across to Ho Sin Hang.
    block(189.28,200.63,29.64,33.9,4.81,5.19,steel)
    block(189.28,200.63,29.62,33.92,8.25,8.47,steel)
    block(189.28,200.63,29.67,33.84,5.12,8.26,pane)
    for i in range(10):
        x=189.34+1.21*i
        block(x,x+.071,29.62,33.89,5.12,8.26,steel)
    beam((138.02,34.21,14.52),(138.02,46.83,4.32),.249,.329,steel)
    beam((138.02,38.24,4.36),(138.02,46.83,12.33),.25,.29,steel)
    apartment(200.,227.68,29.57,40.74,4,5,'#b9ad95')
    apartment(196.54,225.26,69.23,116.97,4,5,'#b8af9d')
    apartment(210.71,220.36,40.84,69.13,4,2,'#bbad96')
    for p,q in ((119.46,143.),(19.32,71.13)):
        block(189.42,231.,p,q,-.03,.101,pavement)
    block(129.31,152.29,5.08,143.94,-.03,.141,pavement)
    block(137.15,230.88,5.08,24.21,-.032,.139,pavement)
    block(107.5,129.51,49.89,69.31,.131,.146,pavement)
    block(117.03,117.88,52.38,64.72,.146,1.825,granite('#b8a286'))
    block(117.89,117.92,53.44,63.65,1.16,1.624,granite('#b5b7b9'))
    sign('土 木 工 程 系    建 设 管 理 系',(117.95,58.61,1.41),.831,mat('#53423a',.46,.5),pi/2,.028)
    for x,y,dx,dy in [(124.71,66.82,4,2.61),(125.23,50.87,3,1.62),(109.32,54.,4.,3.),(132.46,117.,3.,19.5),(210.2,10.71,17.,3.81)]:
        block(x-dx,x+dx,y-dy,y+dy,.116,.25,granite('#9a9187'))
        block(x-dx+.16,x+dx-.16,y-dy+.16,y+dy-.16,.251,.28,grass())
    for j in range(6):
        for v in (1,-1):
            y=58.21+v*R.uniform(6.6,8.81)
            tree(104.11+5.34*j,y,R.uniform(7,12),'sapling',.155+max(0.,y-64.92)*.378)
    for i in range(6):tree(132.36,101.+6.23*i,9.76,'sapling',.26)
    for i in range(7):
        x=154.+9.22*i
        tree(x,10.81,10.4+i%3,'locust',.146)
        block(x-1.,x+1.,9.81,11.81,.14,.171,ground('soil'))
    finish('Civil | western entrance, research hall, brise-soleil and the bridge')
