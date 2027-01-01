"""Criblage des conducteurs. La branche entière est imposée à la plus petite section."""
from scenarios import *
import pcbnew as k
import numpy as np
def sections(file):
 b=k.LoadBoard(file)
 a=defaultdict(list)
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA):continue
  name=t.GetNetname();width=t.GetWidth()/1e6
  cu=35 if t.GetLayer() in (k.F_Cu,k.B_Cu) else 18
  a[name].append((width*cu/1000,b.GetLayerName(t.GetLayer()),width,cu,t.GetLength()/1e6))
 return {key:min(v) for key,v in a.items()}
# Lecture arrondie du graphique conservateur, HowTo2152 p.2, sections en mil².
S=[5,10,20,30,50,70,100]
I10=[.24,.36,.57,.75,1.05,1.4,1.75]
I20=[.31,.53,.76,1,1.45,1.9,2.4]
I30=[.38,.63,.95,1.28,1.85,2.45,3.0]
I45=[.45,.71,1.08,1.45,2.05,2.72,3.45]
def check(sec,amps):
 if not S[0]<=sec<=S[-1]:return None,'hors abaque'
 lim=[np.interp(sec,S,A) for A in [I10,I20,I30,I45]]
 return float(lim[0]),next((v for v,a in zip(['<=10','10-20','20-30','30-45'],lim) if amps<=a),'>45')
def calc():
 allc=rows('Courants.csv');stats=[]
 for rev,folder in [('155','../155-serigraphie/'),('156','')]:
  c=sections(folder+'KiCad/Cyclope.kicad_pcb')
  for case in data:
   route=case['Trajet'];net=case['Reseau']
   if net=='BAT156':continue
   name=net+'.'+route if net in ('VSYS','GND','DOVDD','V33') else net
   if net in ('CHGLED','VRTC','LED_A'):name='LED'
   if net in ('LX1','LX2'):continue
   value=R[('BAT156' if rev=='156' and net=='BAT' else net,route)]
   arr=[row for row in allc if row['Revision']==rev and row['Branche']==name]
   assert arr,name
   for mode in ('Capture_TX','Charge_active','Camera_haute','Charge_seule','Veille','Emission_soutenue'):
    for corner in ('Froid','Nominal','Bas','Resistif'):
     sample=max((z for z in arr if z['Profil']==mode and z['Coin']==corner),key=lambda z:float(z['Eff_A']))
     temp={'Froid':0,'Nominal':20,'Bas':70,'Resistif':70}[corner]
     derate=.8 if corner=='Resistif' else 1
     r=value*(1+.00393*(temp-20))/derate
     eff=float(sample['Eff_A']);pic=float(sample['Pic_abs_A'])
     area,layer,width,um,length=c[net]
     sec=area*derate/.0254**2
     lim,dt=check(sec,eff)
     stats.append([int(rev),mode,corner,sample['Port_A'],net,route,layer,width,um,length,sec,lim,eff,pic,dt,r*1000,r*pic*1000,eff**2*r*1000])
 table('Pertes','Revision Profil Coin Port_A Reseau Trajet Couche_trace_min Largeur_mm Cu_um Segment_mm Section_mil2 I10_A Eff_A Pic_A DeltaT_classe_C R_mOhm Chute_pic_mV P_mW',stats)
if __name__=='__main__':calc()
