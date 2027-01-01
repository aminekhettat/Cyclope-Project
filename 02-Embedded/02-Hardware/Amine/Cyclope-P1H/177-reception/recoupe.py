from modele import *
rows=[]
for r in read('../175-nappe/Retours.csv'):
 label=key(r)
 b=float(r['Contact_mOhm'])+float(r['Cu_mOhm'])
 lien=float(r['Liaison_mOhm'])
 io,dv,av,i10,i23,j=calc(label,b,b,b,b,b,lien)
 # Recoupement indépendant via les deux vecteurs complets de potentiels.
 gc,_=charges(label)
 g2=dict(gc,io=gc['io']-j,analogique=gc['analogique']+j)
 dg=voltage('io',g2)+b*i10
 ag=voltage('analogique',g2)+b*i23
 if math.isfinite(lien):assert abs(dg-ag-j*lien)<1e-9
 assert abs(i10+i23-gc['io']-.115)<1e-12
 reg=1470+voltage('ldo',g2)-voltage('coeur',g2)-.08*(b+157.066013*1.1965)-b*i10
 assert abs(reg-dv)<.00001
 assert abs(io-1000*float(r['IO_V']))<.00001 and abs(av-1000*float(r['AV_V']))<.00001
 assert abs(1000*float(r['DV_V'])-dv-j*d('ldo'))<.00001
 rows.append([*label,lien,b,dv,reg,-1000*j*d('ldo')])
assert len(rows)==10800
write('Correction.csv','XCLK PCLK Activite Charge_pF TX Bus Liaison_mOhm Branche_mOhm DV_mV Verification_mV Delta_uV',rows)
print('Delta uV',min(t[-1] for t in rows),max(t[-1] for t in rows),'DV min mV',min(t[-3] for t in rows))
