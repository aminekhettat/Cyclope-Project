import csv
nets=[r for r in csv.DictReader(open('../16-dvp/pistes.csv'),delimiter=';') if r['net'] in {'VSYNC','HREF','PCLK',*['D'+str(i) for i in range(8)]}]
assert len(nets)==11
with open('lignesH65.cir','w') as f:
 print('''* 11 routes P1E, response to an isolated unit transition, lossless FPC
.step param corner list 0 1 2
.step param mode list 0 1 2
.step param rs list .1 22 47
.param ro=table(corner,0,35,1,65,2,20)
.param cap=table(corner,0,10p,1,25p,2,8p)
.param tf=table(corner,0,126p,1,468p,2,126p)
.param zc=table(corner,0,55,1,40,2,70)
.param edge=table(corner,0,1n,1,2n,2,.6n)
Vin src 0 PWL(0 0 1n 0 {1n+edge} 1)
.options plotwinsize=0
.tran 0 30n 0 15p''',file=f)
 for r in nets:
  n=r['net']
  print(f'''R{n} src t{n} {{if(mode==2,30+rs,ro+rs)}}
T{n} t{n} 0 {n} 0 Z0={{zc}} TD={{if(mode==2,0,tf)+{r["mm"]}*6p}}
C{n} {n} 0 {{if(mode==1,5p,cap)}}
.save V({n})''',file=f)
 print('.end',file=f)
