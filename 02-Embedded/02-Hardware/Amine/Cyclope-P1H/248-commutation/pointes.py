from pathlib import Path
src=Path('demarrage.py').read_text()
exec(src[:src.index('rows=[]')])
rows=[]
for name,op in [('V(vin)',np.argmax),('V(vin)',np.argmin),('I(L1)',np.argmax),('V(out)',np.argmax)]:
 i=op(a['v'][t<500,indices[name]])
 print(name,op.__name__,i,t[i],a['v'][i,indices[name]],flush=True)
 for j in range(max(0,i-3),i+4):
  rows.append([name,op.__name__,j,t[j],t[j]-t[j-1] if j else 0,*[a['v'][j,indices[k]] for k in ('V(vin)','I(Vsys)','I(L1)','V(out)','V(radio)','V(pg)')]])
with open(src.stem+'-pointes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Signal Extremum Indice t_us Pas_us Vin_V Isys_A IL1_A Out_V Radio_V PG_V'.split());w.writerows(rows)
