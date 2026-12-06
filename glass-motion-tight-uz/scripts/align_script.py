# align_script.py <words.json> <script.txt> <words_aligned.json>
# Foydalanuvchi bergan aniq matnni (ssenariy) whisper so'z vaqtlariga joylaydi. O'zbekcha ASR xato qiladi,
# matn esa to'g'ri: so'zlar matndan, vaqtlar whisperdan olinadi. Mos kelmagan bo'laklarda vaqt harf soniga
# qarab taqsimlanadi; matnda yo'q (ortiqcha) ASR so'zlarining vaqti oldingi so'zga qo'shiladi, shunda
# silence_cut ularning ovozini "jimlik" deb kesib tashlamaydi.
import json, os, re, sys, difflib
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from transcribe_uz import uz_norm

wj, sj, out = sys.argv[1:4]
asr = json.load(open(wj, encoding='utf-8'))
script = uz_norm(open(sj, encoding='utf-8-sig').read()).split()
key = lambda s: re.sub(r"[^\w]", '', s.lower().replace('ʻ', '').replace('ʼ', ''))
ops = difflib.SequenceMatcher(None, [key(w['w']) for w in asr], [key(s) for s in script], autojunk=False).get_opcodes()
res, stats = [], {'equal': 0, 'replace': 0, 'insert': 0, 'delete': 0}

def spread(toks, t0, t1):
    n = sum(len(t) for t in toks) or 1; t = t0
    for tk in toks:
        d = (t1 - t0) * len(tk) / n
        res.append({'w': tk, 'start': round(t, 3), 'end': round(t + d, 3)}); t += d

def fuzzy(i1, i2, j1, j2):
    # almashtirilgan bo'lak ichida o'xshash so'zlarni juftlaydi (skilni ~ skillni, yukilaysas ~ yuklaysiz):
    # juftlar ASR vaqtini oladi, juftsiz matn so'zlari qo'shni juftlar orasidagi vaqtga harf soni bo'yicha yoyiladi
    A, B = asr[i1:i2], script[j1:j2]
    sim = lambda a, b: difflib.SequenceMatcher(None, key(a), key(b)).ratio()
    S = [[0.0] * (len(B) + 1) for _ in range(len(A) + 1)]
    for a in range(1, len(A) + 1):
        for b in range(1, len(B) + 1):
            r = sim(A[a-1]['w'], B[b-1])
            S[a][b] = max(S[a-1][b], S[a][b-1], S[a-1][b-1] + r if r >= 0.5 else -1)
    pairs, a, b = {}, len(A), len(B)
    while a and b:
        r = sim(A[a-1]['w'], B[b-1])
        if r >= 0.5 and S[a][b] == S[a-1][b-1] + r: pairs[b-1] = a-1; a -= 1; b -= 1
        elif S[a][b] == S[a-1][b]: a -= 1
        else: b -= 1
    used = set(pairs.values())
    b, t_prev, n0 = 0, A[0]['start'], len(res)
    while b < len(B):
        if b in pairs:
            a = pairs[b]; t0 = A[a]['start']
            # oldidagi juftsiz ASR so'z shu so'zning boshi ("1." + "qadam" -> "1-qadam:")
            if a > 0 and a - 1 not in used and (b == 0 or b - 1 in pairs): t0 = A[a-1]['start']
            res.append({'w': B[b], 'start': t0, 'end': A[a]['end']}); t_prev = A[a]['end']; b += 1; continue
        e = b
        while e < len(B) and e not in pairs: e += 1
        t_next = A[pairs[e]]['start'] if e < len(B) else A[-1]['end']
        if t_next - t_prev < 0.12 * (e - b) and len(res) > n0:
            # oraliq yo'q: bitta ASR so'z ikki so'zni yutgan ("tayorqala" = "tayyor qilib"), oldingi so'z bilan bo'lishamiz
            p = res.pop(); spread([p['w']] + B[b:e], p['start'], max(t_next, p['end']))
        else:
            spread(B[b:e], t_prev, max(t_next, t_prev + 0.05 * (e - b)))
        t_prev = res[-1]['end']; b = e

for op, i1, i2, j1, j2 in ops:
    stats[op] += max(i2 - i1, j2 - j1)
    if op == 'equal':
        for a, s in zip(asr[i1:i2], script[j1:j2]): res.append({'w': s, 'start': a['start'], 'end': a['end']})
    elif op == 'replace':
        print(f'  ASR "{" ".join(w["w"] for w in asr[i1:i2])}" -> matn "{" ".join(script[j1:j2])}"')
        fuzzy(i1, i2, j1, j2)
    elif op == 'insert':
        t0 = res[-1]['end'] if res else (asr[0]['start'] if asr else 0)
        t1 = asr[i1]['start'] if i1 < len(asr) else t0 + 0.3 * (j2 - j1)
        print(f'  ASR eshitmagan: "{" ".join(script[j1:j2])}" ({t0:.2f}-{t1:.2f}s)')
        spread(script[j1:j2], t0, max(t1, t0 + 0.05))
    else:  # delete: ovoz bor, matnda yo'q
        print(f'  matnda yoʻq: "{" ".join(w["w"] for w in asr[i1:i2])}" (vaqti oldingi soʻzga qoʻshildi)')
        if res: res[-1]['end'] = asr[i2 - 1]['end']
if asr and res:  # boshidagi/oxiridagi ortiqcha so'zlarning ovozi ham saqlansin
    res[0]['start'] = min(res[0]['start'], asr[0]['start']); res[-1]['end'] = max(res[-1]['end'], asr[-1]['end'])
json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
print(f'{len(res)} soʻz; mos: {stats["equal"]}, almashtirilgan: {stats["replace"]}, qoʻshilgan: {stats["insert"]}, olib tashlangan: {stats["delete"]}')
