"""日食に見せる案（皆既・金環・部分・ダイヤモンドリング）。python3 design/logo/generate8.py"""
import json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
E=json.load(open('enso-paths.json'))
INK='#1B1916'; NIGHT='#0E0D0B'; PAPER='#F4EFE6'
DEFS=('<defs>'
 '<radialGradient id="gold" cx=".38" cy=".35" r=".72"><stop offset="0" stop-color="#F8E2B0"/><stop offset=".55" stop-color="#DDA24F"/><stop offset="1" stop-color="#B06B28"/></radialGradient>'
 '<linearGradient id="goldline" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6DCA4"/><stop offset=".5" stop-color="#E2A957"/><stop offset="1" stop-color="#B8742E"/></linearGradient>'
 '<radialGradient id="corona" cx=".5" cy=".5" r=".5"><stop offset=".56" stop-color="#F3C982" stop-opacity=".95"/><stop offset=".64" stop-color="#E2A957" stop-opacity=".55"/><stop offset=".82" stop-color="#C8893A" stop-opacity=".16"/><stop offset="1" stop-color="#C8893A" stop-opacity="0"/></radialGradient>'
 '<radialGradient id="spark" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".25" stop-color="#FFF3D6" stop-opacity=".95"/><stop offset="1" stop-color="#F3C982" stop-opacity="0"/></radialGradient>'
 '</defs>')
def rays(r_in, lens, w=.6, n=48, color='#DDA24F', op=1):
    out=[]
    for i in range(n):
        a=2*math.pi*i/n-math.pi/2; L=lens[i%len(lens)]
        out.append(f'<line x1="{50+r_in*math.cos(a):.2f}" y1="{50+r_in*math.sin(a):.2f}" x2="{50+L*math.cos(a):.2f}" y2="{50+L*math.sin(a):.2f}"/>')
    return f'<g stroke="{color}" stroke-width="{w}" stroke-linecap="round" opacity="{op}">{"".join(out)}</g>'
def stroke(k, s, fill, dx=0, dy=0, rot=0):
    return f'<g transform="translate({50+dx} {50+dy}) rotate({rot}) scale({s}) translate(-50 -50)"><path fill="{fill}" fill-rule="evenodd" d="{E[k]}"/></g>'
def moon(r=30, dx=0, dy=0, c='MOON'): return f'<circle cx="{50+dx}" cy="{50+dy}" r="{r}" fill="{c}"/>'
def spark(x, y, s=1):
    return (f'<circle cx="{x}" cy="{y}" r="{9*s}" fill="url(#spark)"/>'
            f'<g stroke="#FFF6E2" stroke-linecap="round"><line x1="{x-11*s}" y1="{y}" x2="{x+11*s}" y2="{y}" stroke-width="{.5*s}"/><line x1="{x}" y1="{y-11*s}" x2="{x}" y2="{y+11*s}" stroke-width="{.5*s}"/></g>'
            f'<circle cx="{x}" cy="{y}" r="{1.6*s}" fill="#fff"/>')
V={
 'J1':('皆既日食：月（墨の円）を光の冠が包み、縁を金の円相が走る',
       '<circle cx="50" cy="50" r="50" fill="url(#corona)"/>'+rays(33,[47,41,43],w=.45,n=60,op=.8)+moon(29)+stroke('E1',.80,'url(#goldline)')),
 'J2':('金環日食：金の円相そのものが「光の輪」',
       '<circle cx="50" cy="50" r="46" fill="url(#corona)" opacity=".7"/>'+stroke('E1',1.0,'url(#goldline)')+moon(27)),
 'J3':('部分日食：金の太陽の右上を月が隠し、月の縁に白い三日月の一筆',
       rays(37.5,[49,44,44])+'<circle cx="50" cy="50" r="36" fill="url(#gold)"/>'+moon(31,dx=9,dy=-7)+stroke('M2',.86,'RIM',dx=9,dy=-7)),
 'J4':('ダイヤモンドリング：乾いた三日月の一筆＋一点の輝き',
       '<circle cx="50" cy="50" r="50" fill="url(#corona)" opacity=".55"/>'+moon(31)+stroke('M1',.9,'url(#goldline)')+spark(73.5,30,1.15)),
 'J5':('皆既日食＋三日月の一筆（墨の多いM2）',
       '<circle cx="50" cy="50" r="50" fill="url(#corona)"/>'+rays(33,[47,41,43],w=.45,n=60,op=.8)+moon(30)+stroke('M2',.84,'url(#goldline)')),
 'J6':('ダイヤモンドリング＋円相（E1）',
       '<circle cx="50" cy="50" r="50" fill="url(#corona)" opacity=".6"/>'+moon(28)+stroke('E1',.80,'url(#goldline)')+spark(28,69,1.05)),
}
def word(fg): return (f'<text x="160" y="80" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">YOGETSU</text>'
    f'<text x="160" y="120" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">AKASAKA</text>'
    f'<text x="162" y="148" font-family="Noto Serif JP" font-size="15" letter-spacing="14" fill="#C8893A">赤坂陽月</text>')
for k,(lab,body) in V.items():
    for tone,fg,moonc,rim in (('dark',PAPER,NIGHT,PAPER),('light',INK,INK,PAPER)):
        mk=DEFS+body.replace('"MOON"',f'"{moonc}"').replace('"RIM"',f'"{rim}"')
        open(f'mark-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mk}</svg>')
        open(f'logo-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(14,20) scale(1.32)">{mk}</g>{word(fg)}</svg>')
json.dump({k:v[0] for k,v in V.items()},open('labels-J.json','w'),ensure_ascii=False)
print('ok')
