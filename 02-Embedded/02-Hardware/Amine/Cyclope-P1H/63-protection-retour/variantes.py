from pathlib import Path
src=Path('retourH63.cir').read_text()
for i,n in enumerate(['coeur','analog']):
 s=src if not i else src.replace('1P5','2P8').replace('18.75','80')
 s=s.replace('method=gear reltol=.002','method=trap reltol=.003 vntol=10u abstol=10n trtol=7')
 Path(n+'H63.cir').write_text(s)
