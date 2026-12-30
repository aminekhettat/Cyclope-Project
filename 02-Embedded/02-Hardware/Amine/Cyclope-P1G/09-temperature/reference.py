"""Synthétiser la variante à référence shunt sur les mêmes bancs de simulation."""
from pathlib import Path
div='''R21 vcc ref25 2.2k
Bshunt25 ref25 0 I=max(0,(V(ref25)-vref)*10)
R13 ref25 froid {10k*(1-.01*top)}
R14 froid mil {10k*(1+.01*ecart)}
R15 mil chaud {10k*(1+.01*ecart)}
R16 chaud bas {5.1k*(1-.01*ref)}
R22 bas 0 {1k*(1-.01*ref)}
'''
for src,dst in [('fenetre','reference'),('autorisation','dynamique')]:
 s=Path(src+'.cir').read_text()
 fin='Bvalid' if src=='fenetre' else 'R17'
 s=s[:s.index('R13 ')]+div+s[s.index(fin):]
 if src=='fenetre':
  s=s.replace('0 95 1','0 191 1').replace('top=if(point>47,1,-1)','top=if(mod(floor(point/48),2),1,-1) vref=if(point>95,2.530,2.470)').replace('3.8 4.35 4.75 5.25','3.2 4.35 5.25')
  s=s.replace('.end\n','.meas tran shunt_min MIN I(Bshunt25)\n.end\n')
 else:
  s=s.replace('Vcc vcc 0','.param top=0 ecart=0 ref=0 vref=2.5\nVcc vcc 0')
 Path(dst+'.cir').write_text(s)
