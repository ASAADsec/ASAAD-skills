# check_cuts.py <audio16k.wav> <segments.json>: level at every cut point (should be far below speech, e.g. < -45 dB)
import json, sys, soundfile as sf, numpy as np
a, sr = sf.read(sys.argv[1], dtype='float32'); segs = json.load(open(sys.argv[2]))
def db(t, w=0.03):
    i = int(t * sr); x = a[max(0, i - int(w*sr)):i + int(w*sr)]
    return 20 * np.log10(np.sqrt(np.mean(x**2)) + 1e-9) if len(x) else -200
print('clip RMS %.1f dB' % (20*np.log10(np.sqrt(np.mean(a**2)))))
bad = 0
for s in segs:
    a0, a1 = db(s['src'][0]), db(s['src'][1]); flag = '  <-- check' if max(a0, a1) > -45 else ''
    bad += bool(flag); print(s['src'], 'start %.1f dB  end %.1f dB%s' % (a0, a1, flag))
print('joints to widen pad on:', bad)
