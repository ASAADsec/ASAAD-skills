import cv2, json, sys
src, out, model = sys.argv[1:4]; step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.2
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
W, H = int(cap.get(3)), int(cap.get(4)); n = int(cap.get(7))
s = 480 / W; w, h = 480, int(H * s)
det = cv2.FaceDetectorYN.create(model, '', (w, h), 0.6)
samples, last = [], None
stepf = max(1, round(fps * step)); i = 0
while i < n:
    ok, f = cap.read()
    if not ok: break
    if i % stepf == 0:
        _, faces = det.detect(cv2.resize(f, (w, h)))
        if faces is not None and len(faces):
            x, y, bw, bh = max(faces, key=lambda r: r[2] * r[3])[:4] / s
            last = [x - .35 * bw, y - .6 * bh, bw * 1.7, bh * 2.05]
        samples.append({'t': round(i / fps, 3), 'box': [round(float(v)) for v in last] if last else None})
    i += 1
boxes = [p['box'] for p in samples if p['box']]
u = [min(b[0] for b in boxes), min(b[1] for b in boxes),
     max(b[0] + b[2] for b in boxes), max(b[1] + b[3] for b in boxes)]
json.dump({'W': W, 'H': H, 'fps': fps, 'samples': samples,
           'union': [u[0], u[1], u[2] - u[0], u[3] - u[1]]}, open(out, 'w'))
print('face found in', len(boxes), 'of', len(samples), 'samples; union', u)
