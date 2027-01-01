from pathlib import Path
import csv,re
for name,errs in zip(('brut','decale','ajuste','tourne','pivot','cible','solution','plage'),[45,11,9,6,2,3,0,0],strict=True):
 counts=list(map(int,re.findall('Found (\\d+)',Path(name+'.rpt').read_text())))
 assert counts[0]==errs and counts[2]==0 and counts[1] in (234,235)
 print(name,*counts)
with open('jeux.csv') as f:
 rows={(r['mobile'],r['obstacle']):float(r['jeu_mm']) for r in csv.DictReader(f,delimiter=';')}
assert rows['CAM1 contacts','J2 butée']==0 and rows['CAM1 contacts','J2 gauche']==.035
assert rows['Verrou ouvert indicatif','Flanc.001']==-1.7 and rows['Guide J3','B3 indicatif']==.7
with open('solution.csv') as f:
 pos={r['ref']:(float(r['X']),float(r['Z'])) for r in csv.DictReader(f,delimiter=';')}
assert pos['J2']==(16.7,-2.25) and pos['J3']==(23.05,-.7)
