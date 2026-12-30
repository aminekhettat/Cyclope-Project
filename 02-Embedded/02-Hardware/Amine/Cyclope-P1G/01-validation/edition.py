from pathlib import Path
import figures
import markdown,subprocess,re
css="""@page{size:A4;margin:16mm 15mm 16mm;@bottom-left{content:'BLIND SYSTEMS    /    CYCLOPE     •     REVUE DE CONCEPTION     /     30.12.2026';font:8pt Arial;color:#32526a}@bottom-right{content:counter(page);font:9pt Arial;color:#32526a}}body{font:10.4pt/1.39 'Liberation Sans',sans-serif;color:#192f45;margin:0}h1,h2,h3{break-after:avoid;line-height:1.13;color:#103653}h1{font-size:23pt;margin:0 0 7mm;padding:4mm 0 0;border-top:6px solid #148179}h2{font-size:15pt;margin:6mm 0 2mm;color:#0a6968}p,li{orphans:3;widows:3;margin:0 0 2.8mm}li{padding-left:1mm}ol,ul{padding-left:6mm}a{color:#006c78;text-decoration:underline}table{width:100%;border-collapse:collapse;font-size:9.1pt;line-height:1.31;margin:4mm 0;overflow-wrap:anywhere}tr{break-inside:avoid}td,th{padding:1.7mm;text-align:left;vertical-align:top;border-bottom:.3mm solid #cad9dd}th{background:#153952;color:white}td:first-child{font-weight:bold;color:#0c5d61}tr:nth-child(even){background:#edf5f5}thead{display:table-header-group}section+section{break-before:page}.risk table{font-size:8.1pt}.risk td,.risk th{padding:1mm}strong{color:#0a485e}code{font-size:9pt}section:not(.risk) td:first-child{min-width:24mm}.risk td:first-child{min-width:15mm}.risk table:has(tr td:nth-child(8)) td:nth-child(5){min-width:10mm}.risk table:has(tr td:nth-child(8)) td:nth-child(7){min-width:7mm}.risk table:has(tr td:nth-child(9)) td:last-child{min-width:12mm}html{print-color-adjust:exact}"""
def export(n,parts):
 body=''
 for key in parts:
  raw=Path(key+'.md').read_text()
  html=markdown.markdown(raw,extensions=['tables','sane_lists'])
  if key=='Revue':
   html=html.replace('<h2>Architecture fonctionnelle','<h2 style="break-before:page;margin-top:0">Architecture fonctionnelle').replace('<h2>F1 et F2',figures.structure()+'<h2>F1 et F2').replace('<h2>F1 ·',figures.fault()+'<h2>F1 ·').replace('<h2>F6 et',figures.temps()+'<h2>F6 et').replace('<p><strong>Résultat discriminant','<h2 style="break-before:page;margin-top:0">Essais de commande et de coupure</h2><p><strong>Résultat discriminant')
   html=re.sub('<h2>(F1 et F2|F7 et F8|F1 ·|F3 ·|F4 ·|F5 ·|F6 et F8|F9 ·|Ordre de)',r'<h2 style="break-before:page;margin-top:0">\1',html)
  body+='<section class="'+('risk' if key in ['Camera','Mecanique','Energie'] else '')+'">'+html+'</section>'
 p=Path(n+'.html');p.write_text('<!doctype html><html lang="fr"><meta charset="utf-8"><title>Cyclope GEN3 • '+n+'</title><style>'+css+'</style><body>'+body+'</body></html>')
 subprocess.run(['google-chrome','--headless','--disable-gpu','--user-data-dir=/tmp/cyclope-edition','--no-pdf-header-footer','--print-to-pdf='+str(Path(n+'.pdf').resolve()),p.resolve().as_uri()],check=True)
export('Cyclope-P1G',['Revue','Fonctions'])
export('AMDEC',['fmea-cyclope-2026-12-30','Energie','Camera','Mecanique'])
