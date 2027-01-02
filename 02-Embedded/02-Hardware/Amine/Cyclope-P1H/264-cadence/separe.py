"""Conserver la phase TX après la capture. Utiliser exclusivement le solveur DC de H232."""
import csv,os,sys,itertools
from pathlib import Path
src=Path('../232-courant').resolve()
with open('Batterie.csv') as f:refs=list(csv.DictReader(f,delimiter=';'))
sys.path.insert(0,str(src))
home=Path.cwd()
os.chdir(src)
import charges as h
phase=h.profiles['Capture_TX'][2]
assert phase[1:]==(.355,0,.01,0,0,0,0)
rows=[]
for fab,cell in itertools.product('JP',(140,400)):
 def bound(strict):
  def evaluate(voc):
   c,vol,m,_=h.solve(fab,70,voc,cell/1000,'Capture_TX',phase,0)
   ib=c['BAT']['pack']
   vs=m['BAT']+3-ib*.1
   assert abs(vs-m['VIN']-1.8-(vol['VSYS','buck']+vol['GND','buck'])/1000)<1e-8
   return min([m['BAT'],m['VIN'],m['WROOM']]+([vs-3.2] if strict else [])),ib,vs
  lo,hi=3,4.2
  assert evaluate(lo)[0]<0<=evaluate(hi)[0]
  for _ in range(44):
   mid=(lo+hi)/2
   if evaluate(mid)[0]<0:lo=mid
   else:hi=mid
  return hi,*evaluate(hi)[1:]
 for strict in (True,False):
  lim,ib,vs=bound(strict)
  for bus in ('Repos','ACK'):
   t={r['TX']:float(r['Voc_lim_V']) for r in refs if r['Fab']==fab and r['Bus']==bus and int(r['Cell_mOhm'])==cell}
   sep=max(t['0'],lim)
   rows.append([fab,cell,bus,int(strict),t['0'],lim,ib,vs,sep,t['1'],1000*(t['1']-sep)])
os.chdir(home)
with open('Separe.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Fab Cell_mOhm Bus SYS320_pendant_TX Capture_V TX_seul_V I_TX_A SYS_TX_V Limite_separee_V Simultane_V Gain_mV'.split())
 w.writerows(rows)
