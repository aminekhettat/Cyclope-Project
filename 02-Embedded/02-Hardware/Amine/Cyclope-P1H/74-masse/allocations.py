from masse import *
out=[]
for v in variants:
 name,L,H,E,A=v
 for pl in plates:
  n=pl[0]
  items=compose(v,pl)
  mk=lambda val:ceil(val*100)/100
  # Maximum contractuel souhaité. Conserver l'épaisseur nominale de 1 mm.
  cap=dict(pack=24.,faisceau=.55,camera=1.90,PCBA=7.90,coque=mk(coque(L+.2,H+.2,E+.2,1.05)*.00096),pince=1.50,maintien=.60,joints=.70,finition=.30,thermique=mk(sum(y for x,y in list(items.values())[-3:])))
  total=round(sum(cap.values()),2)
  out.append(dict(version=name,plaque=n,**cap,somme_plafonds=total,mesure=.1,reste_g=round(49.9-total,2),pack_limite_g=round(49.9-total+cap['pack'],2)))
export('allocations',out)
