import csv
from pathlib import Path
def tables(n):
 return list(csv.DictReader(open(n,encoding='utf-8-sig'),delimiter=';'))
def svg(title,content,h):
 return f'<svg role="img" aria-label="{title}" viewBox="0 0 680 {h}" style="width:100%;display:block;break-inside:avoid;font-family:Liberation Sans,sans-serif"><rect width="680" height="{h}" rx="7" fill="#eef5f5"/>'+label(16,25,title,15,'#103653','start','bold')+content+'</svg>'
def label(x,y,t,z=13,c='#163850',a='middle',w='normal'):
 return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" fill="{c}" font-weight="{w}">{t}</text>'
def box(x,y,a,b,color):
 return f'<rect x="{x}" y="{y}" width="137" height="51" fill="{color}" rx="5"/>'+label(x+68,y+20,a,13,'white','middle','bold')+label(x+68,y+38,b,12,'white')
def structure():
 s=''
 for j,row in enumerate([[('USB-C','5 V autorisé'),('Protection','ESD · OV · Imax'),('Chargeur','PowerPath'),('Pack 1S','CTN + protection')],[('Appui neuf','après libération'),('Verrou','défaut prioritaire'),('Conversion','3,3 V + reset'),('ESP32-S3','radio et commandes')]]):
  for i,(a,b) in enumerate(row):
   s+=box(15+i*171,46+j*92,a,b,'#146c70' if j and i<2 else '#183953')
   if i<3:s+=label(169+i*171,79+j*92,'↔' if not j and i==2 else '→',20)
 s+=label(425,124,'↓',20)+label(448,121,'SYS',11)+label(340,170,'',11)
 s+=label(338,145,'EN',10)+label(425,215,'↓',20)+label(596,215,'↕',20)
 s+=box(357,225,'3 rails fixes','séquence et arrêt','#183953')+box(528,225,'OV3660','interface isolée','#183953')+label(511,258,'→',20)
 s+=label(188,220,'Veille sur pack protégé ou source de service',13)+label(188,240,'Remise à zéro indépendante du processeur',13)+label(188,260,'Inhibition de charge sur danger commun',13)
 return svg('P1G   /   Énergie et autorisations du monobloc',s,292)
def temps():
 rows=tables('Mesures/DeuxHeures.csv');s=''
 for i,k in enumerate([.25,.35,.511]):
  g=[float(r['avant_C']) for r in rows if r['ambiance_C']=='35' and float(r['A'])==k]
  a,b=min(g),max(g);y=56+32*i
  s+=label(20,y+4,f'{round(k*1000)} mA',13,'#153952','start')+f'<rect x="{110+(a-35)*14}" y="{y-5}" width="{(b-a)*14}" height="10" rx="4" fill="#147474"/>'+label(100+(a-35)*14,y+4,f'{a:.1f}'.replace('.',','),13,'#153952','end')+label(120+(b-35)*14,y+4,f'{b:.1f} °C'.replace('.',','),13,'#153952','start')
 return svg('Face avant à 35 °C après 2 h   /   Étendue des neuf hypothèses par courant',s,145)
def fault():
 s=''
 for i,(f,name) in enumerate([('Coupure','Capture seule'),('Etirement','Avec allongement')]):
  r=tables('Mesures/'+f+'.csv');n=sum(float(x['retour'])>1 for x in r);y=55+i*33
  s+=label(15,y+4,name,13,'#153952','start')
  for j,x in enumerate(r):
   c='#b04a23' if float(x['retour'])>1 else '#147474';s+=f'<rect x="{152+j*18}" y="{y-8}" width="14" height="16" rx="2" fill="{c}"/>'
  s+=label(624,y+5,f'{n} / 24',14)
 s+=label(16,120,'Orange = retour prématuré de EN. Vert = inhibition conservée jusqu’au réarmement.',13,'#163850','start')
 return svg('Défauts très brefs   /   Nombre de reprises prématurées',s,137)
