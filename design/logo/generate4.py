"""筆シミュレーションの円相（enso_brush.py）＋太陽。python3 design/logo/generate4.py"""
import json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
E=json.load(open('enso-paths.json'))
INK='#1B1916'; PAPER='#F4EFE6'
DEFS=('<defs><radialGradient id="gold" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#F8E2B0"/><stop offset=".55" stop-color="#DDA24F"/><stop offset="1" stop-color="#B06B28"/></radialGradient>'
      '<radialGradient id="shu" cx=".4" cy=".36" r=".72"><stop offset="0" stop-color="#EE6238"/><stop offset=".6" stop-color="#CF3E1E"/><stop offset="1" stop-color="#A52A15"/></radialGradient></defs>')
def corona(cx,cy,r,n=36,long=1.55,short=1.3,w=.5):
    ls=''.join(f'<line x1="{cx+(r+1.4)*math.cos(2*math.pi*i/n):.2f}" y1="{cy+(r+1.4)*math.sin(2*math.pi*i/n):.2f}" x2="{cx+r*(long if i%3==0 else short)*math.cos(2*math.pi*i/n):.2f}" y2="{cy+r*(long if i%3==0 else short)*math.sin(2*math.pi*i/n):.2f}"/>' for i in range(n))
    return f'<g stroke="#DDA24F" stroke-width="{w}" stroke-linecap="round">{ls}</g>'
def enso(k,color,scale=1.0):
    if scale==1.0: return f'<path fill="{color}" fill-rule="evenodd" d="{E[k]}"/>'
    return f'<g transform="translate(50 50) scale({scale}) translate(-50 -50)"><path fill="{color}" fill-rule="evenodd" d="{E[k]}"/></g>'
SX,SY=53,48
V={
 'F1':('円相（力強い一筆）＋金の太陽・細い光芒', lambda m: corona(SX,SY,9.5)+f'<circle cx="{SX}" cy="{SY}" r="9.5" fill="url(#gold)"/>'+enso('E1',m)),
 'F2':('円相（力強い一筆）＋朱の太陽', lambda m: f'<circle cx="{SX}" cy="{SY}" r="11" fill="url(#shu)"/>'+enso('E1',m)),
 'F3':('閉じる円相＋朱の太陽', lambda m: f'<circle cx="50" cy="50" r="11" fill="url(#shu)"/>'+enso('E2',m)),
 'F4':('軽やかな円相＋金の太陽・細い光芒', lambda m: corona(SX,SY,9)+f'<circle cx="{SX}" cy="{SY}" r="9" fill="url(#gold)"/>'+enso('E3',m)),
 'F5':('太陽の中に月：光芒をまとう金の太陽に墨の円相', lambda m: corona(50,50,38,n=48,long=1.29,short=1.16,w=.7)+'<circle cx="50" cy="50" r="38" fill="url(#gold)"/>'+enso('E1',INK,0.74)),
 'F6':('太陽の中に月：朱の太陽に白い円相', lambda m: '<circle cx="50" cy="50" r="48" fill="url(#shu)"/>'+enso('E1',PAPER,0.86)),
}
def word(fg): return (f'<text x="160" y="80" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">YOGETSU</text>'
    f'<text x="160" y="120" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">AKASAKA</text>'
    f'<text x="162" y="148" font-family="Noto Serif JP" font-size="15" letter-spacing="14" fill="#C8893A">赤坂陽月</text>')
for k,(lab,fn) in V.items():
    for tone,m,fg in (('dark',PAPER,PAPER),('light',INK,INK)):
        mk=DEFS+fn(m)
        open(f'mark-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mk}</svg>')
        open(f'logo-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(14,20) scale(1.32)">{mk}</g>{word(fg)}</svg>')
json.dump({k:v[0] for k,v in V.items()},open('labels-F.json','w'),ensure_ascii=False)
print('ok')
