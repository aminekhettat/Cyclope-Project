from itertools import product
import csv
rows=[]
for nom,rt,rb,ref,imax in [('UV+',24900,10000,[1.183,1.223],1e-7),('UV-',24900,10000,[1.076,1.116],1e-7),('OV+',34800,10000,[1.183,1.223],1e-7),('OV-',34800,10000,[1.076,1.116],1e-7),('FB',511000,91000,[.495,.505],1e-7)]:
 for tol in [.001,.01]:
  start=len(rows)
  for a,b,v,i in product([-1,1],[-1,1],ref,[-imax,imax]):
   top=rt*(1+a*(.01 if nom=='FB' else tol))
   bot=rb*(1+b*tol)
   val=v*(1+top/bot)+i*top
   rows.append([nom,100*tol,top,bot,v,i,val])
  u=[x[-1] for x in rows[start:]]
  print(nom,tol,round(min(u),5),round(max(u),5))
with open('Ponts.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow('Fonction Tol_bas_pct Rhaut_ohm Rbas_ohm Seuil_V Fuite_A Sortie_V'.split())
 w.writerows(rows)
