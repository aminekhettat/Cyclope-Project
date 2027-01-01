from pathlib import Path
src=Path('../103-extremes-video/chargeH103.cir')
lines=[]
for line in src.read_text().splitlines():
 if line.startswith('V'):
  line=line.split(' ',3)[0:3]
  pulse='2.43 .27 2n 4n 4n 12.666667n 41.666667n' if line[0].startswith('Vpclk') else '.27 2.43 5n 4n 4n 37.666667n 83.333333n'
  line=' '.join(line)+' PULSE('+pulse+')'
 lines.append(line.replace('H103','H114'))
assert sum('PULSE' in line for line in lines)==110
Path('synchroH114.cir').write_text('\n'.join(lines)+'\n')
s=Path('synchroH114.cir').read_text().replace('24 MHz','10 MHz').replace('2.43','2.66').replace('.27 ','.14 ')
s=s.replace('5n 4n 4n 37.666667n 83.333333n','2n 1n 1n 99n 200n').replace('2n 4n 4n 12.666667n 41.666667n','2n 1n 1n 49n 100n')
assert all(a==b for a,b in zip(lines,s.splitlines()) if a.startswith('T'))
Path('rebondH114.cir').write_text(s)
