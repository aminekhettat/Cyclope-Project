from pathlib import Path
import csv,re,hashlib
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
txt=Path('Transition.txt').read_text()
assert txt.splitlines()[0]==hashlib.sha256(Path('Transition.cir').read_bytes()).hexdigest() and 'Total elapsed time:' in txt
raw=dict(re.findall(r'^(bas\d+p\d+): .*?=([0-9.]+)',txt,re.M))
ref=read('Attendus')
assert len(raw)==len(ref)==30
check=[[r['Mesure'],r['V'],raw[r['Mesure']],(float(raw[r['Mesure']])-float(r['V']))*1e6] for r in ref]
save('Verification','Mesure Modal_V LT_V Delta_uV',check)
print('Ecart LT',max(abs(r[-1]) for r in check))
assert max(abs(r[-1]) for r in check)<5
cycles=read('Cycles');fronts=read('Fronts')
assert len(cycles)==1152 and len(fronts)==128
out=[]
for fab in 'JP':
 for p in ('10','24'):
  for flex,sw in [('20','175'),('10','175'),('20','31'),('10','31')]:
   row=[fab,p,flex,sw]
   for bus in ('Repos','ACK'):
    def valid(r):return [r[k] for k in ('Fab','PCLK','Flex_mOhm','U151_mOhm','Bus')]==[fab,p,flex,sw,bus]
    samples=[r for r in cycles if r['XCLK']=='20' and valid(r)]
    ramps=[r for r in fronts if valid(r)]
    assert len(samples)==24 and len(ramps)==4
    def limit(r):return min(float(r['Marge_IO_mV']),float(r['Marge_log_mV']))
    row.extend([min(map(limit,samples)),sum(limit(r)>=0 for r in samples),min(map(limit,ramps))])
   out.append(row)
save('Synthese','Fab PCLK Flex_mOhm U151_mOhm Repos_mV Repos_OK_sur24 Repos_front_mV ACK_mV ACK_OK_sur24 ACK_front_mV',out)
for file in ('ChargeCPU','ChargeCalcul'):
 for r in read(file):
  if r['Decision'] in ('admis','reprise'):assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):assert Path(link).is_file(),link
sep=read('Separe')
assert len(sep)==16
for r in sep:
 if r['SYS320_pendant_TX']=='1':
  assert abs(float(r['SYS_TX_V'])-3.2)<1e-8
  assert abs(float(r['Gain_mV'])-1000*(float(r['Simultane_V'])-max(float(r['Capture_V']),float(r['TX_seul_V']))))<1e-6
assert max(float(r['Surcroit_max_uV']) for r in fronts)<63
