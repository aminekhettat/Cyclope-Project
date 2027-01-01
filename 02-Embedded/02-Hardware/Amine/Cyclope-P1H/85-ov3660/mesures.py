"""Extraire les fronts par interpolation linéaire sans dépendance de bibliothèque externe."""
import csv,struct,re,sys
from pathlib import Path
src=Path(sys.argv[1])
def raw(n):
 h,b=(src/(n+'H85.raw')).read_bytes().split('Binary:\n'.encode('utf-16le'),1)
 cols=[x.split()[1] for x in h.decode('utf-16le').splitlines() if x.startswith('\t')]
 t,*y=zip(*struct.iter_unpack('<d'+'f'*(len(cols)-1),b))
 return [abs(x)*1e9 for x in t],{n[2:-1].lower():v for n,v in zip(cols[1:],y)}
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def cross(y,v,rise):
 return [t[i]+(v-a)*(t[i+1]-t[i])/(b-a) for i,(a,b) in enumerate(zip(y,y[1:])) if (a<v<=b if rise else a>v>=b)]
def metrics(y,lo,hi):
 up=cross(y,hi,True);down=cross(y,lo,False)
 return len(up),len(down),up[-1] if up else None,down[-1] if down else None
t,data=raw('video')
assert len(data)==37 and t[-1]>42.99
out=[]
for n,y in sorted(data.items()):
 a,b=(.1,3.2) if n[0]=='b' else (.14,2.66)
 lo,hi={'d':(.25*3.094,.75*3.465),'a':(.8,2.),'b':(.25*3.094,.75*3.465),'x':(.3*2.8,.7*2.8)}[n[0]]
 u,f,r,s=metrics(y,lo,hi)
 v10=a+.1*(b-a);v90=a+.9*(b-a)
 tr=cross(y,v90,True)[-1]-cross(y,v10,True)[0]
 tf=cross(y,v10,False)[-1]-cross(y,v90,False)[0]
 out.append(dict(path=n[0],line=n[1:],lo=lo,hi=hi,pic_V=round(max(y),5),min_V=round(min(y),5),tr_ns=round(tr,4),tf_ns=round(tf,4),up=u,down=f,valid_up_ns=round(r-2,4),valid_down_ns=round(s-22.833333,4),MH_mV=round((b-hi)*1000,3),ML_mV=round((lo-a)*1000,3)))
save('video',out)
t,data=raw('od')
assert len(data)==48 and t[-1]>3999
out=[]
for n,y in sorted(data.items()):
 line,r,c=re.fullmatch(r'([a-z]+)(\d+)c(\d+)',n).groups()
 low=y[0];high=max(y)
 # 10-90% of DOVDD, not of the reduced observed swing
 u=cross(y,2.716*.9,True);f=cross(y,2.716*.1,False)
 tr=u[0]-cross(y,2.716*.1,True)[0] if u else None
 tf=f[0]-cross(y,2.716*.9,False)[0] if f and u else None
 th=cross(y,.75*3.465,True)
 out.append(dict(line=line,R_ohm=r,C_pF=c,VOL=round(low,5),VOH=round(high,5),MH_esp_mV=round((high-.75*3.465)*1000,3),tr_ns=round(tr,3) if tr else '',tf_ns=round(tf,3) if tf else '',vers_VIH_ns=round(th[0]-1001,3) if th else '',front_300ns=bool(tr and tf and max(tr,tf)<=300)))
save('od',out)
# Early/late receiver switching bracket and symmetric launch on opposite PCLK edge.
t,data=raw('video')
eye=[]
for mode in 'dab':
 lo,hi=(.8,2.) if mode=='a' else (.25*3.094,.75*3.465)
 clk=data[mode+'pclk']
 earliest=min(cross(clk,lo,True)[0]-2,cross(clk,hi,False)[0]-22.833333)
 latest=max(cross(clk,hi,True)[-1]-2,cross(clk,lo,False)[-1]-22.833333)
 for name,y in data.items():
  if name[0]!=mode or name==mode+'pclk':continue
  start=min(cross(y,lo,True)[0]-2,cross(y,hi,False)[0]-22.833333)
  end=max(cross(y,hi,True)[-1]-2,cross(y,lo,False)[-1]-22.833333)
  for mhz in (12,24,40,48,54,108):
   half=500/mhz
   eye.append(dict(path=mode,signal=name[1:],MHz=mhz,early_clk=round(earliest,5),late_clk=round(latest,5),early_data=round(start,5),late_data=round(end,5),before=round(half+earliest-end-.03,4),after=round(half+start-latest-.03,4)))
save('fenetres',eye)
for mode in 'dab':
 for mhz in (24,48,108):
  print(mode,mhz,*[min(x[k] for x in eye if x['path']==mode and x['MHz']==mhz) for k in ('before','after')])
