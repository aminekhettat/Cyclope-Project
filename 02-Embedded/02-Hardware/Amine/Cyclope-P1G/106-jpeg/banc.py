"""Injecter les tailles relevées sur les JPEG de test dans le modèle de coque lisse."""
import csv
from pathlib import Path
rows=list(csv.DictReader(open('comparaison.csv'),delimiter=';'))
assert len(rows)==27 and all(int(r['interieur'])==0 for r in rows)
def table(k):return 'table(image,'+','.join(f'{i},{r[k]}' for i,r in enumerate(rows))+')'
s=Path('../104-ailettes/nervures104.cir').read_text()
s='''P1G106 JPEG output sizes, 5 fps request, worst front exposure
.step param image list '''+' '.join(map(str,range(len(rows))))+'''
.step param choix list 0 1 2
.step param debit list 2Meg 10Meg
.step param amb list 30 35
.param h=8 support=20 version=0 gap=0 mode=1 waitamp=.020
.param taille=if(choix==0,'''+table('temoin')+','+table('sortie')+''')
.param capture=table(choix,0,.120,1,.040,2,.015)
.param tx=(taille+384)*8/debit
'''+s[s.index('.param addition'):]
s=s.replace('.meas tran tmax','.meas tran serie PARAM busy\n.meas tran radio PARAM tx\n.meas tran tmax')
Path('flux106.cir').write_text(s)
