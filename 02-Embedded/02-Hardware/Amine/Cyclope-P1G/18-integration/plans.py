src=src.replace('board=k.BOARD()','board=k.BOARD()\nboard.SetCopperLayerCount(4)')
i=src.index('linked=')
src=src[:i]+"""
for net in ['/GND','/AON']:
 for p in pads[net]:
  mask=masks(net)
  x,y,_=p
  potentials=sorted((math.hypot(u-x,v-y),u,v) for u in range(max(x-13,5),min(nx-5,x+14)) for v in range(max(y-13,5),min(ny-5,y+14)) if not mask[u,v,2])
  for dist,u,v in potentials:
   try: path=search(p,(u,v,0),mask)
   except ValueError:continue
   if len(path)>16:continue
   route(net,[(u,v,1)]+path)
   break
  else:raise ValueError(('via',net,p))
pairs=[q for q in pairs if q[1] not in ('/GND','/AON')]
"""+src[i:]
src=src.replace('for layer in (k.F_Cu,k.B_Cu):','for layer in (k.F_Cu,k.B_Cu,k.In1_Cu,k.In2_Cu):').replace('z.SetNet(nets["/GND"])','z.SetNet(nets["/AON" if layer==k.In2_Cu else "/GND"])')
