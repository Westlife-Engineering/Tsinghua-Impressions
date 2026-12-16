"""Branching and leaf phyllotaxis. Dimensions in metres for one plant before instancing."""
from studio import *
from blades import timber,leaf_mesh,palette,DATA
import numpy as np

UP=Vector((0,0,1))
NORTH=Vector((0,1,0))
EAST=Vector((1,0,0))
ZERO=Vector((0,0,0))

def horiz(angle):return Vector((cos(angle),sin(angle),0))
def rand3(r,a):return Vector((r(-a,a),r(-a,a),r(-a,a)))
def tangent(v):return UP if abs(v.z)<.84 else EAST

class Wood:
    def __init__(self,r):
        self.r=r
        self.verts=[]
        self.faces=[]
        self.coords=[]
        self.mat=[]
    def stem(self,points,radii,n,mat=0,rough=0):
        """Parallel-transport rings and metric bark UVs along a taper."""
        start=len(self.verts)
        dist=self.r(0.,.42)
        rots=ring(n)
        ripple=[self.r(-rough,rough) for k in range(n)]
        offset=self.r(.07,.92)
        for i,(point,radius) in enumerate(zip(points,radii)):
            direction=(points[min(i+1,len(points)-1)]-points[max(0,i-1)]).normalized()
            if not i:u=tangent(direction).cross(direction).normalized()
            else:u=(u-direction*direction.dot(u)).normalized()
            v=direction.cross(u).normalized()
            self.verts.extend([tuple(point+radius*(1+ripple[k]+self.r(-rough,rough)*.34)*(co*u+si*v)) for k,(co,si) in enumerate(rots)])
            if not i:continue
            L=(point-points[i-1]).length
            prev=start+(i-1)*n
            sx=max(.18,tau*radii[0])/n
            for k in range(n):
                a=prev+k;b=prev+(k+1)%n
                self.faces.append((a,b,b+n,a+n))
                x=k*sx+offset
                self.coords.extend(((x,dist),(x+sx,dist),(x+sx,dist+L),(x,dist+L)))
            self.mat.extend([mat]*n)
            dist+=L
        if radii[-1]>.014:
            # Close the exposed end with a dark annual ring and a smaller, dry cut surface.
            last=start+(len(points)-1)*n
            for co,si in rots:
                self.verts.append(tuple(points[-1]+direction*.0018+radii[-1]*.781*(u*co+v*si)))
            for k in range(n):
                a=last+k;b=last+(k+1)%n
                self.faces.append((a,b,b+n,a+n))
                self.coords.extend([(offset,.21),(offset+.04,.216),(offset+.04,.23),(offset,.23)])
            self.faces.append(tuple(range(last+n,last+2*n)))
            self.mat.extend([1]*n+[2])
            self.coords.extend(rots)
    def build(self,kind,name):
        if not self.faces:return
        mesh=bpy.data.meshes.new(name+' | bark')
        mesh.from_pydata(self.verts,[],self.faces,shade_flat=False)
        slug={'green':'cherry','poplar':'lichen','plane':'lichen','locust':'acacia',
              'pine':'pine','crooked':'pine','cypress':'pine'}.get(kind,'grey')
        mesh.materials.append(timber(slug,kind=='poplar'))
        mesh.materials.append(mat('#514234',.879,.01,.64))
        mesh.materials.append(mat('#a08668',.833,0,.95))
        mesh.polygons.foreach_set('material_index',self.mat)
        layer=mesh.uv_layers.new(name='Surface')
        layer.data.foreach_set('uv',np.asarray(self.coords,dtype='f').ravel())
        mesh.update()
        return mesh

# height, radius at breast height, branching height, nominal crown half-width,
# branch count, blade length, fullness after leaf drop
forms={
    'poplar':(21.,.319,.285,.223,29,.135,.93),
    'plane':(16.,.305,.237,.361,19,.217,.88),
    'locust':(15.,.349,.323,.384,17,.153,.88),
    'gold':(13.,.226,.212,.239,31,.132,1.01),
    'sparse':(12.,.196,.235,.211,27,.131,.48),
    'ginkgo':(14.,.23,.226,.257,28,.139,1.16),
    'amber':(13.,.225,.217,.312,19,.189,.88),
    'green':(8.,.139,.296,.329,15,.129,.95),
    'maple':(9.,.172,.204,.352,19,.174,.94),
    'sapling':(7.8,.064,.357,.218,14,.106,.59),
    'willow':(12.6,.261,.262,.415,18,.178,1.),
    'pagoda':(3.8,.095,.593,.498,16,.107,1.14),
    'pine':(11.6,.249,.213,.308,27,.395,.935),
    'crooked':(7.8,.209,.236,.347,21,.354,.95),
    'cypress':(15.6,.251,.097,.139,37,.385,1.14),
}

class Individual:
    def __init__(self,kind,variant,lod):
        self.kind=kind;self.variant=variant;self.lod=lod
        self.rng=random.Random(71700+sum(ord(x)*k*341 for k,x in enumerate(kind,1))+431*variant)
        self.r=self.rng.uniform
        self.conifer=kind in ('cypress','pine','crooked')
        self.fan=kind in ('gold','sparse','ginkgo')
        self.umbrella=kind in ('pagoda','willow')
        self.h,self.radius,self.start,self.width,self.count,self.blade,self.full=forms[kind]
        self.full*=self.r(.74,1.11)
        self.radius*=self.r(.796,1.129)
        self.width*=self.r(.89,1.12)
        self.start*=self.r(.89,1.12)
        self.updraft=horiz(self.r(0,tau))
        self.phase=self.r(0,tau)
        self.tilt=self.updraft*self.h*self.r(.016,.083)
        if kind=='crooked':self.tilt=Vector((-.99,-.897,0))
        if kind=='sparse':self.tilt=Vector((.726,.48,0))
        if self.kind in ('poplar','cypress'):self.tilt*=.554
        if self.kind=='poplar':
            self.full*=(1.09,.869,.724,1.14,.87)[variant%5]
            self.start*=(.857,1.021,.964,.865,1.09)[variant%5]
        if self.kind=='sparse':self.full*=.73
        # Keep tall forks stable when the retessellation of the bark changes with distance.
        self.detail=random.Random(20913+variant*561)
        self.main=Wood(self.detail.uniform)
        self.root_angle=self.r(0,tau)
        self.masts=[]
    def centre(self,t):
        curve=self.radius*(.53 if self.kind!='poplar' else .29)
        wiggle=horiz(self.root_angle+t*9)*curve*sin(pi*.83*t)+horiz(self.root_angle-7*t)*curve*.48*sin(pi*3.12*t)
        return UP*(self.h*t)+self.tilt*(t+sin(t*pi)*.261)+wiggle
    def bole(self):
        r=self.radius;R=self.detail.uniform;h=self.h;kind=self.kind
        tall=kind in ('poplar','cypress','pine','crooked','sapling') or self.fan
        end=.937 if tall else .782 if not self.umbrella else .714
        stops=[-.042,0,.011,.027,.059,.086]
        stops.extend(.086+(end-.086)*(i+1)/21 for i in range(21))
        centres=[self.centre(t) for t in stops]
        sizes=[r*v for v in [1.69,1.35,1.197,1.077,1.036,1.]]
        for t in stops[6:]:
            sizes.append(r*(max(.016,1-(t/end)**(1.54 if tall else 1.22))**.797)*R(.923,1.063))
        self.main.stem(centres,sizes,(8,13,20)[self.lod],0,.116)
        for k in range(7 if self.lod else 3):
            a=tau*k/7+R(-.23,.23)
            d=horiz(a);e=horiz(a+R(-.47,.47));u=R(.78,1.42)
            self.main.stem([d*(.47*r)+UP*r*R(1.25,2.76),d*r*.94+UP*r*.60,d*r*1.57+UP*.05,e*r*2.61*u-UP*r*.29,e*r*3.98*u-UP*r*.41],
                           [r*.421,r*.472,r*.347,r*.198,.023],(4,6,9)[self.lod],0,.22)
        if self.lod>0:
            for k in range(self.detail.randint(2,6)):
                a=self.phase+k*2.37
                y=R(.071,max(.12,self.start*.98));v=horiz(a)
                s=self.centre(y)
                rad=r*R(.083,.164)
                self.main.stem([s+v*r*.63,s+v*r*R(.91,.99)+UP*rad,s+v*r*R(1.01,1.08)+UP*rad*1.4],[rad*1.98,rad*1.26,rad*.774],12,0,.109)
        if self.lod and kind in ('poplar','locust','plane','pine'):
            # Callus folds, clustered burrs and desiccated side shoots.
            for k in range(self.detail.randint(2,8)):
                y=R(.091,self.start)
                a=R(0,tau);v=horiz(a)
                s=self.centre(y)
                rad=r*R(.094,.161)
                self.main.stem([s+v*r*.52-UP*rad*2.63,s+v*r*.853-UP*rad*1.29,s+v*r*.971,s+v*r*.883+UP*rad*1.318,s+v*r*.49+UP*rad*2.14],
                              [rad*.573,rad*1.629,rad*1.156,rad*1.312,rad*.43],7,0,.222)
                if R(0,1)<.093:
                    root=s+v*r*.782
                    top=root+v*R(.141,.251)+UP*R(.143,.232)
                    self.main.stem([root,root+v*.132,top],[.017,.012,.005],5,1)
                    self.main.stem([root+v*.132,top-v*.074+horiz(a+1)*.192],[.009,.004],3,1)
    def trace(self,wood,p,q,d,slack=0.,segments=5,stem=.24):
        R=self.r
        amount=(q-p).length
        pts=[p];rs=[d]
        bow=rand3(R,.078)*amount+UP*(slack*amount)
        for i in range(1,segments):
            t=i/segments
            pts.append(p.lerp(q,t)+sin(pi*t)*bow+rand3(R,(.014 if segments>4 else .036))*amount)
            rs.append(d*(1-t*(1-stem))*R(.891,1.082))
        pts.append(q);rs.append(d*stem)
        wood.stem(pts,rs,(5 if d>.045 else 3) if not self.lod else (8 if d>.059 else 5 if d>.024 else 3),int(d<.026),.084)
        return pts
    def spray(self,wood,leaves,p,q,shade,thin,leafy):
        # Petiole spacing follows a spiral around the current year's growth.
        R=self.r
        length=(q-p).length
        direction=(q-p).normalized()
        midpoint=p.lerp(q,R(.459,.6))+rand3(R,.102)*length
        if self.lod or not leafy:
            wood.stem([p,midpoint,q],[.0074,.0042,.0019],3,1)
        if not leafy:return
        phi=atan2(-direction.x,direction.y)
        nr=int(R(8.4,16.8)*self.full*thin)
        if self.umbrella:nr=int(nr*1.17)
        if self.conifer:nr=int(nr*.68)
        if not self.lod:nr=max(2,int(nr*.62))
        for i in range(nr):
            t=R(.076,.94) if not self.fan else .231+.261*(i%4)+R(-.081,.084)
            b=p.lerp(midpoint,t*2) if t<.5 else midpoint.lerp(q,t*2-1)
            b+=rand3(R,.003)
            theta=i*2.4+phi+R(-.35,.35)
            elev=R(-.816,.49)+direction.z*.283
            roll=R(-1.11,1.136)
            if self.fan:
                elev+=R(-.13,.33)
                roll*=1.26
            if self.umbrella:elev-=.479
            if self.conifer:
                elev=R(.15,1.12)
                theta=phi+R(-1.37,1.37)
                roll=R(-1.68,1.68)
            size=self.blade*R(.75,1.34)*(1. if self.lod==2 else 1.264 if self.lod==1 else 2.37)
            if self.kind in ('poplar','locust','plane'):size*=1.12
            k=shade if R(0,1)<.829 else self.rng.randrange(5)
            leaves.append((b.x,b.y,b.z,theta,elev,roll,size,k))
    def scaffold(self,index):
        # Main leaders. Nonuniform radial growth and secondary crowns on old, pruned trees.
        R=self.r;kind=self.kind;u=index/self.count
        t=self.start+(.865-self.start)*u
        width=(1-u**2)**.69
        if self.umbrella:t=self.start+.084*u
        if not (self.conifer or self.fan or kind in ('sapling','poplar')):t=self.start+(.716-self.start)*u
        if kind in ('pine','crooked','cypress') or self.fan:width=(1-u)**.58
        if kind=='cypress':width=(1-u**2)**.877
        if kind=='poplar':width=(.872+.19*sin(u*4.8))*(1-u**1.54)**.61
        if self.umbrella:width=R(.74,1.08)
        a=self.phase+index*2.399963+R(-.458,.44)
        rad=horiz(a)
        bias=R(.68,1.14)*(.977+.138*rad.dot(self.updraft))
        p=self.centre(t)
        rise=(.9-t)*R(.38,.94)
        if self.conifer:rise=R(.037,.156)*(1-u*.65)
        if self.fan:rise=(1-t)*R(.16,.57)
        if kind=='locust':rise=(1-t)*R(.23,.826)
        if kind=='poplar':rise=(1-t)*R(.19,.778)
        if self.umbrella:rise=R(.148,.238)
        if u>.79 and not self.umbrella:rise=R(.71,.91)*(1-t)
        extent=self.width*width*bias*self.h
        z=rise*self.h
        q=p+rad*extent+UP*z
        if kind=='crooked' and index<6:q+=Vector((-.85,-.63,-.078))
        if self.conifer:q+=rad*R(0,.56)
        diameter=self.radius*R(.19,.439)*(1-.76*u)
        if not (self.conifer or self.fan) and index<4:diameter*=1.541
        length=(q-p).length
        slow=self.umbrella or self.kind=='crooked'
        points=self.trace(self.main,p,q,diameter,.116 if slow else -.104 if not self.conifer else -.128,6,.087)
        return points,diameter,rad,a,u

    def crown(self,branch,wood,leaves):
        points,d,rad,a,u=branch
        R=self.r;H=self.h
        # Primary and secondary order length scales vary with species. The terminals avoid a spherical envelope.
        n=self.rng.randint(4,7) if not self.conifer else self.rng.randint(5,8)
        thin=self.lod==0
        if self.kind in ('sapling','poplar','pine'):n+=1
        if thin:n=4
        isbare=R(0,1)<(.148 if self.kind in ('sparse','poplar') else .029)
        late=self.kind in ('amber','maple','plane','sparse')
        f0=self.rng.randrange(5)
        for j in range(n):
            uv=(j+R(.71,1.03))/n
            t=.293+.707*uv;v=min(5,int(6*t))
            p=points[v].lerp(points[v+1],t*6-v)
            angle=a+(-1 if j%2 else 1)*R(.585,1.724)
            scale=self.width*(.193+.145*(1-u))*R(.66,1.62)
            if self.fan:scale*=.827
            if self.umbrella:scale*=.668
            if self.kind=='cypress':scale*=1.287
            vertical=R(-.031,.109)
            if self.conifer:vertical=R(-.025,.058)
            if self.umbrella:vertical=R(-.112,.144)
            dz=min(H*vertical,H*R(.925,1.0)-p.z)
            q=p+horiz(angle)*scale*H+UP*dz
            path=self.trace(wood,p,q,max(.009,d*.44*(1-.534*uv)),.057 if self.umbrella else -.034,3 if thin else 4,.21)
            shade=f0 if R(0,1)<.555 else self.rng.randrange(5)
            leafy=not isbare and R(0,1)>.075
            m=self.rng.randint(7,13)
            if self.conifer:m=9
            if self.kind in ('poplar','locust','plane'):m+=4
            if thin:m=min(m,7)
            for i in range(m):
                f=(.165+R(.617,.813)*(i+1)/m)*(len(path)-1)
                k=int(f)
                b=path[k].lerp(path[k+1],f-k)
                beta=angle+i*2.3999+R(-.38,.38)
                elv=R(-.038,.066)*H
                ext=R(.18,.54)*scale*H
                if self.conifer:
                    ext=R(.12,.47)
                    elv=R(.036,.287)
                if self.umbrella:elv=-R(.12,.373)*H;ext*=.448
                dest=b+horiz(beta)*ext+UP*min(elv,1.014*H-b.z)
                self.spray(wood,leaves,b,dest,shade,R(.78,1.23),leafy)
    def grow(self):
        self.bole();n=(1,3,5)[self.lod]
        limbs=[self.scaffold(i) for i in range(self.count)]
        name='%s %d.%d'%(self.kind,self.variant,self.lod)
        fixed=self.main.build(self.kind,name+' | bole')
        groups=[]
        for i in range(n):
            leaves=[];wood=Wood(self.r)
            for j,branch in enumerate(limbs):
                if j%n==i:self.crown(branch,wood,leaves)
            group=wood.build(self.kind,name+' | branches')
            detail=self.lod>1 or self.conifer or (self.fan and self.lod==1)
            mass=leaf_mesh(self.kind,leaves,detail,self.rng.randrange(1<<30))
            groups.append((group,mass))
        return fixed,groups,self.h,self.start

def breeze(seconds,x,y):
    """Wind travels NE across the site. The higher harmonics advect at different speeds."""
    p=x*.75+y*.65
    t=seconds-p*.173
    return .71+.28*sin(1.661*t+.127*y)+.27*sin(2.871*t+.252*x)+.21*sin(4.93*t-.14*y)+.11*sin(7.161*t+.25*x)+.068*sin(9.213*t)

@lru_cache(None)
def generate(kind,variant,lod):
    return Individual(kind,variant,lod).grow()
