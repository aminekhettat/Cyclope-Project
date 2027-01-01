from carte import *
h=sys.argv[1]
b=load(dest)
init()
try:rows=list(analyse(b,'DVDD',cases['DVDD'],float(h)))
finally:g.finalize()
assert len(rows)==1 and float(rows[0][13])<1e-7
print(rows[0])
with open(f'DVDD-{h}.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow((Path('../167-bilan/DVDD.csv').read_text().splitlines()[0]).split(';'));w.writerows(rows)
