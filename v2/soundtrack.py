"""Render the instrumental score and location foley. Run with the edit's timeline.py.

python v2/soundtrack.py mix.wav [--stems]
The optional stems are pre-master 48 kHz float stereo, time-aligned from frame 0.
"""
import argparse
from functools import lru_cache
from math import pi, tau
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d, maximum_filter1d
from scipy.signal import butter, fftconvolve, sosfilt

if __package__:
    from .timeline import FPS, LIVE, CARD, START, TAKES
else:
    from timeline import FPS, LIVE, CARD, START, TAKES

SR = 48000
assert SR % FPS == 0
N = (LIVE + CARD) * (SR // FPS)
END = N / SR
TITLE = LIVE / FPS
SAMPLES = Path(__file__).resolve().parents[1] / 'samples'


def at(shot, fraction=0.):
    """Camera splines in film.py reach u=1 on the last frame, inclusive."""
    return (START[shot] + fraction * (TAKES[shot][1] - 1)) / FPS


def seconds(n):
    return np.arange(n) / SR


def stereo():
    return np.zeros((N, 2), dtype=np.float64)


def rms(x):
    return np.sqrt(np.mean(x*x))


def db(x):
    return 20 * np.log10(np.maximum(1.e-12, x))


def fade(x):
    return np.sin(.5 * pi * np.clip(x, 0., 1.))**2


def band(x, lo, hi):
    return sosfilt(butter(2, (lo, hi), btype='bandpass', fs=SR, output='sos'), x, axis=0)


def texture(rng, n, lo, hi):
    y = band(rng.standard_normal(n), lo, hi)
    return y / rms(y)


def place(out, x, when, level, pan=0.):
    i = round(when * SR)
    a = max(0, -i)
    b = min(len(x), N - i)
    if b > a:
        out[i+a:i+b] += x[a:b, None] * (level * np.sqrt([1-pan, 1+pan]))


# The school song, as transcribed in ../score.py. Scale degrees, E flat, 4/4.
# Use the first sixteen and the final four bars. '+' is a raised fourth.
MELODY = (
    '1 1/ 3/ 5 5', '6 8/ 6/ 5 5', '3 3 5/ 3/ 1', '0 1/ 3/ 5-',
    '6 6 6/ 8/ 5', '3 2 3/ 2/ 1', '2 5 5/ +/ 5', '6 6 7/ 6/ 5',
    '8. 8/ 6 8', '5. 6/ 5-', '6. 6/ 5 3', '2 2/ 3/ 5-',
    '1. 1/ 1 3', '2 3/ 2/ 1-', '6. 6/ 5 3', '2 3/ 2/ 1-',
    '8 8- r', '6 6- r', '5 5 6 5', '2 3/ 2/ 1-',
)
SCALE = dict(zip('012345678+', [60, 63, 65, 67, 68, 70, 72, 74, 75, 69]))

# One line per measure. Numbers denote MIDI keys in eighth-note slots, dots
# let the sustain pedal do the work. The last chord is played separately.
PIANO = (
    '39 . 46 55 . 58 . .', '36 . 43 51 55 . 58 .',
    '43 46 51 . 58 . 55 .', '44 . 51 . 55 60 . 63',
    '41 . 48 56 . 60 63 .', '43 46 51 . 55 . 46 51',
    '41 48 53 60 63 . 60 .', '46 . 53 58 62 . 65 68',
    '36 43 51 . 55 58 63 .', '34 . 46 . 43 . 51 .',
    '44 . 51 60 . 55 63 .', '46 53 58 . 62 65 . .',
    '39 . 46 55 . . 58 .', '36 43 51 . 55 58 . .',
    '41 . 48 . 56 . 60 .', '46 . 53 62 39 . 46 55',
    '36 43 51 55 58 . 63 67', '44 51 56 60 63 . 67 70',
    '43 . 51 58 41 48 56 60', '46 . 53 62 . . . .',
)
# Sustained countermotion. The cello leaves space under the first piano
# phrase, and the upper desk steps out while the listener hears the bicycle.
CELLO = (0, 0, 51, 48, 41, 43, 48, 46, 51, 43, 44, 46, 51, 48, 41, 46, 48, 44, 43, 46)
INNER = (0, 0, 0, 55, 56, 58, 60, 62, 63, 0, 0, 58, 55, 58, 60, 62, 63, 60, 58, 56)
HIGH = (0, 0, 0, 0, 63, 0, 0, 65, 67, 0, 0, 65, 0, 0, 63, 0, 67, 63, 65, 0)
# Shape the stress and release of individual sung syllables instrumentally.
ACCENTS = (
    (1., .81, 1.01, 1.11, .83), (1.04, .98, .9, .92, .78),
    (.93, .79, 1., .92, .91), (.9, .84, .95, 1.09),
    (1., .87, .84, 1., .93), (1., .84, .91, .87, .81),
    (.91, 1., .88, .79, .97), (1., .85, 1.02, .92, .82),
    (1., .87, .81, .98), (1., .91, .94), (.95, .89, 1., .88), (.96, .92, 1., 1.08),
    (1., .83, .91, 1.), (.92, 1., .83, .92), (.97, .8, 1., .89), (.91, .98, .84, .88),
    (.96, 1.03, 0.), (.95, 1.05, 0.), (.89, .85, 1.04, .94), (.99, .96, .82, 1.04),
)
# Dynamics for the theme, the wind player, and the lower piano part.
PHRASE = (
    (.85, 0, .72), (.89, 0, .79), (.78, 0, .82), (.87, .28, .87),
    (.80, .70, 1.), (.74, .64, .84), (.78, .61, .93), (.81, .67, 1.),
    (.85, .65, .93), (.82, 0, .76), (.80, 0, .78), (.75, .53, .86),
    (.81, 0, .79), (.77, 0, .78), (.70, .51, .72), (.63, .47, .77),
    (.818, .689, .923), (.976, .82, 1.), (.92, .67, 1.), (.81, .58, .94),
)


def bars():
    """Put the held notes on the cuts, keeping a breath between phrases."""
    starts = []
    last_area = min(START[s] for s in TAKES if TAKES[s][0] == 'electronics') / FPS
    anchors = [
        (.58, [.99, .97, .98, 1.07]),
        (at('turn') - 2.53, [1., .97, .96, 1.08]),
        (at('courtview'), [1.]),
        (at('ride'), [.98, 1.02]),
        (at('third'), [1.06, 1.01, .96, .96, 1.01]),
        (at('return'), [1.]),
        (last_area, [.98, .99, .62]),
        (TITLE - .46, []),
    ]
    for (a, weights), (b, _) in zip(anchors, anchors[1:]):
        # The final interval spans only two beats. The tonic rings on into the card.
        starts.extend(a + (b-a) * np.cumsum([0] + weights[:-1]) / sum(weights))
    final = anchors[-1][0]
    return np.array(starts + [2*final-starts[-1]])


@lru_cache(None)
def source(instrument, key):
    paths = [(int(p.stem.split('-')[1]), p) for p in SAMPLES.glob(instrument+'-*.wav')]
    centre, path = min(paths, key=lambda p: (abs(p[0]-key), p[0]))
    rate, raw = wavfile.read(path)
    speed = rate / SR * 2**((key-centre)/12)
    y = np.interp(np.arange(0., len(raw)-1, speed), np.arange(len(raw)), raw)
    if instrument == 'key':
        y = band(y, 32, 8300)
        return y/rms(y[:round(SR*.255)]), .014
    if instrument == 'flute':
        y = band(y, 144, 10300)
        # Low notes in these samples speak later.
        return y/rms(y[SR//5:SR]), (.135 if centre < 69 else .047)/speed
    y = band(y, 47 if instrument == 'cello' else 104, 7900)
    # Retain the bow motion within a note while gently levelling the natural
    # long crescendo in the ensemble samples. Keep the first draw of the bow.
    step = SR//100
    energy = np.mean(y[:len(y)//step*step].reshape(-1, step)**2, axis=1)
    power = gaussian_filter1d(energy, 15)
    envelope = np.interp(np.arange(len(y))/step, np.arange(len(power)), power)
    y /= np.maximum(envelope, np.max(power)*.046)**.31
    return y/rms(y[SR//2:SR*2]), .31 if instrument == 'violin' else .206


def chamber(dry, rng):
    """Crossfeed into two different early reflection patterns and a diffuse tail."""
    wet = stereo()
    t = seconds(3*SR)
    for side in range(2):
        direct = .68*dry[:, side] + .32*dry[:, 1-side]
        hall = band(rng.standard_normal(len(t)), 134, 5900) * np.exp(-3.64*t)
        hall += .56 * band(rng.standard_normal(len(t)), 240, 2600) * np.exp(-3.14*t)
        hall *= fade((t-.026)/.037)
        hall /= np.sqrt(np.sum(hall*hall))
        for delay, gain in ((.014, .45), (.033, .41), (.056, .33), (.077, .26), (.106, .15)):
            hall[round(SR*(delay+rng.uniform(-.003, .004)))] += gain
        wet[:, side] = fftconvolve(direct, hall)[:N]
    return dry + .35*wet


def score():
    rng = np.random.default_rng(1924)
    dry = stereo()

    def play(inst, key, start, duration, gain, pan, softness=0.):
        x, lead = source(inst, key)
        attack, release = {
            'key': (.003, .64 if key < 55 else .36),
            'flute': (.051, .123),
            'cello': (.246, .44),
            'violin': (.355, .47),
        }[inst]
        skip = 0 if inst == 'key' else round(rng.uniform(0., .5*lead)*SR)
        x = x[skip:skip + round((duration+lead+release)*SR)]
        t = seconds(len(x))
        if inst == 'key':
            # Softer strokes lose more of the hammer transient.
            soft = band(x, 21, 3160 - softness*1330)
            x = x*(.59-.48*softness) + soft*(.41+.48*softness)
        if inst in ('cello', 'violin'):
            x = x * (1. + .121*np.sin(pi*t/(duration+.1)) - .14*fade((t-1.5)/.77))
        x = x * fade(t/attack) * fade((len(x)/SR-t)/release)
        place(dry, x, start-lead+rng.normal(0., .006), gain, pan)

    marks = bars()
    assert len(marks) == len(MELODY)+1 and np.all(np.diff(marks) > 0)
    for i, line in enumerate(MELODY):
        down = marks[i]
        beat = (marks[i+1] - down) / 4
        melody, flute, hand = PHRASE[i]
        q = 0
        for token, accent in zip(line.split(), ACCENTS[i], strict=True):
            beats = {'/': .5, '-': 2., '.': 1.5, '': 1.}[token[1:]]
            if token != 'r':
                key = SCALE[token[0]]
                volume = accent*(1.04 if not q else .87 if beats < 1 else 1.)
                volume *= rng.uniform(.98, 1.02)
                # Lean into the middle, then take a breath at the end of each phrase.
                push = .019*np.sin(pi*q*.5) * (1. if i%4 < 2 else -1.)
                breath = .032 if i%4 == 3 and q >= 2 and i != 19 else 0.
                strike = down + beat*q + push + breath + (.013 if q%1 else 0.)
                sustained = beats*beat
                last = (i == 19 and q == 2)
                play('key', key, strike, 3.15 if last else sustained+.092,
                     .56*volume*melody, -.076 + .009*(key-63), 1.16-melody*accent)
                if flute and (i != 3 or q == 2):
                    held = .83 if q+beats == 4 else .93
                    play('flute', key, strike+.012, sustained*held, .308*volume*flute, .32)
                if (i in (8, 16, 17) and q <= 1) or (i in (3, 11) and q == 2):
                    play('key', key+12, strike+.027, sustained+.29, .085*volume, .26, .86)
            q += beats
        assert q == 4
        for j, token in enumerate(PIANO[i].split()):
            if token == '.':
                continue
            key = int(token)
            height = np.clip((key-39.)/26., 0., 1.)
            volume = (.235 if not j else .155-.052*height) * hand
            start = down + beat*j/2 + (.022 if j%2 else -.015)
            sustain = min((4.-j/2)*beat, 1.78 - height*.63)
            if i == 19:
                sustain = (2.-j/2)*beat
            play('key', key, start, sustain, volume*rng.uniform(.89, 1.06),
                 -.32+height*.36, .73)
        hold = beat*(1.88 if i in (15, 18, 19) else 3.89)
        for instrument, key, level, pan, offset in (
            ('cello', CELLO[i], .164, .44, .018),
            ('violin', INNER[i], .113, -.51, .049),
            ('violin', HIGH[i], .081, -.32, .133)
        ):
            if key:
                play(instrument, key, down+offset, hold, hand*level, pan)
        if i in (15, 18):
            play('cello', 39 if i == 15 else 41, down+2*beat, 1.95*beat, .138*hand, .44)
            play('violin', 58 if i == 15 else 56, down+2*beat+.05, 1.86*beat, .083, -.51)

    tonic = .5*(marks[-1] + marks[-2])
    for j, key in enumerate((39, 46, 55, 58, 67, 70, 77)):
        play('key', key, tonic-.189+.081*j, 3.48, .245*.808**j, -.29+.087*j, .66)
    for inst, key, level, pan in (('cello', 39, .162, .44), ('violin', 58, .099, -.51),
                                  ('violin', 67, .078, -.32)):
        play(inst, key, tonic, 2.18, level, pan)
    play('key', 75, tonic+.94, 2.36, .122, .17, .89)
    y = chamber(dry, rng)
    t = seconds(N)
    # A shallow dip for the turning head and the bell, then a taper on the held chord.
    y *= (1-.125 * fade((t-at('ride')+.45)/.81)*fade((at('third')+.26-t)/.82))[:, None]
    y *= (1-.76 * fade((t-tonic-.37)/2.44))[:, None]
    return y / rms(y)


# Approximate listening positions for two stands of trees per shot, in scene
# metres. The last four numbers shape the sound as the camera moves away from
# a crown, enters a portico, or looks back across the road.
TREES = {
    'gate': ((-10.6, -20.36), (13.78, 6.27), (1.06, .78, .42, 1.16)),
    'dial': ((-4.9, 125.19), (49.4, 125.19), (.44, .36, .46, .60)),
    'hall': ((-4.9, 205.7), (49.4, 216.29), (.62, .75, .56, .83)),
    'turn': ((32.58, 143.61), (-16., 160.), (1.26, .95, .98, .74)),
    'library': ((32.58, 143.61), (18.1, 125.43), (.88, 1.04, .73, .36)),
    'courtview': ((-9., 34.), (30., 68.), (.68, .57, .62, .72)),
    'ride': ((-1.2, -79.), (13., -69.), (1.03, 1.12, .96, .91)),
    'third': ((27.77, -38.), (27.77, -51.), (.82, .69, .52, .55)),
    'court': ((27.77, -51.), (27.77, -67.), (.61, .7, .58, .71)),
    'bfront': ((120., 12.), (112.76, -8.), (1.03, .94, .78, .85)),
    'six': ((132., -4.), (132.13, -28.97), (.66, .59, .31, .16)),
    'return': ((112.76, -7.), (120., 12.), (.27, .46, .57, .84)),
    'marker': ((28.5, -27.2), (35.58, -21.8), (1.13, 1.23, 1., .93)),
    'rohm': ((-17., -43.), (35.58, -21.8), (.73, .62, 1., .86)),
}


def breeze(t, xy):
    """Vector form of arbour.breeze, so building audio needs no bpy."""
    x, y = xy
    u = t - .173*(.75*x + .65*y)
    return (.71 + .28*np.sin(1.661*u + .127*y) + .27*np.sin(2.871*u + .252*x)
            + .21*np.sin(4.93*u - .14*y) + .11*np.sin(7.161*u + .25*x)
            + .068*np.sin(9.213*u))


def modulation(rng, time, hz):
    n = max(3, int(time[-1]*hz)+2)
    return np.interp(time, np.linspace(0., time[-1], n), rng.uniform(-1., 1., n))


def scuff(out, rng, when, pan, gain, spread):
    """A short gathering and scattering of dry leaves on hard ground."""
    # A brief drag between the brittle transients.
    t = seconds(round(4.7*spread*SR))
    drag = texture(rng, len(t), 738, 4710)
    drag *= np.exp(-((t/spread-2.35)/1.11)**2) * (1+.61*modulation(rng, t, 69))
    drag *= fade(t/.019)*fade((t[-1]-t)/.028)
    place(out, drag, when-2.35*spread, .312*gain, pan)
    for _ in range(17):
        t = seconds(rng.integers(975, 5630))
        x = texture(rng, len(t), rng.uniform(925, 3300), rng.uniform(4560, 10100))
        x *= fade(t/rng.uniform(.0018, .015)) * np.exp(-t*rng.uniform(39, 109))
        x *= fade((t[-1]-t)/.006)
        offset = np.clip(rng.normal(), -2., 2.)
        place(out, x, when+offset*spread, gain*rng.uniform(.23, .70), pan+offset*.066)


def air():
    rng = np.random.default_rng(410)
    out = stereo()
    t = seconds(N)
    # Diffuse air and much more localised, faster clusters of foliage. Shape
    # gain at the frame rate, then interpolate and overlap the two sides of cuts.
    ground = .042*texture(rng, N, 56, 231) + .023*texture(rng, N, 247, 770)
    out += (ground*(1 + .22*modulation(rng, t, 1.08)))[:, None]
    for side in range(2):
        energy = np.zeros(LIVE + CARD)
        for shot, (_, frames) in TAKES.items():
            left, right, curve = TREES[shot]
            f = np.arange(frames)
            env = np.interp(f/(frames-1), (0., .34, .66, 1.), curve)
            gust = np.maximum(.08, breeze(f/FPS, (left, right)[side]))
            energy[START[shot]:START[shot]+frames] = env*(.32+.71*gust)
        energy[LIVE:] = energy[LIVE-1]*fade(1.-np.arange(CARD)/(1.42*FPS))
        energy = gaussian_filter1d(energy, .114*FPS)
        gain = np.interp(t, np.arange(len(energy))/FPS, energy)
        slow = .93+.29*modulation(rng, t, 3.44)
        veil = .057*texture(rng, N, 129, 595) + .031*texture(rng, N, 565, 1980)
        veil += .03*texture(rng, N, 1450, 5100) * slow
        veil += .012*texture(rng, N, 4400, 9400) * (1+.61*modulation(rng, t, 14))
        out[:, side] += veil*gain*slow
        # Clumps on one side of the track respond to the same local gust.
        for _ in range(round(TITLE*14)):
            k = rng.integers(LIVE)
            if energy[k] < rng.uniform(.15, .83):
                continue
            u = seconds(rng.integers(1800, 6700))
            foliage = texture(rng, len(u), rng.uniform(970, 2700), rng.uniform(4500, 9600))
            foliage *= fade(u/.012)*fade((u[-1]-u)/.027)*np.exp(-u*25)
            place(out, foliage, k/FPS, .036*energy[k], (-1 if side == 0 else 1)*rng.uniform(.3, .93))

    # Match the two hops in each animation in understory._tumble. The second
    # contact carries more grit because the blade then slides along the ground.
    for shot, x, y, start, stop, pan, gain in (
        ('gate', -.58, -4.31, 4, 28, .09, .083),
        ('gate', -1.66, 8.38, 79, 106, -.13, .123),
        ('turn', 8.72, 143.19, 21, 46, -.29, .066),
        ('library', 29.68, 112.34, 79, 105, .17, .076),
        ('ride', 9.28, -69.58, 23, 50, -.33, .076),
        ('ride', 8.76, -56.76, 71, 98, -.53, .063),
    ):
        f = np.arange(start, stop+1)
        gust = np.maximum(.18, breeze(f/FPS, (x, y)))
        progress = np.cumsum(gust * np.maximum(0., np.sin(pi*(f-start)/(stop-start)))**.65)
        for phase, weight in ((1/1.75, .51), (.57+1/2.35, 1.)):
            tap = np.interp(phase, progress/progress[-1], f)
            if tap < TAKES[shot][1]:
                scuff(out, rng, at(shot)+tap/FPS, pan, gain*weight, .057)
    for shot, u, pan, level in (
        ('gate', .81, -.73, .11), ('dial', .85, .64, .061),
        ('turn', .15, .71, .10), ('library', .33, .68, .108),
        ('ride', .59, .77, .118), ('court', .67, -.59, .089),
        ('bfront', .23, -.73, .085), ('return', .66, .63, .087),
        ('marker', .46, .64, .137), ('rohm', .82, .76, .115),
    ):
        if shot in TAKES:
            scuff(out, rng, at(shot, u), pan, level, .142)
    out *= fade((TITLE+1.68-t)/1.68)[:, None]
    return out


def steps():
    rng = np.random.default_rng(912)
    out = stereo()
    # At the faster moving viewpoints only suggest a few nearby passing steps.
    # For the Sixth, the 48 rad vertical bob in academic.camera has a minimum
    # at 3*pi/2 every cycle. The stone return grows as the path nears the doors.
    events = []
    for k in range(10):
        u = .052 + .094*k
        arch = np.exp(-((u-.592)/.124)**2)
        events.append((at('gate', u), -.29+.35*u, .194+.176*arch, arch))
    for shot, phase, spacing, count, level in (
        ('library', .162, .104, 8, .39), ('third', .156, .191, 5, .43),
    ):
        for k in range(count):
            u = phase+k*spacing
            events.append((at(shot, u), .32-u*.42, level, .14+u*.32))
    for k in range(7):
        u = (1.5*pi+tau*k)/48
        events.append((at('six', u), -.04, .65-.09*u, .31+.64*fade((u-.23)/.49)))
    events += [(at('return', .09), -.29, .41, .77), (at('return', .32), -.33, .28, .5)]
    # Two decorrelated tails for the small reflections under the stone lintel.
    tail = []
    rt = seconds(round(SR*.72))
    for _ in range(2):
        ir = band(rng.standard_normal(len(rt)), 127, 4260)
        ir *= fade((rt-.024)/.035) * np.exp(-rt*9.72)
        tail.append(ir / np.sqrt(np.sum(ir*ir)))
    for k, (time, pan, gain, room) in enumerate(events):
        time += rng.uniform(-.016, .014)
        pan += (-1)**k * .128
        gain *= rng.uniform(.84, 1.09)*(1.06 if k%2 else .935)
        t = seconds(round(SR*.34))
        # Flex of shoe, heel, then a lighter toe and granular sole friction.
        heel = texture(rng, len(t), 83, 223)*np.exp(-t*30)
        heel += .44*texture(rng, len(t), 373, 872)*np.exp(-t*46)
        f = rng.uniform(108., 151.)
        heel += .52*np.sin(tau*(f*t-213*t**2))*np.exp(-t*34)
        sound = .91*heel*fade(t/rng.uniform(.007, .011))
        toe = np.maximum(0., t-rng.uniform(.047, .106))
        sound += .43*texture(rng, len(t), 129, 513)*fade(toe/.011)*np.exp(-toe*32)
        grit = texture(rng, len(t), 1190, 4790)*(1+.7*modulation(rng, t, 210))
        sound += grit*(.23*fade(t/.004)*np.exp(-t*62)+.245*fade(toe/.017)*np.exp(-toe*24))
        if k%5 in (1, 3, 4):
            # A light scrape just before contact, varied to avoid a drum pattern.
            lead = rng.uniform(.074, .128)
            brush = texture(rng, len(t), 510, 3250)*(1.+.75*modulation(rng, t, 126))
            brush *= np.exp(-((t-.052)/.034)**2)*fade(t/.028)
            place(out, brush, time-lead, gain*rng.uniform(.063, .128), pan-.09)
        sound *= fade((t[-1]-t)/.022)
        place(out, sound, time, gain, pan)
        bounce = band(sound, 181, 3850)
        for delay, level, direction in ((.017, .38, .55), (.039, .29, -.66), (.081, .18, .23)):
            place(out, bounce, time+delay+rng.uniform(-.003, .003), gain*room*level, direction)
        if room > .1:
            for side, ir in enumerate(tail):
                place(out, fftconvolve(bounce, ir), time, .42*gain*room, side*2-1)
    return out


def joins():
    """Invert the Y motion in avenue.camera for the panel joints in avenue.road."""
    # Wheel centres from ../qingju.campus_cycle. Assume the rider's eye is
    # 113 mm forward of the midpoint. Ignore the small lateral drift in X.
    eye, halfbase = .113, .539
    for y in range(-90, -61, 5):
        front = at('ride', (y + 90.5 + eye - halfbase)/28.8)
        back = at('ride', (y + 90.5 + eye + halfbase)/28.8)
        yield y, front, back


def wheels():
    rng = np.random.default_rng(728)
    out = stereo()
    start = at('ride')
    duration = at('ride', 1.)-start
    speed = 28.8/duration
    rev = speed/(tau*.318)
    lead = .42
    t = seconds(round((duration + lead + .36)*SR))
    time = t-lead
    roll = fade(t/lead) * fade((duration+.26-time)/.48)
    # Tread, low structure-borne sound and the slipstream by each ear.
    tread = texture(rng, len(t), 120, 435)
    tread += .51*texture(rng, len(t), 643, 2720)
    tread += .26*texture(rng, len(t), 2640, 5450)
    tread *= 1+.096*np.sin(tau*rev*time)+.24*modulation(rng, t, 12)
    place(out, tread*roll, start-lead, .129, -.045)
    for p in (-.91, .91):
        slip = .064*texture(rng, len(t), 63, 206)+.029*texture(rng, len(t), 340, 1330)
        slip *= (1+.45*modulation(rng, t, 3.1))*roll
        place(out, slip, start-lead, .71, p)

    # The front and rear tyres find the same seam in succession. Small variations
    # in seal height and a loose basket give each joint a different weight.
    for (_, front, rear), height in zip(joins(), (.64, .93, .72, 1., .61, .83)):
        for when, gain, pan in ((front, .52, -.08), (rear, .43, .095)):
            u = seconds(round(.18*SR))
            knock = texture(rng, len(u), 92, 275)
            knock += .72*np.sin(tau*(rng.uniform(138., 176.)*u-329*u*u))
            knock *= np.exp(-u*46)
            grit = texture(rng, len(u), 955, 4520)*np.exp(-u*93)
            place(out, (knock+.62*grit)*fade(u/.0029)*fade((u[-1]-u)/.017), when,
                  gain*height, pan)
        rattle = [.024, .049, .067] if height > .75 else [.02]
        for lag in rattle:
            tick = texture(rng, len(u), 1160, 3710)
            tick += 1.15*np.sin(tau*rng.uniform(1760., 2010.)*u)
            place(out, tick*fade(u/.0007)*np.exp(-u*171), front+lag, .15*height, .16)

    # Two spells of coasting, with a gentle stop as the rider pedals again.
    for a, b, peak in ((-.043, .25, .182), (.49, .984, .197)):
        k = 0
        s = duration*a
        while s < duration*b:
            u = seconds(round(.044*SR))
            gain = peak*fade((s-duration*a)/.113)*fade((duration*b-s)/.174)
            gain *= (.97+.31*np.sin(tau*k/18))*rng.uniform(.45, 1.24)
            mode = np.sin(tau*rng.uniform(2150, 2390)*u)
            ratchet = .74*mode + texture(rng, len(u), 1250, 7370)
            ratchet *= fade(u/.00053)*np.exp(-u*rng.uniform(310, 490))
            ratchet += .22*np.sin(tau*3667*u)*fade(u/.00045)*np.exp(-u*233)
            place(out, ratchet, start+s, gain, .18-.42*min(1., s/duration))
            s += rng.uniform(.951, 1.062)/(18*rev)
            k += 1
    return out


def bell():
    # A mechanical lever and two strikes on the same shell. Beating between
    # split modes survives into the decay. The far wall answers from the left.
    out = stereo()
    rng = np.random.default_rng(408)
    onset = at('ride', .286)
    t = seconds(round(2.3*SR))
    for lag, gain in ((0., .559), (.176, .376)):
        ring = np.zeros_like(t)
        for hz, amp, decay in ((1240., 1., 2.79), (1245.36, .53, 3.01),
                               (1720., .21, 10.13), (2927., .56, 5.63),
                               (2940., .25, 6.1), (4610., .396, 6.61),
                               (4701., .13, 9.17), (6523., .22, 15.91),
                               (8596., .103, 18.62)):
            ring += amp*np.sin(tau*hz*t+rng.uniform(-.73, .72))*np.exp(-decay*t)
        ring *= fade(t/.00061)*fade((t[-1]-t)/.11)
        strike = onset+lag
        click = texture(rng, len(t), 658, 3400)*fade(t/.0013)*np.exp(-t*111)
        click += texture(rng, len(t), 110, 425)*fade(t/.003)*np.exp(-t*48)
        place(out, click, strike-.027, .46*gain, -.246)
        scrape = texture(rng, len(t), 1260, 6910)*fade(t/.0004)*np.exp(-t*221)
        place(out, ring+scrape*.53, strike, gain, -.23)
        for delta, echo, pan, speed in ((.031, .18, .83, .998), (.113, .132, -.71, .988)):
            x = np.interp(t*speed, t, ring)
            place(out, band(x, 811, 4900), strike+delta, gain*echo, pan)
    return out


def loudness(x):
    """Integrated loudness for stereo at 48 kHz. K weighting, 400 ms blocks."""
    k = [
        [1.53512485958697, -2.69169618940638, 1.19839281085285, 1., -1.69065929318241, .73248077421585],
        [1., -2., 1., 1., -1.99004745483398, .99007225036621],
    ]
    weighted = sosfilt(k, x, axis=0)
    energy = np.sum(weighted**2, axis=1)
    stride = SR//10
    means = energy[:len(x)//stride*stride].reshape(-1, stride).mean(axis=1)
    blocks = np.convolve(means, np.full(4, .25), mode='valid')
    blocks = blocks[blocks > 10**((-70+.691)/10)]
    blocks = blocks[blocks > np.mean(blocks)*.1]
    return -.691 + 10*np.log10(np.mean(blocks))


def master(layers):
    t = seconds(N)
    mix = sum(layers)
    mix *= (fade(t/.218)*fade((END-.048-t)/.74))[:, None]
    gain = 10**((-16.4-loudness(mix))/20)
    # Stereo-linked gain, sampled at 1 ms with lookahead. Usually only a
    # handful of downbeats need the extra headroom before AAC encoding.
    stride = SR//1000
    peak = np.max(abs(mix), axis=1)
    peak = np.maximum.reduceat(peak, np.arange(0, len(peak), stride))
    local = maximum_filter1d(peak, 49)
    reduction = np.maximum(0., db(gain*local)+2.92)
    reduction = gaussian_filter1d(reduction, 7)
    print('Max gain reduction %.2f dB' % np.max(reduction))
    mix *= (gain * 10**(-np.interp(t*1000, np.arange(len(reduction)), reduction)/20))[:, None]
    print('Mix %.2f LUFS, sample peak %.2f dBFS' % (loudness(mix), db(np.max(abs(mix)))))
    assert np.max(abs(mix)) < .92 and len(mix) == N
    return mix, gain


def render(path, stems=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    print('Stereo 48 kHz, %d frames, %.6f s, %d samples' % (LIVE+CARD, END, N))
    print('Panel joins (Y, front, rear) in local ride frames:')
    for y, a, b in joins():
        print('%3d  %6.2f  %6.2f' % (y, (a-at('ride'))*FPS, (b-at('ride'))*FPS))
    layers = [score(), air(), steps(), wheels(), bell()]
    output, gain = master(layers)
    for layer, name in zip(layers, ('score', 'air', 'steps', 'wheels', 'bell')):
        print('%-7s  %.2f dB RMS relative to score' % (name, db(rms(layer)/rms(layers[0]))))
        if stems:
            wavfile.write(path.with_name(path.stem+'-'+name+'.wav'), SR, (gain*layer).astype('f'))
    wavfile.write(path, SR, output.astype('f'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--stems', action='store_true', help='also write separate pre-master parts')
    args = parser.parse_args()
    render(args.output, args.stems)
