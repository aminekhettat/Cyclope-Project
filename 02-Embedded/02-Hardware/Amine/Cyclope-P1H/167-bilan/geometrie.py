"""Contrôle des 17 réseaux et des portées de réutilisation."""
import sys
sys.path.insert(0,'../163-usb')
from region import *
from collections import Counter
if __name__=='__main__':
 a=load(Path('../155-serigraphie/KiCad'))
 b=load(Path('../164-diodes/Renfort'))
 def nv(board):
  return Counter(t.GetNetname() for t in board.GetTracks() if isinstance(t,k.PCB_VIA))
 va,vb=nv(a),nv(b)
 assert (sum(va.values()),sum(vb.values()))==(319,318)
 with open('Vias.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Reseau H155 H164 Gain_pct'.split())
  for n in sorted(set(va)|set(vb)):w.writerow([n,va[n],vb[n],round(100*(va[n]-vb[n])/va[n],4) if va[n] else ''])
 with open('Surfaces.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Reseau Delta_F_mm2 Delta_In1_mm2 Delta_In2_mm2 Delta_B_mm2 Trous_identiques'.split())
  for n in cases:
   p,h,_=copper(a,n);q,j,_=copper(b,n)
   areas=[u.symmetric_difference(v).area for u,v in zip(p,q)]
   same=sorted(t.bounds for t in h)==sorted(t.bounds for t in j)
   w.writerow([n,*areas,int(same)])
   if sum(areas)>1e-8 or not same:print(n,round(sum(areas),6),same)
