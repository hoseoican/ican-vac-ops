"""사업 색 바꾸기: 화면의 기본 색을 사업 색 계열로 옮긴다.
 1) 청록색 계열(색상 162~200도) → 사업 색 색상(밝기 · 채도 그대로)
 2) 세이지 녹색(색상 120~165도, 채도 낮음 — 2026-12-22 미색 · 세이지 톤) → 사업 색 색상(채도 조금 올림)
 3) 따뜻한 미색 바탕 · 선(색상 30~60도, 채도 낮음, 밝음) → 같은 밝기의 차가운 흰색
 분야 색(FIELD_*) · 운영 구분 색(KIND_*) · 초록(좋음) · 주황(경고) · 테라코타 강조는 건드리지 않는다(채도가 높아 범위 밖).
쓰는 법: python3 tools/recolor.py index.html "#1f6fb2"   (방학집중형 = 운영 관리의 사업 색)
"""
import colorsys, re, sys

path, target = sys.argv[1], sys.argv[2]
tr, tg, tb = (int(target[i:i + 2], 16) / 255 for i in (1, 3, 5))
TH = colorsys.rgb_to_hls(tr, tg, tb)[0]
s = open(path, encoding='utf-8').read()
keep = set(h.lower() for h in re.findall(r'#[0-9a-fA-F]{6}', ''.join(re.findall(r'const (?:FIELD|KIND)_[A-Z]+=\{[^}]*\}', s))))

def shift(r, g, b):
    h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    d = h * 360
    if 162 <= d <= 200 and sat > 0.2:
        return tuple(round(x * 255) for x in colorsys.hls_to_rgb(TH, l, sat))
    if 120 <= d < 162 and 0.05 < sat <= 0.42:          # 세이지 녹색 · 녹색 기운 글자
        return tuple(round(x * 255) for x in colorsys.hls_to_rgb(TH, l, min(sat * 1.35, 0.6)))
    if 28 <= d <= 62 and sat <= 0.42 and l >= 0.78:     # 미색 바탕 · 카드 · 선
        return tuple(round(x * 255) for x in colorsys.hls_to_rgb(210 / 360, l, min(sat * 0.9, 0.3)))
    return None

def hx(m):
    v = m.group(0)
    if v.lower() in keep:
        return v
    n = shift(*(int(v[i:i + 2], 16) for i in (1, 3, 5)))
    return v if n is None else '#%02X%02X%02X' % n

def rgba(m):
    n = shift(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return m.group(0) if n is None else 'rgba(%d,%d,%d' % n

s2 = re.sub(r'#[0-9a-fA-F]{6}\b', hx, s)
s2 = re.sub(r'rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)', rgba, s2)
open(path, 'w', encoding='utf-8').write(s2)
print('바꾼 곳', sum(1 for a, b in zip(re.findall(r'#[0-9a-fA-F]{6}\b|rgba\(\d+,\d+,\d+', s), re.findall(r'#[0-9a-fA-F]{6}\b|rgba\(\d+,\d+,\d+', s2)) if a != b))
