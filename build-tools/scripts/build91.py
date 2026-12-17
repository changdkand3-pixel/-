# 149차: 중3-1 (수학 원본 100문항 + 드라이브 중3-1 폴더 목차 그림 대결판, 영어 m3-1 대결판)
# 사용: python3 build91.py <pack31.js> <중3-1.jpg 목차> <출력 폴더 g91/> <g82.html 틀>
import json, base64, io, sys, os
from PIL import Image
pack_js, poster_path, out, tpl = sys.argv[1:5]
s = open(pack_js, encoding='utf-8').read(); a = s.index('=') + 1
P, _ = json.JSONDecoder().raw_decode(s[a:])
S = '91'
ren = lambda k: k + S if not k[-1].isdigit() else k + '_' + S
CH = {ren(k): v[:2] for k, v in P['CH'].items()}
# 목차 그림(1168×1581) 위 캐릭터 칸 (id, x0, y0, x1, y1)
ROWS = [
    (390, 258, [('trunks', 135, 470, 505, 642), ('mecha_frieza', 620, 425, 925, 642), ('king_cold', 925, 425, 1092, 642)]),
    (655, 452, [('goku', 138, 718, 253, 1005), ('gohan', 258, 718, 367, 972), ('krillin', 371, 718, 481, 972), ('trunks_ss', 485, 718, 598, 972), ('piccolo', 601, 718, 711, 972),
                ('tien', 715, 718, 828, 972), ('yamcha', 832, 718, 946, 972), ('vegeta', 950, 718, 1092, 1002), ('a19', 258, 1008, 502, 1104), ('a20', 565, 1008, 840, 1104)]),
    (1110, 437, [('gohan', 140, 1175, 276, 1430), ('krillin', 283, 1175, 421, 1430), ('trunks_ss', 430, 1175, 571, 1430), ('piccolo', 583, 1175, 726, 1430),
                 ('tien', 738, 1175, 881, 1430), ('vegeta', 893, 1175, 1050, 1432), ('a17', 255, 1434, 497, 1542), ('a18', 565, 1434, 878, 1542)]),
]
SCENES = [[20, y, 1100, h] for y, h, _ in ROWS]
CELLS = [[[ren(c[0]), c[1], c[2], c[3] - c[1], c[4] - c[2]] for c in row] for y, h, row in ROWS]
CAST = {str(i + 1): [c[0] for c in row] for i, row in enumerate(CELLS)}
assert CAST == {k: [ren(x) for x in v] for k, v in P['CAST'].items()}
im = Image.open(poster_path).convert('RGB'); assert im.size == (1168, 1581)
im = im.crop((0, 0, 1125, 1581)); W, H = im.size  # 오른쪽 흰 여백(43px) 자름
buf = io.BytesIO(); im.save(buf, 'WEBP', quality=84, method=6)
poster = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
hd = {ren(k): v for k, v in P['PT'].items()}
UNITS = [['1', '실수와 그 연산'], ['2', '식의 계산과 이차방정식'], ['3', '이차함수']]
types = []
for n in range(1, 101):
    u = next(k for k, v in P['POOL'].items() if n in v); types.append(UNITS[int(u) - 1][1] if u.isdigit() else u)
POOL = {str(i + 1): v for i, v in enumerate(P['POOL'].values())}
assert sorted(sum(POOL.values(), [])) == list(range(1, 101))
pack = {'PT': {k: 'grade91:' + k for k in CH}, 'CH': CH, 'CAST': CAST, 'UNITS': UNITS,
        'UCOL': ['linear-gradient(#58d36f,#1f8a3a)', 'linear-gradient(#6bbcff,#1a63d4)', 'linear-gradient(#ffb454,#d86a0a)', 'linear-gradient(#b779ff,#6a2bb8)', 'linear-gradient(#ff7a6b,#c0262b)', 'linear-gradient(#65d3ca,#137d89)'],
        'POOL': POOL,
        'AREAS': [{'n': '실수와 그 연산', 'e': '🚀', 'x': 25, 'y': 80}, {'n': '식의 계산·이차방정식', 'e': '🏝️', 'x': 70, 'y': 50}, {'n': '이차함수', 'e': '🏭', 'x': 30, 'y': 18}],
        'PICK': [ren(k) for k in P['PICK']],
        'Q': {'images': [x if x.startswith('data:') else 'data:image/webp;base64,' + x for x in P['Q']['images']], 'answers': [str(x) for x in P['Q']['answers']], 'types': types, 'format': 'data-url', 'source': '중3-1 원본 유형 학습지 100문항'},
        'BOSSES': {k: list(v) for k, v in CAST.items()}}
os.makedirs(out, exist_ok=True)
open(out + 'math91.json', 'w', encoding='utf-8').write(json.dumps(pack, ensure_ascii=False).replace('</', '<\\/'))
A = {'poster': poster, 'width': W, 'height': H, 'characters': CH, 'scenes': SCENES, 'cells': CELLS, 'cast': CAST, 'hd': hd}
t = open(tpl, encoding='utf-8').read()
i = t.index('const A=') + 8; _, e = json.JSONDecoder().raw_decode(t[i:])
t = t[:i] + '__A__' + t[i + e:]
t = t.replace('82', '91').replace('중2-2', '중3-1')
t = t.replace("pic([0,0,A.width,410],", "pic([0,0,A.width,385],").replace("pic([0,1500,A.width,101],", "pic([0,1547,A.width,34],")
assert 'pic([0,0,A.width,385]' in t and 'pic([0,1547,A.width,34]' in t and '82' not in t
open(out + 'g91.html', 'w', encoding='utf-8').write(t.replace('__A__', json.dumps(A, ensure_ascii=False).replace('</', '<\\/')))
print('math91.json', os.path.getsize(out + 'math91.json'), 'g91.html', os.path.getsize(out + 'g91.html'))
