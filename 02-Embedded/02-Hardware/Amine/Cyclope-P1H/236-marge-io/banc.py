import marge as x
from pathlib import Path
src=Path('../174-horloge/FrontFin.cir').read_text().splitlines()
for fab in ('J','P'):
 x.fab=fab
 x.configuration(fab,0)
 out=['H236 '+fab+' SCCB 24MHz, 70C, matrice H232']
 for row in x.rc.lines:
  s=list(row)
  if s[0]=='Rserie':s[3]=str(x.m.k*x.m.new['AL1','io']+.175)
  if s[0]=='IaU161':s[-1]='41.666666666667n)'
  if s[0]=='I95':s[-2:]=['19.833333333333n','41.666666666667n)']
  out.append(' '.join(s))
 out.extend(v for v in src if v.startswith('.'))
 Path('Capture'+fab+'.cir').write_text('\n'.join(out)+'\n')
