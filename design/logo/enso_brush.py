"""
円相を「筆のシミュレーション」で描き、輪郭をSVGパスに変換する。
  python3 design/logo/enso_brush.py

考え方（実際の円相の特徴を再現）
- 一筆で描く。起筆は筆を強く置くので墨が溜まり、丸く膨らむ。
- 7〜8時の位置から時計回りに運ぶ。左を上る間は軽く、右側を下る「腹」で再び圧がかかる。
- 筆は多数の毛の束。墨は毛ごとに減り、外側の毛から先に乾く → 終盤に筋状の「かすれ（飛白）」。
- 終筆は速く、筆を抜くので細くなり、毛先が割れる。
- 完全な円ではなく、わずかに歪み、傾く。
"""
import math, os, random, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
S = 1400            # 計算用キャンバス（px）

def smooth_noise(n, scale, rng):
    """1次元の滑らかなノイズ（毛ごとのかすれの筋を作る）"""
    k = max(2, int(n / scale))
    pts = rng.random(k + 3)
    xs = np.linspace(0, k, n)
    i = np.floor(xs).astype(int); f = xs - i
    f = f * f * (3 - 2 * f)
    return pts[i] * (1 - f) + pts[i + 1] * f

def paint(seed=3, start_deg=150, sweep=338, R=0.36, wmax=0.115, bristles=110,
          dry_start=0.42, dry_power=1.6, wobble=0.025, tilt=-8, squash=0.965,
          pressure=None, blob=True, streak=0.0, floor=0.30, blur=1.5):
    """blob: 起筆の墨溜まり / streak: 全体のかすれ量 / floor: 筆圧0のときの束の幅（0で先が尖る）"""
    rng = np.random.default_rng(seed); random.seed(seed)
    img = Image.new('L', (S, S), 0); dr = ImageDraw.Draw(img)
    cx = cy = S / 2; Rpx = R * S; W = wmax * S
    N = 1600
    t = np.linspace(0, 1, N)
    th = np.radians(start_deg) + np.radians(sweep) * t
    # 円のゆらぎ（完全な円にしない）
    rr = Rpx * (1 + wobble * np.sin(2 * np.pi * t + 1.3) + 0.4 * wobble * np.sin(4 * np.pi * t + 0.4))
    x = rr * np.cos(th); y = rr * np.sin(th) * squash
    a = np.radians(tilt)
    X = cx + x * math.cos(a) - y * math.sin(a); Y = cy + x * math.sin(a) + y * math.cos(a)
    # 筆圧：起筆で強く → 左の上りで軽く → 右の下り（腹）で強く → 終筆で抜く
    if pressure is None:
        pressure = lambda u: (0.60 + 0.30 * np.exp(-((u - 0.0) / 0.09) ** 2)
                              + 0.34 * np.exp(-((u - 0.52) / 0.15) ** 2)
                              - 0.10 * np.exp(-((u - 0.2) / 0.10) ** 2)) * (1 - 0.75 * np.clip((u - 0.76) / 0.24, 0, 1) ** 1.3)
    p = pressure(t)
    # 進行方向と法線
    dx = np.gradient(X); dy = np.gradient(Y); L = np.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    # 毛の配置（-0.5〜0.5）と墨の量：外側の毛ほど早く乾く
    u = np.sort(rng.uniform(-0.5, 0.5, bristles))
    cap = 1 - 0.55 * (np.abs(u) * 2) ** 1.5 + rng.normal(0, 0.06, bristles)
    for i in range(bristles):
        # 毛の位置：筆圧が弱いと束がまとまる（幅が狭い）
        wander = (smooth_noise(N, 220, rng) - 0.5) * W * 0.05
        off = u[i] * W * (floor + (1 - floor) * p) + (wander if floor > 0 else wander * p)
        bx = X + nx * off; by = Y + ny * off
        # 墨の減り方：時間と筆圧の積分
        used = np.cumsum(p) / N
        ink = cap[i] - (used / used[-1]) ** dry_power * (1.35 - dry_start) - (streak * (0.6 + 0.8 * rng.random()) if streak else 0)
        noise = smooth_noise(N, 90 + 160 * rng.random(), rng)   # 長い筋になるよう相関を長く
        on = (ink > 0.04) & (noise < np.clip((ink - 0.04) / 0.42, 0, 1) ** 0.7)
        if blob: on[t < 0.02] = True
        rb = max(1.0, W / bristles)
        # 墨が多い毛は太く（隣と融合）、乾いた毛は細く → かすれの白い筋が見える
        wid = np.maximum(1, (2 * rb * (0.45 + 1.25 * np.clip(ink, 0, 1) ** 0.8) * (0.35 + 0.65 * p if not blob else 1))).astype(int)
        for j in range(1, N):
            if on[j] and on[j - 1]:
                dr.line([(bx[j - 1], by[j - 1]), (bx[j], by[j])], fill=255, width=int(wid[j]))
    # 起筆の墨だまり：やや大きい楕円＋ふち の乱れ
    sx, sy = X[0], Y[0]
    ang = math.atan2(dy[0], dx[0])
    for k in range(10 if blob else 0):
        rad = W * (0.34 + 0.05 * rng.random())
        o = rng.normal(0, W * 0.04, 2)
        fwd = W * (0.05 + 0.35 * k / 10)          # 筆を置いてから進む方向へ流す
        ex = sx + fwd * math.cos(ang) + o[0]; ey = sy + fwd * math.sin(ang) + o[1]
        dr.ellipse([ex - rad, ey - rad, ex + rad, ey + rad], fill=255)
    # 和紙へのにじみ：少しぼかしてから二値化（輪郭が有機的になる）
    img = img.filter(ImageFilter.GaussianBlur(blur))
    arr = np.asarray(img, dtype=np.float32) / 255
    grain = np.asarray(Image.effect_noise((S, S), 40).filter(ImageFilter.GaussianBlur(0.8)), dtype=np.float32) / 255
    return (arr + (grain - 0.5) * 0.18) > 0.5

# ---------- 輪郭抽出（マーチングスクエア）と単純化 ----------
def contours(mask):
    m = np.pad(mask.astype(np.uint8), 1)
    H, Wd = m.shape
    a = m[:-1, :-1]; b = m[:-1, 1:]; c = m[1:, 1:]; d = m[1:, :-1]
    code = a * 8 + b * 4 + c * 2 + d
    ys, xs = np.nonzero((code > 0) & (code < 15))
    E = {'T': (0.5, 0), 'R': (1, 0.5), 'B': (0.5, 1), 'L': (0, 0.5)}
    table = {1: [('L', 'B')], 2: [('B', 'R')], 3: [('L', 'R')], 4: [('R', 'T')], 5: [('L', 'T'), ('R', 'B')],
             6: [('B', 'T')], 7: [('L', 'T')], 8: [('T', 'L')], 9: [('T', 'B')], 10: [('T', 'R'), ('B', 'L')],
             11: [('T', 'R')], 12: [('R', 'L')], 13: [('R', 'B')], 14: [('B', 'L')]}
    nxt = {}
    for y, x in zip(ys.tolist(), xs.tolist()):
        for e1, e2 in table[int(code[y, x])]:
            p1 = (x + E[e1][0], y + E[e1][1]); p2 = (x + E[e2][0], y + E[e2][1])
            nxt[p1] = p2
    loops = []
    while nxt:
        st, cur = next(iter(nxt.items()))
        loop = [st]; nxt.pop(st)
        while cur in nxt:
            loop.append(cur); cur = nxt.pop(cur)
        if len(loop) > 12: loops.append(loop)
    return loops

def rdp(pts, eps):
    """Douglas-Peucker（反復版）"""
    P = np.asarray(pts, dtype=float)
    keep = np.zeros(len(P), bool); keep[0] = keep[-1] = True
    stack = [(0, len(P) - 1)]
    while stack:
        i0, i1 = stack.pop()
        if i1 - i0 < 2: continue
        A, B = P[i0], P[i1]; seg = P[i0 + 1:i1]
        AB = B - A; n = math.hypot(*AB)
        if n < 1e-9: d = np.hypot(*(seg - A).T)
        else: d = np.abs(AB[0] * (seg[:, 1] - A[1]) - AB[1] * (seg[:, 0] - A[0])) / n
        j = int(np.argmax(d))
        if d[j] > eps:
            k = i0 + 1 + j; keep[k] = True
            stack += [(i0, k), (k, i1)]
    return [tuple(q) for q in P[keep]]

def to_path(mask, eps=1.1, view=100):
    k = view / S
    out = []
    for lp in contours(mask):
        half = len(lp) // 2
        simp = rdp(lp[:half + 1], eps)[:-1] + rdp(lp[half:] + [lp[0]], eps)[:-1]
        if len(simp) < 4: continue
        out.append('M' + ' '.join(f'{(x - 1) * k:.2f} {(y - 1) * k:.2f}' for x, y in simp) + 'Z')
    return ' '.join(out)

STYLES = {
    # 力強い一筆（起筆の墨だまり、右の腹、終盤のかすれ）
    'E1': dict(seed=7, start_deg=152, sweep=334, wmax=0.13, dry_start=0.40, tilt=-6),
    # 終筆が起筆に重なって閉じる円
    'E2': dict(seed=21, start_deg=140, sweep=372, wmax=0.11, dry_start=0.62, dry_power=2.2, tilt=4),
    # 速く軽い筆。細めで、かすれが多い
    # E1 の三日月版：左（起筆側）を太く、右へ行くほど細く抜ける → 太陽と重ねると三日月に見える
    'E1c': dict(seed=7, start_deg=152, sweep=334, wmax=0.16, dry_start=0.40, tilt=-6,
                pressure=lambda u: (0.55 + 0.45 * np.exp(-((u - 0.12) / 0.20) ** 2)) * (1 - 0.8 * np.clip((u - 0.35) / 0.65, 0, 1) ** 1.1)),
    # 三日月の一筆（参考画像）：両端が尖り、中央が最も太い。全体にかすれの筋
    'M1': dict(seed=12, start_deg=205, sweep=232, wmax=0.17, dry_start=0.75, dry_power=1.0, tilt=0, wobble=0.012,
               blob=False, streak=0.32, floor=0.0, blur=1.0, bristles=150,
               pressure=lambda u: np.sin(np.pi * u) ** 0.85 * (1 + 0.15 * np.sin(np.pi * u * 2 - 0.6))),
    # 少し長く、太め（墨が多い）
    'M2': dict(seed=31, start_deg=195, sweep=262, wmax=0.18, dry_start=0.85, dry_power=1.2, tilt=0, wobble=0.012,
               blob=False, streak=0.18, floor=0.0, blur=1.1, bristles=150,
               pressure=lambda u: np.sin(np.pi * u) ** 0.75),
    # 細い毛の筋が主役（参考画像に最も近い乾いた筆）
    'M3': dict(seed=44, start_deg=210, sweep=225, wmax=0.15, dry_start=0.7, dry_power=0.9, tilt=0, wobble=0.01,
               blob=False, streak=0.48, floor=0.0, blur=0.8, bristles=170,
               pressure=lambda u: np.sin(np.pi * u) ** 0.9),
    'E3': dict(seed=5, start_deg=158, sweep=322, wmax=0.085, dry_start=0.30, dry_power=1.15, tilt=-10, bristles=90),
}

if __name__ == '__main__':
    os.chdir(HERE)
    paths = {}
    for k, kw in STYLES.items():
        mask = paint(**kw)
        Image.fromarray((~mask * 255).astype(np.uint8)).save(f'enso-{k}-raster.png')
        d = to_path(mask)
        paths[k] = d
        open(f'enso-{k}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path fill="#1B1916" fill-rule="evenodd" d="{d}"/></svg>')
        print(k, 'path chars', len(d))
    json.dump(paths, open('enso-paths.json', 'w'))
