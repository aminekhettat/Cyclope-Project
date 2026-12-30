from pathlib import Path
import csv,math,re,itertools,xml.etree.ElementTree as ET
P=itertools.product
def read(n):
 return list(csv.DictReader(next(Path('Entrees').glob(n+'*')).open(encoding='utf-8-sig'),delimiter=';'))
def out(name,cols,rows):
 with open('Mesures/'+name+'.csv','w',encoding='utf-8-sig') as f:
  w=csv.writer(f,delimiter=';');w.writerow(cols.split());w.writerows([[round(x,8) if isinstance(x,float) else x for x in r] for r in rows])
for f in Path('Bancs/Replay').glob('*.log'):
 s=f.read_text(errors='replace')
 steps=re.findall(r'^\.step (.*)',s,re.M)
 if not steps:continue
 assert 'Total elapsed time' in s
 data={}
 for k in s.split('Measurement: ')[1:]:
  a=k.splitlines()
  data[a[0]]=[float(x.split()[1]) for x in a[2:2+len(steps)]]
 out(f.stem,'Cas '+' '.join(data),zip(steps,*data.values()))
 print(f.stem,len(steps),[(k,round(min(v),5),round(max(v),5)) for k,v in data.items() if f.stem!='thermique' or k.endswith('max')])
# F1
def seuil(t,a,b,i):
 rt=34800*(1+a*.001);return t*(1+rt/(10000*(1+b*.001)))+i*1e-7*rt
out('OV','seuil_V signe_Rhaut signe_Rbas signe_I VUSB_V',((*q,seuil(*q)) for q in P([1.183,1.223,1.076,1.116],[-1,1],[-1,1],[-1,1])))
# F2 constant power load via internal resistance
def power():
 for v,r,eff,i in P([3.2,3.5,4.2],[.1,.22,.4],[.8,.9],[.35,.858]):
  p=i*3.3/eff;d=v*v-4*r*p
  u=(v+math.sqrt(d))/2 if d>=0 else 0
  yield v,r,eff,i,u,p/u if u else 'instable',u>=3.2
out('Source','Voc_V R_ohm eta I33_A Vin_V Ibat_A seuil_exploratoire',power())
# F3 external DVDD order and bounded jitter
def seq():
 for mode,j in P(['ensemble','nominal','marge'],[-.2,0,.2]):
  gaps={'ensemble':[0]*5,'nominal':[1,1,5,1,20],'marge':[2,2,6,2,22]}[mode]
  a,b,c,d,e=[max(0,t+j) for t in gaps]
  yield mode,j,a,b,c,d,e,a>0 and b>0 and c>=5 and d>=1 and e>=20 and d+e>=2
out('Sequence','mode erreur_ms IO_A A_D D_PWDN PWDN_RESET RESET_SCCB ordre_ok',seq())
# F4 periodic samples vs serial pipeline with one queued latest frame
def tx():
 for size,mb,fps in P([10,30,60],[.4,1,5,10],[5,10]):
  t=.04+size*8/1000/mb
  yield size,mb,fps,t,1/(t+.2),min(fps,1/t),t<=1/fps
out('Radio','ko Mbit_s cible_Hz traitement_lien_s avec_pause_Hz cadence_bornee_Hz tient',tx())
def fresh():
 last=-1
 for n,age in [(0,80),(0,90),(2,120),(1,170),(3,620),(4,95)]:
  ok=n>last and age<=500
  if ok:last=n
  yield n,age,ok,last
out('Fraicheur','id age_ms accepte dernier',fresh())
# F5 explicit Euler 0.5s, same network as thermique.cir
def therm():
 for mode,h,amb,i in P([0,1,2],[8,13,20],[25,35],[.25,.35,.511]):
  p=f=r=b=amb
  for k in range(14400):
   pf=(p-f)/(14 if mode==0 else 4);pb=(p-b)/55;br=(b-r)/9;fr=(f-r)/(100 if mode==0 else 23)
   g=.008896*h/2
   p,f,r,b=p+.5*(3.7*i-.22*i*i-pf-pb)/7,f+.5*(pf-fr-g*(f-amb)*(1.6 if mode==2 else 1))/[6,7,10][mode],r+.5*(fr+br-g*(r-amb))/7,b+.5*(.22*i*i+pb-br)/22
  assert abs(g*((f-amb)*(1.6 if mode==2 else 1)+r-amb)-3.7*i)<.002
  yield mode,h,amb,i,f,r,p,b,2*i*1000/.8
out('DeuxHeures','mode h ambiance_C A avant_C arriere_C carte_C pack_C mAh_requis_80pct',therm())
# F6 SDOF harmonic base excitation
def vib():
 for m,a,z,q in P([39.55,44.55,49.55],[1,3],[.05,.2],[.5,1,2]):
  tr=math.sqrt((1+(2*z*q)**2)/((1-q*q)**2+(2*z*q)**2))
  yield m,a,z,q,tr,m*.011*a*9.81*tr
out('Vibration','g_masse acceleration_g amortissement f_sur_fn gain couple_mNm',vib())
out('Joint','joint_mm gorge_mm compression_pct hypothese_15_30',((d,g,100*(1-g/d),.15<=1-g/d<=.30) for d,g in P([.95,1,1.05],[.72,.78,.84])))
out('Humidite','pont_ohm mA mW',((r,5250/r,5250*5.25/r) for r in [10,100,1000,10000]))
out('Volume','PCB_mm reserve_mm manque_mm',((20.5,19,1.5),))
# F7/8/9 executable design contract, millisecond steps
def test(held,usb,fault,service,duree):
 arm=run=svc=mid=False
 up=down=starts=stops=0
 for t in range(10500):
  pb=(held and t<500) or 550<=t<558 or 700<=t<700+duree or (mid and 3200<=t<9900)
  vbus=bool(usb) and (t<1650 or t>1690)
  bad=fault<=t<fault+20
  up=0 if pb else up+1
  down=down+1 if pb else 0
  if bad or (svc and (not service or not vbus)):
   run=arm=svc=False;up=0
  elif up>=100:arm=True
  elif arm and pb:
   if not run and down==1000:
    svc=service and vbus
    run=not service or svc;starts+=int(run);arm=False
   elif run and down==6000:
    run=arm=svc=False;stops+=1
  if t==2500:mid=run
  assert not (svc and not vbus)
  if t<1699:assert not run
  if t>=fault and t<3200:assert not run
 assert starts<=1 and not run
 return held,usb,fault,service,duree,starts,mid,stops,run
out('Gestes','maintenu USB defaut_ms strap_service duree_ms departs actif_2500 arrets_forces actif_fin',(test(*q) for q in P([0,1],[0,1],[1699,1900,12000],[0,1],[999,1100,2200])))
# F9
io={n.get('name'):x.get('pinfunction') for n in ET.parse('KiCad/p1e.xml').findall('.//net') for x in n.findall('node') if x.get('ref')=='U4'}
mapping={'RESET':'RESET_ESP','XCLK':'MCLK_ESP','SIOD':'SIO_D','SIOC':'SIO_C',**{'Y'+str(k+2):'D'+str(k) for k in range(8)}}
rows=[]
for sig,pin in re.findall(r'define (\w+)_GPIO_NUM\s+(-?\d+)',Path('Entrees/profil.h').read_text()):
 net=mapping.get(sig,sig);rows.append([sig,net,pin,io[net],io[net]=='IO'+pin])
assert len(rows)==16 and not any(x[-1] for x in rows)
out('GPIO','logiciel reseau pin_SW pin_HW compatible',rows)
out('JointRevise','joint_mm gorge_mm compression_pct hypothese_15_30',((d,g,100*(1-g/d),.15<=1-g/d<=.30) for d,g in P([.95,1,1.05],[.75,.775,.8])))
# F7/8 rearm campaign with fresh press after stable release
def retest(release,badend):
 armed=on=False;low=high=events=0
 for t in range(4600):
  pb=200<=t<2000 or 2000+release<=t<4200
  if 1300<=t<badend:
   armed=on=False;low=high=0
  elif pb:
   low+=1;high=0
   if low==1000 and armed:
    events+=1;armed=False;on=True
  else:
   low=0;high+=1
   if high>=100:armed=True
  if 1300<=t<3000:assert not on
 assert on==(release>=100 and badend<=2000+release-100)
 return release,badend,events,on
out('Rearmement','relache_ms fin_defaut_ms demarrages marche_finale',(retest(*q) for q in P([0,30,99,100,150,300],[1320,2010,4500])))
# F9 aggregate, cross-reference
supp=[]
for name in ['Energie','Camera','Mecanique']:
 for l in Path(name+'.md').read_text().splitlines():
  a=[x.strip() for x in l.replace('*','').strip('|').split('|')]
  if len(a)<7 or not re.fullmatch(r'\d+/\d+/\d+',a[4]):continue
  s,o,d=map(int,a[4].split('/'));assert s*o*d==int(a[6])
  supp.append((a[0].split()[0],a[1],s,o,d,s*o*d,a[0],name))
risks=read('03')
base=[]
for x in risks:
 s,o,d,c,e=[int(x[k]) for k in ['S','O','D','Oc','Dc']]
 assert s*o*d==int(x['NPR']) and s*c*e==int(x['NPR cible'])
 base.append((x['ID'],x['Mode et effet'],s,o,d,s*o*d,x['Fonctions'],'R3'))
print('AMDEC',len(base),len(supp))
assert len(supp)==22
allm=sorted(base+supp,key=lambda r:(r[2]>=9,r[5]),reverse=True)
out('Priorites','ID Effet S O D NPR Renvoi Source Priorite',((*x,'Sécurité' if x[2]>=9 else 'Action' if x[5]>=100 else 'Suivi') for x in allm))
proof=['Branchement OV USB Verrou Humidite Rampe ChargeLineaire','Source Inhibition Charge','Camera Sequence GPIO CourtCore','Radio Fraicheur Silence','thermique DeuxHeures Sonde','Volume Vibration Joint JointRevise','Verrou Vidange Rearmement Coupure Etirement','Gestes Rearmement BoutonBloque','GPIO Gestes']
alloc=read('09');bom=read('05')
print('allocations',len(alloc),'BOM',len(bom))
def trace():
 for x in alloc:
  f=x['Exigence'][:2];j=int(f[1])-1
  yield *x.values(),' '.join(r[0] for r in supp if f in r[6]),proof[j],' '.join(r['Repère'] for r in bom if f in r['Fonctions'])
out('CycleV','Exigence Fonction Pilote Responsable Obligation Acceptation Blocs Risques Essai Protocole Etat Modes_ajoutes Modeles_partiels_du_service Reperes_P1E',trace())
# V3 worst-case excess current fed into effective cap while over-voltage switch opens
def pulse():
 for c,i,delay in P([1,2.2,4.7,10],[.15,.5,1.5],[.1,1,5]):
  peak=min(3.3,1.54+i*delay/c)
  yield c,i,delay,peak,peak<=1.575,(1.575-1.54)*c/i
out('CourtCore','Ceff_uF Iexc_A retard_us Vmax_V sous_limite delai_max_us',pulse())
# V1 and V5, rough figures under nominal current caps
out('ChargeLineaire','Vin_V Vbat_V courant_A pertes_W duree_min_h_1400mAh',((v,u,i,(v-u)*i,1.4/i) for v,u,i in P([4.75,5,5.25],[3.2,3.7,4.1],[.1,.3,.5])))
out('Rampe','Caval_uF dVdt_pF slew_V_ms courant_mA_ideal temps_5V_ms',((c,k,2000/k,c*2000/k,5*k/2000) for c,k in P([5,10,134.2],[3135,3300,3465])))
# V5 worst sensor behavior, illustrative active trip threshold, t=0 ambient
def limit():
 for policy,loss in P(['aucune','CPU','coupure','coupure_CPU_fige'],['normale','ouverte','court','bloquee_basse']):
  f=r=p=b=35.;maximum=f;trip=-1
  for t in range(7200):
   sense={'normale':f,'ouverte':100,'court':-10,'bloquee_basse':35}[loss]
   if policy.startswith('coupure') and trip<0 and (sense>=43 or sense<0):trip=t
   i=0 if trip>=0 else .2 if policy in ['CPU','coupure'] and sense>=41 else .511
   pf=(p-f)/4;pb=(p-b)/55;br=(b-r)/9;fr=(f-r)/23;g=.008896*13/2
   p,f,r,b=p+(3.7*i-.22*i*i-pf-pb)/7,f+(pf-fr-g*(f-35)*1.6)/10,r+(fr+br-g*(r-35))/7,b+(.22*i*i+pb-br)/22
   maximum=max(f,maximum)
  yield policy,loss,trip,maximum
out('Sonde','politique sonde coupure_s pic_avant_C',limit())
def silence():
 last=-1;capture=None;active=False;session=1
 for t in range(0,2001,10):
  if t==1000:session=2;last=-1;capture=None
  if t in [100,300,1100,1500]:
   n,k,cap={100:(1,1,0),300:(2,1,200),1100:(3,1,900),1500:(1,2,1400)}[t]
   if k==session and n>last and t-cap<=500:last=n;capture=cap
  prev=active;active=capture is not None and t-capture<=500
  if t in [710,1100,1910]:assert not active
  yield t,session,last,active,prev and not active
out('Silence','ms session derniere_trame utilisable alerte_perte',silence())
s=Path('Bancs/Replay/Charge.log').read_text()
assert 'Total elapsed time' in s
out('Charge','Mesure unite_SI',re.findall(r'^(dem|creux|bobine|enoff|fin|pgon): .*?(?: AT |=(?!2 AT))([0-9.]+)',s,re.M))
# V8 start gesture still held. Require release by 3s total or abort startup.
def stuck(guard,hold):
 armed=on=False;low=high=starts=0
 for t in range(9000):
  pb=200<=t<200+hold
  if pb:
   high=0;low+=1
   if armed and low==1000:
    on=True;armed=False;starts+=1
   if guard and low>=3000:on=False
  else:
   low=0;high+=1
   if high>=100:armed=True
 assert starts<=1 and on==(hold>=1000 and not (guard and hold>=3000))
 return guard,hold,starts,on
out('BoutonBloque','garde duree_ms departs actif_fin',(stuck(*q) for q in P([False,True],[999,1100,2999,3000,6000,10000])))
