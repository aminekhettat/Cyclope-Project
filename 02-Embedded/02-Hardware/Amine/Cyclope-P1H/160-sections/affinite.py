"""Maintenir les seuls fils LTspice de cette campagne sur un cœur."""
import os,time,csv,sys
from pathlib import Path
folder=Path(sys.argv[1]).resolve()
assert folder.name.startswith('bs-session-') and folder.parent==Path('/tmp')
cpu=min(os.sched_getaffinity(0))
with Path('Affinite.csv').open('a') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 if not f.tell():w.writerow(['UTC','PID','Fils','CPU','Corrections'])
 count=0;last=0
 while folder.is_dir():
  for p in Path('/proc').glob('[0-9]*/comm'):
   try:
    if p.read_text().strip()!='LTspice.exe' or (p.parent/'cwd').resolve()!=folder:continue
    tasks=list((p.parent/'task').iterdir())
    for task in tasks:
     tid=int(task.name)
     if os.sched_getaffinity(tid)!={cpu} and (p.parent/'cwd').resolve()==folder:
      os.sched_setaffinity(tid,{cpu});count+=1
    if time.monotonic()-last>5:
     w.writerow([time.strftime('%FT%TZ',time.gmtime()),p.parent.name,len(tasks),cpu,count]);f.flush()
     last=time.monotonic()
   except (FileNotFoundError,PermissionError,ProcessLookupError):pass
  time.sleep(.25)
