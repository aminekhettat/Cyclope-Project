"""Lecture RAW à pas variable. Les seuils de la caméra ne sont pas ceux de l'ESP."""
import csv,sys,struct,math
from pathlib import Path
fine=len(sys.argv)>2 and sys.argv[2]=='fin'
pulls,caps=((1200,1370,1430),(70,75,80,85)) if fine else ((1000,1500,2200),(35,75,90,120))
h,b=(Path(sys.argv[1])/('finH91.raw' if fine else 'sccbH91.raw')).read_bytes().split('Binary:\n'.encode('utf-16le'),1)
names=[x.split()[1][2:-1].lower() for x in h.decode('utf-16le').splitlines() if x.startswith('\t')][1:]
cases={r['net']:r for r in csv.DictReader(open('fin.csv' if fine else 'cas.csv'),delimiter=';')}
assert len(names)==len(cases)==120 and set(names)==set(cases)
t,*data=zip(*struct.iter_unpack('<d120f',b))
t=[abs(x)*1e9 for x in t]
assert abs(t[-1]-5000)<.01 and max(y-x for x,y in zip(t,t[1:]))<1.00001
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def cross(y,v,up):
 for i,(l,r) in enumerate(zip(y,y[1:])):
  if (l<v<=r if up else r<v<=l):
   return t[i]+(v-l)*(t[i+1]-t[i])/(r-l)
def dur(v1,v2):
 return round(v2-v1,4) if v1!=None and v2!=None else None
rows=[]
for name,y in zip(names,data):
 x=cases[name]
 vi,r,f,c,ron=[float(x[k]) for k in ('VIO','rappel_ohm','facteur','pF','drain_ohm')]
 rp=r*f;vo=vi-1e-6*rp;vl=ron*vo/(ron+rp)
 assert abs(min(y)-vl)<.0001 and abs(max(y)-vo)<.0001
 tr=dur(cross(y,.1*vi,1),cross(y,.9*vi,1))
 tf=dur(cross(y,.9*vi,0),cross(y,.1*vi,0))
 tv=dur(3001,cross(y,.75*3.465,1))
 # Le niveau bas estimé peut empêcher le franchissement de 10 % du rail.
 if tr!=None:
  dt=c*rp*.001*math.log((vo-.1*vi)/(vo-.9*vi))
  assert abs(dt-tr)<.5
 rows.append(dict(**x,VOL=round(vl,5),Ibas_mA=round(1000*vl/ron,4),MH_mV=round(1000*(vo-.75*3.465),2),
    ML_mV=round(1000*(.25*3.094-vl),2),tr_ns=tr,tf_ns=tf,tVIH_ns=tv,
    fenetre_ns=round(1300-900-tv,3) if tv else None,
    seuil_ok=int(vo>.75*3.465 and vl<.25*3.094),front_ok=int(bool(tr and tf and max(tr,tf)<=300))))
save('detail-fin' if fine else 'resultats',rows)
stats=[]
for r in pulls:
 for c in caps:
  g=[x for x in rows if int(x['rappel_ohm'])==r and int(x['pF'])==c]
  assert len(g)==10
  stats.append(dict(R=r,C=c,valides=sum(x['seuil_ok']*x['front_ok'] for x in g),non_mesurables=sum(x['tr_ns']==None for x in g),max_Vol=max(x['VOL'] for x in g),max_I_mA=max(x['Ibas_mA'] for x in g),max_tr_ns=max(x['tr_ns'] or 0 for x in g),max_VIH_ns=max(x['tVIH_ns'] for x in g),min_fenetre_ns=min(x['fenetre_ns'] for x in g)))
save('bilan-fin' if fine else 'bilan',stats)
