# transcribe_uz.py <audio16k.wav> <words.json> [model=large-v3] [lang=uz] [prompt]
# O'zbekcha so'z darajasidagi transkripsiya: faster-whisper (CTranslate2), word_timestamps bilan, CPU'da offline.
# Model nomi (Systran/faster-whisper-<nom>) yoki CT2 formatidagi papka yo'li. Parakeet faqat inglizcha bo'lgani uchun
# o'zbek nutqi uchun shu skript ishlatiladi. Chiqish formati transcribe.py bilan bir xil: [{"w","start","end"}].
# Kirill harfidagi so'zlar lotinga o'giriladi, oʻ/gʻ va tutuq belgisi (ʼ) to'g'ri belgilarga keltiriladi.
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')   # Windows konsolida ʻ/ʼ chop etilganda yiqilmasin

CYR = {'а':'a','б':'b','в':'v','г':'g','д':'d','ж':'j','з':'z','и':'i','й':'y','к':'k','л':'l','м':'m','н':'n',
       'о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'x','ч':'ch','ш':'sh','щ':'sh','ъ':'ʼ','ь':'',
       'ы':'i','э':'e','ў':'oʻ','қ':'q','ғ':'gʻ','ҳ':'h','ц':'s','ё':'yo','ю':'yu','я':'ya','е':'e'}
VOW = set('аеёиоуўэюяы')

def cyr2lat(s):
    out = []
    for i, ch in enumerate(s):
        lo = ch.lower()
        if lo not in CYR: out.append(ch); continue
        prev = s[i-1].lower() if i else ''
        # е so'z boshida yoki unli/ъ/ь dan keyin "ye"; ц unlidan keyin "ts"
        if lo == 'е' and (not prev.isalpha() or prev in VOW or prev in 'ъь'): t = 'ye'
        elif lo == 'ц' and prev in VOW: t = 'ts'
        else: t = CYR[lo]
        if ch != lo and t:
            nxt = s[i+1] if i + 1 < len(s) else ''
            t = t.upper() if (nxt.isupper() and len(t) > 1) else t[0].upper() + t[1:]
        out.append(t)
    return ''.join(out)

def uz_norm(s):
    s = cyr2lat(s)
    s = re.sub(r"([oOgG])[ʻʼ'‘’`´]", r"\1ʻ", s)                 # oʻ, gʻ (U+02BB)
    s = re.sub(r"(?<=\w)[ʼ'’`´](?=\w)", "ʼ", s)                  # tutuq belgisi (U+02BC): maʼno, taʼlim
    return s

if __name__ == '__main__':
    wav, out = sys.argv[1:3]
    model = sys.argv[3] if len(sys.argv) > 3 else 'large-v3'
    lang = sys.argv[4] if len(sys.argv) > 4 else 'uz'
    # prompt standart holda yo'q: whisper ishonchsiz joylarda promptni so'zma-so'z "eshitib" qo'yadi.
    # Faqat brend/ism imlosi uchun bering (masalan "Claude, Figma, Telegram."), va chiqishni tekshiring.
    prompt = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] else None
    from faster_whisper import WhisperModel   # shu yerda: align_script.py uz_norm'ni modelsiz import qila olsin
    import soundfile as sf   # 16 kHz mono wavni o'zimiz o'qiymiz: PyAV versiyasi mos kelmasa ham ishlaydi
    audio, sr = sf.read(wav, dtype='float32')
    if audio.ndim > 1: audio = audio.mean(axis=1)
    if sr != 16000: sys.exit(f'{wav}: {sr} Hz, 16000 Hz kerak (ffmpeg -ac 1 -ar 16000)')
    m = WhisperModel(model, device='cpu', compute_type='int8')
    segs, info = m.transcribe(audio, language=lang, word_timestamps=True, beam_size=5, vad_filter=True,
                              condition_on_previous_text=False, initial_prompt=prompt)
    words, leaked = [], 0
    key = lambda s: re.sub(r'[^\w]', '', s.lower().replace('ʻ', '').replace('ʼ', ''))
    for sg in segs:
        txt = uz_norm(sg.text.strip()) if lang == 'uz' else sg.text.strip()
        flag = ''
        if prompt and len(key(txt)) > 3 and key(txt) in key(uz_norm(prompt)):
            leaked += 1; flag = '   <-- PROMPT TAKRORLANDI, ehtimol aytilmagan'
        print(f'[{sg.start:.2f}-{sg.end:.2f}]', txt + flag)
        for w in sg.words or []:
            t = w.word.strip()
            if not t: continue
            if lang == 'uz': t = uz_norm(t)
            # whisper ba'zan tinish belgisini alohida "so'z" qilib beradi: oldingi so'zga yopishtiramiz
            if words and not re.search(r'\w', t): words[-1]['w'] += t; continue
            words.append({'w': t, 'start': round(w.start, 3), 'end': round(w.end, 3), 'p': round(w.probability, 2)})
    json.dump(words, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
    low = [w['w'] for w in words if w['p'] < 0.5]
    print(len(words), 'words; lang', info.language, f'{info.language_probability:.2f}')
    print('past ishonchli (p<0.5) soʻzlar, tekshiring:', low)
    if leaked: print(f'{leaked} ta segment promptni takrorladi: promptsiz qayta ishga tushiring')
