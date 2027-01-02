"""Banc H333. La séquence est imposée, les seuils ne régulent aucune source."""
from admittance import matrix,circuit,Path,csv
import hashlib
board=Path('../333-angle/Correction/Cyclope.kicad_pcb')
assert hashlib.sha256(board.read_bytes()).hexdigest()=='670fa682713199bfbe135e81fd806331648118345fcc93c8c890535fec83eff4'
with open('../338-ensemble/BOM.csv') as f:parts={r['Repere']:r for r in csv.DictReader(f,delimiter=';')}
assert all(parts[n]['Valeur']=='10k' for n in ('R35','R36','R26','R37'))
assert parts['U153']['Fabricant_MPN']=='TLV75515PDBVR'
logic=['U95','U96','U97','U109','U161']
def r(n,p):return matrix(n)[p][p]*1.1965
for name,reg,panne,delay,qod,extra in [('Centre',2.8,0,2,150,0),('Bas',2.716,0,2,300,1),('Ouvert',2.8,1,2,150,0),('Reset',2.8,0,0,150,1)]:
 sub={'Ral1':f'supply al1 {r("AL1","io")}','Ral2':f'supply al2 {r("AL2","analogique")}',
 'Rvin':f'ca local {r("VIN_D","coeur")}','Cio':'io 0 1.6u Rser=20m','Cav':'av 0 1.1u Rser=20m',
 'C156':'ldo gl 1.1u Rser=20m','V33':'src gb PWL(0 0 .4m 3.094)',
 'Ven':'en gb PWL(0 0 13m 0 13.001m 3.094 16m 3.094 16.001m 0)',
 'X4':'en gl local ldo nc TLV75515P_TRANS','C155':'local gl 1u Rser=30m',
 'R26':'adc_a gr 10k','R37':'adc_io gr 10k','.tran':'0 25m 0 2u'}
 for key,node,start,t in [('Vi','gatei',3,16+2*delay),('Va','gatea',9,16+delay)]:
  sub[key]=f'{node} 0 PWL(0 0 {start}m 0 {start+2}m 1 {t}m 1 {t+.001}m 0)'
 lines=[f'H333 {name}',f'.param reg={reg} panne={panne} flex=.047074']
 for line in Path('../157-camera/elargi.cir').read_text().splitlines()[1:]:
  if line.startswith(('.param','.meas','.save','.end','*','Rio ','Rav ','Rret ','R33 ','Rd ','Baux ','Bja ','Rsonde ')):continue
  t=line.split()[0]
  if t in sub:line=t+' '+sub.pop(t)
  if t in ('Bqi','Bqa'):line=line.replace('/150',f'/{qod}')
  lines.append(line)
 assert not sub
 lines+=circuit('GND','0',dict(pack='gp',buck='gb',radio='gr',analogique='ga',io='gi',ldo='gl',**{u:'g'+u for u in logic}),333)
 lines+=circuit('DOVDD','io',dict(io='jo',**{u:'o'+u for u in logic}),333)
 lines+=circuit('V33','src',dict(radio='esp',coeur='an',**{u:'p'+u for u in logic[:3]}),333)
 lines.extend([f'Rav av ja {{{r("AVDD","analogique")}+flex}}',f'Rd ldo jd {{{r("DVDD","coeur")}+flex/2}}',
  'Rio jo ji {flex/2}','Rret ret gi {flex/2}','Rsonde ja ga 10Meg',
  'Bja ja ga I=(20u+.02798*V(test))*limit(V(ja,ga)/2.5,0,1)',
  'Besp esp gr I=.095*limit(V(esp,gr)/3,0,1)',
  'Bpack gp 0 I=.12+.15*V(test)','Breg 0 gb I=.115+.1*V(test)'])
 for u in logic:
  lines.append(f'B{u} o{u} g{u} I={.3 if u in logic[:3] else .05}*(.0025+.0155*V(test))*limit(V(o{u},g{u})/2.5,0,1)')
  if u in logic[:3]:lines.append(f'Bp{u} p{u} g{u} I=.006666667*V(test)')
 for n,v,th,t in [('io','ji,ret',2.705,16+2*delay),('av','ja,ga',2.605,16+delay),('dv','jd,ret',1.43,16)]:
  if extra:lines.append(f'Cmod{n} {v.replace(","," ")} 1u Rser=40m')
  if n!='io' or not panne:
   lines += [f'.meas tran {n}_up WHEN V({v})={th} RISE=1',f'.meas tran {n}_down WHEN V({v})=.095 FALL=1 TD=15.9m']
  lines += [f'.meas tran {n}_min MIN V({v}) FROM 14.01m TO 15m',f'.meas tran {n}_reste MAX V({v}) FROM {t+2}m TO 25m']
 for n,v,t in [('amont','adc_io,gr',2),('charge','adc_io,gr',14.5),('aux','adc_a,gr',14.5),('local','local,gl',14.5),('radio','esp,gr',14.5)]:
  lines.append(f'.meas tran {n} FIND V({v}) AT={t}m')
 lines+=['.save V(ji) V(ja) V(jd) V(ret) V(ga) V(gr) V(esp) V(gl) V(local) V(adc_io) V(adc_a)','.end']
 assert not any('{k*' in s for s in lines)
 Path(name+'.cir').write_text('\n'.join(lines)+'\n')
