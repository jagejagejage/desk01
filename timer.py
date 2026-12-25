import math, sys, time
import pifaceio

board = pifaceio.PiFace()
presets = {8: 5, 4: 10, 2: 15, 1: 30}
test = '--test' in sys.argv
state = 'idle'
end = duration = preview = finished = 0
selected = 0
raw = stable = 0
changed = time.monotonic()
pressed = 0
pressed_at = 0
last = None
shutdown_at = None
combo_latched = False

def bar(n):
    return ((1 << n) - 1) << 2

print('DESK//01 ready. Test mode:', test, flush=True)
board.write(0)
try:
    for light in [4,8,16,32,64,128,252,0]:
        board.write(light)
        time.sleep(.22 if light != 252 else .7)
    while True:
        now = time.monotonic()
        value = board.read() & 15
        if value == 3:
            combo_latched = True
            if shutdown_at is None:
                shutdown_at = now
            if now - shutdown_at >= 5:
                print('Safe shutdown requested', flush=True)
                for light in [252,120,48,0]:
                    board.write(light)
                    time.sleep(.5)
                raise SystemExit(42)
        else:
            shutdown_at = None
        if combo_latched:
            raw = stable = value
            pressed = 0
            if value == 0:
                combo_latched = False
        if value != raw:
            raw, changed = value, now
        if raw != stable and now - changed >= .05:
            stable = raw
            if stable in presets:
                pressed, pressed_at = stable, now
            elif stable == 0 and pressed:
                if state == 'done':
                    state = 'idle'
                elif state == 'idle':
                    minutes = presets[pressed]
                    duration = minutes * (1 if test else 60)
                    selected = [5, 10, 15, 30].index(minutes) + 1
                    end = now + duration
                    preview = now + .6
                    state = 'running'
                    print('Started:', minutes, flush=True)
                pressed = 0
            elif stable not in presets:
                pressed = 0
        if pressed and stable == pressed and now - pressed_at >= 1.2:
            state, pressed = 'idle', 0
            print('Cancelled', flush=True)
        if state == 'running' and now >= end:
            state, finished = 'done', now
            print('TIME UP!', flush=True)
        if state == 'running':
            remaining = end - now
            n = max(1, min(6, math.ceil(6 * remaining / duration)))
            mask = bar(selected) if now < preview else bar(n)
            if now >= preview and remaining <= min(60, duration / 5):
                if int(now * 2) % 2:
                    mask &= ~(1 << (n + 1))
        elif state == 'done':
            pattern = [4,12,28,60,124,252,248,240,224,192,128,0,84,168,84,168,252,0]
            mask = pattern[int((now - finished) / .35) % len(pattern)]
        else:
            mask = 0
        if mask != last:
            board.write(mask)
            last = mask
        time.sleep(.04)
except KeyboardInterrupt:
    pass
finally:
    board.write(0)
