from parametres import *
from pathlib import Path
src=Path('../06-aluminium/aluH06.cir').read_text()
# H06, arch A. Les deux valeurs sont extraites pour idx 6 et 7.
import re
lines=[]
for line in src.splitlines():
 if line.startswith('.step') or line.startswith('.tran') or line.startswith('.end') or line.startswith('.meas'):continue
 if 'table(idx' in line:
  seq=re.search(r'table\(idx,([^)]*)\)',line)[1].split(',')[1::2]
  assert len(seq)==12
  line=re.sub(r'table\(idx,[^)]*\)',seq[6] if seq[6]==seq[7] else 'if(worn,'+seq[7]+','+seq[6]+')',line)
 lines.append(line)
values=[]
for tag,L,H,E,A in variants:
 for plate in plates:
  n,l,h,t,a=plate
  area=2*(L*H+L*E+H*E)*1e-6
  m=metal(plate,E)
  values.append(dict(idx=len(values),version=tag,plaque=n,masse=m,surface=area,
    r71=2+1000*1.1/3/a if a else 1e12,air=1000*.35/.026/a if a else 0,
    r74=30+1000*((22 if l==32 else 18)+6+max(0,E-16-.3)-t)/(180*t*h) if t else 1e12,
    r76=(160 if l==32 else 260) if t else 1e12))
export('reseau',values)
def tab(k):return 'table(idx,'+','.join(str(r['idx'])+','+str(round(r[k],10)) for r in values)+')'
out=['* H74 contact et masse, architecture A','.step param idx 0 34 1','.step param worn list 0 1','.step param gap list 0 1','.step param ta list 25 35']
for k in ['masse','surface','r71','air','r74','r76']:out.append('.param p'+k+'='+tab(k))
repl={'C7':'max(.01,.9*pmasse)','R71':'pr71+gap*pair','R74':'pr74','R76':'pr76','R73':'if(pmasse>0,150,1T)','R7amb':'if(pmasse>0,1T,100)','R3amb':'1/((psurface/2-320u)*8)','R5amb':'2/(psurface*8*if(worn,.55,1))'}
for line in lines[1:]:
 key=line.split()[0]
 if key in repl:line=re.sub(r'\{[^}]*\}','{'+repl[key]+'}',line)
 if key=='Va':line='Va amb 0 {ta}'
 out.append(line.replace('ic=35','ic={ta}'))
for j in range(8):out.append(f'.meas tran t{j} find V(n{j}) at=7200')
out+=['.tran 0 7200 0 10 uic','.end']
Path('aluH74.cir').write_text('\n'.join(out)+'\n')
