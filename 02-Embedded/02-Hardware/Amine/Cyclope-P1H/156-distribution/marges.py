"""Enveloppe résistive par phase. Les troncs communs sont majorés par réciprocité."""
from scenarios import *
def budget(source,lower,loss):return (source-loss-lower)*1000
lines=[]
for row in rows('Phases.csv'):
 n=row['Profil'];p=int(row['Phase'])
 d,esp,core,video,io,aux,av,cmd=profiles[n][p]
 if io<=0:continue
 corner=row['Coin'];temp={'Froid':0,'Nominal':20,'Bas':70,'Resistif':70}[corner]
 mult=(1+.00393*(temp-20))*(1.25 if corner=='Resistif' else 1)
 r=lambda n,t:mult*wire(n,t)
 # Borne sur la valeur absolue des termes mutuels pour chaque paire de ports.
 def zdrop(loads,key,network):
  return sum(abs(i)*math.sqrt(r(network,key)*r(network,other)) for other,i in loads.items())
 buck=float(row['IversU3_A']);ib=float(row['Ibat_A']);iu=float(row['Iusb_A'])
 ret={'pack':ib,'prise':iu,'buck':buck,'radio':esp,'io':io+aux,'analogique':av,'coeur':core}
 power={'radio':esp,'coeur':core,'video':video}
 aldo=float(row['U1_VSYS_V'])-zdrop({'buck':buck,'LDO':io+aux+av},'LDO','VSYS')
 rail=min(2.716,aldo-.30)
 sw=.175
 for flex in (.08,.25):
  # Résistance de boucle J2 + nappe. Courant du retour commun numérique IO et coeur.
  f=flex*(1+.00393*(temp-25))
  digital=rail-(io+aux)*(r('AL1','io')+sw)-zdrop({'io':io,'video':aux},'io','DOVDD')-zdrop(ret,'io','GND')-f*(io+core/2)
  analog=rail-av*(r('AL2','analogique')+sw+r('AVDD','analogique')+f)-zdrop(ret,'analogique','GND')
  vin=3.094-zdrop(power,'coeur','V33')-.45-core*r('VIN_D','coeur')-zdrop(ret,'coeur','GND')
  dv=min(1.47-zdrop(ret,'coeur','GND'),vin-.5)-core*r('DVDD','coeur')-f*(core+io/2)
  vesp=3.094-zdrop(power,'radio','V33')-zdrop(ret,'radio','GND')
  lines.append([row['Revision'],corner,n,row['Port_A'],p,flex,aldo,rail,digital,analog,vin,dv,vesp,*[1000*(x-y) for x,y in [(digital,2.7),(analog,2.6),(dv,1.425),(vesp,3)]],int(aldo>=3.016 and row['Filtre_OK']=='True')])
table('Marges','Revision Coin Profil Port_A Phase Boucle_FPC_ohm ALDOIN_V ALDO_V DOVDD_V AVDD_V VIN_D_V DVDD_V WROOM_V Marge_IO_mV Marge_A_mV Marge_D_mV Marge_WROOM_mV Filtre_amont',lines)
