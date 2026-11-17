"""太陽を「満月」に見せないための3案（光線／朱色／朱色＋光線）。python3 design/logo/generate3.py"""
import math, os, importlib.util
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
spec=importlib.util.spec_from_file_location('g2','generate2.py'); g2=importlib.util.module_from_spec(spec); spec.loader.exec_module(g2)
os.chdir(here)
MOON, MOON_FAT = g2.MOON, g2.MOON_FAT
INK='#1B1916'; PAPER='#F4EFE6'
DEFS=('<defs>'
 '<radialGradient id="gold" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#F8E2B0"/><stop offset=".55" stop-color="#DDA24F"/><stop offset="1" stop-color="#B06B28"/></radialGradient>'
 '<radialGradient id="shu" cx=".4" cy=".36" r=".72"><stop offset="0" stop-color="#F06A3A"/><stop offset=".6" stop-color="#D2401F"/><stop offset="1" stop-color="#A52A15"/></radialGradient>'
 '</defs>')

def rays(cx, cy, r0, r1, r2, n=12, w=0.16, color='#DDA24F', rot=0):
    """筆で払ったような先細りの光線。長短を交互に。"""
    out=[]
    for i in range(n):
        a=math.radians(rot)+2*math.pi*i/n
        L=r1 if i%2==0 else r2
        hw=w*(1 if i%2==0 else .75)
        p1=(cx+r0*math.cos(a-hw/2*0.9), cy+r0*math.sin(a-hw/2*0.9))
        p2=(cx+r0*math.cos(a+hw/2*0.9), cy+r0*math.sin(a+hw/2*0.9))
        tip=(cx+L*math.cos(a), cy+L*math.sin(a))
        out.append(f'M{p1[0]:.2f} {p1[1]:.2f} L{tip[0]:.2f} {tip[1]:.2f} L{p2[0]:.2f} {p2[1]:.2f}Z')
    return f'<path d="{" ".join(out)}" fill="{color}"/>'

def sun(cx, cy, r, style):
    if style=='rays':      # 金の太陽＋光線
        return rays(cx,cy,r+1.5,r*1.75,r*1.45,color='#DDA24F')+f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#gold)"/>'
    if style=='shu':       # 朱色の太陽（日の丸）
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#shu)"/>'
    if style=='corona':    # 金の太陽＋細い光芒（静かな表現）
        lines=''.join(f'<line x1="{cx+(r+1.6)*math.cos(2*math.pi*i/36):.2f}" y1="{cy+(r+1.6)*math.sin(2*math.pi*i/36):.2f}" x2="{cx+(r*(1.5 if i%3==0 else 1.28))*math.cos(2*math.pi*i/36):.2f}" y2="{cy+(r*(1.5 if i%3==0 else 1.28))*math.sin(2*math.pi*i/36):.2f}"/>' for i in range(36))
        return f'<g stroke="#DDA24F" stroke-width=".55" stroke-linecap="round" opacity=".9">{lines}</g><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#gold)"/>'
    if style=='shurays':   # 朱色＋金の光線
        return rays(cx,cy,r+1.5,r*1.75,r*1.45,color='#DDA24F')+f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#shu)"/>'

def embrace(style, moon):          # 円相の月が太陽を抱く
    return f'{DEFS}{sun(56,44,13,style)}<path d="{MOON}" fill="{moon}"/>'
def inside(style, moon):           # 太陽の中に月
    fill='url(#shu)' if style.startswith('shu') else 'url(#gold)'
    if style=='corona':
        rr=''.join(f'<line x1="{50+37.5*math.cos(2*math.pi*i/48):.2f}" y1="{50+37.5*math.sin(2*math.pi*i/48):.2f}" x2="{50+(49 if i%3==0 else 44)*math.cos(2*math.pi*i/48):.2f}" y2="{50+(49 if i%3==0 else 44)*math.sin(2*math.pi*i/48):.2f}"/>' for i in range(48))
        rr=f'<g stroke="#DDA24F" stroke-width=".8" stroke-linecap="round">{rr}</g>'
    else:
        rr = rays(50,50,37,50,45,n=16,w=.12,color='#DDA24F') if style!='shu' else ''
    r = 36 if style!='shu' else 47
    m_fill = PAPER if style.startswith('shu') else INK
    sc = r/48*0.78
    return (f'{DEFS}{rr}<circle cx="50" cy="50" r="{r}" fill="{fill}"/>'
            f'<g transform="translate(50 50) scale({sc:.3f}) translate(-50 -50)"><path d="{MOON_FAT}" fill="{m_fill}"/></g>')

def word(fg): return (f'<text x="160" y="80" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">YOGETSU</text>'
    f'<text x="160" y="120" font-family="Cormorant Garamond" font-size="40" letter-spacing="9" fill="{fg}">AKASAKA</text>'
    f'<text x="162" y="148" font-family="Noto Serif JP" font-size="15" letter-spacing="14" fill="#C8893A">赤坂陽月</text>')
variants={'C1':(embrace,'rays'),'C2':(embrace,'shu'),'C3':(embrace,'shurays'),
          'C4':(inside,'rays'),'C5':(inside,'shu'),'C6':(inside,'shurays'),
          'C7':(embrace,'corona'),'C8':(inside,'corona')}
for k,(fn,st) in variants.items():
    for tone,moon,fg in (('dark',PAPER,PAPER),('light',INK,INK)):
        m=fn(st,moon)
        open(f'mark-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 104 104">{m}</svg>')
        open(f'logo-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(22,28) scale(1.16)">{m}</g>{word(fg)}</svg>')
print('ok')
