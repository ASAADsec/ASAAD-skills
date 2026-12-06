# transcribe.py <audio16k.wav> <words.json> <chunk_cuts_s comma list or "-"> <parakeet_model_dir>
# Word-level transcript with sherpa-onnx + NeMo Parakeet TDT (works offline; model from k2-fsa/sherpa-onnx GitHub releases).
# Cut chunks (~16-20s) at the quietest points so no number or name is split.
import sherpa_onnx, soundfile as sf, json, sys
wav, out, cuts_arg, m = sys.argv[1:5]
m = m.rstrip('/') + '/'
cuts = [] if cuts_arg in ('-', '') else [float(x) for x in cuts_arg.split(',')]
rec = sherpa_onnx.OfflineRecognizer.from_transducer(
    encoder=m+'encoder.int8.onnx', decoder=m+'decoder.int8.onnx', joiner=m+'joiner.int8.onnx',
    tokens=m+'tokens.txt', model_type='nemo_transducer', num_threads=2)
a, sr = sf.read(wav, dtype='float32')
bounds = [0] + cuts + [len(a) / sr]
words = []
for s, e in zip(bounds[:-1], bounds[1:]):
    st = rec.create_stream(); st.accept_waveform(sr, a[int(s*sr):int(e*sr)]); rec.decode_stream(st)
    r = st.result; toks, ts = r.tokens, r.timestamps
    durs = getattr(r, 'durations', None)
    print(f'[{s:.2f}-{e:.2f}]', r.text)
    cur = None
    for i, (tk, t) in enumerate(zip(toks, ts)):
        tend = (t + durs[i]) if durs and len(durs) == len(toks) else (ts[i+1] if i+1 < len(ts) else t+0.3)
        if tk.startswith(' ') or cur is None:
            if cur: words.append(cur)
            cur = {'w': tk.strip(), 'start': round(s+t, 3), 'end': round(s+tend, 3)}
        else:
            cur['w'] += tk; cur['end'] = round(s+tend, 3)
    if cur: words.append(cur)
json.dump(words, open(out, 'w'))
print(len(words), 'words')
