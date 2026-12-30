from pathlib import Path
src=Path('../18-integration/emprise.py').read_text()
exec(src[:src.index('catalog=')])
ancien={f.GetReference():f for f in board.GetFootprints()}
nomen={r['Repère']:r for r in read('../26-commande/nomenclature.csv')}
def fetch(ref):
 if ref in ('U301','U302'):return k.FootprintLoad('KiCad/Cyclope.pretty','RJW0024A')
 a,b=nomen[ref]['Empreinte'].split(':')
 d=Path('../26-commande/KiCad' if a in ('P1A','Cyclope','Boutons') else lib)/(a+'.pretty')
 f=k.FootprintLoad(str(d),b); return f
