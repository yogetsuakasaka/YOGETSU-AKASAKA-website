"""E1 の円相に大きな太陽を埋める／円相を三日月に見せる案。python3 design/logo/generate5.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
E=json.load(open('enso-paths.json'))
INK='#1B1916'; PAPER='#F4EFE6'
DEFS=('<defs><radialGradient id="gold" cx=".38" cy=".35" r=".72"><stop offset="0" stop-color="#F8E2B0"/><stop offset=".55" stop-color="#DDA24F"/><stop offset="1" stop-color="#B06B28"/></radialGradient>'
      '<radialGradient id="shu" cx=".4" cy=".36" r=".72"><stop offset="0" stop-color="#EE6238"/><stop offset=".6" stop-color="#CF3E1E"/><stop offset="1" stop-color="#A52A15"/></radialGradient></defs>')
def ens(k,c): return f'<path fill="{c}" fill-rule="evenodd" d="{E[k]}"/>'
def sun(cx,cy,r,g): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{g})"/>'
V={
 'G1':('E1＋朱の太陽を内側いっぱいに（円相が太陽を包む）', lambda m: sun(50,50,30,'shu')+ens('E1',m)),
 'G2':('三日月版＋朱の太陽（右上へずらし、円相の上に筆が重なる）', lambda m: sun(54,46,31,'shu')+ens('E1c',m)),
 'G3':('三日月版＋金の太陽（同じ配置）', lambda m: sun(54,46,31,'gold')+ens('E1c',m)),
 'G4':('三日月版＋朱の太陽が細い側を覆う（三日月が最もはっきり）', lambda m: ens('E1c',m)+sun(56,45,32,'shu')),
 'G5':('三日月版＋金の太陽が細い側を覆う', lambda m: ens('E1c',m)+sun(56,45,32,'gold')),
 'G6':('E1＋金の太陽を内側いっぱいに', lambda m: sun(50,50,30,'gold')+ens('E1',m)),
}
def word(fg): return (f'<text x="160" y="80" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">YOGETSU</text>'
    f'<text x="160" y="120" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">AKASAKA</text>'
    f'<text x="162" y="148" font-family="Noto Serif JP" font-size="15" letter-spacing="14" fill="#C8893A">赤坂陽月</text>')
for k,(lab,fn) in V.items():
    for tone,m,fg in (('dark',PAPER,PAPER),('light',INK,INK)):
        mk=DEFS+fn(m)
        open(f'mark-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mk}</svg>')
        open(f'logo-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(14,20) scale(1.32)">{mk}</g>{word(fg)}</svg>')
json.dump({k:v[0] for k,v in V.items()},open('labels-G.json','w'),ensure_ascii=False)
print('ok')
