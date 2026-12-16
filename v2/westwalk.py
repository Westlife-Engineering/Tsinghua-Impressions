"""Teaching walk only. Middle distance behind the Fourth and Fifth.

The winter Esri roof plan and the campus map in research/library.md give
the extent of the courts. Cross-check with research/heritage.md and the
2014 coordinate list. Roof heights follow the historic scene where shared.
Photos: Wikimedia Commons, File:清華第四教學樓(真維斯樓).jpg and
File:View_of_No.4_Teaching_Building_of_Tsinghua_University_2.JPG.
Cross check the westward view from the Third at vr.tsinghua.edu.cn/jsdl1/1162.jhtml
and the southbound ride BV1bt411S7xX at 02:00–02:22 (omit the temporary fence).
Façade openings, tree positions and river banks are approximate. There is
no survey of the interiors or of the gates on these service roads.
"""
from studio import *
from distance import wing
from heritage_blocks import hips
from heritage_site import bank as gate_bank, mound
from surfaces import ground
from qingju import parked


def pitched(x,y,w,d,h,floors,rise,wall,roof='#746e64'):
    """Low-detail shell for the pitched roofs seen from over 100 m away."""
    box((x,y,h*.5-.055),(w,d,h+.11),wall)
    box((x,y,.55),(w+.17,d+.17,1.19),'#918675')
    pane=glass('#41484a',.18)
    for side in (-1,1):
        for along,width,depth in ((True,w,d),(False,d,w)):
            count=round(width/3.27)
            for j in range(count):
                u=((j+.5)/count-.5)*width
                v=side*(depth*.5+.025)
                for k in range(floors):
                    z=(k+.525)*h/floors
                    span=min(1.57,width/count*.51)
                    box((x+u,y+v,z) if along else (x+v,y+u,z),
                        (span,.08,h*.51/floors) if along else (.08,span,h*.51/floors),pane)
    hips(x,y,w,d,h,rise,roof)


def older_courts():
    # Campus north in the gate scene is about 1.7 degrees west of the
    # teaching grid. Rotate this group around the old gate as a unit.
    red='#9e6852'
    grey='#817972'
    # First, Old Hydraulic Engineering, Civil and the L of Mechanical
    # Engineering. Keep the yards and the lane between the two lower roofs.
    pitched(-22.46,51.94,14.68,61.88,12.71,3,3.53,'#c5b59e')
    pitched(-22.85,144.95,14.9,41.98,10.62,2,3.18,'#9c6047')
    pitched(-35.22,132.04,10.39,16.01,10.6,2,3.17,'#9c6047')
    pitched(117.27,75.94,50.6,21.09,11.3,2,3.73,'#aa957f')
    pitched(74.64,70.78,21.7,20.81,14.16,3,3.19,'#937e69')
    pitched(73.61,47.23,63.48,15.87,9.69,2,3.14,'#9f704e')
    pitched(105,47.23,22.5,24.2,9.67,2,3.26,'#9f704e')
    pitched(82.41,13.84,82.13,19.42,11.48,3,4.19,red)
    pitched(129.25,29.1,17.7,44.7,11.45,3,3.52,red)
    # A U enclosing the Xuetang court. The long axis of Tongfangbu
    # lies parallel to the southern return, beyond the court.
    tile='#954731'
    pitched(65.69,153.07,11.77,30.56,11.4,2,2.16,grey,tile)
    pitched(116.82,134.34,94.64,11.37,11.45,2,2.2,grey,tile)
    pitched(159.1,153.2,11.85,32.1,11.41,2,2.21,grey,tile)
    for x in (65.7,159.1):
        pitched(x,134.41,11.9,11.78,11.68,2,3.01,grey,tile)
    pitched(87.81,176.36,29.17,10.19,5.22,1,2.56,grey,tile)
    pitched(120.72,177.07,34.82,15.3,11.08,2,3.62,grey,tile)
    # Wenxi and the three sides of the newer Hydraulic Engineering court.
    pitched(158.1,205.8,17.4,55.3,13.4,3,3.85,red)
    pitched(74.68,273.57,20.42,57.18,13.92,3,4.73,red)
    pitched(117.89,292.99,66.3,18.51,13.91,3,4.74,red)
    pitched(160.01,274.57,19.66,56.43,13.95,3,4.7,red)
    # Main east walk, south turn by the Xuetang, and the open approach
    # to the old gate. Do not close the gap across the lawn.
    road=asphalt()
    block(50,59.5,115,316,-.09,.023,road)
    block(-119,175,112,122,-.09,.026,road)
    block(-5.5,5.5,-9,115,-.09,.024,road)
    block(55,178,310,319,-.09,.021,road)
    gate_bank()
    # The raised ground opposite the First is the last open break between
    # the two teaching buildings. Carry the same profile as the gate scene.
    az=radians(1.7)
    for x,y,h,kind in [(17,38,12,'pine'),(36,65,16,'green'),(23,79,15,'pine'),
                       (11,88,13,'locust'),(29,92,12,'locust'),(42,98,11,'green'),
                       (-11,77,12,'locust'),(-19,93,13,'pine'),(-33,87,16,'locust'),
                       (-38,103,11,'pine'),(-47,104,14,'green'),(-53,92,15,'locust')]:
        tree(-297+x*cos(az)-y*sin(az),-239+x*sin(az)+y*cos(az),h,kind,mound(x,y) if x>0 else 0)
    me=finish('West walk | old courts across the stream',link=False)
    place(me,(-297,-239,0),az)


def stream():
    # The short sine-wave river in neighbours ends inside Wennan. Bend
    # just this copy of the water surface out to the west of the building.
    # The cross street from the south stops on the east bank on the map.
    water=glass('#4e5442')
    path=[(-239,-109.5),(-184,-114),(-149,-110),(-135,-104),
          (-121,-89),(-110,-77),(-95,-70),(-81,-65.5),
          (-55,-65.1),(-43,-66),(-27,-72),(-8,-94),
          (7,-108),(40,-109),(66,-107.5),(77,-114),(94,-106),(142.4,-88)]
    def centre(y):
        for (a,x),(b,u) in zip(path,path[1:]):
            if y<=b:return x+(u-x)*(y-a)/(b-a)
        return path[-1][1]
    def bank(y,side):
        return centre(y)+side*(3.19 if -95<=y<=-43 else 4.31)
    def edging(a,b):
        # Interrupt the low stone lip where the two crossings meet the bank.
        for lo,hi in [(-239,-82.24),(-77.64,-68.36),(-59.68,55),(76,142)]:
            c,d=max(a,lo),min(b,hi)
            if d<=c:continue
            for side in (-1,1):
                x=bank(a,side)
                k=(bank(b,side)-x)/(b-a)
                p,q=(x+k*(c-a),c),(x+k*(d-a),d)
                lintel(p,q,-.05,.21,.31,'#827b6c')
                lintel(p,q,.21,.26,.37,'#a09684')
    # In the original batch each water quad owns its four vertices.
    west=next(m for m in bpy.data.meshes if m.name.startswith('West | sediment laboratory'))
    for poly in west.polygons:
        if west.materials[poly.material_index]!=water:continue
        for i,s in zip(poly.vertices,(-1,1,1,-1)):
            v=west.vertices[i].co
            v.x=bank(v.y,s)
        edging(west.vertices[poly.vertices[0]].co.y,v.y)
    # The lane necks down between the two wings of the Fifth.
    for vertex in west.vertices:
        x,y,z=vertex.co
        if abs(y+68.41)<.001 and (abs(x+132.45)<.001 or abs(x+3.21)<.001):
            vertex.co.y=-62.69
    west.update()
    slab([(-84,-62.69),(-75,-68.41),(-3.21,-68.41),(-3.21,-62.69)],-.06,.027,asphalt())
    for (a,x),(b,u) in zip(path,path[1:]):
        if b<=-149:
            edging(a,b)
            quad((x-4.31,a,.015),(x+4.31,a,.015),(u+4.31,b,.015),(u-4.31,b,.015),water)
    # Keep the existing trees with their bank, clear of the Fifth, the
    # east-west footbridge and the crossing on the laboratory side.
    from studio import _plants
    for i,(x,y,z,h,kind,w) in enumerate(_plants):
        if kind!='willow' or not -82<x<-56 or not -149<=y<=142.4:continue
        y={-102:-114,-83:-93,-64:-70,-46:-48,67:57}.get(round(y),y)
        side=1 if -94<y<-43 else -1
        _plants[i]=(bank(y,side)+side*1.67,y,z,h,kind,w)
    # Trim the old overlong west end of the slab, which otherwise makes
    # a second bridge under the east end of Old Hydraulic Engineering.
    roads=bpy.data.meshes['Concrete panels and shoulders']
    for vertex in roads.vertices:
        x,y,z=vertex.co
        if abs(x+170)<.001 and y in (-172,-163):
            vertex.co.x=-97
    roads.update()
    # The north footway and the bridge between the Fourth and the Fifth.
    for y,half,z in [(-64.02,4.34,.052),(-79.94,2.3,.423)]:
        block(-71.4,-59.6,y-half,y+half,-.03,z,ground('road'))
        for s in (-1,1):
            a=y+s*(half-.075)
            for k in range(7):
                x=-71.2+k*1.92
                cyl((x,a,z),(x,a,z+.85),.044,'#726f68',8)
            for dz in (.41,.85):
                cyl((-71.2,a,z+dz),(-59.68,a,z+dz),.045,'#726f68',8)
    finish('West walk | river bend and bridges')


def approaches():
    # Bank road west of the Fifth meets the two returns of the old
    # quadrangle. Keep the shaded open ground south of the Xuetang.
    road=asphalt()
    slab([(-132,-244),(-123,-244),(-122,77),(-130,77)],-.06,.029,road)
    block(-125,-115,45,54,-.06,.031,road)
    # Plan offsets of the service buildings. The Fifth is already modelled
    # in neighbours.py down to the short bridge from the Fourth.
    wing((-113,-99),(-113,-65),14.5,2,'#b5a68f',height=3.53)
    wing((-118,-98),(-101,-98),13.3,2,'#b5a68f',height=3.51)
    wing((-99,-25),(-89,-25),19.7,2,'#a9957f')
    wing((-96,14),(-96,59),12.2,3,'#af9b80')
    wing((-88,17),(-88,48),13,3,'#ab9987')
    wing((-169,132),(-169,172),21,4,'#ada395')
    wing((-75,-194),(-75,-226),13,2,'#ae9d89')
    wing((-78,-195),(-20,-195),12,2,'#af997e')
    # Open the Fourth's southern service lane to the river-side return.
    block(-69,-59.95,-111.2,-103.46,-.033,.122,road)
    slab([(-69,-104),(-79,-119),(-88,-137),(-88,-164),(-82,-164),
          (-82,-139),(-74,-122),(-63,-106)],-.035,.072,road)
    # The bike groups and low planting are visible in the two street
    # photographs of the Fourth and in the westward panorama of the Third.
    block(-11.51,-4,-102.2,-81.95,-.024,.126,ground('aggregate'))
    block(-22,-4,-114.3,-111.2,-.024,.118,ground('aggregate'))
    rng=random.Random(471)
    for first,n in [(-97.4,6),(-88.16,8)]:
        for j in range(n):
            x=-8.95+rng.uniform(-.45,.37)
            y=first+.69*j+rng.uniform(-.07,.07)
            parked(x,y,rng.uniform(-.37,.3),.126,rng.random()<.48,rng.uniform(-.139,-.06))
    for j in range(3):
        bush(-10.42,-92.84+j*1.34,1.65,1.21+.09*j,.125)
    for j in range(18):
        if j in (5,6,7,12,13):continue
        parked(-20.88+.87*j,-112.3+rng.uniform(-.24,.26),1.51+rng.uniform(-.31,.35),
               .118,rng.random()<.51,rng.uniform(-.127,-.077))
    # The kerb steps down to the pavement along the poplar strip.
    from avenue import axis,HALF
    a,b=-114.3,-81.98
    slab([(-4,a),(axis(a)-9.3,a),(axis(b)-9.3,b),(-4,b)],-.026,.073,ground('aggregate'))
    block(-4.08,-3.94,a,b,-.026,.128,'#a8a49c')
    a,b=-68.41,-59.62
    slab([(-3.21,a),(axis(a)-HALF,a),(axis(b)-HALF,b),(-3.21,b)],-.06,.027,road)
    # A narrow paved edge beside the access, with gaps at each end.
    for y in (-69.61,-58.48):
        block(-56,-15,y-1.12,y+1.12,-.039,.107,ground('aggregate'))
        for side in (-1,1):block(-56,-15,y+side*1.09-.06,y+side*1.09+.06,.1,.131,'#979183')
    finish('West walk | service courts and bike parking')


def build():
    older_courts()
    stream()
    approaches()
    # Small groups on the bends and at the garden corners visible in
    # the orthophoto. Leave the banks, road axes and yards open.
    for x,y,h,kind in [
        (-81.5,-120,12,'locust'),(-93,-131,9,'green'),(-97,-138,15,'plane'),
        (-110,-113,16,'plane'),(-114,-118,11,'pine'),(-118,-127,14,'locust'),
        (-136,-112,13,'plane'),(-152,-117,11,'green'),(-165,-110,16,'locust'),
        (-142,-142,12,'locust'),(-155,-133,15,'plane'),(-169,-138,13,'pine'),
        (-200,-145,11,'green'),(-212,-136,15,'plane'),(-236,-131,13,'plane'),
        (-149,-169,16,'locust'),(-140,-178,10,'green'),(-146,-194,13,'plane'),
        (-104,-161,10,'green'),(-106,-173,14,'plane'),(-105,-197,14,'willow'),
        (-104,-213,14,'plane'),(-149,-208,15,'pine'),(-139,-219,12,'locust'),
        (-112,-39,11,'locust'),(-118,-53,13,'pine'),(-113,-30,9,'green'),
        (-81,-34,12,'green'),(-80,-14,14,'locust')]:
        tree(x,y,h,kind)
