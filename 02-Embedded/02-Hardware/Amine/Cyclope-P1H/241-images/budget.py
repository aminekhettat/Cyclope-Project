"""Croisement I(t), température de coque et taille de JPEG de travail. Aucun accès réseau."""
from pathlib import Path
import os,sys,subprocess,csv,math
from functools import lru_cache
import numpy as np
root=Path.cwd()
sys.path.insert(0,str(root.parent/'240-contact'))
from reseau240 import steady,read
os.chdir('../232-courant')
sys.path.insert(0,str(Path.cwd()))
import charges as h
def blob(rev,path):
 return subprocess.check_output(['git','show',rev+':'+path],text=True).splitlines()
esp=blob('756007d9e6e87e9ba475547e8f61445663f08558','02-Embedded/01-Software/ESP32Cam_Cyclope_III/esp32_s3_ai_camera_vv/esp32_s3_ai_camera_vv.ino')
for n,s in [(83,'20000000'),(84,'PIXFORMAT_JPEG'),(87,'FRAMESIZE_XGA'),(157,'handleHttpsStream'),(235,'client.write(fb->buf, fb->len)'),(244,'delay(200)'),(254,'CROP_W = 640'),(347,'quality = 60'),(480,'cropAndEncodeJPEG'),(508,'jpegOut,jpegLen'),(526,'delay(200)'),(563,'startHttpsServer()'),(572,'handleStream')]:
 assert s in esp[n-1] and not esp[n-1].lstrip().startswith('//'),n
android=blob('65ef4e9bbd7c350c01569f0ff82bc15b76f479b4','05-MobilApp/Android/VisionLab/app/src/main/java/org/blindsystems/cyclope/visionlab/MainActivity.kt')
assert 'Phone camera only' in android[81]
imgs=read('78-autonomie/images')
assert len({r['Objet_git'] for r in imgs})==len(imgs)==24
sizes=sorted(int(r['Octets']) for r in imgs)
print(sizes[0],sizes[-1],sum(n>50000 for n in sizes))
# Le courant du WROOM est exprimé sur le rail 3,3 V. Charges du capteur maintenues ou actives.
def phase(fab,esp,mode):
 if mode=='maintien':load=(.00004,.0001,.00002,.0025,.00002)
 elif mode=='actif':load=(.08,.02,.0128,.018,.035)
 elif mode=='pic':load=(.10,.020,.060,.04,.040)
 else:raise ValueError
 currents,_,margins,fail=h.solve(fab,70,3.7,.14,'Capture_TX',(1,esp,*load,0),0)
 i=currents['BAT']['pack'];radio=esp*3.3;cell=.14*i*i;pmic=.1*i*i
 q=np.array([3.7*i-radio-pmic-cell,radio,pmic,0,0,0,cell,0])
 assert min(q)>=0 and abs(q.sum()-3.7*i)<1e-10
 return q,i,fail or 'OK',margins['SYS']+3.2
ph=[];cases=[];limits=[]
for fab in ('J','P'):
 ref=read('232-courant/Detail-'+fab)
 for mode in ('maintien','actif'):
  for idle in (.005,.020):
   seq=[phase(fab,idle,mode),phase(fab,.095,'actif'),phase(fab,.355,'pic'),phase(fab,.355,mode)]
   for j,(q,i,fail,sysv) in enumerate(seq):
    ph.append([fab,mode,idle,j,i,q.sum(),sysv,fail])
   for j,idx in [(1,1),(2,3)]:
    r,=[r for r in ref if r['Coin']=='Chaud' and r['Profil']=='Capture_TX' and int(r['Phase'])==idx and r['Net']=='BAT']
    assert abs(float(r['A'])-seq[j][1])<1e-9
   for air in (25,35):
    temperatures=np.array([steady('compacte',0,air,q) for q,*_ in seq])
    def mix(acq,tx):
     # Les 100 µs de crête sont incluses dans la transmission.
     d=np.array([200-acq-tx,acq,.1,tx-.1])
     assert min(d)>-1e-8 and abs(sum(d)-200)<1e-8
     temp=d@temperatures/200
     ma=d@np.array([s[1] for s in seq])*5
     return temp,ma
    for target in (37.35,35.56):
     for acq in (15,40):
      t0,_=mix(acq,.1);t1,_=mix(acq,200-acq)
      assert min((t1-t0)[3:6])>0
      frac=min((target-t0[3:6])/(t1-t0)[3:6])
      txmax=0 if frac<0 else .1+(199.9-acq)*min(1,frac)
      if txmax:assert max(mix(acq,txmax)[0][3:6])<=target+1e-8
      limits.append([fab,mode,idle,air,target,acq,max(t0[3:6]),txmax,math.floor(txmax*2500),sizes[-1]*.008/txmax if txmax else ''])
      for rate in (2,20,40,60,80):
       for r in imgs:
        n=int(r['Octets']);tx=.008*n/rate
        assert tx>.1
        left=200-acq-tx
        vals=['']*4
        if left>=0:
         t,ma=mix(acq,tx)
         assert (max(t[3:6])<=target)==(tx<=txmax)
         vals=[max(t[3:6]),t[6],ma*2,int(tx<=txmax)]
        cases.append([fab,mode,idle,air,target,acq,rate,r['Objet_git'],n,tx,left,1000/(200+acq+tx),*vals])
os.chdir(root)
h.write('Phases','Fab Mode Repos_A Etape Ibat_A W SYS_V Echecs',ph)
h.write('Limites','Fab Mode Repos_A Air_C Cible_C Acquisition_ms Surface_pic_seul_C TX_max_ms Octets20 Debit_24_images_Mbps',limits)
h.write('Images','Fab Mode Repos_A Air_C Cible_C Acquisition_ms Mbps Objet Octets TX_ms Reste_ms IPS_avec_delai Surface_C Cellule_C Deux_heures_mAh Thermique_OK',cases)
assert len(cases)==7680 and len(limits)==64
out=[]
for k in range(0,len(cases),24):
 batch=cases[k:k+24]
 timed=[r for r in batch if r[10]>=0]
 ok=[r for r in timed if r[-1]]
 out.append([*batch[0][:7],len(timed),len(ok),min(r[11] for r in batch),max(r[11] for r in batch),max((r[-2] for r in timed),default='')])
h.write('Bilan','Fab Mode Repos_A Air_C Cible_C Acquisition_ms Mbps Cadence_possible Thermique_possible IPS_min_delai IPS_max_delai Max_2h_mAh',out)
# Courant radio compatible avec le seul budget thermique. Interpolation interdite.
os.chdir('../232-courant')
inverse=[]
for fab in ('J','P'):
 def surface(i,mode):
  return steady('compacte',0,35,phase(fab,i*.001,mode)[0])[3:6]
 table=np.array([surface(i,'maintien') for i in range(5,356)])
 assert np.all(np.diff(table,axis=0)>0)
 idle=table[0];cap=surface(95,'actif');peak=surface(355,'pic')
 for cpu in (0,5,10,25):
  for rate in (20,40,60,80):
   for n in (sizes[0],59696,sizes[-1]):
    tx=.008*n/rate
    base=(15*cap+.1*peak+cpu*table[90]+(185-cpu-tx)*idle)
    t=(base+(tx-.1)*table)/200
    ok=np.flatnonzero(t.max(axis=1)<=37.35)
    imax=5+int(ok[-1]) if len(ok) else None
    if imax and imax<355:assert max(t[imax-4])>37.35
    inverse.append([fab,cpu,rate,n,tx,imax if imax else '',max(t[0]),max(t[-1])])
os.chdir(root)
h.write('Courant','Fab Traitement_ms Mbps Octets TX_ms I_WROOM_max_mA Surface_5mA_C Surface_355mA_C',inverse)
