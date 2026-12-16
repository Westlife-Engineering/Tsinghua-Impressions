"""One continuous teaching district. Local north is perpendicular to the Third's north wing."""
from studio import *
import avenue,botta
def build():
    random.seed(190911)
    avenue.build()
    finish('Road and opposite bank')
    botta.build()
    finish('Humanities precinct')
    if os.getenv('SECTION')=='north':
        return
    try:import academic
    except ModuleNotFoundError as err:
        if err.name!='academic' or not os.getenv('BLOCKOUT'):raise
        for footprint in [(22,33,-95,-45,4.4),(33,96,-31,-14,20),
             (55,110,-96,-80,17),(55,110,-67,-51,16),(55,63,-85,-57,15)]:
            x0,x1,y0,y1,h=footprint
            block(x0,x1,y0,y1,0,h,'#ece1ce')
        for f in (-1,1):
            box((176+f*18,-30,12.5),(54,16,25),'#a3553c',f*pi/4)
        cyl((161,-57,0),(161,-57,18),26,'#aa5539',60)
        return
    academic.build()
    finish('Third and Sixth teaching buildings')

def lerp(a,b,t):return a+(b-a)*t

def camera(shot,t):
    if shot in ('turn','library','courtview'):
        return botta.camera(shot,t)
    if shot=='ride':
        return avenue.camera(t)
    import academic
    return academic.camera(shot,t)
def views():
    v={**avenue.views(),**botta.views()}
    if os.getenv('SECTION')!='north':
        import academic
        v.update(academic.views())
    return v
