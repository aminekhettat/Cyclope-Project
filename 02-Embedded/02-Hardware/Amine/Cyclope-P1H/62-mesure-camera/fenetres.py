"""Recherche exhaustive des seuils HF en mode x4. Toutes les valeurs internes sont en volts."""
import csv
def err(x):
 return .0075 if x<=1.475 else x*(.006 if x<=2.95 else .007)
def hyst(x):
 return .011 if x<=1.475 else (.016 if x<=2.95 else .028)
def scenarios():
 # Current includes a sensitivity term for signalling on IO. TLV adds 60 mV/A load sensitivity.
 for target in [2.8,2.85]:
  for rail,low,high,I in [('IO',2.7,3,.0128),('IO_charge',2.7,3,.016),('A',2.6,3,.035)]:
   yield rail,target,low,high,I,target*.015
 for err_d,label in [(.0225,'D_TLV'),(.0225+.060*.079,'D_TLV_charge'),(.03,'D_DQN'),(.04,'D_DBV')]:
  yield label,1.5,1.425,1.575,.08,err_d
def pick(low,high,current,target,delta,r):
 values=[(.8+.02*n,n) for n in range(236)]
 # Compare worst falling trip including cable, release on the board, overvoltage at zero load.
 us=[(u-err(u)-current*r-low,target-delta-u-err(u)-hyst(u),u,n) for u,n in values]
 os=[(high-v-err(v),v-err(v)-hyst(v)-target-delta,v,n) for v,n in values]
 return [max(group,key=lambda p:min(p[:2])) for group in (us,os)]
with open('fenetres.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('rail cible_V R_ohm I_A erreur_V UV_V UV_code UV_detection_mV UV_reprise_mV OV_V OV_code OV_detection_mV OV_reprise_mV statique'.split())
 for label,target,low,high,current,delta in scenarios():
  for r in (.08,.15,.294212):
   u,o=pick(low,high,current,target,delta,r)
   row=[label,target,r,current,round(delta,5)]
   for a,b,v,n in (u,o):row.extend([round(v,3),n,round(a*1000,3),round(b*1000,3)])
   w.writerow(row+[int(min(*u[:2],*o[:2])>0)])
