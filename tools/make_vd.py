# meet/index.html(해방 버전)에서 Values Date 전용 페이지 meet/vd.html 을 만든다.
# index.html 을 고친 뒤에는 이 스크립트를 다시 돌리면 vd.html 도 같이 맞춰진다.
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / 'meet'
s = (root / 'index.html').read_text(encoding='utf-8')
def rep(a, b, n=1):
    global s
    assert s.count(a) >= 1, a
    s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
LOGO = ('<svg viewBox="0 0 64 64" width="34" height="34" aria-hidden="true" style="flex:none">'
        '<circle cx="32" cy="32" r="31" fill="#f4ece2"/>'
        '<text x="32" y="41" text-anchor="middle" font-family="Lora,serif" font-size="26" fill="#5b3a3f">V<tspan fill="#d98f9c">·</tspan>D</text></svg>')
rep('<title>Values Date · 해방</title>', '<title>Values Date · 부천 대화 소개팅</title>')
s = re.sub(r'(<meta name="description" content=")[^"]*"', r'\1Values Date · 12월 18일(금) 저녁 6시 30분, 부천 신중동. 질문 카드와 밸런스 게임으로 대화로 알아 가는 소개팅. 26~34세."', s, count=1)
rep('<link rel="icon" href="img/logo.png">', '<link rel="icon" href="data:image/svg+xml,' + LOGO.replace('"', "'").replace('#', '%23') + '">')
rep('    <img src="img/logo.png" alt="">', '    ' + LOGO)
s = re.sub(r'\n    <a href="https://www.instagram.com/haebang.bar_bucheon/" target="_blank" rel="noopener">@haebang.bar_bucheon</a>\n  </header>', '\n  </header>', s, count=1)
rep('    <a href="#admin" data-tab="admin" class="small">관리</a>\n', '')
HERO = ('<div class="vdhero" role="img" aria-label="Values Date">'
        '<div class="vdh-s">12 · 18 · FRI</div><div class="vdh-t">Values <i>Date</i></div><div class="vdh-l"></div>'
        '<div class="vdh-b">BUCHEON · 26–34</div></div>')
rep('    <img src="img/lineup.webp" alt="바 테이블 위에 선 해방 캐릭터들" width="800" height="500">', '    ' + HERO)
rep('<div class="card"><small>장소</small><strong>해방 혼술바</strong>', '<div class="card"><small>장소</small><strong>부천 신중동</strong>')
rep('<p>해방에서 만나요 🥃</p>', '<p>12월 18일에 만나요 🥂</p>')
rep('<div><strong>해방 혼술바</strong><small>부천 신중동 · 신중동역 3번 출구에서 걸어서 5분</small></div>',
    '<div><strong>부천 신중동</strong><small>신중동역 3번 출구에서 걸어서 5분 · 정확한 장소는 확정 문자로 다시 알려 드려요</small></div>')
s = re.sub(r'<p class="foot">.*?</p>', '<p class="foot">문의 · Values Date 인스타그램 DM<br>Values Date · 부천 신중동</p>', s, count=1, flags=re.S)
CSS = ('.vdhero{position:relative;aspect-ratio:8/5;display:grid;place-content:center;text-align:center;'
       'background:radial-gradient(70% 80% at 50% 35%,#4a1f25 0%,#1d0e0f 70%,#120d0a 100%);color:#f3e0b0}'
       '.vdh-s{font-family:Lora,serif;font-size:13px;letter-spacing:.45em;color:#dcbd80;padding-left:.45em}'
       '.vdh-t{font-family:Lora,serif;font-weight:600;font-size:clamp(44px,13vw,72px);line-height:1.05;margin-top:10px}'
       '.vdh-t i{color:#ff9fb2;font-weight:500}'
       '.vdh-l{width:60px;height:1px;background:#dcbd80;opacity:.7;margin:16px auto}'
       '.vdh-b{font-family:Lora,serif;font-size:12px;letter-spacing:.4em;color:rgba(220,189,128,.75);padding-left:.4em}\n</style>')
rep('</style>\n</head>', CSS + '\n</head>')
assert '해방' not in re.sub(r'<script.*?</script>', '', s, flags=re.S).replace('해방 혼술바 신중동', ''), [m.start() for m in re.finditer('해방', s)][:5]
(root / 'vd.html').write_text(s, encoding='utf-8')
print('ok')
