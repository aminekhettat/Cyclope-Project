"""Contrôle LTspice et présélection à vide. Aucune commande matérielle."""
import csv,math,re,hashlib,sys
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
log=Path('Prises.txt').read_text()
assert log.splitlines()[0]==hashlib.sha256(Path('Prises.cir').read_bytes()).hexdigest()
raw=dict(re.findall(r'^(adc\d+x[01]): .*?=([0-9.]+)',log,re.M))
refs=read('Attendus')
assert 'Total elapsed time:' in log and len(refs)==len(raw)==72
delta=[[r['Mesure'],r['Calcul_V'],raw[r['Mesure']],1e6*(float(raw[r['Mesure']])-float(r['Calcul_V']))] for r in refs]
err=max(abs(q[-1]) for q in delta)
print('Ecart maximal en µV',err)
assert err<.1
save('Verification','Mesure Calcul_V LTspice_V Delta_uV',delta)
bounds=read('Bornes')
pts=read('Points')
assert len(pts)==576 and len(bounds)==144
limits=[];codes=[];errors=[]
for r in read('../261-bilan/Marges'):
 if r['Carte']!='H227' or r['Coin'] not in ('Chaud','Bas') or r['Profil'] not in ('Capture_TX','Charge_active') or r['Phase'] not in ('1','3'):continue
 srcmax=2716+1000*float(r['ALDO_V'])
 src=min(srcmax,2716)
 need=src-1000*float(r['IO_V'])
 limits.append([r['Fab'],r['Coin'],r['Profil'],r['USB_A'],r['Phase'],need,srcmax,srcmax-need,1000*float(r['SYS_V']),r['Echecs']])
assert len(limits)==24
save('Consigne','Cuivre Coin Profil USB_A Phase Besoin_AL1_mV Plafond_dropout_mV Reserve_mV Marge_SYS_mV Echecs_H261',limits)
req=math.ceil(max(r[5] for r in limits))
print('AL1 minimum arrondi',req)
for cfg in ('H227','H165','R17'):
 for rail in ('AL1','AL2'):
  q=[r for r in bounds if r['Pont']==cfg and r['Rail']==rail and r['Phase']=='Repos']
  for low in ([2716,req] if rail=='AL1' else [2716]):
   # Interpolation affine des deux bornes de la tension au GPIO pendant la présélection.
   lo=[];hi=[]
   for fab in ('J','P'):
    x,y=[next(r for r in q if r['Cuivre']==fab and float(r['Source_V'])==u) for u in (2.716,2.884)]
    l,h=float(x['GPIO_max_mV']),float(y['GPIO_max_mV'])
    lo.append(l+(h-l)*(low-2716)/168)
    hi.append(float(y['GPIO_min_mV']))
   for e in (0,1,2,3,4,5,6,7,10,11,15,20,25):
    a=math.ceil(max(lo)+e);b=math.floor(min(hi)-e)
    n=max(0,b-a+1)
    codes.append([cfg,rail,low,e,a if n else '',b if n else '',n])
    if e==7:print(codes[-1])
  for phase in ('Repos','Capture','Pointe'):
   s=[float(r['Erreur_entree_interrupteur_mV']) for r in pts if r['Pont']==cfg and r['Rail']==rail and r['Phase']==phase and r['Source_V']!='2.987']
   errors.append([cfg,rail,phase,min(s),max(s)])
save('Presel','Pont Rail Min_amont_mV Erreur_ADC_mV Min_lu_mV Max_lu_mV Codes',codes)
save('Erreur','Pont Rail Phase Min_mV Max_mV',errors)
witness=[]
for cfg,rail,low,e,a,b,n in codes:
 vals=[r for r in bounds if r['Pont']==cfg and r['Rail']==rail and r['Phase']=='Repos' and r['Source_V']=='2.8']
 x=math.ceil(min(float(r['GPIO_min_mV']) for r in vals)-e)
 y=math.floor(max(float(r['GPIO_max_mV']) for r in vals)+e)
 witness.append([cfg,rail,low,e,x,y,int(bool(n and a<=x and y<=b)),max(0,min(b,y)-max(a,x)+1) if n else 0])
save('Nominal','Pont Rail Min_amont_mV Erreur_ADC_mV Lecture_min Lecture_max Toutes_admises Codes_communs',witness)
for cfg in ('H227','H165','R17'):
 print(cfg,max((r[3] for r in witness if r[0]==cfg and r[2]==req and r[6]),default=None))
if not Path("Mesure/Cyclope.kicad_pcb").exists():sys.exit(0)
def stripped(path):
 return re.sub(r'\(property "Value" "(?:34k8|10k) 0.1%"',r'(property "Value" "10k"',Path(path).read_text())
assert stripped('Mesure/Cyclope.kicad_pcb')==stripped('../227-sda/Liaisons/Cyclope.kicad_pcb')
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 if not link.startswith('https://'): assert Path(link).is_file(),link
assert len(read('BOM'))==166 and len(read('References'))==7
