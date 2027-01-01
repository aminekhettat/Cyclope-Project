from chercher import *
rev,h=sys.argv[1:]
board=load(base if rev=='161' else Path('Detour'))
init()
try:row,=analyse(board,'CLR2_N',[('clr','U110.4','U601.13')],float(h))
finally:g.finalize()
with open('CLR-'+rev+'-'+h+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net Port Source Charge Maille_mm Noeuds R_mOhm F_mW In1_mW In2_mW B_mW Trous_mW I_via_A Residu_A Ilots'.split())
 w.writerow(row)
print(rev,h,row[6])
