# refine_words.py <words.json> <silencedetect_log.txt> <audio16k.wav> <words_refined.json>
# Parakeet word ends often run through the following pause, so word gaps look like 0s and
# silence_cut finds nothing to cut. Clamp word bounds to ffmpeg silencedetect intervals and the
# clip's energy onset/offset so real pauses show up as gaps.
import json, re, sys, soundfile as sf, numpy as np
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
wj, sil_log, wav, out = sys.argv[1:5]
words = json.load(open(wj, encoding='utf-8')); txt = open(sil_log, encoding='utf-8', errors='replace').read()
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', txt)]
en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', txt)]
for ss, se in zip(st, en):
    for w in words:
        if w['start'] < ss < w['end']: w['end'] = round(ss, 3)
        if ss <= w['start'] < se: w['start'] = round(se, 3)
        if w['end'] < w['start']: w['end'] = w['start'] + 0.05
a, sr = sf.read(wav, dtype='float32')
hop = int(0.01 * sr)
rms = np.array([np.sqrt(np.mean(a[i:i+hop]**2)) for i in range(0, len(a) - hop, hop)])
db = 20 * np.log10(rms + 1e-9)
on = np.argmax(db > -35) * 0.01; off = (len(db) - np.argmax(db[::-1] > -35)) * 0.01
words[0]['start'] = max(words[0]['start'], round(on, 3)); words[-1]['end'] = min(words[-1]['end'], round(off, 3))
json.dump(words, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
gaps = [(words[i]['w'], round(words[i+1]['start'] - words[i]['end'], 2)) for i in range(len(words)-1) if words[i+1]['start'] - words[i]['end'] > 0.1]
print('speech %.2f-%.2f; gaps > 0.1s:' % (on, off), gaps)
