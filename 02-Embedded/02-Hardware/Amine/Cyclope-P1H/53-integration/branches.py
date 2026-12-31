from pathlib import Path
import csv,subprocess,re
def git(*args):
 return subprocess.check_output(['git',*args],text=True).strip()
def rows(p):
 with open(p) as f:return list(csv.reader(f,delimiter=';'))[1:]
def write(name,data):
 with open(name,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(data)
p='CYCLOPE_GEN3_'
paths={'3D':'04-3D_Design','HW':'02-Embedded/02-Hardware','ESP32CAMSW':'02-Embedded/01-Software/ESP32Cam_Cyclope_III','AndroidVision':'05-MobilApp/Android/VisionLab','AndroidNavigation':'05-MobilApp/Android/NavigationLab'}
revisions=[['Branche','Révision locale de origin','Répertoire vérifié','Fichiers suivis']]
readme=git('show','origin/'+p+'3D:README.md')
for b,path in paths.items():
 name=p+b
 assert name in readme
 sha=git('rev-parse','origin/'+name)
 assert git('cat-file','-t',sha+':'+path)=='tree'
 count=len(git('ls-tree','-r','--full-tree','--name-only',sha,'--',':(top)'+path).splitlines())
 assert count>0
 revisions.append([name,sha,path,count])
write('revisions.csv',revisions)
req=rows('../49-specification/fonctions.csv')
owners=rows('responsabilites.csv')
pages=rows('feuilles.csv')
assert [r[0] for r in owners]==[r[0] for r in req]==['F'+str(i) for i in range(1,19)]
assert len({r[1] for r in pages})==len(pages)
assert [r[0] for r in pages]==[f'{i:02}' for i in range(1,len(pages)+1)]
assert set(' '.join(r[2] for r in pages).split())<={r[0] for r in req}
out=[['Fonction','Service','Essai','Branche pilote','Contributions','Pages HW','Livrable','État']]
for (f,b,c,result),r in zip(owners,req):
 assert b in paths and set(c.split())<=paths.keys() and b not in c.split()
 sheets=[i[0] for i in pages if f in i[2].split()]
 if b=='HW' or 'HW' in c.split():assert sheets,f
 out.append([f,r[1],r[4],p+b,' '.join(p+i for i in c.split()),' '.join(sheets),result,'Affectation proposée'])
write('branches.csv',out)
print(len(req),'fonctions',len(paths),'branches',len(pages),'pages prévues')
