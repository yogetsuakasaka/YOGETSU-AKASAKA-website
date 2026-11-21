"""K5（光の冠のみ）と J1（直線の光）の中間案。python3 design/logo/generate10.py"""
import json, os, importlib.util, io, contextlib
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
spec=importlib.util.spec_from_file_location('g9','generate9.py'); g9=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(g9)
os.chdir(here)
rays, glow, moon, enso, word, DEFS = g9.rays, g9.glow, g9.moon, g9.enso, g9.word, g9.DEFS
INK, NIGHT, PAPER = g9.INK, g9.NIGHT, g9.PAPER
BLUR='<defs><filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation=".6"/></filter></defs>'
def blurred(svg): return f'<g filter="url(#soft)">{svg}</g>'
base = lambda extra: glow(1)+extra+moon()+enso()
V={
 'L0':('左の案（光の冠のみ）', base('')),
 'L1':('ほのかな光線：J1の光線を薄く（30%）', base(rays(33,[47,41,43],w=.42,op=.3))),
 'L2':('細い光線を少しだけ（24本）', base(rays(33,[46,41],w=.4,n=24,op=.55))),
 'L3':('髪の毛ほどの細い光線（72本・光の冠に溶ける）', base(rays(33,[45,40,42],w=.22,n=72,op=.6))),
 'L4':('短い光線が輪の縁から少しだけ', base(rays(33,[41,38,39.5],w=.4,n=60,op=.75))),
 'L5':('ぼかした光の筋（光が射す感じ）', base(blurred(rays(33,[48,42,45],w=.7,n=48,op=.6)))),
 'L6':('光の冠＋上下左右だけ長い光（静かな十字の光）', base(rays(33,[49]+[40]*5,w=.35,n=48,op=.55))),
 'L7':('J1の光線を短く・半透明に（右の案寄り）', base(rays(33,[44,39.5,41.5],w=.42,op=.65))),
}
for k,(lab,body) in V.items():
    for tone,fg,moonc in (('dark',PAPER,NIGHT),('light',INK,INK)):
        b=body.replace('"MOON"',f'"{moonc}"')
        if tone=='light': b=b.replace('url(#moonvol)',INK)
        mk=DEFS+BLUR+b
        open(f'mark-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mk}</svg>')
        open(f'logo-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(14,20) scale(1.32)">{mk}</g>{word(fg)}</svg>')
json.dump({k:v[0] for k,v in V.items()},open('labels-L.json','w'),ensure_ascii=False)
print('ok')
