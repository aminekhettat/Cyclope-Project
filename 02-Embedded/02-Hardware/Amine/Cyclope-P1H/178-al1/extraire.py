from essai178 import *
h=sys.argv[1]
b=load(dest)
init()
try:rows=list(analyse(b,'AL1',cases['AL1'],float(h)))
finally:g.finalize()
assert len(rows)==1 and float(rows[0][13])<1e-7
print(rows[0])
with open(f'AL1-{h}.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow((Path('../161-bord/AL1-0.02.csv').read_text().splitlines()[0]).split(';'));w.writerows(rows)
