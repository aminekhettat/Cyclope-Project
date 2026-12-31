"""Plan de sondage hors tension. La vue arrière retourne le circuit autour de l'axe vertical."""
import csv,html
from pathlib import Path
sondes=sorted(csv.DictReader(open('sondes.csv'),delimiter=';'),key=lambda r:int(r['ref'][2:-2]))
assert len(sondes)==len(set(r['ref'] for r in sondes))==24
s=['''<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cyclope P1G-52B · Localisation des sondes</title>
<style>
*{box-sizing:border-box}body{background:#f4f6f7;color:#152f3b;max-width:1180px;margin:auto;padding:20px;font:16px/1.42 system-ui}h1{font-size:clamp(23px,3vw,34px);margin:0}h2{font-size:18px;margin:0 0 8px}p{margin:8px 0 18px}
main{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}article{background:white;padding:18px;border:1px solid #d5dee4;border-radius:12px}
svg{width:100%;display:block;background:#edf2f2}g{cursor:pointer}circle{fill:#fff6bc;stroke:#0c313a;stroke-width:1}g.on text{font-size:15px;paint-order:stroke;stroke:#ff8238;stroke-width:2px}g.on circle{r:14px;fill:#ff8238;stroke:white;stroke-width:2}text{text-anchor:middle;fill:#092935;font:bold 10px sans-serif}
section{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:12px}button{background:#f4f6f7;color:inherit;text-align:left;padding:8px;border:1px solid transparent;border-radius:6px;font-size:14px;cursor:pointer}button[aria-pressed=true]{border-color:#b64200;background:#ffe4cc}b{display:inline-block;width:54px}output{position:sticky;top:0;display:block;padding:13px 15px;background:#15394a;color:white;margin-bottom:16px;border-radius:9px;z-index:1}
@media(max-width:800px){main{grid-template-columns:1fr}}@media(max-width:420px){section{grid-template-columns:1fr}}@media print{body{padding:0}main{grid-template-columns:1fr 1fr}button{font-size:11px;padding:3px}}
</style>
<h1>Cyclope · 24 points de test</h1>
<p>P1G-52B · Carte principale vue hors boîtier. Repérage à sec, hors tension, sans cellule. Sélectionner un signal pour afficher ses coordonnées KiCad en millimètres.</p><output aria-live="polite"></output><main>''']
for face,title in [('F.Cu','Avant · côté ESP32-S3'),('B.Cu','Arrière · côté U401')]:
 reverse=face=='B.Cu'
 s.append(f'<article><h2>{title}</h2><svg viewBox="-12 -12 864 434" role="img" aria-label="{title}">')
 transform='translate(840 0) scale(-1 1)' if reverse else ''
 s.append(f'<path fill="#185956" transform="{transform}" d="M0 0 H840 V374 H580 L574 380 H560 V410 H200 V380 H0 Z"/>')
 if not reverse:s.append('<rect x="200" width="360" height="389" fill="#28736e"/><text x="380" y="200" style="fill:white;font-size:25px">U4</text>')
 else:s.append('<rect x="292" y="76" width="154" height="110" fill="#28736e"/><text x="369" y="138" style="fill:white;font-size:20px">U401</text>')
 buttons=[]
 for r in sondes:
  if r['face']!=face:continue
  name=r['ref'].split('.')[0];net=html.escape(r['net'])
  x=round((float(r['x_mm'])-79)*20,3);y=round((float(r['y_mm'])-63)*20,3)
  if reverse:x=840-x
  s.append(f'<g id="{name}" transform="translate({x} {y})"><title>{name} · {net}</title><circle r="7.5"/><text y="3.5">{name[2:]}</text></g>')
  msg=f"{name} · {net} · {face} · X {r['x_mm']} mm · Y {r['y_mm']} mm · Rayon libre estimé {r['rayon_libre_mm']} mm"
  buttons.append(f'<button data-ref="{name}" data-info="{msg}"><b>{name}</b>{net}</button>')
 s.append('</svg><section>'+''.join(buttons)+'</section></article>')
s.append('''</main>
<p>Vue arrière en miroir horizontal. Les coordonnées restent celles du fichier KiCad. Les surfaces colorées servent de repères. Vérifier la révision, le sens et l’accès réel avant toute mesure. TP12 rejoint la branche de jauge et TP43 observe la sortie INT de U401.</p>
<script>
const boutons=document.querySelectorAll('button')
function choisir(el){
 for(const b of boutons){
  document.getElementById(b.dataset.ref).classList.toggle("on",b===el)
  b.setAttribute('aria-pressed',String(b===el))
 }
 const g=document.getElementById(el.dataset.ref);g.parentNode.append(g)
 document.querySelector("output").textContent=el.dataset.info
}
for(const b of boutons){
 b.onclick=()=>choisir(b)
 document.getElementById(b.dataset.ref).onclick=b.onclick
}
choisir(document.querySelector('[data-ref=TP12]'))
</script></html>''')
Path('Points.html').write_text(''.join(s))
