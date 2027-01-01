"""Contrôle hors ligne des 36 000 trames. Temps de la même horloge en µs.
Le débit inclut le traitement de transport. Les températures proviennent du banc.
"""
import csv,math,sys
def verifier(rows,limite,incertitude):
 if limite not in (35.56,37.35) or not math.isfinite(incertitude) or incertitude<0:raise ValueError('seuil ou incertitude')
 h=7200000000
 n=0;last=-1;maxgap=0;tx=0;bytes_=0;low=math.inf;hot=-math.inf;worst=0
 for n,row in enumerate(rows,1):
  ident,a,b,c,octets=map(int,row[:5])
  v,face,point,skin=map(float,row[5:])
  if not all(map(math.isfinite,(v,face,point,skin))) or min(face,point,skin)<=-273.15 or v<=0:raise ValueError('mesure invalide')
  if ident!=n or not 0<=a<=b<c<=h or c<=last or octets<=0:raise ValueError('trame invalide')
  maxgap=max(maxgap,c-max(0,last));last=c
  tx+=c-b;bytes_+=octets;worst=max(worst,c-b);low=min(low,v);hot=max(hot,face,point,skin)
 if not n:raise ValueError('vide')
 return dict(images=n,ips=n/7200,intervalle_max_us=max(maxgap,h-last),tx_moyen_us=tx/n,tx_max_us=worst,
  Mbps_utiles=bytes_*8/tx,SYS_min=low,surface_max=hot,
  cadence_moyenne=n>=36000,tension=low>3.2,température=hot+incertitude<limite)
def test():
 def stream(count=36000,v=3.25,temp=36):
  for i in range(count):
   a=200000*i
   yield [i+1,a,a+15000,a+23000,60000,v,35,temp,36]
 a=verifier(stream(),37.35,.2)
 assert a['ips']==5 and a['Mbps_utiles']==60 and a['tx_max_us']==8000
 assert not verifier(stream(35999),37.35,.2)['cadence_moyenne']
 assert not verifier(stream(1,3.2),37.35,.2)['tension']
 assert not verifier(stream(1,temp=37.2),37.35,.2)['température']
 for rows in [[],stream(1,float('nan')),stream(36001),[next(stream())]*2]:
  try:verifier(rows,37.35,.2)
  except ValueError:continue
  raise AssertionError('trace invalide admise')
 print('8 contrôles synthétiques')
if __name__=='__main__':
 if len(sys.argv)==1:test()
 else:
  with open(sys.argv[1],encoding='utf-8-sig') as f:
   reader=csv.reader(f,delimiter=';')
   if next(reader)!=open('terrain.csv').read().strip().split(';'):raise ValueError('colonnes')
   print(verifier(reader,float(sys.argv[2]),float(sys.argv[3])))
