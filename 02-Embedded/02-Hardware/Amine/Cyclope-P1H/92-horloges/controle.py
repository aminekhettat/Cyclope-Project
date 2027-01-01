"""PLL OV3660 selon la figure 2-7, root divider à 1, SELD5 à 1."""
from pathlib import Path
import csv
rows=[]
for nom,consigne,source,n,mult,pdiv in [
 ('XGA témoin',20,160,8,30,10),
 ('XGA pilote inchangé',24,160,6,30,10),
 ('XCLK corrigé seul',24,240,10,30,10),
 ('XGA mêmes cadences',24,240,10,25,10),
 ('XGA PCLK 12',24,240,10,24,8),
 ('XGA branche 16',16,160,10,24,8)]:
 x=source/n
 ref=x/3
 pll=ref*mult
 pclk=pll/2/pdiv
 checks=abs(x-consigne)<.001 and 6<=x<=27 and 4<=ref<=13.5 and 150<pll<500 and pll<=216 and pclk<=40
 rows.append([nom,consigne,source,n,round(x,6),mult,pdiv,round(ref,6),round(pll,6),round(pll/4,6),round(pclk,6),round(x*27/3/2,6),int(checks)])
with open('profils.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('profil consigne_MHz source_MHz div XCLK_MHz mult pdiv Xref_MHz PLL_MHz SYS_MHz PCLK_MHz auto_reset_CF1_MHz tri'.split())
 w.writerows(rows)
assert [x[-1] for x in rows]==[1,0,0,1,1,0]
log=Path('clkH92.log').read_text().lower()
assert 'total elapsed time:' in log and not any(x in log for x in ('warning:', 'failed', 'error:'))
with open('fronts.csv') as f:
 g=list(csv.DictReader(f,delimiter=';'))
 assert len(g)==len({(r['profil'],r['charge_pF'],r['R_ohm']) for r in g})==45
 for r in g:
  x={'ref':20,'exact':24,'frac':24,'ent':160/6,'lent':16}[r['profil']]
  assert abs(float(r['freq_MHz'])-x)<.002
  if r['R_ohm']=='22':
   assert r['multiple']=='0' and max(float(r[k]) for k in ('tr_ns','tf_ns'))<5
   assert abs(float(r['pp_ns'])-(6.25 if r['profil']=='frac' else 0))<.01
assert '2964 défauts' in Path('essais.txt').read_text()
print('45 formes de signal, six profils et 12 essais de configuration vérifiés.')
