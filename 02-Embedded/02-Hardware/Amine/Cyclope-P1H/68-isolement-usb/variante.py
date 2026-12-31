"""Chiffrage et identification avant tout changement du produit."""
import csv
from pathlib import Path
def read(name):
 with open(name) as f:return list(csv.reader(f,delimiter=';'))
def save(name,rows):
 with open(name,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
m={r:c for v,r,c,_ in read('../56-double-surveillance/projections.csv') if v=='SYS conservé'}
for v,r,c,d,_ in read(next(Path('..').glob('60-*/delta.csv'))):
 if v=='H60 deux fronts':
  assert m.get(r,'')==c
  m[r]=d
assert (len(m),len(set(m.values())))==(114,48)
base=set(m.values())
h,*rows=read('../67-usb-esp/catalogue.csv')
codes='C852808 C25104 C852823 C477447 C1525 C25744'.split()
sub=[r for r in rows if r[0] in codes]
assert len(sub)==6 and all(r[1]==r[4] and r[5]=='InStock' for r in sub)
save('catalogue.csv',[h]+sub)
extra=dict(zip('R681 R682 R683 U681 C681 R684'.split(),codes))
assert m.keys().isdisjoint(extra)
m.update(extra)
labels={r:k for r,k,s in read(next(Path('..').glob('58-*/marquage.csv')))[1:] if k=='Test' or r in ('R33','C57')}
assert len(labels)==32 and 'TP31' not in labels
labels['TP31']='Test'
assert labels.keys().isdisjoint(m)
save('reperes.csv',[['Repère imprimé','Type','Code']]+[[r,'Composant',m[r]] for r in sorted(m)]+[[r,labels[r],''] for r in sorted(labels)])
print(len(m),len(set(m.values())),sorted(set(m.values())-base),len(labels)+len(m))
