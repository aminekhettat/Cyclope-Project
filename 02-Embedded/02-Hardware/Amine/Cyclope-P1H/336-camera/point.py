"""Bilan DC avec restitution explicite des défauts de tension."""
def point(m,a,b,pull,rr,ack,tx,detail=None):
 io=.0128;core=.080;av=.035;esp=.355 if tx else .095
 aux=sum(a.values())+sum(pull.values())
 distal=pull['R25'] if ack else 0
 local=sum(pull.values())-distal
 video=sum(b.values())
 def drop(net,ports):return m.drop(m.matrix(net,157,True),ports,m.k)
 power=3.3*(video+esp+core+.00001)/.84
 buck=power/3.3
 for _ in range(120):
  ib=buck+io+aux+av+.000121
  gc=dict(pack=ib,buck=buck-video+local,radio=esp+local,io=io+distal,coeur=core,analogique=av,R95=rr,**{u:a[u]+b.get(u,0) for u in m.logic})
  gc['U161']-=rr
  assert abs(sum(gc[u] for u in (*m.logic,'R95'))+local+distal-aux-video)<1e-12
  g=drop('GND',gc)
  assert abs(g['io']-g['coeur']-g['buck'])<1e-8
  sys=3.7-ib*(.14+.1+m.k*m.new['BAT156','pack']+.1)-g['pack']
  sy=drop('VSYS',dict(buck=buck,LDO=io+aux+av))
  vin=sys-sy['buck']-g['buck']
  if abs(power-buck*vin)<1e-11:break
  buck=power/vin
 else:raise ArithmeticError
 inlet=sys-sy['LDO']
 assert min(sys-3.2,sys+ib*.1-3,inlet-3.016)>0
 v=drop('DOVDD',dict(io=io,**a,**pull))
 trunk=2.716-(io+aux)*(m.new['AL1','io']*m.k+.175)
 wroom=3.094-drop('V33',dict(radio=esp,coeur=core,**b))['radio']-g['radio']
 assert wroom>3
 if detail is not None:
  # Hypothèses H232, masse commune IO et cœur dans la nappe.
  rail=drop("V33",dict(radio=esp,coeur=core,**b))
  r=m.kf*.020
  entrance=3.094-rail["coeur"]-.45-drop("VIN_D",dict(coeur=core))["coeur"]-g["ldo"]
  digital=min(1.47,entrance-.5)-drop("DVDD",dict(coeur=core))["coeur"]+g["ldo"]-g["coeur"]-r*(2*core+io+distal)
  analog=2.716-drop("AL2",dict(analogique=av))["analogique"]-.175*av-drop("AVDD",dict(analogique=av))["analogique"]-g["analogique"]-2*r*av
  module=trunk-v["io"]-g["io"]-r*(2*io+core+distal)
  detail.extend([wroom,entrance,module,analog,digital])
 return [ib,buck,sys+ib*.1,sys,vin,inlet,trunk-v['io']-g['io'],min(trunk-v[u]-g[u] for u in m.logic)]
