"""Supprimer séparément les inductances des branches de condensateurs, à R et C constants."""
from pathlib import Path
src=Path('../248-commutation/U3H227.cir').read_text().splitlines()
for name,keep in [('Direct',[]),('Entree',['vin']),('Sortie',['out','radio'])]:
 nodes={l.split()[1]:l.split()[2] for l in src if l.startswith('LC') and l.split()[2] not in keep}
 omit={l.split()[0] for l in src if l.startswith('LC') and l.split()[1] in nodes}
 lines=[]
 for l in src:
  t=l.split()
  if t[0] in omit or (l.startswith('K') and omit.intersection(t[1:3])):continue
  if l.startswith('C') and t[1] in nodes:
   t[1]=nodes[t[1]];l=' '.join(t)
  if l.startswith('*'):l='* H250 '+name+' - test de sensibilite sur H227'
  lines.append(l)
 assert len([l for l in lines if l.startswith('C')])==11
 assert len([l for l in lines if l.startswith('K')])==dict(Direct=0,Entree=3,Sortie=36)[name]
 assert [l for l in lines if l.startswith(('V','B','R','X','Lsrc','LU3U4','L1 ','.'))]==[l for l in src if l.startswith(('V','B','R','X','Lsrc','LU3U4','L1 ','.'))]
 Path(name+'.cir').write_text('\n'.join(lines)+'\n')
