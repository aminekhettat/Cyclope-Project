"""Tester D1 = RUN ou non GPIO12. L'ordre de confirmation suit le relâchement du drain."""
from pathlib import Path
import banc
go=[(5,6),(47,90)]
modes=dict(banc.modes)
for name in ('normal','perte_apres','parasite_arret','retour_vite','12_coince_haut','12_coince_bas'):
 modes[name]=(go+([(112,113)] if name=='parasite_arret' else []),modes[name][1])
modes.update({
 'cas12':(go+[(46,46.5)],banc.release),
 'sans_premier':([(47,90)],banc.release),
 'ordre_court':(banc.arm+[(47,49)],banc.release),
 '38_apres_reset':(go+[(102,170)],banc.release+[(102,170)]),
 'perte_12_puis_38':(go+[(140,170)],banc.release+[(130,170)]),
 'retour_12_38_bas':(go,banc.release+[(130,170)]),
 '38_et_12_au_repos':([(47,90)],[(45,100)]),
 'sans_premier_tardif':([(47,90)],[(48,100)]),
 'parasite_avant':(banc.arm+[(42,42.5)],banc.release),
 '38_long_sans_12':([(5,175)],[]),
 '38_indu':(banc.arm+[(54,88)],banc.release),
 '12_coupe_actif':(go,[(45,85),(86,100)])})
def cases():
 for i,(name,c) in enumerate(banc.product(modes,(0,1))):
  yield dict(i=i,mode=name,coin=c)
def build():
 src=Path('banc.py').read_text()
 src=src[src.index('def build():'):src.index('if __name__')]
 src=src.replace("f'Aone{i} un 0 arm", """f'Bd{i} data{i} 0 V=if(V(in{i})>.5,V(run{i}),1)',
    f'Aone{i} data{i} 0 arm""").replace('armH111','conditionH111')
 ns=dict(vars(banc),cases=cases,modes=modes)
 exec(src,ns)
 ns['build']()
if __name__=='__main__':build()
