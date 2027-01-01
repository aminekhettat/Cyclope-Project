"""Un seul processus bloquant par cas, lié à un seul CPU, sans remplacement de journal."""
from pathlib import Path
import os,subprocess,re,hashlib
from scenarios import table
from depouiller import read
read('conversion.log' if Path('conversion.log').exists() else 'Conversion.txt')
dst=Path(os.environ['BS_SESSION_TMP'])
cpu=str(min(os.sched_getaffinity(0)))
for name in ['camera','transition','retrait','transfert']:
 source=Path(name+'.cir').read_text()
 measures=re.findall(r'^\.meas tran (\w+)',source,re.M)
 lines=[]
 for opt in (0,1):
  for low in (0,1):
   stem=f'{name}{opt}{low}'
   circuit=source.replace('\n',f'\n.param option={opt} pire={low}\n',1)
   sha=hashlib.sha256(circuit.encode()).hexdigest()
   record=Path(stem+'.txt')
   if not record.exists():
    (dst/(stem+'.cir')).write_text(circuit)
    print('Début',stem,flush=True)
    subprocess.run(['nice','-n','15','taskset','-c',cpu,'ltspice','-b',stem+'.cir'],cwd=dst,check=True)
    log=(dst/(stem+'.log')).read_text().replace('\r','')
    assert 'Total elapsed time:' in log and 'FAIL' not in log.upper()
    log=re.sub(r'Z:.*\\'+stem,stem,log)
    with record.open('x') as out:
     out.write(sha+'\n'+'\n'.join(l.rstrip() for l in log.splitlines())+'\n')
   log=record.read_text()
   assert log.startswith(sha) and 'Total elapsed time:' in log
   values=[float(re.search('^'+k+r':.*?=\s*([-+.eE0-9]+)',log,re.M|re.I)[1]) for k in measures]
   lines.append([opt,low,*values])
   print('Vérifié',stem,flush=True)
 table(name.capitalize(),'Option Pire '+' '.join(measures),lines)
