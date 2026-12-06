# make_sfx.py <out_dir>: synthesizes the quiet Apple-style UI cues (48 kHz mono WAV, peak-normalized).
# The skill ships these files in assets/sfx; rerun only to regenerate or tweak them.
import numpy as np, soundfile as sf, sys, os
SR = 48000; out = sys.argv[1]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(7)
def env(n, a=0.002, d=0.08):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def norm(s): return (s / np.abs(s).max() * 0.9).astype(np.float32)
def pop():
    n = int(.16*SR); t = np.arange(n)/SR; f = 620 + 520*np.exp(-t/0.018)
    return norm(np.sin(2*np.pi*np.cumsum(f)/SR) * env(n, .0015, .035))
def click():
    n = int(.05*SR); t = np.arange(n)/SR
    return norm(0.6*np.sin(2*np.pi*2300*t)*env(n, .0005, .006) + 0.4*rng.standard_normal(n)*env(n, .0003, .003))
def tick():
    n = int(.03*SR); t = np.arange(n)/SR
    return norm(np.sin(2*np.pi*3200*t)*env(n, .0003, .004) + 0.3*rng.standard_normal(n)*env(n, .0002, .002))
def swish():
    n = int(.36*SR); t = np.arange(n)/SR; x = rng.standard_normal(n); y = np.zeros(n); a = 0.0
    al = 1 - np.exp(-2*np.pi*(400 + 2600*np.sin(np.pi*t/t[-1])**2)/SR)
    for i in range(n): a += al[i]*(x[i]-a); y[i] = a
    return norm(y * np.clip(np.sin(np.pi*t/t[-1]), 0, 1)**1.6)
def ding():
    n = int(1.1*SR); t = np.arange(n)/SR
    return norm((np.sin(2*np.pi*1318.5*t) + .45*np.sin(2*np.pi*2637*t)*np.exp(-t/.15) + .25*np.sin(2*np.pi*1975.5*t))*env(n, .002, .35))
for name, fn in [('ui-pop', pop), ('ui-click', click), ('typing-tick', tick), ('zoom-swish', swish), ('clean-ding', ding)]:
    sf.write(os.path.join(out, name + '.wav'), fn(), SR); print('wrote', name)
