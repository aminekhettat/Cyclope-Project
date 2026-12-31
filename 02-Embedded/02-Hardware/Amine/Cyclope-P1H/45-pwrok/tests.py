from capture import verifier
def cas():
 return [dict(t=i*1e-8,VBUS=u,SYS=4.4,PWROK=0,EN=0,V33=0,CHIP_PU=0,IO=0,A=0,D=0) for i,u in enumerate([0,5,0,5,5])]
assert not verifier(cas())['alertes']
for nom in ('EN','V33','CHIP_PU','IO','A','D'):
 for i in range(5):
  c=cas()
  c[i][nom]=1.14
  assert nom in verifier(c)['alertes']
  if nom=='EN':assert len(verifier(c)['alertes'])==3
for k,v in [('t',0),('EN',float('nan')),('D',float('inf'))]:
 c=cas()
 c[1][k]=v
 try:verifier(c)
 except ValueError:pass
 else:raise AssertionError
assert verifier(cas()[:3])['alertes']
assert verifier(cas(),5e-9)['alertes']
print('36 tests synthétiques réussis')
