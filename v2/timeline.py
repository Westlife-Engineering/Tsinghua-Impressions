"""Ordered edit, durations in frames. Individual takes run on their own timeline."""
FPS=24
# Directory keys are also safety boundaries for the motion shutter.
TAKES={
    'gate': ('heritage',148), 'dial': ('heritage',74), 'hall': ('heritage',78),
    'turn': ('campus',76), 'library': ('campus',108), 'courtview': ('campus',57), 'ride': ('campus',122),
    'third': ('campus',74), 'court': ('campus',56), 'bfront': ('campus',37), 'six': ('campus',110), 'return': ('campus',64),
    'marker': ('electronics',38), 'rohm': ('electronics',150)
}
CARD=96
START={s:sum(t[1] for t in list(TAKES.values())[:i]) for i,s in enumerate(TAKES)}
LIVE=sum(t[1] for t in TAKES.values())
LENGTH=LIVE+CARD

if __name__=='__main__':
    import sys
    if '--count' in sys.argv:print(LENGTH)
    else:
        for k,(_,n) in TAKES.items():
            print(k,START[k],n,'%.3f'%(START[k]/FPS))
        print('card',LIVE,CARD,'%.3f'%(LIVE/FPS))

# Shutter as a fraction of the 24 fps frame interval, Cycles samples per 4K pixel.
EXPOSURES={
    'gate':(.308,23), 'dial':(.388,30), 'hall':(.403,25),
    'turn':(.323,23), 'library':(.333,23), 'courtview':(.397,24),
    'ride':(.311,27), 'third':(.326,23), 'court':(.375,24),
    'bfront':(.32,26), 'six':(.35,30), 'return':(.345,25),
    'marker':(.386,26), 'rohm':(.359,26)
}
