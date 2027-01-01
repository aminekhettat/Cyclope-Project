import csv
from pathlib import Path
def data(p):
 return {n:(int(k),float(l),int(v)) for n,k,l,v in list(csv.reader(open(p),delimiter=';'))[1:]}
a=data('../123-departs/Reseaux.csv')
b=data('Reseaux.csv')
assert b==data('essais/M2.csv')
assert set(a)==set(b)
with open('Evolution.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n')
 out.writerow(['Réseau','Ouverts H123','Ouverts H124','Delta','Pistes H123 mm','Pistes H124 mm','Vias H123','Vias H124'])
 for n in sorted(b):
  old,l,v=a[n];new,m,w=b[n]
  out.writerow([n,old,new,new-old,l,m,v,w])
for n in 'GND V33 USB5 VBUS BAT VSYS LX1 LX2 AVDD DVDD CC1 CC2 USB_DP USB_DM DP DM PWRON TS VREF VMID MCLK MCLK_ESP ESP_EN SIO_D'.split():assert b[n][0]==0,n
print('Fermés',*[n for n in b if a[n][0] and not b[n][0]])
print('Rouverts',*[n for n in b if not a[n][0] and b[n][0]])
print('Dégradés',*[n for n in b if a[n][0]<b[n][0]])
