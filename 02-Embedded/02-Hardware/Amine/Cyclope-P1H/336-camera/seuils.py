"""Recherche du budget AL1 + U151 à 70 °C sur la base de la garde la plus basse."""
import marge as x
import math
rows=[]
for fab in ('J','P'):
 x.fab=fab
 x.configuration(fab,0)
 al=1000*x.m.k*x.m.new['AL1','io']
 for flex in (20,10):
  def test(total):
   # Le modèle RC ne voit que la somme des deux résistances en série.
   assert total>0
   io,logic,_=x.simulation(None,flex,12,total=total)
   return min(io,logic)
  a=test(175);b=test(350)
  assert a>b
  est=175+175*a/(a-b)
  lo=math.floor(est)
  for _ in range(5):
   l,h=test(lo),test(lo+1)
   if l>=0>h:break
   lo+=1 if h>=0 else -1
  else:raise ArithmeticError
  rows.append([fab,flex,al,lo,l,lo+1,h,lo-al,lo-175])
  print(rows[-1],flush=True)
x.m.emit('Seuils','Fab Branche_mOhm AL1_mOhm Serie_bas_mOhm Garde_bas_uV Serie_haut_mOhm Garde_haut_uV Budget_U151_mOhm Budget_AL1_mOhm',rows)
