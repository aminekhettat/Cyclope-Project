"""Rejeu en variations autour du point initial pour supprimer les CI des inductances couplées."""
from pathlib import Path
code_banc=Path('banc.py').read_text()
exec(code_banc[:code_banc.index('lines=')])
i0=I[start];f0=R@i0-np.r_[vc[start],0]
assert np.max(abs(A@i0-J[start,:2]))<1e-8
# Les deux ports se mesurent par rapport à la même référence de 3,3 V.
offset=f0+A.T@np.full(2,3.3)
code_banc=code_banc[code_banc.index('lines='):].replace('Boucle.cir','Variation.cir').replace("home/'Attendus'","home/'AttendusVariation'")
code_banc=code_banc.replace('pwl(J[:,0])','pwl(J[:,0]-J[start,0])').replace('pwl(J[:,1])','pwl(J[:,1]-J[start,1])')
code_banc=code_banc.replace(' IC={vc[start,j]}','').replace(' IC={I[start,j]}','')
code_banc=code_banc.replace('pwl(J[:,2:]@X[j])','pwl(J[:,2:]@X[j]+offset[j]+((ts-ts[start])*i0[j]/C[j] if j<8 else 0))')
code_banc=code_banc.replace('expect.append([q,signal,ts[start+q]*.001+550,y[start+q]])',"""off={'via':i0[8]-i0[2]-i0[3],'lien':i0[8],'c10':i0[2],'c11':i0[3]}[signal]
  expect.append([q,signal,ts[start+q]*.001+550,y[start+q]-off,off])""").replace('Temps_us Courant_A','Temps_us Delta_A Variation_A')
exec(code_banc)
