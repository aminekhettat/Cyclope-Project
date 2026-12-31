"""Chemin total représenté par une résistance équivalente à la durée du pic."""
import csv
with open('allocation.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('archi cellule_mOhm commun_mOhm batfet_mOhm total_mOhm ampere_33 V_amont_min marge_a_3V32'.split())
 for arch,bat in [('AXP_indicatif',50),('BQ_typ',15),('BQ_haut',25)]:
  for cell in (120,400):
   z=(cell+70+bat)/1000
   for amp in (.2,.35,.5,.62,.858):
    need=3.2+z*amp*3.3/(.84*3.2)
    w.writerow([arch,cell,70,bat,round(z*1000),amp,round(need,4),round(3.32-need,4)])
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="15" fill="#163048">','<text x="34" y="34" font-size="20">Tension requise en amont du chemin batterie</text><text x="34" y="57">Cible SYS 3,20 V · rendement supposé 84 % · régime établi</text>']
def x(z):return 90+1350*z
def y(v):return 444-500*(v-3.1)
for z in range(0,551,50):
 svg.append(f'<path d="M{x(z/1000)} 90V444" stroke="#d6e0e6"/><text x="{x(z/1000)-10}" y="468">{z}</text>')
for i in range(8):
 v=3.1+i*.1
 svg.append(f'<path d="M90 {y(v)}H835" stroke="#d6e0e6"/><text x="32" y="{y(v)+5}">{v:.1f} V</text>')
svg.append(f'<path d="M90 {y(3.32)}H835" stroke="#912443" stroke-width="2" stroke-dasharray="7 4"/><text x="94" y="{y(3.32)-7}" fill="#912443">3,32 V</text>')
for amp,col in ((.858,'#004d74'),(.62,'#007967'),(.35,'#9b5b05'),(.2,'#67418c')):
 v=3.2+.55*3.3*amp/(.84*3.2)
 svg.append(f'<path d="M90 {y(3.2)}L{x(.55)} {y(v)}" stroke="{col}" stroke-width="3"/><text x="838" y="{y(v)+5}" fill="{col}">{int(amp*1000)} mA</text>')
svg.append('<text x="260" y="503">Résistance équivalente totale du chemin (mΩ)</text></g></svg>')
open('budget.svg','w').write('\n'.join(svg)+'\n')
