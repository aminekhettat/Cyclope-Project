from pathlib import Path
import csv,sys,re
rows=list(csv.DictReader(open('chutes.csv'),delimiter=';'))
assert len(rows)==28
labels=['P1E','P1G-C','BAT6','BAT12']
params=[]
for net in ('BAT','VSYS','USB5','VBUS','V33'):
 a=[float(r['mOhm_25um']) for r in rows if r['net']==net]
 params.append('.param r'+net+'={1m*f*table(carte,'+','.join(f'{j},{v}' for j,v in enumerate(a))+')}')
deck='''Cyclope 03 - independent load steps on extracted PCB resistances
.step param carte list 0 1 2 3
.step param deg list 20 70
.step param tension list 3.2 3.5 4.2
.param f={1+.00393*(deg-20)}
'''+ '\n'.join(params)+'''
* Independent sources, stress at forced current. Not simultaneous operation.
Vpack bat 0 {tension}
Rpack bat j3 .22
Rbec j3 pmic {rBAT}
Rfet pmic sys .06
Rin sys in {rVSYS}
Istep in 0 PWL(0 .08 1m .08 1.01m 1.2 3m 1.2 3.01m .08)
Cin in 0 60u Rser=15m
Vusb j1 0 4.75
Rusb j1 ef {rUSB5}
Ref ef protected .028
Rpmic protected vbus {rVBUS}
Iusb vbus 0 PWL(0 .1 1m .1 1.01m 1.307 3m 1.307 3.01m .1)
Cvbus vbus 0 10u Rser=10m
* Inject former regulator minimum as conservative source plateau
Vreg out 0 3.167621
Rrail out module {rV33}
Icpu module 0 PWL(0 .065 1m .065 1.01m .858 3m .858 3.01m .065)
Ccpu module 0 10u Rser=12m
.tran 0 4m 0 1u
.meas tran convertisseur MIN V(in)
.meas tran chargeur MIN V(vbus)
.meas tran module MIN V(module)
.meas tran pertebat MAX V(j3,pmic)
.meas tran dissipation MAX V(j3,pmic)*I(Rbec)
.end
'''
if 'extraire' not in sys.argv:Path('pointes.cir').write_text(deck)
else:
 assert Path('pointes.cir').read_text()==deck
 s=Path('pointes.log').read_text()
 assert 'Total elapsed time' in s and 'ERROR:' not in s
 steps=re.findall('^\\.step carte=(\\d) deg=(\\d+) tension=([0-9.]+)',s,re.M)
 assert len(steps)==24
 data={}
 for m in s.split('Measurement: ')[1:]:
  a=m.splitlines()
  data[a[0]]=[float(l.split()[1]) for l in a[2:26]]
 assert len(data)==5
 with open('pointes.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['carte','cuivre_C','pack_V','U3_entree_V','U1_VBUS_V','ESP_V','chute_BAT_V','perte_BAT_W'])
  for j,(c,t,v) in enumerate(steps):
   w.writerow([labels[int(c)],t,v,*[round(x[j],6) for x in data.values()]])
