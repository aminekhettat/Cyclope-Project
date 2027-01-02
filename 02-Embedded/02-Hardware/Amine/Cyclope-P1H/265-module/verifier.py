from reseau import *
import re,hashlib
text=Path('Nappe.txt').read_text()
assert 'WARNING' not in text and 'Total elapsed time:' in text and text.splitlines()[0]==hashlib.sha256(Path('Nappe.cir').read_bytes()).hexdigest()
raw={n:(10**(float(db)/20),float(ph),int(f)) for n,db,ph,f in re.findall(r'^nappe(\d+): .*?=\(([-.0-9]+)dB,([-.0-9]+)°\) at (\d+)$',text,re.M)}
assert len(raw)==24
rows=[]
for r in read('Transfert'):
 i=r['Cas'];gain,angle,f=raw[i]
 assert f==float(r['MHz'])*1e6
 rows.append([i,gain,angle,1e6*(gain/float(r['Gain'])-1),angle-float(r['Phase_deg'])])
assert max(abs(i[-1]) for i in rows)<1e-6 and max(abs(i[-2]) for i in rows)<.01
save('Controle','Cas Gain_LT Phase_LT_deg Ecart_ppm Ecart_deg',rows)
budget=[]
for r in read('../264-cadence/Synthese'):
 if r['PCLK']!='10':continue
 lim=[float(v['Gain']) for v in read('Transfert') if int(float(v['Flex_mOhm']))==int(r['Flex_mOhm'])]
 for bus in ('Repos','ACK'):
  m=float(r[bus+'_front_mV'])
  budget.append([r['Fab'],r['Flex_mOhm'],r['U151_mOhm'],bus,m,max(lim),max(0,m)/max(lim)])
save('Budget','Fab R_branche_mOhm U151_mOhm Bus Marge_mV Gain_max J2_pic_limite_mV',budget)
for x in budget[:8]:print(x)
for file in ('ChargeCPU','ChargeCalcul'):
 for r in read(file):
  if r['Decision'] in ('admis','reprise'):assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):assert Path(link).is_file(),link
assert len(read('Spectre'))==1152 and len(read('Verification'))==72
