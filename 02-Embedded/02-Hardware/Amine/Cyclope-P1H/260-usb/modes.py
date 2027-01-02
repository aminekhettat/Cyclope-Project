"""Double liaison en régime harmonique. Excitations orthonormées D et C."""
import csv,math,numpy as np
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
raw=read('Graphe')
rows=[r for r in raw if r['Carte']=='H227']
def signatures(card):
 return sorted(tuple(v for k,v in x.items() if k!='Carte') for x in raw if x['Carte']==card)
for c in ['V1','V2']:assert signatures(c)==signatures('H227')
nodes={};pins={}
def point(r,i):
 key=tuple(r[k+str(i)] for k in ['Noeud','X','Y'])
 if key not in nodes:nodes[key]=len(nodes)
 if not key[0].endswith('Cu'):pins[key[0]]=nodes[key]
 return nodes[key]
edges=[(point(r,1),point(r,2),r['Type'],float(r['D_mm']),float(r['Hors_mm'])) for r in rows]
N=len(nodes)
def idx(*names):return [pins[n] for n in names]
W=idx('U4.14','U4.13')
R1=idx('R19.1','R20.1');R2=idx('R19.2','R20.2')
T=np.array([[1,-1],[1,1]])/np.sqrt(2)
def matrix(mhz,profile):
 s=2j*np.pi*mhz*1e6
 Y=np.zeros((N,N),complex)
 for i,j,typ,d,out in edges:
  if typ=='R':continue
  assert d>0
  z=45 if profile=='continu' else 45+30*out/d
  delay=6e-12*d
  if typ=='via':
   # Corps traversé, partie inutilisée et pastilles ramenés à un modèle local.
   y=1/(.003+s*d*.8e-9)
   yc=s*(.25+.1*(1-d))*1e-12/2
   a,b=y+yc,-y
  else:
   # Ligne sans pertes, matrice admittance exacte.
   a,b=1/(z*np.tanh(s*delay)),-1/(z*np.sinh(s*delay))
  Y[i,i]+=a;Y[j,j]+=a;Y[i,j]+=b;Y[j,i]+=b
 for p in idx('D1.1','D2.1'):Y[p,p]+=1/(s*1e-9+1/(s*.42e-12))
 for p in idx('J1.A6','J1.A7','J1.B6','J1.B7'):Y[p,p]+=s*.5e-12
 return Y
def model(mhz,profile,side,cm,filtering):
 s=2j*np.pi*mhz*1e6
 Y=matrix(mhz,profile)
 # La self hypothétique est ajoutée côté R19/R20, après les inégalités vues du câble.
 z=np.zeros(2,complex)
 if filtering:
  z=.2+s*np.array([10,100])*1e-9
  z=1/(1/z+s*.5e-12)
 B=T.T@np.diag(1/(22+z))@T
 for i,j,sign in [(R1,R1,1),(R2,R2,1),(R1,R2,-1),(R2,R1,-1)]:Y[np.ix_(i,j)]+=sign*B
 J=idx('J1.'+side+'6','J1.'+side+'7')
 # 23 ohms par sortie du WROOM. 45 ohms par conducteur en différentiel.
 Y[np.ix_(W,W)]+=np.eye(2)/23
 Z=np.array([45,cm])
 Y[np.ix_(J,J)]+=T.T@np.diag(1/Z)@T
 I=np.zeros((N,4),complex);I[W,:2]=T.T/23;I[J,2:]=T.T/Z
 v=np.linalg.solve(Y,I)
 assert np.max(abs(Y@v-I))<1e-8
 a=T@v[J,:2];b=T@v[W,2:]
 assert np.max(abs(a/Z[:,None]-b.T/23))<1e-8
 # Les deux ports sont terminés. Excitations unitaires en tension de Thévenin.
 return a,b
def db(x):return 20*np.log10(abs(x))
res=[];summary=[]
for profile in ['continu','discontinu']:
 for side in 'AB':
  for cm in [10,45,150]:
   for f in [6,12,24,48,100,240,480,1000]:
    (a,b),(c,d)=[model(f,profile,side,cm,on) for on in (False,True)]
    for fl,fw,bw in [('initial',a,b),('self',c,d)]:
     res.append([profile,side,cm,f,fl,db(fw[0,0]),db(fw[1,0]/fw[0,0]),db(fw[1,1]),db(bw[0,0]),db(bw[1,0]/bw[0,0]),db(bw[1,1])])
    summary.append([profile,side,cm,f,db(c[0,0]/a[0,0]),db(c[1,0]/a[1,0]),db(c[1,1]/a[1,1]),db(d[1,0]/b[1,0])])
save('Conversion','Profil Sens Rcm_ohm MHz Etat TX_DD_dB TX_CD_rel_dB TX_CC_dB RX_DD_dB RX_CD_rel_dB RX_CC_dB',res)
save('Insertion','Profil Sens Rcm_ohm MHz Delta_DD_dB Delta_CD_TX_dB Delta_CC_dB Delta_CD_RX_dB',summary)
