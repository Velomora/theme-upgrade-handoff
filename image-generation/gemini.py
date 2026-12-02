"""Gemini 3 Pro Image for the Velomora skeleton (hero image).
usage: python gemini.py NAME PROMPT_FILE [--ref photo.jpg ...] [--ratio 3:4]
Saves ../raw/NAME_k.png. The API key is read from ~/.gemini_api_key and sent only as a header, never printed.
Each image costs about $0.134 (~Rs 12); every call is logged in spend.log."""
import base64, json, pathlib, sys, urllib.request, urllib.error, datetime

H = pathlib.Path(__file__).parent
OUT = H / 'out'; OUT.mkdir(exist_ok=True)
KEY = (pathlib.Path.home() / '.gemini_api_key').read_text().strip()
INR_PER_IMAGE = 12

a = sys.argv[1:]
refs, ratio = [], '3:4'
while '--ref' in a:
    i = a.index('--ref'); refs.append(a[i + 1]); del a[i:i + 2]
if '--ratio' in a:
    i = a.index('--ratio'); ratio = a[i + 1]; del a[i:i + 2]
name, prompt_file = a
prompt = pathlib.Path(prompt_file).read_text(encoding='utf-8')

parts = []
for r in refs:
    mime = 'image/png' if r.lower().endswith('.png') else 'image/jpeg'
    parts.append({'inline_data': {'mime_type': mime, 'data': base64.b64encode(open(r, 'rb').read()).decode()}})
parts.append({'text': prompt})
body = {'contents': [{'parts': parts}],
        'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': ratio, 'imageSize': '2K'}}}
req = urllib.request.Request(
    'https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent',
    data=json.dumps(body).encode(), headers={'x-goog-api-key': KEY, 'Content-Type': 'application/json'})
try:
    d = json.load(urllib.request.urlopen(req, timeout=300))
except urllib.error.HTTPError as e:
    print('HTTP', e.code, e.read()[:500].decode(errors='replace')); sys.exit(1)

with open(H / 'spend.log', 'a', encoding='utf-8') as f:
    f.write(f'{datetime.datetime.now():%Y-%m-%d %H:%M} {name} Rs{INR_PER_IMAGE}\n')

for c in d.get('candidates', []):
    for p in c.get('content', {}).get('parts', []):
        if 'inlineData' in p:
            k = len(list(OUT.glob(name + '_*.png')))
            out = OUT / f'{name}_{k}.png'
            out.write_bytes(base64.b64decode(p['inlineData']['data']))
            print('saved', out.name); sys.exit(0)
print('no image', json.dumps(d)[:500])
