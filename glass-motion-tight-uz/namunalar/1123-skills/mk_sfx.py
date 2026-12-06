import json, re
W = json.load(open('words_cut.json', encoding='utf-8'))
nz = lambda s: re.sub(r'[^\w]', '', s.lower().replace('ʻ', '').replace('ʼ', ''))
def at(word, after=0.0):
    k = nz(word)
    for w in W:
        if w['start'] >= after - 0.01 and nz(w['w']).startswith(k):
            return w['start']
    raise SystemExit('missing ' + word)
ev = [[0.0, 'pop']]
swish = [('claude', 0), ('natijada', 0), ('github', 0), ('ikkinchisi', 0), ('u', 7.0), ('subtitr', 8), ('va', 11.4),
         ('uchinchisi', 0), ('hammasi', 13.5), ('bu', 17), ('tortinchisi', 0), ('dizayn', 20.8), ('kadrini', 0),
         ('beshinchisi', 0), ('bu', 28), ('beshalasini', 0), ('skillar', 38), ('olish', 0), ('koproq', 0)]
for w, a in swish: ev.append([round(at(w, a) - 0.05, 3), 'swish'])
for w in ('hyperframes', 'remotion', 'taste', 'impeccable', 'emil'): ev.append([round(at(w) + 0.1, 3), 'pop'])
for w, a, k in [('chiqadi', 0, 'click'), ('hammasini', 10, 'click'), ('tekin', 0, 'pop'), ('xil', 0, 'pop'),
                ('qutuladi', 0, 'click'), ('qiyshiq', 0, 'click'), ('togirlaydi', 0, 'click'), ('silliqlik', 0, 'click'),
                ('tezlik', 0, 'click'), ('chiroyli', 0, 'click'), ('joyladim', 0, 'pop'), ('qoldiring', 0, 'click'),
                ('obuna', 45, 'click'), ('unutmang', 0, 'click')]:
    ev.append([round(at(w, a) + (0.3 if k == 'click' and w in ('silliqlik', 'tezlik', 'chiroyli') else 0), 3), k])
t62 = at('62')
ev += [[round(t62 + i * 0.3, 3), 'tick'] for i in range(4)]
tb = at('beshalasini'); to = at('ornatsangiz')
ev += [[round(tb + 0.4 + i * 0.3, 3), 'tick'] for i in range(int((to - tb) / 0.3))]
tv = at('video', 41)
ev += [[round(tv + i * 0.12, 3), 'tick'] for i in range(3)]
ev.append([round(to + 0.25, 3), 'ding'])
ev.sort()
json.dump(ev, open('sfx_events.json', 'w'), indent=0)
print(len(ev), ev[-6:])
