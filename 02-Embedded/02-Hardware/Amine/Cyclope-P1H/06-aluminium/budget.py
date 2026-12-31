from modele import *
out=[]
for a,n,amb,h in product(arch,plates,[25,35],[8,13]):
 def resp(w):
  P=np.array([.35,.65,.003,.02])*w
  return thermal(a,n,h,True,7200,P[None,:,None],amb,final=True)[:,0]
 z=resp(0);w=resp(1)
 for lim in (35.56,37.35):
  q=(lim-z[5])/(w[5]-z[5])
  t=resp(q)
  assert abs(t[5]-lim)<1e-8
  out.append(dict(arch=a,plaque=n,amb=amb,h=h,seuil=lim,mW_charge=round(q*1000,3),mA_equiv_3V7=round(q/3.7*1000,3),Tcellule=round(t[6],3),Tlocal=round(t[4],3)))
export('budget',out)
