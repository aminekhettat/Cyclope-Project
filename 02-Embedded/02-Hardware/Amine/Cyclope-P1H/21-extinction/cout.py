import csv
from decimal import Decimal
def read(n):
    with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={r['code']:r for r in read('../19-monocarte/catalogue')+read('catalogue')}
def price(bom,column):
    return sum(Decimal(codes[code][column]) for code in bom.values())
variants={'H19':{},'PG':{'R11':'C25900'},'FB':{'R9':'C25908','R10':'C852624','R11':'C25900'},'FB1':{'R9':'C25908','R10':'C11702','R11':'C25900'},'PG10':{'R11':'C25900','R211':'C25744'},'PG1':{'R11':'C25900','R211':'C11702'}}
with open('cout.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow('variante essai R9 R10 R11 R211 C12 codes pièces bas_USD haut_USD'.split())
    for name in ['Ac','B']:
        stock={i['repère']:i['code'] for i in read('../19-monocarte/nomenclature') if i['variante']==name}
        for var,patch in variants.items():
            for cap in (['C52923','C326836','C1525'] if var=='FB' else ['C326836'] if var=='FB1' else ['C52923']):
                bom=stock|patch|{'C12':cap}
                assert all(codes[c]['verdict']=='catalogue' for c in bom.values())
                w.writerow([name,var,*[bom.get(r,'') for r in ('R9','R10','R11','R211','C12')],len(set(bom.values())),len(bom),price(bom,'min_USD'),price(bom,'max_USD')])
