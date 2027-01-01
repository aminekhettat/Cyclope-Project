"""Réservations de continuité pour CC1, CC2, D− et B1 sur B.Cu."""
import sys
bus={'CC1':[(816,184),(816,192),(795,213),(795,226)],
     'USB_DP':[(755,226),(755,242),(761,248),(769,248),(775,242),(775,226)],
     'TS':[(841,63),(841,54),(855,40)],
     'CC2':[(716,178),(726,178),(726,195),(735,204),(735,226)],
     'USB_DM':[(765,226),(765,212),(771,206),(779,206),(785,212),(785,226)],
     'PWRON':[(718,24),(749,24),(831,24)]}
for n,pts in bus.items():
 if n not in sys.argv[1:]:continue
 for a,b in zip(pts,pts[1:]):
  print('T',n,1,*a,*b,1.3)
for line in sys.stdin:print(line,end='')
