from pathlib import Path
import csv
with open('../74-masse/reseau.csv') as f:
 r=next(i for i in csv.DictReader(f,delimiter=';') if i['version']=='X5.5' and i['plaque']=='compacte')
params='\n'.join('.param p'+k+'='+r[k] for k in ('masse','surface','r71','air','r74','r76'))
src=Path('../74-masse/aluH74.cir').read_text()
model=src[src.index('Va amb'):src.index('I0 0')].replace('{22} ic','{21} ic')
s='''* H78 thermal continuous worn, X5.5 compact, 400m + 70m + 40m + 50m
.step param mode list 0 1 2 3
.step param gap list 0 1
.step param ta list 25 35
.param worn=1
.param acq=table(mode,0,15,1,15,2,40,3,80)
.param tx=table(mode,0,8,1,8,2,20,3,80)
.param idle=if(mode,.074,.0185)
.param peak=3.3*.858/.84
.param rest=200-acq-tx
.param load=(acq*.74+(tx-.1)*1.184+.1*peak+rest*idle)/200
.param sq=(acq*.74**2+(tx-.1)*1.184**2+.1*peak**2+rest*idle**2)/200/3.2**2
'''+params+'\n'+model+'''I0 0 n0 {.35*load+.11*sq}
I1 0 n1 {.65*load}
I2 0 n2 {.05*sq}
I6 0 n6 {.4*sq}
'''+src[src.index('.meas tran t0'):]
Path('portH78.cir').write_text(s)
with open('images.csv') as f:images=list(csv.DictReader(f,delimiter=';'))
b=int(next(r['Octets'] for r in images if r['Cas']=='result_initial'))
high=max(int(r['Octets']) for r in images)
q=s[:s.index('.step')]+f'''.step param octets list {b} {high}
.step param mbps list 20 40 60 80
.step param gap list 0 1
.param ta=35 worn=1 acq=15 idle=.0185 tx=octets*.008/mbps
'''+s[s.index('.param peak'):]
Path('jpegH78.cir').write_text(q)
