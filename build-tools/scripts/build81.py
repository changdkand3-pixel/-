import json, base64, io
from PIL import Image
d = '/tmp/claude-0/-home-user--/5a7f4e02-8167-5b41-9e5e-5931ec1b1330/scratchpad/'

CH = {'vegeta81': ['베지터', 24000], 'cui81': ['큐이', 18000], 'dodoria81': ['도도리아', 20000], 'zarbon81': ['자봉', 21000], 'zarbon28000_81': ['변신 자봉', 28000]}
OX = 0
ROWS = [
    (405, 335, [('vegeta81', 425, 645), ('cui81', 793, 1037)]),
    (772, 330, [('vegeta81', 425, 645), ('dodoria81', 793, 1037)]),
    (1130, 328, [('vegeta81', 395, 590), ('zarbon81', 648, 840), ('zarbon28000_81', 850, 1052)]),
]
SCENES = [[18, y - 5, 1058, h + 10] for y, h, _ in ROWS]
CELLS = [[[c[0], c[1] - OX, (c[3] if len(c) > 3 else y), c[2] - c[1], ((c[4] - c[3]) if len(c) > 3 else h)] for c in row] for y, h, row in ROWS]
CAST = {str(i + 1): [c[0] for c in row] for i, row in enumerate(CELLS)}
BOSSES = {k: list(v) for k, v in CAST.items()}  # 143차: 손오공도 상대로 고를 수 있게

def b64(path, mime):
    return 'data:' + mime + ';base64,' + base64.b64encode(open(path, 'rb').read()).decode()

# poster
im = Image.open(d + 'drivem21/poster.png').convert('RGB'); buf = io.BytesIO(); im.save(buf, 'WEBP', quality=84, method=6)
poster = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
hd = {k: b64(d + f'g81/{k}.webp', 'image/webp') for k in CH}

# math problems
P = json.load(open(d + 'probs81.json'))
answers = open(d + 'ans81.txt').read().strip().split(',')
answers = [a.replace(';', ',') for a in answers]
assert len(answers) == 100, len(answers)
types = [P[str(n)]['type'] for n in range(1, 101)]
images = []
for n in range(1, 101):
    q = Image.open(d + f'q81/q{n:03d}.png').convert('RGB')
    if q.width > 930: q = q.resize((930, round(q.height * 930 / q.width)), Image.LANCZOS)
    buf = io.BytesIO(); q.save(buf, 'WEBP', quality=82, method=6); images.append('data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode())
POOL = {'1': list(range(1, 29)), '2': list(range(29, 66)), '3': list(range(66, 101))}
assert sorted(sum(POOL.values(), [])) == list(range(1, 101))
UNITS = [['1', '유리수의 표현과 식의 계산'], ['2', '부등식과 연립방정식'], ['3', '일차함수']]
pack = {'PT': {k: 'grade81:' + k for k in CH}, 'CH': CH, 'CAST': CAST, 'UNITS': UNITS,
        'UCOL': ['linear-gradient(#58d36f,#1f8a3a)', 'linear-gradient(#6bbcff,#1a63d4)', 'linear-gradient(#ffb454,#d86a0a)', 'linear-gradient(#b779ff,#6a2bb8)', 'linear-gradient(#ff7a6b,#c0281b)', 'linear-gradient(#65d3ca,#137d89)'],
        'POOL': POOL,
        'AREAS': [{'n': '유리수와 식의 계산', 'e': '🔢', 'x': 25, 'y': 80}, {'n': '부등식·연립방정식', 'e': '⚖️', 'x': 70, 'y': 50}, {'n': '일차함수', 'e': '📈', 'x': 30, 'y': 18}],
        'PICK': ['vegeta81'],
        'Q': {'images': images, 'answers': answers, 'types': types, 'format': 'data-url', 'source': '중2-1 원본 유형 학습지 100문항'},
        'BOSSES': BOSSES}
open(d + 'g81/math81.json', 'w', encoding='utf-8').write(json.dumps(pack, ensure_ascii=False).replace('</', '<\\/'))

A = {'poster': poster, 'width': 1093, 'height': 1625, 'characters': CH, 'scenes': SCENES, 'cells': CELLS, 'cast': CAST, 'hd': hd}
js = json.dumps(A, ensure_ascii=False).replace('</', '<\\/')
html = '''<style id="wk81-style">
.wk81-board{border:3px solid #e6bd36;border-radius:16px;overflow:hidden;background:#0e3781}
.wk81-photo{display:block;width:100%;height:auto}
.wk81-title{display:flex!important;align-items:center!important;width:100%!important;gap:12px!important;background:linear-gradient(90deg,#ffe15a,#fff5c0)!important;color:#192330!important;border:0!important;border-radius:0!important;padding:10px!important;font:bold clamp(13px,2.5vw,22px) system-ui!important;text-align:left!important;cursor:pointer}
.wk81-title b{background:#133e67;color:#fff;padding:5px 12px;border-radius:6px}
.wk81-title small{margin-left:auto;font-size:11px!important}
.wk81-scene{position:relative}
.wk81-op{position:absolute!important;background:transparent!important;border:2px solid transparent!important;border-radius:10px!important;cursor:pointer;padding:0!important;min-height:0!important;margin:0!important}
.wk81-op:hover,.wk81-op:focus-visible{border-color:#ffe259!important;box-shadow:0 0 14px #ffee69}
.wk81-op span{position:absolute;bottom:0;left:0;right:0;background:#103458e8;color:#fff;font:800 clamp(8px,1.3vw,12px) system-ui;padding:2px;opacity:0;transition:opacity .15s}
.wk81-op:hover span,.wk81-op:focus-visible span{opacity:1}
.wk81-locked{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#08102b99;color:#fff49b;font-weight:bold;pointer-events:none}
.wk81-portrait{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:cover}
</style>
<script id="wonki-grade81-script">(()=>{const A=__A__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ROMAN=['Ⅰ','Ⅱ','Ⅲ','Ⅳ','Ⅴ','Ⅵ'];
function init(){if(document.getElementById('wkGrade81Sheet'))return;const ns='http://www.w3.org/2000/svg',s=document.createElementNS(ns,'svg');s.setAttribute('width','0');s.setAttribute('height','0');s.setAttribute('aria-hidden','true');s.style.position='absolute';const defs=document.createElementNS(ns,'defs'),image=document.createElementNS(ns,'image');image.id='wkGrade81Sheet';image.setAttribute('href',A.poster);image.setAttribute('width',A.width);image.setAttribute('height',A.height);defs.appendChild(image);s.appendChild(defs);document.body.appendChild(s);}
function pic(r,label){return '<svg class="wk81-photo" viewBox="'+r.join(' ')+'" role="img" aria-label="'+esc(label)+'"><use href="#wkGrade81Sheet"/></svg>';}
function render(subject,rows){init();return '<section class="wk81-board" aria-label="중2-1 '+esc(subject)+' 단원 목차">'+pic([0,0,A.width,375],'드래곤볼 중2-1 CONTENTS')+rows.map((row,i)=>{const n=row.scene??i,sc=A.scenes[n];const cells=A.cells[n].filter(c=>row.enemies.includes(c[0]));return '<article><button type="button" class="wk81-title" '+row.action+'><b>'+ROMAN[n]+'</b><span>'+esc(row.title)+'</span><small>'+esc(row.status)+'</small></button><div class="wk81-scene">'+pic(sc,row.title+' 캐릭터')+(row.locked?'<span class="wk81-locked">🔒 앞 단원 수련 후 열림</span>':'')+cells.map(([id,x,y,w,h])=>'<button type="button" class="wk81-op" '+row.enemyAction(id)+' aria-disabled="'+!!row.locked+'" aria-label="'+esc(A.characters[id][0])+' '+esc(subject)+' 대결 시작" style="left:'+((x-sc[0])/sc[2]*100)+'%;top:'+((y-sc[1])/sc[3]*100)+'%;width:'+(w/sc[2]*100)+'%;height:'+(h/sc[3]*100)+'%"><span>'+esc(A.characters[id][0])+' · 대결</span></button>').join('')+'</div></article>';}).join('')+pic([0,1475,A.width,150],'강해져라! 수학은 모험이다!')+'</section>';}
const prev=window.wonkiGrade21Portrait;window.wonkiGrade21Portrait=function(id,grade,name){if(grade==='중2-1'&&A.hd[id])return '<img class="wk81-portrait" src="'+A.hd[id]+'" alt="'+esc(name||A.characters[id][0])+'" decoding="async">';return prev?.(id,grade,name)||null;};
window.WonkiGrade81={render,characters:A.characters,cast:A.cast};})();</script>
'''.replace('__A__', js)
open(d + 'g81/g81.html', 'w', encoding='utf-8').write(html)
import os
print('math81.json', os.path.getsize(d + 'g81/math81.json'), 'g81.html', os.path.getsize(d + 'g81/g81.html'))
