"""Contrôle du fichier livré, sans réutiliser le générateur du banc."""
import csv,math,numpy as np
from pathlib import Path
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def number(s):
 if 'k' in s[:-1]:return float(s.replace('k','.'))*1000
 if s[-1] in 'knmu':return float(s[:-1])*dict(k=1e3,n=1e-9,m=1e-3,u=1e-6)[s[-1]]
 return float(s)
rows=[]
for nom in ('H227','V1','V2','C22'):
 carte='H227' if nom=='H227' else 'V1'
 bom=read('../245-cem/test-reports/'+('V2' if nom=='V2' else 'V1')+'/BOM.csv')
 values={r['Repere']:r['Valeur'].replace(' ','').replace('F','') for r in bom}
 if nom=='C22':values['C22']='1u'
 lines=Path('U3'+nom+'.cir').read_text().splitlines()
 stim=[s for s in lines if s.startswith(('V','B','X','.'))]
 if nom=='H227':common=stim
 assert stim==common and len([s for s in stim if s.startswith('.meas')])==12
 d={s.split()[0]:s.split()[1:] for s in lines if not s.startswith(('*','.'))}
 for r in ['R9','R10','R11']:
  assert number(d[r][2])==number(values[r])
 for group,refs in [('Entree','C7 C5 C6'.split()),('Sortie','C8 C9 C10 C11 C12 C22 C21 C113 U3U4'.split())]:
  m=len(refs);L=np.zeros((m,m))
  for j,k in enumerate(refs):
   terminal='vin' if group=='Entree' else 'out' if j<4 else 'radio'
   l=d['L'+k]
   if k=='U3U4':
    assert l[:2]==['out','radio']
   else:
    assert l[:2]==['x'+k,terminal] and d[k][:2]==['x'+k,'0']
    assert math.isclose(number(d[k][2])*2,number(values[k]))
    assert d[k][3]=='Rser=20m'
   L[j,j]=number(l[2])*1e9
  for k,v in d.items():
   if k.startswith('K') and v[0][1:] in refs:
    i,j=[refs.index(u[1:]) for u in v[:2]]
    assert i!=j and L[i,j]==0
    L[i,j]=L[j,i]=float(v[2])*math.sqrt(L[i,i]*L[j,j])
  if group=='Entree':
   G=np.eye(3)*.5
   for r in read(('../233-boucles' if nom=='H227' else '../245-cem/test-reports/V1')+'/Mutuelles.csv'):
    if r['Boucle']=='Entree':
     i,j=refs.index(r['A']),refs.index(r['B'])
     G[i,j]+=float(r['M_nH']);G[j,i]=G[i,j]
  else:
   G=np.array([[float(r[k]) for k in refs] for r in read('../246-v33/Inductances'+carte+'.csv')])+np.diag([.5]*8+[0])
  err=np.max(abs(L-G));ev=np.linalg.eigvalsh(L).min()
  assert err<1e-8 and ev>0
  rows.append([nom,group,m,ev,err])
with open('Controle.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Groupe Taille Lambda_min_nH Erreur_max_nH'.split());w.writerows(rows)
