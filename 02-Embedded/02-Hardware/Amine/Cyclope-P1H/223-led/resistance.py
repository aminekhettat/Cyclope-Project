from carte import *
rev,n,h=sys.argv[1:]
b=load(source if rev=='164' else e.dest)
init()
try:row,=analyse(b,n,cases[n],float(h))
finally:g.finalize()
assert float(row[13])<1e-7
with open(f'{rev}-{n}-{h}.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(Path('../167-bilan/DVDD.csv').read_text().splitlines()[0].split(';'));w.writerow(row)
print(rev,n,h,row[6])
