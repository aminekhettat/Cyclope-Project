from identifier import *
import re
after=Path('Contours')/pcb.name
refs={r['Ref'] for r in read('Affectations.csv')}
names={r['Apres']:r['Avant'] for r in read('Affectations.csv')}
edits={r['UUID'] for r in read('Modifications.csv') if r['Modifie']=='1' and r['Ref'] in refs}
def stripped(file):
 seen=set()
 def sub(m):
  g=m[0]
  id=re.search(r'\(uuid "([^"]+)"',g)[1]
  if id not in edits:return g
  seen.add(id)
  assert 'SilkS' in g
  return re.sub(r'\((start|end) ([-0-9.]+) ([-0-9.]+)\)',r'(\1)',g)
 s=re.sub(r'(?ms)^\t\t\(fp_(?:line|circle)\n.*?^\t\t\)$',sub,file.read_text())
 assert seen==edits
 for new,old in names.items():s=s.replace(new,old)
 return s
assert stripped(pcb)==stripped(after)
c=k.LoadBoard(str(after))
assert len(c.GetFootprints())==166
prior={tuple(sorted((v['UUID_encre'],v['UUID_pad']))) for v in read('../243-plafonds/Mesures.csv') if v['Carte']=='H227'}
pairs,vias=inspect('Contours',c)
assert pairs.keys()<=prior and len(prior)==471
save('Restes','Carte Face Nature Ref Pad Jeu_mm UUID_encre UUID_pad',sorted(pairs.values()))
print('Restes',Counter(v[2] for v in pairs.values()),flush=True)
import os,shutil
def areas(boardfile,tag):
 folder=Path(os.environ['BS_SESSION_TMP'])/tag
 shutil.copytree(pcb.parent,folder)
 dst=folder/pcb.name
 shutil.copyfile(boardfile,dst)
 board=k.LoadBoard(str(dst))
 board.BuildConnectivity()
 k.ZONE_FILLER(board).Fill(board.Zones())
 return {(uid(z),layer):sh.union_all(list(poly(z.GetFilledPolysList(layer)))) for z in board.Zones() if not z.GetIsRuleArea() for layer in (k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu) if z.IsOnLayer(layer)}
a=areas(pcb,'reference');d=areas(after,'correction')
assert a.keys()==d.keys() and len(a)>0
rows=[[*key,a[key].area,d[key].area,a[key].symmetric_difference(d[key]).area] for key in sorted(a)]
save('Zones','UUID Couche Avant_mm2 Apres_mm2 Difference_mm2',rows)
print('zones',len(rows),sum(x[-1] for x in rows))
assert all(x[-1]==0 for x in rows)
