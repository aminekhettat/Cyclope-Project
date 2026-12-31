"""Audit en lecture seule des témoins, depuis ce répertoire avec pcbnew 9."""
import csv, pcbnew as k
from pathlib import Path
from collections import Counter

def read(name):
    with open(name,encoding='utf-8-sig') as f:
        return list(csv.DictReader(f,delimiter=';'))

def write(name,header,rows):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,delimiter=';',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

e=read('../../Cyclope-P1F/Documents-R3/05-Composants.csv')
base={i['Repère']:(i['Code catalogue'],i['Candidat'],'P1E-'+i['Bloc']) for i in e if i['Code catalogue']}
assert Counter(x[0] for x in base.values())==Counter({i['Code']:int(i['Quantité']) for i in read('../01-faisabilite/base.csv')})
g=read('../../Cyclope-P1G/90-fronts/ensemble.csv')
assert (len(set(i['code'] for i in g)),sum(int(i['quantite']) for i in g))==(66,208)
def add(b,r,c,m,s):
    assert r not in b,r
    b[r]=(c,m,s)

common={}
a,b={},{}
for r,(c,m,s) in base.items():
    if s.endswith(('B1','B7')) or (s.endswith('B6') and r not in ('C21','C22')) or r in 'J3 SW1 D6 C12 R14 C17 C18 C19 J2 R32 R33'.split():
        add(common,r,c,m,s)
    elif s.endswith(('B2','B3')) or r in ('C14','C16','C29'):
        add(a,r,c,m,s)
for i in read('../07-conversion/conversion.csv'):
    if i['Option']=='1':
        add(common,i['Ref'],i['Code'],i['MPN'],'H07')
area={}
for folder,target in [('11-puissance',b),('12-verrou',common),('15-ldo',b)]:
    for i in read('../'+folder+'/nomenclature.csv'):
        add(target,i['Repère'],i['LCSC'],i['MPN'],'H'+folder[:2])
    for i in read('../'+folder+'/occupation.csv'):
        assert target[i['ref']][0]==i['code']
        area[i['ref']]=float(i['encombrement_mm2'])
for r in ['R24','R25','R161','R162']:
    add(common,r,*base['R12'][:2],'H16-OD')
for r in ['R163','R164','C161']:
    add(common,r,*base['C22' if r[0]=='C' else 'R14'][:2],'H16-MCLK')
add(common,'U161','C12519','74LVC1G125GW,125','H16-MCLK')
add(b,'U102','C2682616','MAX17048G+T10','H13-jauge')
add(b,'C102',*base['C22'][:2],'H13-jauge')
for j in range(3):
    add(a,'U'+str(141+j),'C2681320','TPS22917DBVR','H14-coupure')
    add(a,'R'+str(141+j),*base['R14'][:2],'H14-coupure')
    add(a,'C'+str(141+j),*base['C22'][:2],'H14-ADC')
    add(a,'R'+str(144+j),'C25756','0402WGF1502TCE','H14-ADC')
    add(a,'R'+str(147+j),*base['R14'][:2],'H14-ADC')
assert not (common.keys() & (a.keys()|b.keys()))
# Ac et B partagent la même alimentation caméra H15.
ac={r:i for r,i in a.items() if not i[2].startswith('H14') and r not in ('C14','C16','C29')}
ac.update({r:i for r,i in b.items() if i[2]=='H15'})
boards={'P1E':base,'A':common|a,'Ac':common|ac,'B':common|b}
assert set(base)<=set(common)|set(a)
codes={}
for bom in boards.values():
    for c,m,s in bom.values():
        assert codes.setdefault(c,m)==m,(c,m,codes[c])
write('codes','code MPN P1E A Ac B',[(c,m,*[sum(x[0]==c for x in bom.values()) for bom in boards.values()]) for c,m in sorted(codes.items())])
for name,bom in boards.items():
    print(name,len({i[0] for i in bom.values()}),len(bom),Counter(x[2] for x in bom.values()))

pcb=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
assert pcb.GetCopperLayerCount()==4
fp={i.GetReference():i for i in pcb.GetFootprints()}
assert set(fp)-set(base)=={'TP'+str(i) for i in range(1,22)}
def bounds(items):
    boxes=[i.GetBoundingBox() for i in items]
    return (min(z.GetLeft() for z in boxes)/1e6-70,max(z.GetRight() for z in boxes)/1e6-70,
            70-max(z.GetBottom() for z in boxes)/1e6,70-min(z.GetTop() for z in boxes)/1e6)
def surface(f):
    z=f.GetBoundingBox(False,False)
    return z.GetWidth()*z.GetHeight()/1e12
def lib(folder,part):
    f=k.FootprintLoad('/usr/share/kicad/footprints/'+folder+'.pretty',part)
    assert f
    return surface(f)
rfq={i['Objet']:[float(i[t]) for t in 'Xmin Xmax Ymin Ymax Zmin Zmax'.split()] for i in read('../01-faisabilite/Integration.csv')}
x,X,y,Y,z,Z=rfq['Carte']
assert [x,X,y,Y,z,Z]==[9,51,3.3,4.3,-12,7]
p,q,u,v=bounds(fp['U4'].Pads())
edge=.2
assert v-u+2*edge>Z-z
wall=rfq['Fond'][5]
tab=z-u+edge
assert abs(tab-1.15)<1e-6
sides=[('F.Cu',10),('B.Cu',62)]
def rnd(nums):
    return [round(a,4) for a in nums]
pads=[]
for r,f in sorted(fp.items()):
    for pad in f.Pads():
        l,h,lo,hi=bounds([pad])
        gap=min(l-x,X-h,lo-z,Z-hi)
        pads.append([r,pad.GetNumber(),f.GetLayerName(),*rnd([l,h,lo,hi,gap]),'écart' if gap<edge-1e-6 else 'ok'])
write('pastilles','ref pad face Xmin Xmax Zmin Zmax jeu_mm verdict',pads)
print('Bord à reprendre',Counter(i[0] for i in pads if i[-1]=='écart'))
print('Hauteur min, déplacement min/max, débord, jeu nominal et avec tolérance de découpe',rnd([v-u+2*edge,z+edge-u,Z-edge-v,tab,z-tab-wall,z-tab-wall-.2]))
assert len([i for i in pads if i[-1]=='écart'])==12
area.update({r:surface(f) for r,f in fp.items()})
area['U4']=(q-p)*(Z-u)
area['U161']=lib('Package_TO_SOT_SMD','SOT-353_SC-70-5')
area['U102']=lib('Package_DFN_QFN','TDFN-8-1EP_2x2mm_P0.5mm_EP0.8x1.2mm')
for j in range(3):
    area['U'+str(141+j)]=lib('Package_TO_SOT_SMD','SOT-23-6')
rows=[]
for name,bom in boards.items():
    for r,(c,m,s) in sorted(bom.items()):
        if r not in area:
            assert r[0] in 'RC'
            area[r]=area['R14' if r[0]=='R' else 'C22']
        rows.append([name,r,c,m,s,round(area[r],4),'identique' if r in base and c==base[r][0] else 'remplacé' if r in base else 'ajout'])
    total=sum(area[r] for r in bom)
    test=sum(area[r] for r in fp if r.startswith('TP'))
    print(name,'mm² composants, TP, total, reste 2 faces',rnd([total,test,total+test,2*42*19-total-test]))
write('nomenclature','variante repère code MPN origine mm2 vs_P1E',rows)
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 400"><rect width="100%" height="100%" fill="white"/>']
def label(a,b,msg,size=14):
    svg.append(f'<text font-family="sans-serif" font-size="{size}" x="{a}" y="{b}" fill="#142d47">{msg}</text>')
def rect(box,color,opacity=.6):
    l,h,lo,hi=box
    svg.append(f'<rect x="{ox+(l-x)*10:.2f}" y="{190-hi*10:.2f}" width="{10*(h-l):.2f}" height="{10*(hi-lo):.2f}" fill="{color}" fill-opacity="{opacity}" stroke="{color}" stroke-width="1"/>')
fab=[]
for face,ox in sides:
    ox=ox*10-45
    label(ox,25,face+'    •    projection X/Z depuis le même côté',17)
    rect([x,X,z,Z],'#203d58',.04)
    rect([19,37,-13.5,z],'#f09a23',.2)
    for r,f in sorted(fp.items()):
        if f.GetLayerName()!=face:continue
        if r in ('U4','J1','J2','J3','SW1','SW2','SW3','D9'):
            box=bounds(i for i in f.GraphicalItems() if i.GetLayer() in (k.F_Fab,k.B_Fab) and i.GetClass()=='PCB_SHAPE')
            rect(box,'#00877d',.13)
            fab.append([r,face,*rnd(box)])
            label(ox+(box[0]-x)*10,186-box[3]*10,r,12)
        for pad in f.Pads():
            box=bounds([pad])
            rect(box,'#c32433' if box[2]<z else '#875dae' if r.startswith('TP') else '#366891',.65)
    for r in (['U4 antenne','U4 blindage'] if face=='F.Cu' else ['J1','J2','SW1']):
        l,h,_,_,lo,hi=rfq[r]
        rect([l,h,lo,hi],'#ed8500',.035)
label(55,356,'Bleu • pastilles P1E     Rouge • hors rectangle     Violet • tests     Vert • dessins Fab principaux')
label(55,380,'Orange • volumes RFQ et extension P1E sous U4      |      Limite 42 × 19 mm      |      Projection nominale, sans routage')
Path('projection.svg').write_text('\n'.join(svg+['</svg>'])+'\n')
write('fab','repère face Xmin Xmax Zmin Zmax',fab)

from decimal import Decimal
if not Path('catalogue.csv').exists():raise SystemExit(0)
prices={i['code']:i for i in read('catalogue.csv')}
assert set(prices)==set(codes)
cost=[]
for name,bom in boards.items():
    for lot in ['TOTAL']+sorted(set(x[2] for x in bom.values())):
        parts=[prices[c] for c,m,s in bom.values() if s==lot or lot=='TOTAL']
        ok=[i for i in parts if i['verdict']=='catalogue' and i['min_USD'] and i['max_USD']]
        sums=[sum(Decimal(i[t]) for i in ok) for t in ['min_USD','max_USD']]
        cost.append([name,lot,len(set(i['code'] for i in parts)),len(parts),len(ok),*sums])
        if lot=='TOTAL':print(cost[-1])
write('couts','variante origine codes pièces chiffrées bas_USD haut_USD',cost)
for r in base:
    if r[0] in 'RC':
        assert str(fp[r].GetFPID().GetLibItemName()).split('_')[1] in ('0402','0603','0805','1206'),r
for folder in ('11-puissance','12-verrou','15-ldo'):
    for i in read('../'+folder+'/nomenclature.csv'):
        if i['Repère'][0] in 'RC':
            assert i['Empreinte'].split(':')[1].split('_')[1] in ('0402','0603','0805','1206'),i
assert all(i['verdict']=='catalogue' and i['min_USD'] and i['max_USD'] for i in prices.values())
assert len([r for r in boards['Ac'] if r in b and r.startswith('U')])==3
