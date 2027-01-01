"""Conduction différentielle entre C18 et J2, comparaison directe et par superposition."""
import sys,tempfile,shutil
sys.path.insert(0,'../158-retours')
from ports import *
rev,h=sys.argv[1:]
src={'179':'../179-diagonale/Diagonale','198':'../198-coeur/Coeur'}[rev]
net='DVDD' if h in ('0.04','0.02') else 'GND'
test=('boucle','C18.1','J2.15') if net=='DVDD' else ('boucle','J2.10','C18.2')
with tempfile.TemporaryDirectory() as d:
 folder=Path(d)/'pcb'
 shutil.copytree(src,folder)
 b=k.LoadBoard(str(folder/'Cyclope.kicad_pcb'))
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 # Même idéalisation des contacts que H194. Laisser tous les autres ports sans courant imposé.
 autres=[('ref','U153.5','C156.1')] if net=='DVDD' else [('ref','C155.2','C156.2')]
 init();Z={}
 try:row,_=analyse(b,net,[test,*autres],float(h),Z)
 finally:g.finalize()
 assert float(row[13])<1e-7
 chemin='../194-reservoir/' if rev=='179' or net=='GND' else '../198-coeur/Ports-'
 with open(f'{chemin}{net}-{h}.csv') as f:z={r['Port']:r for r in csv.DictReader(f,delimiter=';')}
 i,j='Module','Connecteur'
 calc=float(z[i][i])+float(z[j][j])-float(z[i][j])-float(z[j][i])
 assert abs(calc-row[6])<1e-5
 print(rev,net,h,row[6],calc)
 with open(f'H{rev}-{net}-{h}.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Carte Net Pas_mm Direct_mOhm Superposition_mOhm Residu_A'.split());w.writerow([rev,net,h,row[6],calc,row[13]])
