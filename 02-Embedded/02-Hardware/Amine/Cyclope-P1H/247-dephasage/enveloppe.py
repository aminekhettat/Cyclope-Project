"""Majorant de superposition pour deux impulsions isolées sur la fenêtre échantillonnée."""
from impulsions import *
data=[]
for row in read('Resultats'):
 if float(row['U3_A'])!=0 or row['Carte'] not in ['V1','C22','V2']:continue
 name=row['Carte'];fab=row['Fab'];f=float(row['Fraction']);g=int(row['Facteur_front'])
 for cap in ([f] if name=='V1' else [.1,.25,.5,1]):
  C=f*np.array([100,22000,22000,22000,100,100,10000,100],float)
  if name=='V2':C[0]=1000*cap
  if name!='V1':C[5]=1000*cap
  dt=.25
  v,loss=response(name,float(row['Rliaison_ohm']),C,dt,g)
  for sign in (-1,1):
   for j,port in enumerate(['U3','WROOM']):
    a=sign*v[:,j,0,:];b=v[:,j,1,:]
    # Les maxima des deux contributions peuvent être alignés en décalant la première.
    direction=1 if a.max()+b.max()>=-a.min()-b.min() else -1
    u,x=np.unravel_index((direction*a).argmax(),a.shape)
    w,y=np.unravel_index((direction*b).argmax(),b.shape)
    value=direction*(a[u,x]+b[w,y]);delay=(y-x)*dt
    witness=value
    if u!=w:
     # Une limite à gauche se rejoint au temps précédent, côté droit.
     # Avant la première impulsion, le réseau est au repos.
     i=x-u;k=y-w
     witness=direction*((a[0,i] if i>=0 else 0)+(b[0,k] if k>=0 else 0))
     delay=(k-i)*dt
    data.append([name,fab,f,cap,g,sign,port,direction,dt*x,dt*y,u,w,value,delay,witness])
save('Enveloppe','Carte Fab Fraction_origine Fraction_1u Facteur Signe Port Polarite T_U3_ns T_RF_ns Gauche_U3 Gauche_RF Borne_mV Retard_temoin_ns Temoin_mV',data)
