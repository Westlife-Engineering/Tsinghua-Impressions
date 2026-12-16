"""Tsinghua–Rohm Hall. Dimensions in metres, X east and Y north.
The glazed arc is centred at (0,0). Its outward normal at midspan is SE.
See research/rohm.md for surveyed stations, stills and film time codes.
"""
from studio import *
from surfaces import granite as thermal,sett

R, D, L, W = 15.40, 17.42, 49.20, 45.45
CROWN, SOFFIT, LANDING = 47.60, 7.48, 1.05
PITCH, STEP = 3.92, pi/42
SQ, DIAG = sqrt(.5), pi/4
RED, GREY, DARK = '#ac5946','#c3bdb5','#303234'
METAL, FRAME = '#767778','#37363a'
BANDS = [(LANDING,8.36)]+[(9.78+i*PITCH,12.33+i*PITCH) for i in range(7)]+[(37.27,44.71)]

def se(u,d,z=0):
    """Local entrance elevation. Positive u goes right, d toward the street."""
    return ((d+u)*SQ,(u-d)*SQ,z)

def local(u,d,z,w,t,h,m):
    box(se(u,d,z),(w,t,h),m,DIAG)

def polar(angle,r,z=0):
    return (r*sin(angle),-r*cos(angle),z)

def arc(a,r,z,w,t,h,m):
    box(polar(a,r,z),(w,t,h),m,a)

def wallsection(a,b,r,z0,z1,t,m):
    arc((a+b)/2,r*cos((b-a)/2),(z0+z1)/2,2*r*sin((b-a)/2),t,z1-z0,m)

def polygon(xy,z0,z1,m):
    cross=sum(x*v-y*u for (x,y),(u,v) in zip(xy,xy[1:]+xy[:1]))
    slab(xy if cross>0 else list(reversed(xy)),z0,z1,m)

def series(n):
    return [k/n for k in range(n+1)]

@lru_cache(None)
def coated(tint='#bed3da', reflect=.165, rough=.035, wave=.010):
    """Thin reflective pane, with a mild roll in the reflection of each sheet."""
    m,nt,bs=base('Insulated glazing '+tint,tint,.12,0)
    nt.nodes.remove(bs)
    t=node(nt,'BsdfTransparent',Color=rgb(tint))
    g=node(nt,'BsdfAnisotropic',Roughness=rough,Color=rgb('#e9f7ff'))
    bump(nt,g,noise_tex(nt,.55,1.6),.54,wave)
    f=node(nt,'Fresnel',IOR=1.66)
    mix=node(nt,'Math')
    mix.operation='MULTIPLY_ADD'
    mix.inputs[1].default_value=.82
    mix.inputs[2].default_value=reflect-.050
    join(nt,f,mix)
    sh=node(nt,'MixShader')
    join(nt,mix,sh)
    join(nt,t,sh,0,1)
    join(nt,g,sh,0,2)
    join(nt,sh,nt.nodes.get('Material Output'))
    return m

@lru_cache(None)
def veneer(upright=False,shade='#a34736'):
    # THAD's brick-effect paint. The short joints line up on successive rows.
    m,nt,bs=base('Painted masonry '+shade,shade,.77,0)
    xyz=join(nt,node(nt,'TexCoord'),node(nt,'SeparateXYZ'),'Object')
    uv=node(nt,'CombineXYZ')
    su=node(nt,'Math')
    su.operation='ADD'
    join(nt,xyz,su,0,0)
    join(nt,xyz,su,1,1)
    join(nt,su,uv,0,int(upright))
    join(nt,xyz,uv,2,int(not upright))
    tex=node(nt,'TexBrick',Scale=1,Brick_Width=.29,Row_Height=.059,Mortar_Size=.0031,Mortar_Smooth=.38)
    tex.offset=0
    tex.offset_frequency=1
    tex.inputs[1].default_value=rgb(shade,.91)
    tex.inputs[2].default_value=rgb(shade,1.08)
    tex.inputs[3].default_value=rgb('#d0b7a3',.78)
    join(nt,uv,tex)
    mix=node(nt,'MixRGB')
    mix.blend_type='MULTIPLY'
    mix.inputs[0].default_value=.51
    join(nt,tex,mix,0,1)
    join(nt,ramp(nt,noise_tex(nt,1.4,6),(.56,.52,.49,1),(1.24,1.18,1.14,1),.22,.79),mix,0,2)
    join(nt,mix,bs)
    bb=join(nt,tex,node(nt,'Bump',Strength=.22,Distance=.002),1,'Height')
    bb.invert=True
    join(nt,bb,bs,0,'Normal')
    return m

@lru_cache(None)
def luminous(c,strength):
    m,nt,b=base('Reflected daylight '+c,c,.68,0)
    b.inputs['Emission Color'].default_value=rgb(c)
    b.inputs['Emission Strength'].default_value=strength
    return m

def wing(east):
    """Each arm has two open elevations, separated by a common service spine."""
    rng=random.Random(668+east)
    def p(u,r,z):
        return (r,u,z) if east else (-u,-r,z)
    def cell(u,r,z,w,t,h,m):
        box(p(u,r,z),(w,t,h),m,pi/2 if east else 0)
    def wall(u0,u1,r0,r1,z0,z1,m):
        cell((u0+u1)/2,(r0+r1)/2,(z0+z1)/2,u1-u0,r1-r0,z1-z0,m)
    red,up=veneer(),veneer(True)
    steel=mat('#36404a',.27,.67)
    bronze=mat('#352e2a',.22,.74)
    aluminium=mat('#787e81',.30,.63)
    gasket=mat('#202527',.5)
    rooms=mat('#9e9586',.74)
    deck=stone('#a9a7a6')
    granite=stone('#d0ccc4')
    reveal=veneer(False,'#8b3f32')
    dark=mat('#2e3031',.7)
    # The thin upper parapet is dark metal on three sides.
    wall(.015,L-.58,3.84,D-4.76,SOFFIT,W-.43,rooms)
    wall(10.8,L-.58,3.84,D-4.76,-.05,SOFFIT,rooms)
    wall(0,.49,.004,D-.007,-.06,LANDING,granite)
    wall(0,.49,.004,D-.007,SOFFIT,W,red)
    wall(0,.49,13.95,D-.007,LANDING,SOFFIT,red)
    wall(L-.59,L,.004,D-.007,-.08,LANDING,granite)
    wall(L-.59,L,.004,D-.007,LANDING,W,red)
    for r0,r1 in [(0,.16),(D-.16,D)]:
        wall(0,L,r0-.06,r1+.06,W,W+.14,steel)
        wall(-.01,L+.018,r0-.124,r1+.124,W-.10,W-.035,aluminium)
    for u in [0,L]:
        cell(u,D/2,W+.07,.24,D+.12,.14,steel)
    for i in range(11):
        z=LANDING if not i else 9.23+PITCH*(i-1)
        if i==10:z=W-.42
        wall(.04,L-.12,.37,D-.53,z-.26,z,deck)
        if 1<=i<=9:
            wall(.04,L-.12,.40,D-.64,z-.58,z-.26,rooms)
    # End wall and the return at right angles to the front elevation.
    for j in range(11):
        z=4.71 if not j else 8.41+(j-1)*PITCH
        wall(-.009,.53,13.96,D,z,z+.87,up)
        wall(L-.56,L+.006,0,D,z,z+.87,up)
    wall(.06,L-.11,.18,D-.22,W-.44,W-.37,mat('#424447',.8,0,.48))

    def facade(front):
        s=1 if front else -1
        r0=D if front else 0
        def rr(d):return r0-d*s
        def at(u,d,z):return p(u,rr(d),z)
        def pane_face(a,b,c,d,m):
            # Keep the Fresnel normal on the outdoor side in all four elevations.
            if front==east:quad(a,b,c,d,m)
            else:quad(d,c,b,a,m)
        def elem(u,d,z,w,t,h,m):cell(u,rr(d),z,w,t,h,m)
        def segment(left,right,lo,hi,depth=.97):
            if right-left<.001:return
            elem((left+right)/2,depth/2,(lo+hi)/2,right-left,depth,hi-lo,red)
        def pier(left,right):
            segment(left,right,LANDING,W,1.62)
            elem((left+right)/2,.79,(LANDING-.05)/2,right-left,1.58,LANDING+.05,granite)
        def breaker(u,y,z,w):
            for k in range(7):
                elem(u,y-.094-.106*k,z,w,.062,.032,steel)
            elem(u,y-.761,z,w+.052,.037,.076,bronze)
            for du in (-.38,-.13,.13,.38):
                x=u+w*du
                elem(x,y-.4,z-.044,.042,.79,.062,steel)
                if abs(du)>.3:
                    beam(at(x,y-.01,z-.41),at(x,y-.712,z-.074),.037,.043,bronze)
        def unit(u,width,z0,z1,j,y,side):
            h,zc=z1-z0,(z1+z0)/2
            left,right=u-width/2,u+width/2
            # Narrow outer opening light and wider fixed central pane.
            div=u+side*width*.177
            pane=rng.choice([coated('#cdd9d8',.145),coated('#c2d2d7',.15),coated('#c7d1ce',.16)])
            interior=luminous(rng.choice(['#584d45','#46413c','#495054','#474848']),.058)
            elem(u,y+2.66,zc,width,.14,h+.32,interior)
            elem(u,y+1.58,z1-.05,width,2.88,.16,rooms)
            if rng.random()<.23:
                elem(u,y+1.47,z1-.14,1.32,.29,.05,luminous('#fff5d9',rng.uniform(.72,1.6)))
            if rng.random()<.68:
                lh=rng.choice([.29,.77,.98,1.49,1.6,h*.94])
                curtain=luminous(rng.choice(['#aaa69c','#d4cac1','#a6a7aa','#c7c4bc']),rng.uniform(.115,.264))
                elem(u,y+.185,z1-lh/2,width-.052,.025,lh,curtain)
                elem(u,y+.17,z1-lh,width-.037,.036,.03,aluminium)
                if rng.random()<.42:
                    for k in range(1,int(lh/.07)):
                        elem(u,y+.165,z1-k*.07,width-.08,.012,.012,rooms)
            if rng.random()<.22:
                elem(u-.08,y+.79,z0+.02,width-.13,.61,.09,rooms)
                elem(u+rng.uniform(-.64,.6),y+.93,z0+.28,.63,.09,.415,dark)
            for dx in (left,div,right):
                elem(dx,y,zc,.067,.145,h,steel)
                elem(dx,y-.085,zc,.037,.028,h,bronze)
            # A few upper-suspended casements project from their opening.
            high=z1-.64
            low=z0+(.62 if j in (0,8) else .43)
            for z in (z0+.043,high,z1-.044):
                elem(u,y,z,width,.145,.078,steel)
            elem(u,y+.145,low,width,.063,.046,aluminium)
            if j in (0,8):
                elem(u,y,low,width,.125,.066,steel)
                for dx in [-.42,-.21,0,.21,.42]:
                    elem(u+dx*width,y+.15,z0+.32,.028,.032,.64,aluminium)
            opening=rng.random()<(.12 if j else .04)
            for i,(x0,x1) in enumerate(((left,div),(div,right))):
                if side<0 and i==1 or side>0 and i==0 or not opening:
                    pane_face(at(x0,y,z0),at(x1,y,z0),at(x1,y,z1),at(x0,y,z1),pane)
                    continue
                dy=rng.uniform(.20,.43)
                x=(x0+x1)/2
                for z,b in [(z0,low),(high,z1)]:
                    pane_face(at(x0,y,z),at(x1,y,z),at(x1,y,b),at(x0,y,b),pane)
                pane_face(at(x0,y-dy,low),at(x1,y-dy,low),at(x1,y,high),at(x0,y,high),pane)
                elem(x,y,low,x1-x0,.08,.067,steel)
                elem(x,y-dy,low,x1-x0,.063,.079,bronze)
                for dx in [x0+.037,x1-.037]:
                    beam(at(dx,y,high),at(dx,y-dy,low),.06,.07,bronze)
                    beam(at(dx,y,low+.04),at(dx,y-dy,low+.135),.034,.021,steel)
            if j:breaker(u,y,z1-.288,width+.044)
        def bays(c,width):
            left,right=c-width/2,c+width/2
            elem(c,.69,(LANDING-.08)/2,width,1.38,LANDING+.08,granite)
            elem(c,.85,LANDING-.22,width,1.89,.16,deck)
            # Two tall glazed bays at grade and at the conference levels.
            for j,(z0,z1) in enumerate(BANDS):
                if j:
                    segment(left,right,BANDS[j-1][1],z0)
                h,zc=z1-z0,(z1+z0)/2
                y=1.34 if not j else .59
                mid=.864 if width>4.97 else 0
                if mid:
                    elem(c,y+.09,zc,mid,.59,h,reveal)
                    elem(c,y-.222,zc,mid-.04,.045,h,up)
                    for k in range(1,int(h/.143)):
                        elem(c,y-.256,z0+.143*k,mid-.03,.063,.034,mat('#864b42',.55,.11))
                if j==0:
                    elem(c,.29,z1-.202,width,.128,.33,bronze)
                    elem(c,.29,z1-.037,width,.151,.07,aluminium)
                    elem(c,.72,z1-.12,width,1.38,.073,rooms)
                    for i in range(1,7):
                        elem(c,.18*i,z1-.162,width,.017,.014,steel)
                else:
                    elem(c,.28,z0+.029,width+.012,.72,.059,steel)
                if not 0<j<8:
                    elem(c,y,zc,width,.166,.89,glass('#356367',.075))
                    for z in [zc-.46,zc+.46]:
                        elem(c,y-.02,z,width,.14,.067,gasket)
                for side in ((-1,1) if mid else (1,)):
                    wd=(width-mid)/2 if mid else width
                    center=c+side*(wd+mid)/2 if mid else c
                    if not 0<j<8:
                        unit(center,wd,z0,zc-.44,0,y,side)
                        unit(center,wd,zc+.44,z1,j,y,side)
                    else:
                        unit(center,wd,z0,z1,j,y,side)
            segment(left,right,BANDS[-1][1],W)
        if front:
            openings=[(5.06+k*8.,7.01) for k in range(6)]
            prev=.013
        else:
            openings=[(27.24,7.01),(35.24,7.01),(41.22,3.08)]
            prev=23.23
            # Three narrow stair windows adjacent to the courtyard drum.
            segment(.019,14.018,SOFFIT,W,1.62)
            u0=14.018
            for c in [17.30,19.53,21.76]:
                pier(u0,c-.36)
                base=-.20
                for i in range(11):
                    z=1.66+3.96*i
                    segment(c-.36,c+.36,base,z)
                    elem(c,.26,z+1.11,.72,.17,2.22,glass('#263b42'))
                    elem(c,.154,z+1.72,.72,.08,.05,steel)
                    base=z+2.22
                segment(c-.36,c+.36,base,W)
                u0=c+.36
            pier(u0,prev)
        for c,width in openings:
            pier(prev,c-width/2)
            bays(c,width)
            prev=c+width/2
        pier(prev,L-.011)
        # The broad stripes continue across the piers into the side returns.
        for i in range(9):
            lo=8.41+i*PITCH if i<=7 else W-.666
            h=.87 if i<=7 else .58
            elem(L/2,-.006,lo+h/2,L,.017,h,up)
        if front:
            elem(.774,-.006,5.145,1.546,.017,.87,up)
    facade(True)
    facade(False)
    finish('Rohm · '+('east wing' if east else 'south wing'))

def curtain():
    """A pair of 21-light glazed arcs with galleries behind the mullions."""
    rng=random.Random(1199)
    frame=mat('#303942',.25,.65)
    trim=mat('#626d74',.235,.73)
    post=mat('#a5adb2',.27,.53)
    fascia=luminous('#d1d4d5',.21)
    column=luminous('#efefe7',.38)
    office=mat('#877e74',.8)
    desk=mat('#b8b0a2',.64)
    chair=mat('#414847',.49)
    green=glass('#36565b',.079)
    panes=[coated('#b0c8d1',.187,.033,.014),coated('#b9cfd6',.169,.033,.011),
           coated('#b5cacf',.175,.033,.013),coated('#b4c8d1',.172,.034,.010)]
    pleats=[luminous(c,.19) for c in ['#c8c8bd','#c1bfb7','#dddacf','#dbd8c4']]
    pale=luminous('#d1d0be',.32)
    shade=luminous('#71756e',.066)
    # The central well stops ten metres short of the glazing line.
    cyl((0,0,SOFFIT+.06),(0,0,W-.42),5.61,'#383a3c',56)
    # The first and last ribbons have two tiers. A projected row check
    # against Yu Yin's 2023 photo gives 8.36, 12.36, ... 43.70 metres.
    levels=[8.36+j*PITCH for j in range(10)]
    cyl((0,0,SOFFIT+.03),(0,0,8.41),R-.199,fascia,84)
    for i,z in enumerate(levels):
        cyl((0,0,z+.047),(0,0,z+.78),R-.18,fascia,84)
        if i:
            cyl((0,0,z-.37),(0,0,z+.049),R-.25,fascia,84)
    cyl((0,0,levels[-1]+.78),(0,0,W-.32),R-.11,mat('#3c4043',.8,.08,.38),84)
    for rear in [False,True]:
        origin=pi if rear else 0
        for u in (-3.86,3.86):
            d=sqrt(14.25**2-u**2)
            s=-1 if rear else 1
            cyl(se(u,d*s,SOFFIT),se(u,d*s,W-.60),.482,column,44)
        for i in range(22):
            a=origin+i*STEP
            b=a+STEP
            mid=(a+b)/2
            def strip(r,z,h,d,m):wallsection(a,b,r,z-h/2,z+h/2,d,m)
            def sheet(r,z0,z1,m,r1=None):
                rr=r if r1 is None else r1
                quad(polar(a,r,z0),polar(b,r,z0),polar(b,rr,z1),polar(a,rr,z1),m)
            arc(a,R-.047,(SOFFIT+CROWN)/2,.067,.16,CROWN-SOFFIT,frame)
            arc(a,R+.046,(SOFFIT+CROWN)/2,.028,.024,CROWN-SOFFIT,trim)
            if i==21:break
            edge=i in (0,1,19,20)
            for j,z in enumerate(levels):
                # Reflected ribbons correspond to actual slab edges, below
                # each rail and outside the curtain and the white columns.
                sill=z+.87 if j<9 else W
                strip(R-.043,(z+sill)/2,sill-z,.048,green)
                strip(R+.016,z+.021,.055,.088,frame)
                strip(R+.008,sill,.049,.091,frame)
                if j==9:
                    strip(R,CROWN,.097,.16,frame)
                    strip(R,CROWN-.565,.038,.081,trim)
                    sheet(R,sill,CROWN,coated('#c1dadd',.115,.046,.009))
                    continue
                head=levels[j+1]
                if edge:
                    cut=sill+1.15
                    strip(R,cut,.074,.128,frame)
                    strip(R,head-.46,.072,.128,frame)
                    sheet(R,sill,cut,panes[0])
                    sheet(R,head-.46,head,panes[0])
                    dy=rng.uniform(.135,.35) if (7*j+11*i)%13 in [0,2,5,6] else .012
                    for x in [a,b]:
                        beam(polar(x,R+dy,cut),polar(x,R,head-.46),.07,.069,frame)
                        if dy>.019:
                            beam(polar(x,R,cut+.08),polar(x,R+dy*.94,cut+.21),.024,.039,trim)
                    strip(R+dy,cut,.071,.095,frame)
                    sheet(R+dy,cut,head-.46,panes[0],R)
                else:
                    sheet(R,sill,head,rng.choice(panes))
                # Half-height balustrade, fine pickets, desks and room dividers.
                strip(R-.48,sill+.916,.052,.064,post)
                strip(R-.48,sill+.081,.037,.052,trim)
                for k in range(6):
                    arc(a+STEP*k/6,R-.479,sill+.493,.025,.031,.848,post)
                arc(a,R-.48,sill+.451,.044,.05,.911,post)
                strip(9.71,sill+1.51,3.28,.26,shade if i%4!=0 else office)
                if not rear and j in (0,1,8):
                    # Alternating facets on a single pleated surface, stopping
                    # behind the rail but in front of the centre of the columns.
                    for k in range(12):
                        aa=a+STEP*k/12
                        bb=aa+STEP/12
                        ra=R-.82+.034*(-1)**k
                        rb=R-.82-.034*(-1)**k
                        quad(polar(aa,ra,sill),polar(bb,rb,sill),
                             polar(bb,rb,head-.405),polar(aa,ra,head-.405),pleats[(i+3*j+k//3)%4])
                else:
                    if j==4:
                        low=sill+(.28 if i%6 else 1.24)
                        strip(R-.76,(low+head-.39)/2,head-.39-low,.05,pale)
                        strip(R-.76,low,.052,.065,trim)
                    if j==3 and i%7 not in (0,1):
                        strip(R-1.14,sill+.71,1.62,.097,pale)
                    if i%2:
                        arr=rng.uniform(12.17,12.65)
                        arc(mid,arr,sill+.71,1.46,.93,.072,desk)
                        arc(mid,arr-.48,sill+.438,.55,.51,.54,chair)
                        arc(mid,arr-.71,sill+.818,.57,.092,.61,chair)
                        arc(mid,arr+.24,sill+.953,.078,.08,.48,frame)
                        arc(mid,arr+.24,sill+1.163,.595,.072,.365,chair)
                        arc(mid,arr+.20,sill+1.40,.631,.079,.036,post)
                    if i%4==1:
                        arc(mid,11.64,head-.415,.28,1.62,.043,luminous('#faf3e6',.43))
            strip(R-.043,(SOFFIT+levels[0])/2,levels[0]-SOFFIT,.048,green)
            strip(R+.008,44.63,.049,.091,frame)
            strip(R+.011,SOFFIT+.055,.113,.16,frame)
        finish('Rohm · '+('court' if rear else 'street')+' curtain wall')
    # Clear top railing continues above the two flat roofs.
    for i in [*range(21,42),*range(63,84)]:
        a=i*STEP
        b=a+STEP
        arc(a,R-.041,(W+CROWN)/2,.067,.166,CROWN-W,frame)
        wallsection(a,b,R,CROWN-.05,CROWN+.05,.17,frame)
        wallsection(a,b,R,CROWN-.588,CROWN-.546,.09,trim)
        wallsection(a,b,R,W-.36,W,.14,frame)
        quad(polar(a,R,W),polar(b,R,W),polar(b,R,CROWN),polar(a,R,CROWN),
             coated('#c1dadd',.115,.046,.009))
    finish('Rohm · clear crown')

def roof():
    """Low, gridded circular skylight and the two rows of roof plant."""
    rim=mat('#788187',.25,.65)
    iron=mat('#484f51',.27,.62)
    dark=mat('#282d32',.5,.16)
    alum=mat('#d0cfc7',.46,.24,.36)
    screen=glass('#6e8e94',.109)
    veil=glass('#284452',.087)
    cyl((0,0,W-.42),(0,0,W+.071),7.94,rim,76)
    cyl((0,0,W),(0,0,W+1.46),7.79,veil,76)
    cyl((0,0,W+1.46),(0,0,W+1.535),7.86,screen,76)
    for i in range(38):
        a=tau*i/38
        arc(a,7.801,W+.77,.115,.136,1.54,rim)
        wallsection(a,a+tau/38,7.90,W+1.46,W+1.563,.17,iron)
    for i in range(-6,7):
        x=i*1.16
        y=sqrt(7.85**2-x*x)
        box((x,0,W+1.55),(.042,2*y,.037),rim)
        box((0,x,W+1.558),(2*y,.042,.037),rim)
    for east in (False,True):
        def pt(u,v,z):
            return (v,u,W+z) if east else (-u,-v,W+z)
        def part(u,v,z,w,t,h,m):
            box(pt(u,v,z),(w,t,h),m,pi/2 if east else 0)
        for x in [16.48,19.96]:
            part(x,7.68,.934,.31,11.21,2.58,veneer())
            part(x,7.68,2.196,.38,11.34,.14,rim)
            part(x,7.41,.11,.39,10.3,.16,iron)
        part(18.23,7.68,2.09,3.52,11.20,.17,alum)
        part(18.23,4.26,.97,3.44,4.53,2.34,veneer())
        part(18.23,9.24,.48,3.07,2.66,1.71,iron)
        for j in range(4):
            part(18.23,12.30,.21+j*.12,2.89,1.28,.081,iron)
        for n in range(5):
            for j in range(6):
                x=22.1+j*1.47
                y=3.54+2.49*n
                if east:
                    x=23.51+j*1.48
                    if n>2:continue
                part(x,y,.58,1.31,.895,1.69,alum)
                part(x,y,.12,1.35,.935,.12,iron)
                part(x,y+.463,.58,1.26,.021,1.47,mat('#b8b39d',.75))
                for s in [-.32,.32]:
                    cyl(pt(x+s,y,1.425),pt(x+s,y,1.45),.275,dark,16)
                    cyl(pt(x+s,y,1.45),pt(x+s,y,1.49),.052,iron,10)
                    for i in range(3):
                        k=tau*i/3
                        beam(pt(x+s,y,1.45),pt(x+s+.28*cos(k),y+.28*sin(k),1.453),.019,.024,rim)
        for y in [1.03,1.61]:
            cyl(pt(3,y,-.07),pt(45.47,y,-.07),.142,rim,10)
        for x in range(3,46,2):
            part(x,1.32,-.193,.252,1.60,.38,dark)
        for i in range(4):
            x=37.61+2.24*i
            part(x,2.74,.38,1.85,1.6,1.38,alum)
            part(x,3.49,.48,1.69,.14,.89,rim)
    # Visible in the aerial view behind the eastern stair house.
    for i in range(9):
        x=1.51+1.67*i
        for j in range(4):
            y=39.94+1.36*j
            z=W-.08+.61*j
            quad((x,y,z),(x+1.64,y,z),(x+1.64,y+1.33,z+.59),(x,y+1.33,z+.59),
                 glass('#263f59',.129))
            beam((x,y,z),(x,y+1.36,z+.61),.046,.052,rim)
            box((x+.821,y,z),(1.67,.053,.044),rim)
            cyl((x,y,W-.42),(x,y,z),.053,iron,8)
    finish('Rohm · skylight and rooftop plant')
