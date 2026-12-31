"""Contrat exécutable. Une transition par ms dans le banc, indépendant des rails du chargeur."""
import csv,itertools
class Produit:
 def __init__(self,sp,lp):
  self.sp,self.lp=sp,lp
  self.mode='INHIBE'
  self.duree=self.relache=0
  self.origine=None
 def tick(self,bouton,sain=True,logiciel=True,usb=False):
  # usb n'a aucun pouvoir sur la machine. Le chargeur est indépendant.
  if not sain:
   self.mode='INHIBE'
   self.relache=self.duree=0
   self.origine=None
  elif not bouton:
   self.duree=0
   self.relache+=1
   if self.relache>=50:
    if self.mode=='INHIBE':self.mode='ARME'
    self.origine=None
  else:
   self.relache=0
   if self.origine is None:self.origine=self.mode
   self.duree+=1
   if self.mode=='ARME' and self.origine=='ARME' and self.duree>=self.sp:
    self.mode='MARCHE'
   elif self.mode=='MARCHE' and self.duree>=self.lp:
    self.mode='INHIBE'
   elif self.mode=='MARCHE' and self.origine=='MARCHE' and logiciel and self.duree>=1500:
    self.mode='INHIBE'
  return int(self.mode=='MARCHE')
with open('gestes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('SP_ms LP_ms USB scénario transitions_ms'.split())
 for sp,lp,usb,cas in itertools.product((1058,1780),(3207,5343),('absent','fixe','rebonds'),('coince','court','normal','fige','maintien','defaut','rebond','reprise')):
  p=Produit(sp,lp)
  trace=[]
  old=0
  for i in range(15000):
   u=usb=='fixe' or usb=='rebonds' and (i//7)%2
   key=100<=i<2000 or 3000<=i<14000
   if cas=='coince':key=i<14000
   if cas=='court':key=100<=i<400
   if cas=='maintien':key=i>=100
   if cas=='rebond':key=i>=100 and i!=1950
   if cas=='reprise':key=key or i>=14100
   out=p.tick(key,not(cas=='defaut' and 3050<=i<3080),cas!='fige',u)
   if out!=old:trace.append(i);old=out
  attendu={'coince':[],'court':[],'normal':[99+sp,4499],'fige':[99+sp,2999+lp],'maintien':[99+sp,99+lp],'defaut':[99+sp,3050],'rebond':[99+sp,1950+lp],'reprise':[99+sp,4499]}[cas]
  # poursuivre le réarmement au-delà de la fenêtre initiale
  if cas=='reprise':
   for i in range(15000,16200):
    out=p.tick(True,usb=True)
    if out!=old:trace.append(i);old=out
   attendu.append(14099+sp)
  assert trace==attendu,(cas,sp,lp,trace,attendu)
  w.writerow([sp,lp,usb,cas,','.join(map(str,trace)) or 'aucune'])
