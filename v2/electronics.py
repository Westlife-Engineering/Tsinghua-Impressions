"""The two façades meet at a glazed quadrant over the SE entrance.
For control images and dimensions see research/rohm.md. Local X east, Y north.
"""
from rohm_site import *

from rohm_neighbours import neighbours

def views():
    return {
        'snow':((12.45,-9.14,36.83),(64.38,-93.04,19.47),26),
        'trees':((-28,51,1.68),(-8,7,13),17.8),
        'returns':((15.49,-27.15,1.64),(-21.47,-51.12,19.21),21),
        'street':((43,-48,1.68),(0,0,19),18.7),
        'november':((47,-29,1.62),(0,0,18.8),15.3),
        'entry':((21.9,-21.6,1.70),(8,-8,5.56),19.8),
        'landing':((12.47,-11.9,2.69),(7,-7,3.83),17.5),
        'letters':(marker(.061,.695,1.65),marker(.025,.635),42),
        'stone':((37.27,-25.31,1.589),marker(0.,1.307),23.9),
        'rock':((41.39,-32.39,1.65),(32.28,-25.13,1.51),45),
        'rockside':((42.24,-28.81,1.68),(32.28,-25.13,1.46),43),
        'rockback':((25.8,-16.17,1.68),(32.28,-25.13,1.5),43),
        'plaque':((14.54,-3.41,4.36),(15.795,0,5.04),46),
        'inside':(se(.77,6.25,3.22),se(0,-5.25,3.47),22.7),
        'foyer':(se(-.72,-2.93,2.99),se(.36,8.57,3.69),21.1),
        'ramp':(se(15.83,30.72,1.75),se(11.6,16.32,2.534),21.4),
        'back':((9.5,-9.5,2.65),(32,-25,3.2),24),
        'parking':((7.6,-28.23,1.68),(-5,-25.53,2.6),26.9),
        'service':((38.5,-27.45,1.68),(44.37,-24.5,1.71),22.6),
        'south':((-43,-34.5,1.67),(13,-30,4),27),
        'east':((40,-17,1.75),(31,51,10),22),
        'court':((-22,39,1.69),(-2,3,9),19),
        'well':((-12.6,27.33,.96),(-3.7,8.6,3),21.1),
        'bridge':((-7.16,33,1.74),(-6,12,3.59),23.6),
        'west':((-33,7.4,1.69),(-12,7.23,3.51),23.6),
        'aerial':((29.58,-140.63,86.98),(4,-1,36),33),
        'plan':((0,-4,151),(0,-3.99,0),24),
    }

def camera(shot,t):
    # Cutting from the incised eastern face of the stone to a moving reflection.
    if shot=='marker':
        eye=(37.44+.69*t,-25.26-1.33*t,1.47+.19*t)
        target=Vector(marker(.06+.17*t,1.365+.09*t))
        look(eye,target,24.5+1.48*t)
        return
    # Oblique start at the end of the south garden. The eye rises slightly
    # with the top of the screen wall while the vanishing point shifts left.
    if os.getenv('RCAM')=='low':
        v=t
        eye=(9.52+31.12*v,-39.72-8.33*v*v,1.98+1.39*v)
        target=(-7.21*(1-v),-7.86*(1-v),17.9+1.55*v)
        look(eye,target,18.61-3.*v,shift=.081-.073*v)
        return
    v=.83*t+.17*t*t*(3-2*t)
    eye=(10.85+29.55*v,-40.08-9.17*v**2.48,3.13+2.57*v)
    target=(-7.72*(1-v),-7.49*(1-v),19.17+1.29*v)
    look(eye,target,20.04-3.97*v,shift=.075*(1-v*v)+.084*v*(1-v)-.006*v)

def build():
    paving()
    courtyard()
    entry()
    wing(False)
    wing(True)
    curtain()
    roof()
    neighbours()
    from rohm_neighbours import precinct
    precinct()
    grounds()
