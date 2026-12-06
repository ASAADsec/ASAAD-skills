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
for w, a in [('u', 1), ('xabar', 0), ('testlarda', 0), ('ikkinchisi', 0), ('u', 12.5), ('natijaga', 0), ('va', 19.5), ('u', 21), ('aniqligini', 0)]:
    ev.append([round(at(w, a) - 0.05, 3), 'swish'])
for w in ('graphify', 'codeburn', 'ponytail'): ev.append([round(at(w) + 0.1, 3), 'pop'])
for w, a, k, d in [('hammasini', 5, 'pop', 0), ('hojat', 0, 'click', 0), ('nazorat', 0, 'click', -0.1), ('nazorat', 0, 'click', 0.25),
                   ('olasiz', 0, 'pop', 0), ('outputini', 0, 'swish', 0), ('yaxshilaydi', 0, 'pop', 0)]:
    ev.append([round(at(w, a) + d, 3), k])
tt = at('testlarda')
ev += [[round(tt + 0.3 + i * 0.3, 3), 'tick'] for i in range(5)]
tu = at('u', 12.5)
ev += [[round(tu + 0.1 + i * 0.3, 3), 'tick'] for i in range(4)]
tk = at('kamaytiradi')
ev.append([round(tk, 3), 'ding'])
te = tk + 0.75
ev += [[round(te, 3), 'swish'], [round(te + 1.0, 3), 'click'], [round(te + 1.3, 3), 'click']]
ev.sort()
json.dump(ev, open('sfx_events.json', 'w'), indent=0)
print(len(ev))
