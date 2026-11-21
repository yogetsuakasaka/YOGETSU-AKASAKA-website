"""F5（光芒をまとう金の太陽＋墨の円相）の展開。python3 design/logo/generate6.py"""
import json, math, os, random
os.chdir(os.path.dirname(os.path.abspath(__file__)))
E=json.load(open('enso-paths.json'))
INK='#1B1916'
DEFS=('<defs><radialGradient id="gold" cx=".38" cy=".35" r=".72"><stop offset="0" stop-color="#F8E2B0"/><stop offset=".55" stop-color="#DDA24F"/><stop offset="1" stop-color="#B06B28"/></radialGradient>'
      '<radialGradient id="shu" cx=".4" cy=".36" r=".72"><stop offset="0" stop-color="#EE6238"/><stop offset=".6" stop-color="#CF3E1E"/><stop offset="1" stop-color="#A52A15"/></radialGradient>'
      '<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset=".62" stop-color="#E9B567" stop-opacity=".55"/><stop offset="1" stop-color="#E9B567" stop-opacity="0"/></radialGradient></defs>')
def rays(r_in, lens, w=.75, color='#DDA24F', n=48, jitter=0, seed=1):
    rnd=random.Random(seed); out=[]
    for i in range(n):
        a=2*math.pi*i/n - math.pi/2
        L=lens[i%len(lens)]*(1+jitter*(rnd.random()-.5))
        out.append(f'<line x1="{50+r_in*math.cos(a):.2f}" y1="{50+r_in*math.sin(a):.2f}" x2="{50+L*math.cos(a):.2f}" y2="{50+L*math.sin(a):.2f}"/>')
    return f'<g stroke="{color}" stroke-width="{w}" stroke-linecap="round">{"".join(out)}</g>'
def disc(r=36, fill='gold'): return f'<circle cx="50" cy="50" r="{r}" fill="url(#{fill})"/>'
def enso_split(k, s, r, dx=0, dy=0, outside='OUT'):
    """太陽の内側は墨、外側は背景に合わせた色（暗い背景では白）で描く。"""
    g=f'<g transform="translate({50+dx} {50+dy}) scale({s}) translate(-50 -50)"><path fill="{{c}}" fill-rule="evenodd" d="{E[k]}"/></g>'
    return (f'<clipPath id="in{r}"><circle cx="50" cy="50" r="{r}"/></clipPath>'
            f'<mask id="out{r}"><rect x="-10" y="-10" width="120" height="120" fill="#fff"/><circle cx="50" cy="50" r="{r}" fill="#000"/></mask>'
            f'<g clip-path="url(#in{r})">{g.format(c=INK)}</g><g mask="url(#out{r})">{g.format(c=outside)}</g>')
def enso(k='E1c', s=.74, dx=0, dy=0, c=INK):
    return f'<g transform="translate({50+dx} {50+dy}) scale({s}) translate(-50 -50)"><path fill="{c}" fill-rule="evenodd" d="{E[k]}"/></g>'
R=[49,44,44]   # 長・短・短
V={
 'H1':('基本形（F5を三日月版の円相で）', disc()+enso()),
 'H2':('円相を大きく、太陽の縁ぎりぎりまで', disc()+enso(s=.92)),
 'H3':('円相が太陽の縁からはみ出す（動きのある一筆）', disc(33)+enso(s=1.02,dx=1,dy=0)),
 'H4':('光芒を細かく均一に（72本・静か）', None),
 'H5':('光芒の長さを不揃いに（手描きの揺らぎ）', None),
 'H6':('光芒なし・柔らかな光の輪（後光）', None),
 'H7':('朱の太陽＋金の光芒＋墨の円相', None),
 'H8':('元のE1の円相（比較用）', disc()+enso('E1',.74)),
}
V['H1']=(V['H1'][0], rays(37.5,R)+V['H1'][1])
V['H2']=(V['H2'][0], rays(37.5,R)+disc()+enso_split('E1c',.92,36))
V['H3']=(V['H3'][0], rays(34.5,[47,41,41])+disc(33)+enso_split('E1c',1.02,33,dx=1))
V['H4']=(V['H4'][0], rays(37.5,[45],w=.45,n=72)+disc()+enso())
V['H5']=(V['H5'][0], rays(37.5,[49,43,45,42,47,43],w=.7,n=48,jitter=.12,seed=4)+disc()+enso())
V['H6']=(V['H6'][0], '<circle cx="50" cy="50" r="50" fill="url(#glow)"/>'+disc()+enso())
V['H7']=(V['H7'][0], rays(37.5,R)+disc(fill='shu')+enso())
V['H8']=(V['H8'][0], rays(37.5,R)+V['H8'][1])
def word(fg): return (f'<text x="160" y="80" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">YOGETSU</text>'
    f'<text x="160" y="120" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">AKASAKA</text>'
    f'<text x="162" y="148" font-family="Noto Serif JP" font-size="15" letter-spacing="14" fill="#C8893A">赤坂陽月</text>')
for k,(lab,body) in V.items():
    for tone,fg in (('dark','#F4EFE6'),('light',INK)):
        mk=DEFS+body.replace('fill="OUT"', f'fill="{fg}"')
        open(f'mark-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mk}</svg>')
        open(f'logo-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(14,20) scale(1.32)">{mk}</g>{word(fg)}</svg>')
json.dump({k:v[0] for k,v in V.items()},open('labels-H.json','w'),ensure_ascii=False)
print('ok')
