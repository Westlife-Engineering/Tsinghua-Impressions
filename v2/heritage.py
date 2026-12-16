"""The Old Gate district. Metres, +Y approximately 3.8° west of true north."""
from studio import *
from qingju import parked

A,D,H=22.25,120.35,279.6
L,R=A-27.6,A+27.6
S,N=119.75,245.0

def smooth(a,b,t):
    t=min(1,max(0,(t-a)/(b-a)))
    return t*t*(3-2*t)

def camera(shot,t):
    u=smooth(0,1,t)
    if shot=='gate':
        x=-1.572+.413*u+1.201*t**3+.914*smooth(.657,1,t)
        y=-17.6+30.15*t-3.13*t**5
        z=1.56+.23*t+.08*sin(pi*t)
        pitch=.169+.117*sin(pi*min(t/.68,1))**2-.207*smooth(.35,.589,t)+.113*smooth(.615,.972,t)
        yaw=tan(.091-.041*smooth(.284,.578,t)-.881*smooth(.571,1,t))
        lens=24.87-2.818*sin(pi*t)-4.039*u
        look((x,y,z),(x+12*yaw,y+12,z+12*pitch),lens)
    elif shot=='dial':
        r=.28*t+.72*u
        x=A+.068+1.16*(.59*r+.41*t*t)
        y=D-1.321-2.36*r
        z=1.118+.056*r
        yaw=-.058-.109*r
        pitch=-.081+.059*r
        look((x,y,z),(x+yaw*8,y+8,z+pitch*8),47-7*r)
    elif shot=='hall':
        r=.63*t+.37*u
        x=A+19.7-18.499*r
        y=180.8+24.2*r
        z=1.538+1.76*u
        look((x,y,z),(A-.56,288.,7.38+.714*r),48.9-2.88*r,shift=.056+.023*r)

def views():
    return {
      'gateFront':((-1.2,-16,1.65),(0,0,4.7),24),
      'gateBack':((-4.3,24,1.7),(0,0,4),30),
      'crossWest':((-5.18,21.46,1.71),(-15,12,2.43),26),
      'gateThroat':((-.6,0,1.63),(1,22,1.7),22),
      'westOpening':((2.6,11,1.71),(-8.8,25,2),24),
      'notice':((-.677,13.54,1.73),(-12.41,23.21,1.887),61),
      'firstDoor':((-8.15,52.41,1.633),(-15,52.,2.126),27),
      'motto':((80.593,86.633,1.58),(79.52,94.51,1.42),32),
      'class48':((A+16.201,267.55,1.36),(A+16.986,270.175,.529),36),
      'firstHall':((2,52,1.66),(-15,52,3.45),24),
      'toMound':((-9,55,1.65),(18,49,3.6),28),
      'rideNorth':((-.55,38,1.6),(1,106,3.3),36),
      'crossing':((1,100,1.7),(22,147,3.6),20),
      'lawnSW':((-8,117,1.6),(15,163,4.7),26),
      'dialFront':((A+.093,D-1.75,1.21),(A,D-.23,.992),52),
      'dialPlate':((A+.031,D+.651,2.15),(A,D,1.609),42),
      'dialWestern':((A-1.38,D-.119,1.19),(A,D,1.),45),
      'dialEast':((A+2,D-.9,1.31),(A,D,1),43),
      'dialBack':((A-.7,D+2.1,1.9),(A,D,1.12),37),
      'steps':((A+22,253,1.7),(A+1,H,7),27),
      'hallFront':((A,177,1.65),(A,290,12.7),57),
      'balcony':((A,269,1.59),(A,H,7),22),
      'foyer':((A-4.5,270.,2.3),(A+1,280.,6.79),25),
      'neck':((A+5.5,274.6,4.45),(A+2,H,10.996),41),
      'doors':((A-1.4,275.57,3.653),(A-.023,H+1.4,4.37),37),
      'hallAbove':((A-38,243,36.5),(A,H+20,12.85),46),
      'sideWest':((A-30.8,293,3.8),(A-14,300,9.4),24),
      'thad':((A,141.46,1.55),(A,289,12.823),72.9),
      'reverse':((A+16.,256.7,1.84),(A,125.,6.06),35),
      'hallBack':((A,279,3.9),(A-8,125,2.6),25),
      'science':((34.219,204.376,2.581),(-17,204.5,7.062),31),
      'second':((22.17,135.317,1.7),(-14.7,137.897,5.4),30),
      'westStairs':((6.54,252.9,1.67),(-17.84,251.988,5.285),31),
      'xuetang':((44.276,107.926,1.69),(63,131,6.065),31),
      'hydraulic':((31.015,260.819,3.132),(63.81,270.642,6.814),29),
      'birdGate':((21,-13,26),(-3,14,.3),26),
      'quadrangle':((111,12,170),(21,168,0),20)
    }

def grounds():
    from heritage_site import site
    site()
    from heritage_lawn import lawn
    lawn()

def massing():
    from heritage_blocks import hall_one,lodges
    hall_one()
    lodges()
    from heritage_quadrangle import perimeter
    perimeter()
    from heritage_detail import gate,bollards,urns
    gate()
    bollards()
    urns()
    from heritage_dial import sundial
    sundial(A,D)
    from heritage_hall import auditorium
    auditorium()

def build():
    grounds()
    massing()
    # Soft reflection from the road towards the diagonal doorway.
    light=bpy.data.lights.new("First classroom | bounce","AREA")
    light.shape="DISK";light.size=12.1;light.energy=1045.
    light.color=(.96,.973,1.)
    ob=place(light,(-8.7,11.35,6.47))
    ob.rotation_euler=(Vector((-16.15,17.62,1.6))-ob.location).to_track_quat('-Z','Y').to_euler()
    ob.visible_glossy=False
