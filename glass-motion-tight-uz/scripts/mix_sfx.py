# mix_sfx.py <voice.mp4|wav> <sfx_events.json> <sfx_dir> <out.wav>
# sfx_events.json: [[time_s, "pop"|"click"|"tick"|"swish"|"ding"], ...] on the cut timeline.
# Cues sit ~8-12 dB under the voice (levels below are dBFS peak per cue); the mix is never louder than the voice peak.
import json, sys, subprocess, os, tempfile, numpy as np, soundfile as sf
src, ev_path, sfx_dir, out = sys.argv[1:5]
SR = 48000
tmp = os.path.join(tempfile.mkdtemp(), 'voice.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vn', '-ac', '2', '-ar', str(SR), tmp], check=True)
v, _ = sf.read(tmp, dtype='float32')
CUE = {'pop': ('ui-pop', -30), 'click': ('ui-click', -33), 'tick': ('typing-tick', -38),
       'swish': ('zoom-swish', -34), 'ding': ('clean-ding', -29)}
fx = np.zeros(len(v), dtype=np.float32)
for t, k in json.load(open(ev_path)):
    f, db = CUE[k]; s, sr = sf.read(os.path.join(sfx_dir, f + '.wav'), dtype='float32')
    if s.ndim > 1: s = s.mean(1)
    s = s / max(1e-9, np.abs(s).max()) * 10**(db/20)
    i = int(t * SR); s = s[:max(0, len(fx) - i)]; fx[i:i+len(s)] += s
mix = v + fx[:, None]; pk = np.abs(mix).max(); vp = np.abs(v).max()
if pk > vp: mix *= vp / pk
sf.write(out, mix, SR)
print('mixed %d cues; voice peak %.1f dBFS' % (len(json.load(open(ev_path))), 20*np.log10(vp)))
