from pathlib import Path
src=Path('../19-catalogue/extraire.py').read_text()
exec(src[:src.index('src=list')]+"src=list(csv.DictReader(open('achats.csv',encoding='utf-8-sig'),delimiter=';'))\n"+src[src.index('tmp=Path'):])
prev=Path('../19-catalogue/verifier.py').read_text()
exec(prev[prev.index('tmp=Path'):prev.index('for r in src:\n if r')])
