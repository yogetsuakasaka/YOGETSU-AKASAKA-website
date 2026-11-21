"""光芒の金の太陽 × 三日月の一筆（M1〜M3）。python3 design/logo/generate7.py"""
import json, os, importlib.util
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
spec=importlib.util.spec_from_file_location('g6','generate6.py'); g6=importlib.util.module_from_spec(spec)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(g6)
os.chdir(here)
E=json.load(open('enso-paths.json')); g6.E=E
rays, disc, enso, enso_split, DEFS, INK, word = g6.rays, g6.disc, g6.enso, g6.enso_split, g6.DEFS, g6.INK, g6.word
R=[49,44,44]
V={
 'I1':('三日月の一筆（M1）を太陽の中に', rays(37.5,R)+disc()+enso('M1',.80)),
 'I2':('M1 を大きく：太陽の縁を越えた部分は白（三日月が太陽を抱く）', rays(37.5,R)+disc()+enso_split('M1',.98,36,dx=-2,dy=1)),
 'I3':('墨の多い三日月（M2）を太陽の中に', rays(37.5,R)+disc()+enso('M2',.80)),
 'I4':('最も乾いた筆（M3）を太陽の中に', rays(37.5,R)+disc()+enso('M3',.82)),
 'I5':('M1 ＋ 細かく均一な光芒（静か）', rays(37.5,[45],w=.45,n=72)+disc()+enso('M1',.80)),
 'I6':('M2 を大きく：縁を越えた部分は白', rays(37.5,R)+disc()+enso_split('M2',.98,36,dx=-2,dy=1)),
}
for k,(lab,body) in V.items():
    for tone,fg in (('dark','#F4EFE6'),('light',INK)):
        mk=DEFS+body.replace('fill="OUT"', f'fill="{fg}"')
        open(f'mark-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mk}</svg>')
        open(f'logo-{k}-{tone}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 170"><g transform="translate(14,20) scale(1.32)">{mk}</g>{word(fg)}</svg>')
json.dump({k:v[0] for k,v in V.items()},open('labels-I.json','w'),ensure_ascii=False)
print('ok')
