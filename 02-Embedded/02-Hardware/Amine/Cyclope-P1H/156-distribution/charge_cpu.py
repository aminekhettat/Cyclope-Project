"""Admission d'un calcul Cyclope sur un cœur avec suivi de la charge globale."""
import os,time,sys,signal,subprocess,csv,datetime
from pathlib import Path
log=Path(__file__).with_name('ChargeCPU.csv')
def sample():
 try:
  lines=Path('/proc/stat').read_text().splitlines()
  head,*fields=lines[0].split()
  values=list(map(int,fields[:8]))
  cpus=sum(s.startswith('cpu') and s[3].isdigit() for s in lines if len(s)>3)
  if head=='cpu' and cpus and len(values)==8:return sum(values),values[3],cpus
 except (OSError,ValueError,IndexError):pass
def usage(a,b):
 if not a or not b or a[2]!=b[2] or b[0]<=a[0]:return None
 p=100*(1-(b[1]-a[1])/(b[0]-a[0]))
 return p if 0<=p<=100 else None
def blender():
 for p in Path('/proc').glob('[0-9]*/comm'):
  try:
   if p.read_text().strip().lower().startswith('blender'):return True
  except FileNotFoundError:continue
  except OSError:return True
 return False
def note(label,s,dt,u,cost,decision):
 new=not log.exists()
 with log.open('a') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  if new:w.writerow('DateUTC Cas CPU_logiques Duree_s Global_pct Cout_max_pct Decision'.split())
  w.writerow([datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),label,s[2] if s else '',round(dt,3),round(u,3) if u is not None else '',round(cost,3),decision])
def run(label,args,**kw):
 while True:
  a=sample();start=time.monotonic();time.sleep(5);b=sample()
  u=usage(a,b);cost=100/b[2] if b else 100
  decision='attente CPU' if u is None or u+cost>=70 else ('attente Blender' if blender() else 'admis')
  note(label,b,time.monotonic()-start,u,cost,decision)
  if decision=='admis':break
 start=time.monotonic()
 cpu=min(os.sched_getaffinity(0))
 env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
 proc=subprocess.Popen(['nice','-n','15','taskset','-c',str(cpu),*args],env=env,start_new_session=True,**kw)
 stopped=False
 while True:
  try:proc.wait(timeout=1)
  except subprocess.TimeoutExpired:pass
  now=time.monotonic();a,b=b,sample();u=usage(a,b)
  done=proc.poll() is not None
  if done:decision='fin '+str(proc.returncode)
  elif not stopped and (u is None or u>=70 or blender()):
   os.killpg(proc.pid,signal.SIGSTOP);stopped=True;decision='suspension du calcul local'
  elif stopped:
   a=sample();start=time.monotonic();time.sleep(5);b=sample();now=time.monotonic();u=usage(a,b)
   if u is not None and u+cost<70 and not blender():
    os.killpg(proc.pid,signal.SIGCONT);stopped=False;decision='reprise'
   else:decision='attente'
  else:decision='suivi'
  note(label,b,now-start,u,cost,decision)
  if done:break
  start=now
 if proc.returncode:raise subprocess.CalledProcessError(proc.returncode,args)
if __name__=='__main__':run(sys.argv[1],sys.argv[2:])
