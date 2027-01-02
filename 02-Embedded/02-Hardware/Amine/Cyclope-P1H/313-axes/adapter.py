from pathlib import Path
src=Path('../305-passifs/optimiser.py').read_text().replace('H305','H313')
src=src.replace('steps={}', 'steps={};turns=[]')
src=src.replace('450001,50000','500001,50000').replace('time_limit=110','time_limit=130')
src=src.replace("project=r+.25;profile=max(project,.601)", "project=max(.551,r+.25);profile=max(project,.601)")
src=src.replace("locked=n=='BAT'", "locked=n in ('BAT','TS','DOVDD','IRQ')")
src=src.replace('  for vx,vy,target in [(dy,-dx,0),(-dy,dx,0),(dx,dy,-.94*length)]:\n   ge({a[0]:-vx,a[1]:-vy,d[0]:vx,d[1]:vy},target)',"""  allow=min(.11,.155*length) if not locked and length>.18 else 0
  z=var(0,allow,32)
  turns.append((z,n,t.m_Uuid.AsString(),length))
  for vx,vy in [(dy,-dx),(-dy,dx)]:
   ge({a[0]:-vx,a[1]:-vy,d[0]:vx,d[1]:vy,z:1},0)
  ge({a[0]:-dx,a[1]:-dy,d[0]:dx,d[1]:dy},-.25*length)""")
src=src.replace('sizes=Counter()',"""with open('Angles.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\\n');w.writerow('Net UUID Longueur_mm Lateral_mm'.split())
 for z,n,id,length in turns:
  if sol.x[z]>1.e-6:w.writerow([n,id,length,sol.x[z]])
sizes=Counter()""")
src=src.replace('sol=milp(cost,','sol=milp(cost,').replace('LinearConstraint(A,-np.inf,limit)','LinearConstraint(A*1000,-np.inf,limit*1000)')
Path('optimiser.py').write_text(src)
