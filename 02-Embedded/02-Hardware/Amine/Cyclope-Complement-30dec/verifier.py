import csv,math,pathlib
def charge(n):
 return list(csv.DictReader(open(n+'.csv'),delimiter=';'))
attendus=dict(F1Sonde=21,F2Defaut=8,F3Insertion=9,F4Marges=9,F4Reserve=16,F5Retour=12,F5Veille=8,F6Niveaux=4,F6Sequence=3,F7USB=12,F7Direct=6)
for n,count in attendus.items():
 rows=charge(n)
 assert len(rows)==count,n
 assert all(math.isfinite(float(x)) for r in rows for x in r.values())
 for r in rows:
  if n=='F3Insertion':assert math.isclose(float(r['appel']),4.2*float(r['capacite'])/float(r['duree']),rel_tol=.001)
  if n=='F1Sonde':assert math.isclose(float(r['tension']),float(r['sonde'])*float(r['biais']),rel_tol=.001)
  if n=='F5Veille':
   res=float(r['decharge'])
   fin=4*float(r['fuite'])*res
   assert abs(float(r['veille'])-fin-(3.3-fin)*math.exp(-25/(33e-6*res)))<.001
  if n.startswith('F7'):assert abs(float(r['minimum'])+.34*float(r['pack'])-float(r['eoc']))<.001
 print(n,count)
print('Cas complets',sum(attendus.values()))
