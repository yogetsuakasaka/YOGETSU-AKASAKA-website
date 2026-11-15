"""ロゴ（三日月の円相＋太陽）を生成する。python3 design/logo/generate.py"""
import math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def crescent(gap_deg=-40, span=322, R=44, wmax=17, wmin=0.5, cx=50, cy=50):
    N=360; gap=math.radians(gap_deg); thick=gap+math.pi
    start=gap+math.radians((360-span)/2)
    outer=[];inner=[]
    for i in range(N+1):
        t=i/N; a=start+math.radians(span)*t
        c=(1+math.cos(a-thick))/2
        w=(wmax*c**1.6+wmin)*min(1,t/0.05)**0.5*min(1,(1-t)/0.03)**0.5
        n=0.14*math.sin(a*23+1)+0.09*math.sin(a*41+2)   # 筆のかすれ（控えめ）
        ro=R+0.2*math.sin(a*9); ri=ro-w+n*min(1,w/3)
        outer.append((cx+ro*math.cos(a),cy+ro*math.sin(a))); inner.append((cx+ri*math.cos(a),cy+ri*math.sin(a)))
    return "M"+" L".join(f"{x:.2f} {y:.2f}" for x,y in outer+inner[::-1])+"Z"

D=crescent(); gap=math.radians(-40)
def at(r): return 50+r*math.cos(gap), 50+r*math.sin(gap)
S1=at(22); S3=at(9)
GRAD='<defs><radialGradient id="sg" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#F6DFAE"/><stop offset=".55" stop-color="#D9A04F"/><stop offset="1" stop-color="#A9662A"/></radialGradient></defs>'
def sun(v):
    if v==1: return f'<circle cx="{S1[0]:.2f}" cy="{S1[1]:.2f}" r="8.5" fill="#D9A04F"/>'
    if v==2: return f'<circle cx="{S1[0]:.2f}" cy="{S1[1]:.2f}" r="8.5" fill="url(#sg)"/><circle cx="{S1[0]:.2f}" cy="{S1[1]:.2f}" r="12.5" fill="none" stroke="#D9A04F" stroke-opacity=".35" stroke-width=".6"/>'
    return f'<circle cx="{S3[0]:.2f}" cy="{S3[1]:.2f}" r="22" fill="url(#sg)"/>'
def mark(v, moon='#F4EFE6'):
    return f'{GRAD}{sun(v)}<path d="{D}" fill="{moon}"/>' if v==3 else f'{GRAD}<path d="{D}" fill="{moon}"/>{sun(v)}'
def word(fg): return (f'<text x="160" y="80" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">YOGETSU</text>'
    f'<text x="160" y="120" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">AKASAKA</text>'
    f'<text x="162" y="148" font-family="Noto Serif JP" font-size="15" letter-spacing="14" fill="#C8893A">赤坂陽月</text>')
for v in (1,2,3):
    for tone,moon,fg in (('dark','#F4EFE6','#F4EFE6'),('light','#1B1916','#1B1916')):
        open(f'mark-A{v}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mark(v,moon)}</svg>')
        open(f'logo-A{v}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(22,28) scale(1.16)">{mark(v,moon)}</g>{word(fg)}</svg>')
# サイト用（Astroコンポーネントが読み込む）
open('../../src/assets/logo-paths.json','w').write(
  '{"moon":"%s","sun1":[%.2f,%.2f],"sun3":[%.2f,%.2f]}' % (D,S1[0],S1[1],S3[0],S3[1]))
# ファビコン（A-3）
open('../../public/favicon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 112 112"><rect x="-6" y="-6" width="112" height="112" rx="22" fill="#0E0D0B"/>{mark(3)}</svg>')
print('generated')
