"""円相らしい月（筆の入り・かすれ）＋太陽。python3 design/logo/generate2.py"""
import math, os, random
os.chdir(os.path.dirname(os.path.abspath(__file__)))
random.seed(11)

def poly(pts): return "M"+" L".join(f"{x:.2f} {y:.2f}" for x,y in pts)+"Z"

def enso_moon(cx=50, cy=50, R=42, start_deg=125, sweep=338, thick_deg=150, base=3.2, extra=10.5):
    """外周は真円、内側の縁が片側に寄った筆の円（＝月）。終わりはかすれて数本の筆跡に分かれる。"""
    st=math.radians(start_deg); th=math.radians(thick_deg); sw=math.radians(sweep)
    def width(t):
        a=st+sw*t
        c=(1+math.cos(a-th))/2
        w=base+extra*c**1.3
        w*=min(1,t/0.035)**0.45            # 入り（起筆）
        w*=1-0.35*t                         # 墨が減っていく
        return w
    def wob(a): return 0.25*math.sin(a*5+0.7)+0.12*math.sin(a*11)
    paths=[]
    # 本体（0〜0.8）
    T1=0.80; N=300; out=[]; inn=[]
    for i in range(N+1):
        t=T1*i/N; a=st+sw*t; w=width(t); ro=R+wob(a)
        n=0.18*math.sin(a*29)+0.1*math.sin(a*53)
        out.append((cx+ro*math.cos(a),cy+ro*math.sin(a))); inn.append((cx+(ro-w+n)*math.cos(a),cy+(ro-w+n)*math.sin(a)))
    paths.append(poly(out+inn[::-1]))
    # かすれ（0.74〜1.0：筆の毛先が分かれる）
    strands=6
    for k in range(strands):
        f0=(k+0.5)/strands               # 幅方向の位置
        tend=0.86+0.14*random.random()*(1-abs(f0-0.35))
        sw_w=0.85/strands
        o=[];n_=[]
        M=120
        for i in range(M+1):
            t=0.74+(tend-0.74)*i/M; a=st+sw*t; w=width(t); ro=R+wob(a)
            fade=1-((t-0.74)/(tend-0.74))**1.6
            mid=ro-w*f0; hw=w*sw_w*0.5*(0.35+0.65*fade)+0.05
            o.append((cx+(mid+hw)*math.cos(a),cy+(mid+hw)*math.sin(a))); n_.append((cx+(mid-hw)*math.cos(a),cy+(mid-hw)*math.sin(a)))
        paths.append(poly(o+n_[::-1]))
    return " ".join(paths)

MOON=enso_moon()
MOON_FAT=enso_moon(base=2.6, extra=17, thick_deg=160)   # 太陽の中に置く月（三日月を太く）
GRAD=('<defs><radialGradient id="sg" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#F6DFAE"/>'
      '<stop offset=".55" stop-color="#D9A04F"/><stop offset="1" stop-color="#A9662A"/></radialGradient></defs>')
INK='#1B1916'; PAPER='#F4EFE6'
def mark(v, moon):
    if v==1:   # 円相の月＋太陽（小）を内側に
        return f'{GRAD}<path d="{MOON}" fill="{moon}"/><circle cx="58" cy="41" r="9" fill="url(#sg)"/>'
    if v==2:   # 円相の月が太陽を抱く
        return f'{GRAD}<circle cx="55" cy="45" r="22" fill="url(#sg)"/><path d="{MOON}" fill="{moon}"/>'
    if v==3:   # 太陽の中に月（円相）
        return (f'{GRAD}<circle cx="50" cy="50" r="48" fill="url(#sg)"/>'
                f'<g transform="translate(50 50) scale(.74) translate(-50 -50)"><path d="{MOON_FAT}" fill="{INK}" fill-opacity=".92"/></g>')
    if v==4:   # 太陽の中に月（明るい月）
        return (f'{GRAD}<circle cx="50" cy="50" r="48" fill="url(#sg)"/><circle cx="50" cy="50" r="38" fill="#7a4a1c" fill-opacity=".28"/>'
                f'<g transform="translate(50 50) scale(.74) translate(-50 -50)"><path d="{MOON_FAT}" fill="{PAPER}"/></g>')
def word(fg): return (f'<text x="160" y="80" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">YOGETSU</text>'
    f'<text x="160" y="120" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">AKASAKA</text>'
    f'<text x="162" y="148" font-family="Noto Serif JP" font-size="15" letter-spacing="14" fill="#C8893A">赤坂陽月</text>')
for v in (1,2,3,4):
    for tone,moon,fg in (('dark',PAPER,PAPER),('light',INK,INK)):
        open(f'mark-B{v}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 104 104">{mark(v,moon)}</svg>')
        open(f'logo-B{v}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(22,28) scale(1.16)">{mark(v,moon)}</g>{word(fg)}</svg>')
open('../../src/assets/logo-enso-moon.txt','w').write(MOON)
print('ok')
