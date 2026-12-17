import json, base64, io
from PIL import Image
d = '/tmp/claude-0/-home-user--/5a7f4e02-8167-5b41-9e5e-5931ec1b1330/scratchpad/'

CH = {'vegeta82': ['베지터', 30000], 'krillin82': ['크리링', 1860], 'gohan82': ['손오반', 15500], 'guldo82': ['굴드', 3000], 'recoome82': ['리쿰', 45000],
      'goku82': ['손오공', 90000], 'gohan25000_82': ['손오반', 25000], 'krillin14000_82': ['크리링', 14000], 'nail82': ['네일', 42000],
      'burter82': ['바타', 42000], 'jeice82': ['지스', 43000], 'ginyu82': ['기뉴', 120000], 'frieza82': ['프리저', 530000],
      'piccolo82': ['피콜로', 1100000], 'vegeta240000_82': ['베지터', 240000], 'goku150000000_82': ['손오공 (초사이어인)', 150000000], 'gohan1600000_82': ['손오반 (마섬광)', 1600000], 'krillin22000_82': ['크리링', 22000],
      'frieza4240000_82': ['프리저', 4240000], 'frieza6500000_82': ['프리저', 6500000], 'frieza60000000_82': ['프리저 (파워업 50%)', 60000000], 'frieza84000000_82': ['프리저 (파워업 70%)', 84000000], 'frieza120000000_82': ['프리저 (풀파워 100%)', 120000000]}
OX = 0
ROWS = [
    (422, 243, [('vegeta82', 360, 475), ('krillin82', 487, 600), ('gohan82', 613, 725), ('guldo82', 820, 930), ('recoome82', 945, 1058)]),
    (685, 432, [('goku82', 360, 475, 685, 905), ('vegeta82', 491, 608, 685, 905), ('gohan25000_82', 627, 743, 685, 905), ('krillin14000_82', 763, 883, 685, 905), ('nail82', 900, 1013, 685, 905),
                ('recoome82', 327, 445, 908, 1117), ('burter82', 460, 578, 908, 1117), ('jeice82', 595, 715, 908, 1117), ('ginyu82', 731, 882, 908, 1117), ('frieza82', 898, 1020, 908, 1117)]),
    (1133, 364, [('piccolo82', 230, 340, 1133, 1350), ('vegeta240000_82', 355, 467, 1133, 1350), ('goku150000000_82', 478, 792, 1133, 1350), ('gohan1600000_82', 800, 913, 1133, 1350), ('krillin22000_82', 925, 1038, 1133, 1350),
                 ('frieza4240000_82', 230, 350, 1352, 1497), ('frieza6500000_82', 365, 485, 1352, 1497), ('frieza60000000_82', 498, 627, 1352, 1497), ('frieza84000000_82', 640, 767, 1352, 1497), ('frieza120000000_82', 781, 915, 1352, 1497)]),
]
SCENES = [[20, y - 5, 1090, h + 10] for y, h, _ in ROWS]
CELLS = [[[c[0], c[1] - OX, (c[3] if len(c) > 3 else y), c[2] - c[1], ((c[4] - c[3]) if len(c) > 3 else h)] for c in row] for y, h, row in ROWS]
CAST = {str(i + 1): [c[0] for c in row] for i, row in enumerate(CELLS)}
BOSSES = {k: list(v) for k, v in CAST.items()}  # 143차: 손오공도 상대로 고를 수 있게

def b64(path, mime):
    return 'data:' + mime + ';base64,' + base64.b64encode(open(path, 'rb').read()).decode()

# poster
im = Image.open(d + 'drivem22/poster.png').convert('RGB'); buf = io.BytesIO(); im.save(buf, 'WEBP', quality=84, method=6)
poster = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
hd = {k: b64(d + f'g82/{k}.webp', 'image/webp') for k in CH}

# math problems
P = json.load(open(d + 'probs82.json'))
answers = open(d + 'ans82.txt').read().strip().split(',')
answers = [a.replace(';', ',') for a in answers]
assert len(answers) == 100, len(answers)
types = [P[str(n)]['type'] for n in range(1, 101)]
images = []
for n in range(1, 101):
    q = Image.open(d + f'q82/q{n:03d}.png').convert('RGB')
    if q.width > 930: q = q.resize((930, round(q.height * 930 / q.width)), Image.LANCZOS)
    buf = io.BytesIO(); q.save(buf, 'WEBP', quality=82, method=6); images.append('data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode())
POOL = {'1': list(range(1, 37)), '2': list(range(37, 80)), '3': list(range(80, 101))}
assert sorted(sum(POOL.values(), [])) == list(range(1, 101))
UNITS = [['1', '삼각형과 사각형의 성질'], ['2', '도형의 닮음과 피타고라스 정리'], ['3', '확률']]
pack = {'PT': {k: 'grade82:' + k for k in CH}, 'CH': CH, 'CAST': CAST, 'UNITS': UNITS,
        'UCOL': ['linear-gradient(#58d36f,#1f8a3a)', 'linear-gradient(#6bbcff,#1a63d4)', 'linear-gradient(#ffb454,#d86a0a)', 'linear-gradient(#b779ff,#6a2bb8)', 'linear-gradient(#ff7a6b,#c0282b)', 'linear-gradient(#65d3ca,#137d89)'],
        'POOL': POOL,
        'AREAS': [{'n': '삼각형·사각형', 'e': '📐', 'x': 25, 'y': 80}, {'n': '닮음·피타고라스', 'e': '🔺', 'x': 70, 'y': 50}, {'n': '확률', 'e': '🎲', 'x': 30, 'y': 18}],
        'PICK': ['vegeta82', 'krillin82', 'gohan82'],
        'Q': {'images': images, 'answers': answers, 'types': types, 'format': 'data-url', 'source': '중2-2 원본 유형 학습지 100문항'},
        'BOSSES': BOSSES}
open(d + 'g82/math82.json', 'w', encoding='utf-8').write(json.dumps(pack, ensure_ascii=False).replace('</', '<\\/'))

A = {'poster': poster, 'width': 1124, 'height': 1601, 'characters': CH, 'scenes': SCENES, 'cells': CELLS, 'cast': CAST, 'hd': hd}
js = json.dumps(A, ensure_ascii=False).replace('</', '<\\/')
html = '''<style id="wk82-style">
.wk82-board{border:3px solid #e6bd36;border-radius:16px;overflow:hidden;background:#0e3782}
.wk82-photo{display:block;width:100%;height:auto}
.wk82-title{display:flex!important;align-items:center!important;width:100%!important;gap:12px!important;background:linear-gradient(90deg,#ffe15a,#fff5c0)!important;color:#192330!important;border:0!important;border-radius:0!important;padding:10px!important;font:bold clamp(13px,2.5vw,22px) system-ui!important;text-align:left!important;cursor:pointer}
.wk82-title b{background:#133e67;color:#fff;padding:5px 12px;border-radius:6px}
.wk82-title small{margin-left:auto;font-size:11px!important}
.wk82-scene{position:relative}
.wk82-op{position:absolute!important;background:transparent!important;border:2px solid transparent!important;border-radius:10px!important;cursor:pointer;padding:0!important;min-height:0!important;margin:0!important}
.wk82-op:hover,.wk82-op:focus-visible{border-color:#ffe259!important;box-shadow:0 0 14px #ffee69}
.wk82-op span{position:absolute;bottom:0;left:0;right:0;background:#103458e8;color:#fff;font:800 clamp(8px,1.3vw,12px) system-ui;padding:2px;opacity:0;transition:opacity .15s}
.wk82-op:hover span,.wk82-op:focus-visible span{opacity:1}
.wk82-locked{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#08102b99;color:#fff49b;font-weight:bold;pointer-events:none}
.wk82-portrait{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:cover}
</style>
<script id="wonki-grade82-script">(()=>{const A=__A__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ROMAN=['Ⅰ','Ⅱ','Ⅲ','Ⅳ','Ⅴ','Ⅵ'];
function init(){if(document.getElementById('wkGrade82Sheet'))return;const ns='http://www.w3.org/2000/svg',s=document.createElementNS(ns,'svg');s.setAttribute('width','0');s.setAttribute('height','0');s.setAttribute('aria-hidden','true');s.style.position='absolute';const defs=document.createElementNS(ns,'defs'),image=document.createElementNS(ns,'image');image.id='wkGrade82Sheet';image.setAttribute('href',A.poster);image.setAttribute('width',A.width);image.setAttribute('height',A.height);defs.appendChild(image);s.appendChild(defs);document.body.appendChild(s);}
function pic(r,label){return '<svg class="wk82-photo" viewBox="'+r.join(' ')+'" role="img" aria-label="'+esc(label)+'"><use href="#wkGrade82Sheet"/></svg>';}
function render(subject,rows){init();return '<section class="wk82-board" aria-label="중2-2 '+esc(subject)+' 단원 목차">'+pic([0,0,A.width,410],'드래곤볼 중2-2 CONTENTS')+rows.map((row,i)=>{const n=row.scene??i,sc=A.scenes[n];const cells=A.cells[n].filter(c=>row.enemies.includes(c[0]));return '<article><button type="button" class="wk82-title" '+row.action+'><b>'+ROMAN[n]+'</b><span>'+esc(row.title)+'</span><small>'+esc(row.status)+'</small></button><div class="wk82-scene">'+pic(sc,row.title+' 캐릭터')+(row.locked?'<span class="wk82-locked">🔒 앞 단원 수련 후 열림</span>':'')+cells.map(([id,x,y,w,h])=>'<button type="button" class="wk82-op" '+row.enemyAction(id)+' aria-disabled="'+!!row.locked+'" aria-label="'+esc(A.characters[id][0])+' '+esc(subject)+' 대결 시작" style="left:'+((x-sc[0])/sc[2]*100)+'%;top:'+((y-sc[1])/sc[3]*100)+'%;width:'+(w/sc[2]*100)+'%;height:'+(h/sc[3]*100)+'%"><span>'+esc(A.characters[id][0])+' · 대결</span></button>').join('')+'</div></article>';}).join('')+pic([0,1500,A.width,101],'강해져라! 수학은 모험이다!')+'</section>';}
const prev=window.wonkiGrade21Portrait;window.wonkiGrade21Portrait=function(id,grade,name){if(grade==='중2-2'&&A.hd[id])return '<img class="wk82-portrait" src="'+A.hd[id]+'" alt="'+esc(name||A.characters[id][0])+'" decoding="async">';return prev?.(id,grade,name)||null;};
window.WonkiGrade82={render,characters:A.characters,cast:A.cast};})();</script>
'''.replace('__A__', js)
open(d + 'g82/g82.html', 'w', encoding='utf-8').write(html)
import os
print('math82.json', os.path.getsize(d + 'g82/math82.json'), 'g82.html', os.path.getsize(d + 'g82/g82.html'))
