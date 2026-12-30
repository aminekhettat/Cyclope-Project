from pathlib import Path
import csv
root=Path(__file__).resolve().parent
def lire(f):
    with (root/(f+'.csv')).open() as h:
        return list(csv.DictReader(h,delimiter=';'))
def mesures(f):
    return [{k:float(v) for k,v in x.items()} for x in lire('donnees/'+f)]
def ecrire(f,entete,lignes):
    with (root/(f+'.csv')).open('w') as h:
        w=csv.writer(h,delimiter=';')
        w.writerow(entete.split())
        w.writerows(lignes)
r=mesures('Reserve')
assert len(set((x['eoc'],x['charge']) for x in r))==16
lignes=[]
for x in sorted(r,key=lambda x:(x['eoc'],x['charge'])):
    u,i=x['minimum'],x['courant']
    lignes.append([x['eoc'],round(1000*x['charge']),round(u,5),round(i,4),round(1000*(u-2.6),2),round(1000*(1.61-i),1),'candidat' if u>=2.8 and i<=1.45 else 'écarter'])
ecrire('Enveloppe','Vide_V Charge_3V3_mA SYS_min_V Ligne_A Marge_2V6_mV Marge_1A61_mA Préselection',lignes)
print([l[:2] for l in lignes if l[-1]=='candidat'])
for f,k in [('Veille','residu'),('TI','bobine'),('Branchement','surtension'),('Retour','tr'),('Thermique','perte_lineaire_W'),('Sequence','plin')]:
    print(f,k,max(x[k] for x in mesures(f)))
for v in [3,3.2,3.4,3.7]:
    i=min((v-2.8)/.34,1.45)
    print(v,round(.85*i*(v-.61652*i)/3.4,4))
for t in [.01,.001]:
    print('Pont',t,[round(.5*(1+s*.01)*(1+511/91*(1+s*t)/(1-s*t)),4) for s in [-1,1]])
if (root/'Risques.csv').exists():
    a=[]
    for x in lire('Risques'):
        s,o,d,p,q=[int(x[k]) for k in ('S','O','D','Oc','Dc')]
        assert all(1<=n<=10 for n in (s,o,d,p,q))
        a.append([x['ID'],s*o*d,s*o,s*p*q,'sécurité' if s>=9 else ('action' if s*o*d>=100 else 'suivi')])
    assert len(set(y[0] for y in a))==len(a)==10
    ecrire('Priorites','ID NPR Criticité NPR_cible Décision',sorted(a,key=lambda y:-y[1]))
