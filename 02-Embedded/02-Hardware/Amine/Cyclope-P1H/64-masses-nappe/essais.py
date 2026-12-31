from capture import *
def sample(n,case):
 t=n*5e-9
 i,a,d=(.0128,.035,.080) if 200<=n<1400 and case!='sans_charge' else (.001,)*3
 if case=="fragment" and n%100==50:d=.001
 p=[t,2.8,2.8,1.50,2.8,2.8,1.5,0,0,i,a,d]
 if n==500:
  if case=='DGND':p[7]=.08
  if case=='AGND':p[8]=.21
  if case=='IO':p[4]=3.01
  if case=='bord':p[3]=p[6]=1.60
  if case=='incertitude':p[6]=1.426
  if case=='nan':p[4]=math.nan
  if case=='temps':p[0]=0
  if case=='trou':p[0]+=2e-9
 return dict(zip(cols,p))
def run():
 for case,want in [('nominal','OK'),('DGND','D distant'),('AGND','A distant'),('IO','IO distant'),('bord','D local'),('incertitude','D distant'),('nan','rejet'),('temps','rejet'),('trou','rejet'),('sans_charge','rejet'),('fragment','rejet')]:
  try:
   m=check((sample(i,case) for i in range(2401)),.001)
   got=' '.join(k+(' distant' if x['invisibles'] else ' local') for k,x in m.items() if x['defauts']) or 'OK'
  except ValueError:got='rejet'
  assert got==want,(case,got,want)
  yield [case,want,got]
if __name__=='__main__':
 with open('essais.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(['Simulation synthétique','Attendu','Résultat'])
  w.writerows(run())
