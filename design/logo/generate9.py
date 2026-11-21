"""J1（皆既日食＋金の円相）のブラッシュアップ。python3 design/logo/generate9.py"""
import json, math, os, random
os.chdir(os.path.dirname(os.path.abspath(__file__)))
E=json.load(open('enso-paths.json'))
INK='#1B1916'; NIGHT='#0E0D0B'; PAPER='#F4EFE6'
DEFS=('<defs>'
 '<linearGradient id="goldline" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F8E0AA"/><stop offset=".45" stop-color="#E4AC5A"/><stop offset="1" stop-color="#B5712C"/></linearGradient>'
 '<radialGradient id="corona" cx="50" cy="50" r="50" gradientUnits="userSpaceOnUse"><stop offset=".5" stop-color="#F3C982" stop-opacity=".9"/><stop offset=".6" stop-color="#E2A957" stop-opacity=".5"/><stop offset=".78" stop-color="#C8893A" stop-opacity=".14"/><stop offset="1" stop-color="#C8893A" stop-opacity="0"/></radialGradient>'
 '<radialGradient id="rayfade" cx="50" cy="50" r="50" gradientUnits="userSpaceOnUse"><stop offset=".62" stop-color="#EDBE72" stop-opacity="1"/><stop offset=".8" stop-color="#DDA24F" stop-opacity=".75"/><stop offset="1" stop-color="#C8893A" stop-opacity="0"/></radialGradient>'
 '<radialGradient id="moonvol" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#1E1A15"/><stop offset=".8" stop-color="#0F0D0B"/><stop offset="1" stop-color="#0B0A08"/></radialGradient>'
 '<radialGradient id="spark" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".25" stop-color="#FFF3D6" stop-opacity=".95"/><stop offset="1" stop-color="#F3C982" stop-opacity="0"/></radialGradient>'
 '</defs>')
def rays(r_in, base, n=60, w=.45, stretch=0.0, jitter=0.0, taper=False, seed=3, op=1):
    """stretch：左右に長い（実際の皆既日食のコロナ） / taper：先細りの三角形の光"""
    rnd=random.Random(seed); out=[]
    for i in range(n):
        a=2*math.pi*i/n-math.pi/2
        L=base[i%len(base)]*(1+stretch*math.cos(a)**2)*(1+jitter*(rnd.random()-.5))
        if taper:
            hw=math.radians(.9 if i%3==0 else .6)
            p1=(50+r_in*math.cos(a-hw),50+r_in*math.sin(a-hw)); p2=(50+r_in*math.cos(a+hw),50+r_in*math.sin(a+hw))
            out.append(f'<path d="M{p1[0]:.2f} {p1[1]:.2f} L{50+L*math.cos(a):.2f} {50+L*math.sin(a):.2f} L{p2[0]:.2f} {p2[1]:.2f}Z"/>')
        else:
            out.append(f'<line x1="{50+r_in*math.cos(a):.2f}" y1="{50+r_in*math.sin(a):.2f}" x2="{50+L*math.cos(a):.2f}" y2="{50+L*math.sin(a):.2f}"/>')
    if taper: return f'<g fill="url(#rayfade)" opacity="{op}">{"".join(out)}</g>'
    return f'<g stroke="url(#rayfade)" stroke-width="{w}" stroke-linecap="round" opacity="{op}">{"".join(out)}</g>'
def glow(op=1, r=50): return f'<circle cx="50" cy="50" r="{r}" fill="url(#corona)" opacity="{op}"/>'
def moon(r=29, vol=True, rim=True):
    s=f'<circle cx="50" cy="50" r="{r}" fill="{"url(#moonvol)" if vol else "MOON"}"/>'
    if rim: s+=f'<circle cx="50" cy="50" r="{r-.3}" fill="none" stroke="#7A5226" stroke-opacity=".55" stroke-width=".5"/>'
    return s
def enso(s=.80, k='E1'): return f'<g transform="translate(50 50) scale({s}) translate(-50 -50)"><path fill="url(#goldline)" fill-rule="evenodd" d="{E[k]}"/></g>'
def spark(x,y,s=1): return (f'<circle cx="{x}" cy="{y}" r="{8*s}" fill="url(#spark)"/><g stroke="#FFF6E2" stroke-linecap="round"><line x1="{x-10*s}" y1="{y}" x2="{x+10*s}" y2="{y}" stroke-width="{.45*s}"/><line x1="{x}" y1="{y-10*s}" x2="{x}" y2="{y+10*s}" stroke-width="{.45*s}"/></g><circle cx="{x}" cy="{y}" r="{1.4*s}" fill="#fff"/>')
V={
 'K0':('元のJ1（比較用）', glow()+rays(33,[47,41,43],w=.45,op=.8).replace('url(#rayfade)','#DDA24F')+'<circle cx="50" cy="50" r="29" fill="MOON"/>'+enso()),
 'K1':('光線を先へ行くほど消えるように／月に奥行きと光の縁', glow(.9)+rays(33,[49,43,45],w=.42)+moon()+enso()),
 'K2':('先細りの光（三角）＋フェード', glow(.85)+rays(33,[49,42,45],taper=True)+moon()+enso()),
 'K3':('コロナを左右に長く（実際の皆既日食の形）', glow(.9)+rays(33,[44,39,41],w=.42,stretch=.28,jitter=.18)+moon()+enso()),
 'K4':('光線を長短不揃いに（揺らぎのある光）', glow(.9)+rays(33,[50,42,46,40,48,43],w=.4,n=72,jitter=.22,seed=9)+moon()+enso()),
 'K5':('光線なし：柔らかな光の冠だけ（最も静か）', glow(1)+moon()+enso()),
 'K6':('K1＋円相の終わりに一点の輝き（ダイヤモンドリング）', glow(.9)+rays(33,[49,43,45],w=.42)+moon()+enso()+spark(61.5,77.5,.8)),
}
def word(fg): return (f'<text x="160" y="80" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">YOGETSU</text>'
    f'<text x="160" y="120" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">AKASAKA</text>'
    f'<text x="162" y="148" font-family="Noto Serif JP" font-size="15" letter-spacing="14" fill="#C8893A">赤坂陽月</text>')
for k,(lab,body) in V.items():
    for tone,fg,moonc in (('dark',PAPER,NIGHT),('light',INK,INK)):
        b=body.replace('"MOON"',f'"{moonc}"')
        if tone=='light': b=b.replace('url(#moonvol)',INK)
        mk=DEFS+b
        open(f'mark-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mk}</svg>')
        open(f'logo-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(14,20) scale(1.32)">{mk}</g>{word(fg)}</svg>')
# 小さいサイズ用（ファビコン）：かすれと細線を省き、光を太く
small=DEFS+glow(1,50)+rays(33,[46],w=1.6,n=24)+moon(28,rim=False)+'<circle cx="50" cy="50" r="31.5" fill="none" stroke="url(#goldline)" stroke-width="7"/>'
open('mark-K-small.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="{NIGHT}"/>{small}</svg>')
json.dump({k:v[0] for k,v in V.items()},open('labels-K.json','w'),ensure_ascii=False)
print('ok')
