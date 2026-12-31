"""Chercher le jeu minimal sur trois axes AWG28. Dimensions en mm."""
import csv,math
from pathlib import Path
def obstacles():
 with open('obstacles.csv') as f:
  for ref,_,x,X,z,Z,h in list(csv.reader(f,delimiter=';'))[1:]:
   yield 'PCB '+ref,[float(x),float(X),4.3,4.3+float(h),float(z),float(Z)]
def axe(i,u,h=6.30,offset=0):
 ramp=lambda x:min(1,max(0,x))
 a=(1-math.cos(math.pi*ramp((u-24.65)/6)))/2
 b=(1-math.cos(math.pi*ramp((u-48)/6)))/2
 return (u,5+(h-5)*(a-b),.8-i*1.2+offset*(a-b))
def pts(i,h=6.30,offset=0):
 return [axe(i,24.15+j*.05,h,offset) for j in range(598)]
if __name__=='__main__':
 import numpy as np
 b=dict(obstacles());b['Flanc']=[0,100,7,8,-14.5,14.5];b['Carte']=[9,51,3.3,4.3,-12,7]
 with open('trajets.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['h','dz','jeu','obstacle','fil','x','rayon_min'])
  for h in (6.1,6.2,6.25,6.3,6.35,6.4,6.45,6.5):
   for offset in (-.6,-.4,-.375,-.35,-.325,-.3,-.275,-.25,-.225,-.2,0,.2,.4,.6):
    p=np.array([pts(i,h,offset) for i in range(3)])
    def calc(name):
     lo,hi=np.array(b[name]).reshape(3,2).T
     g=np.linalg.norm(np.maximum(0,np.maximum(lo-p,p-hi)),axis=2)
     i,j=np.unravel_index(g.argmin(),g.shape)
     return round(g[i,j]-.315-.028,4),name,i+1,round(p[i,j,0],4)
    w.writerow([h,offset,*min(calc(n) for n in b),round(72/(math.pi**2*math.hypot(h-5,offset)),3)])
