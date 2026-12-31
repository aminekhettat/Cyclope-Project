"""Extraire les courbes numériques constructeur puis construire le banc."""
from pathlib import Path
import sys,subprocess,re,hashlib
pdf=Path(sys.argv[1])
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='b94ca9b4d3bcf9f96d5518312b33916d25f6c201d8a52cf62dbf7224358797db'
txt=subprocess.check_output(['pdftotext','-layout',str(pdf),'-']).decode()
a={}
for l in txt.splitlines():
 v=l.split()
 if len(v)==8 and re.fullmatch('-?[0-9]+',v[0]):
  t=int(v[0])
  if -5<=t<=55:
   a[t]=[round(1000*float(x)) for x in v[1:4]]
assert len(a)==61 and a[0]==[31673,32371,33081] and a[45]==[4278,4358,4438]
for t in range(-5,55):
 assert all(x>y for x,y in zip(a[t],a[t+1]))
def curve(k):
 return ','.join(f'{t},{a[t][k]}' for t in range(-5,56))
Path('mf55H35.cir').write_text(f"""* MF55 103F3950, 3-wire battery. DC only, no thermal lag.
.step param corner 0 7 1
.step param pathcase 0 3 1
.step param age 0 2 1
.param pol=if(corner<4,-1,1)
.param hi=if(mod(corner,4)<2,-1,1)
.param lot=mod(corner,2)
.param offset=table(pathcase,0,0,1,.32,2,-1.2,3,.8)*.035
.param bias=4.4
.param top=10000*(1+.01*hi)
.param tcold=.733+.005*pol
.param thot=.344-.005*pol
Vbias bias 0 {{bias}}
Vx x 0 0
Vg batneg 0 {{offset}}
R1 bias ts {{top}}
Blow lo 0 V=table(V(x),{curve(0)})
Bhigh high 0 V=table(V(x),{curve(2)})
Bntc ntc 0 V=if(lot,V(high),V(lo))*(1+.03*(age-1))
Rts ts batneg R=V(ntc)+.035
.dc Vx -5 55 .1
.meas dc cold when V(ts)={{tcold*bias}} fall=1
.meas dc hot when V(ts)={{thot*bias}} fall=1
.meas dc warm when V(ts)={{.448*bias}} fall=1
.meas dc check find V(ts) at=25
.end
""")
