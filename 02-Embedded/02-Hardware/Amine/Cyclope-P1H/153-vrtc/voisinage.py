"""Mesure des longueurs voisines sur une même couche, hors vias et pastilles."""
import csv
from collections import defaultdict
from shapely.geometry import LineString
from shapely import union_all
tracks=defaultdict(list)
for line in open('pistes.txt'):
 op,n,*rest=line.split()
 if op!='T':continue
 z,x,y,u,v,w=map(float,rest)
 tracks[n,z].append((LineString([(x*.05,y*.05),(u*.05,v*.05)]),w/2000))
with open('Voisinage.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n')
 out.writerow(['Signal','Voisin','Longueur_pistes_mm','Jeu_minimal_mm','Longueur_jeu_au_plus_0.30_mm'])
 for n,m in [("CLK2","ARM38"),("CLK2","SCK"),("ARM_RC","USB_DM"),("ARM_RC","USB_DP"),("ARM_RC","SCK"),*(('ARM_N',m) for m in ['RESETB','SDA','SCK','PG_MR','ESP_EN','CLR2_N','PWDN','EN_CORE','LX1','LX2','V33','V33_EN','RUN','VBUS','VSYS','USB_DM','ARM38','GATE_PWDN','SIO_C','GPIO13']),*(('PWROK',m) for m in ['RESETB','SDA','PG_MR','ESP_EN','CLR2_N','PWDN','EN_CORE','LX1','LX2','V33','V33_EN','RUN','VBUS','VSYS']),('USB_DP','USB_DM'),('USB_DM','USB_DP'),('USB_DM','REQ_A'),('USB_DP','REQ_A'),('REQ_A','REQ_D'),('REQ_A','REQ_IO'),('REQ_A','ESP_EN'),('EN_A','EN_CORE'),('EN_A','DOVDD'),('EN_A','PCLK'),('EN_A','HREF'),('EN_A','MCLK_ESP'),*[('ARM38',m) for m in ['PG_MR','RUN','ESP_EN','RESETB','SDA','SCK','IO45_PD','MCLK_ESP','EN_CORE','USB_DM','GPIO12']],*[('CLR2_N',m) for m in ['PG_MR','RUN','ESP_EN','RESETB','SDA','SCK','IO45_PD','BOOT','ARM38','V33','GATE_PWDN','GND','USB_DM','GPIO13']],*[('RUN',m) for m in ['AL2','DOVDD','A_VSYNC','A_HREF','A_PCLK','GND','DVDD','EN_IO','EN_CORE','GPIO12','USB_DM']],*[('GPIO12',m) for m in ['ADC_A','USB_DP','USB_DM','DP','DM','GND','V33','GPIO13','DOVDD']],*[('GPIO13',m) for m in ['EN_CORE','ESP_EN','RUN','SDA','ARM38','V33','GATE_PWDN']],('TS','RESETB'),*[('SIO_C',m) for m in ['SIO_D','SDA','TS','BAT','RUN','EN_CORE','RESETB','USB_DM','V33']],*[('PWDN',m) for m in ['SCK','SDA','TS','Q2','RUN','CC2','USB_DP','V33']],*[('PWDN',m) for m in ['RESETB','SIO_D','MCLK_ESP','DVDD','DOVDD','BAT','MCLK']],*[('RESETB',m) for m in ['SCK','BAT','TS','V33','GATE_PWDN','ESP_EN','SDA']],*[('EN_IO',m) for m in ['VSYNC','RUN','DOVDD','EN_A','PCLK']]]:
  length=near=0
  gap=float('inf')
  for z in range(4):
   for g,r in tracks[n,z]:
    length+=g.length
    if not tracks[m,z]:continue
    gap=min(gap,min(g.distance(q)-s-r for q,s in tracks[m,z]))
    near+=g.intersection(union_all([q.buffer(r+s+.300001) for q,s in tracks[m,z]])).length
  assert gap>=.15-1e-6 and 0<=near<=length+1e-6
  out.writerow([n,m,round(length,3),round(gap,4) if gap<float('inf') else 'NA',round(near,3)])
