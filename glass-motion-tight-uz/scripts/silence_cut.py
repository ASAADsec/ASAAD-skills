# silence_cut.py <in.mp4> <words.json> <out.mp4> <words_cut.json> [max_gap=0.35] [pad=0.12]
# Also writes segments.json (kept source ranges + their start on the cut timeline) next to <out.mp4>.
import json, sys, subprocess, os
src, wj, out, wout = sys.argv[1:5]
D = os.path.dirname(os.path.abspath(out))
max_gap = float(sys.argv[5]) if len(sys.argv) > 5 else 0.35
pad = float(sys.argv[6]) if len(sys.argv) > 6 else 0.12
words = json.load(open(wj, encoding='utf-8'))
dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))
segs = []
for w in words:
    if segs and w['start'] - segs[-1][1] <= max_gap: segs[-1][1] = w['end']
    else: segs.append([w['start'], w['end']])
segs = [[max(0, s - pad), min(dur, e + pad)] for s, e in segs]
segs[0][0] = max(0, segs[0][0] - 0.10 + pad) if segs[0][0] > 0.10 else 0
segs[-1][1] = min(dur, segs[-1][1] + 0.30 - pad)
m = []
for s, e in segs:
    if m and s <= m[-1][1]: m[-1][1] = max(m[-1][1], e)
    else: m.append([s, e])
f, cat = [], ''
for i, (s, e) in enumerate(m):
    d = e - s
    f.append(f'[0:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS[v{i}]')
    f.append(f'[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS,'
             f'afade=t=in:d=0.01,afade=t=out:st={max(0,d-0.01):.3f}:d=0.01[a{i}]')
    cat += f'[v{i}][a{i}]'
f.append(f'{cat}concat=n={len(m)}:v=1:a=1[v][a]')
open(os.path.join(D,'cut_graph.txt'),'w').write(';\n'.join(f))
enc = ['-map','[v]','-map','[a]','-c:v','libx264','-crf','16','-preset','medium','-r','30','-c:a','aac','-b:a','192k',out]
g = os.path.join(D,'cut_graph.txt')
# ffmpeg 7+ faylni "-/filter_complex" bilan o'qiydi; eskilarida "-filter_complex_script" (ffmpeg 9 da olib tashlangan)
if subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-/filter_complex',g] + enc).returncode:
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex_script',g] + enc, check=True)
offs, acc = [], 0.0
for s, e in m: offs.append((s, e, acc)); acc += e - s
nw = []
for w in words:
    for s, e, o in offs:
        if s <= w['start'] < e:
            nw.append({**w, 'start': round(w['start'] - s + o, 3), 'end': round(min(w['end'], e) - s + o, 3)}); break
json.dump(nw, open(wout, 'w', encoding='utf-8'), ensure_ascii=False)
json.dump([{'src': [round(s,3), round(e,3)], 'at': round(o,3)} for s, e, o in offs], open(os.path.join(D,'segments.json'),'w'))
print(f'{dur:.2f}s -> {acc:.2f}s, {len(m)} segments, removed {dur-acc:.2f}s')
