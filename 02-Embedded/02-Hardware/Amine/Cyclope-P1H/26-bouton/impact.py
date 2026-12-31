import csv
def lire(nom):
 with open(nom,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={x['code']:x for src in ('../19-monocarte/catalogue.csv','catalogue.csv') for x in lire(src)}
ref=lire('../19-monocarte/nomenclature.csv')
q=next(t for t in lire('occupation.csv') if t['ref']=='U84')
with open('impact.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('base variante références poses somme_mm2 delta_mm2 delta_USD_bas delta_USD_haut'.split())
 for arch in ['Ac','B']:
  base=[x for x in ref if x['variante']==arch]
  old=[x for x in base if x['repère'] in ('U84','C82','C83')]
  assert len(old)==3
  nxt=[x for x in base if x not in old]+[dict(code='C3688042',mm2=q['encombrement_mm2'])]
  def area(r):return sum(float(x['mm2']) for x in r)
  for n,a in [('TPS3424',base),('MAX16150A',nxt)]:
   w.writerow([arch,n,len(set(x['code'] for x in a)),len(a),round(area(a),4),round(area(a)-area(base),4),*[round(codes[q['code']][k] and (float(codes[q['code']][k])-sum(float(codes[x['code']][k]) for x in old))*(a is nxt),4) for k in ('min_USD','max_USD')]])
