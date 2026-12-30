from pathlib import Path
import re
s=Path('modeles/Marges.cir').read_text()
s=s.replace('3 3.2 3.7','3 3.2').replace('1 2 3\n','1 3\n')
s=s.replace('Rligne fil bout {rl}\nLligne bout vin {ll}', '''Rligne fil bout {rl/2}
Lligne bout vin {ll/2}
Rret g mid {rl/2}
Lret mid 0 {ll/2}''')
a,b=s.split('Darr ')
b,c=b.split('Cbat ')
c,d=c.split('Vref ')
d,e=d.split('.tran ')
def local(x):
 x=re.sub(r'V\((\w+)\)',r'V(\1,g)',x)
 return '\n'.join(l.replace(' 0 ',' g ',1) if l.startswith(tuple('RVCBIDX')) else l for l in x.split('\n'))
s=a+local('Darr '+b)+'Cbat '+c+local('Vref '+d)+'.tran '+local(e)
s=s.replace('.save V(vin,g) V(out,g) V(bat,g) V(sys,g)', '.save V(vin) V(out) V(bat) V(sys)').replace('V(sys,g)','V(sys)').replace('V(faute,g)','V(faute)').replace('.save V(core,g) V(ana,g)', '.save V(core) V(ana)')
s=s.replace('.end\n','''* Bus SDA, 2 sens, une transaction pendant la pointe
.include BSS138.lib
Vtemp tempin 0 25
Vlo lo 0 1.8
Rlo lo a 2.2k
Rhi rail b 2.2k
Ca a 0 30p
Cb b g 200p
Xq b lo a tempin BSS138
Va cmd1 0 PULSE(0 3.3 6.91m 10n 10n 10u 1m)
Vb cmd2 0 PULSE(0 3.3 6.93m 10n 10n 10u 1m)
Sa a 0 cmd1 0 contact
Sb b g cmd2 0 contact
.model contact SW(Ron=25 Roff=1G Vt=1.65 Vh=.1)
.save V(g) V(a) V(b)
.meas tran gmax MAX V(g) FROM 6.8m TO 7.1m
.meas tran gmin MIN V(g) FROM 6.8m TO 7.1m
.meas tran bas_esp MIN V(b,g) FROM 6.915m TO 6.919m
.meas tran bas_axp MAX V(a) FROM 6.935m TO 6.939m
.meas tran tr TRIG V(b,g) VAL=.99 TD=6.919m RISE=1 TARG V(b,g) VAL=2.31 TD=6.919m RISE=1
.end
''')
Path('modeles/Couplage.cir').write_text(s)
