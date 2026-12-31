from pathlib import Path
import uuid,re
def ident(i,x):return str(uuid.uuid5(uuid.NAMESPACE_URL,'Cyclope/40/'+str(i)+'/'+x))
def adapter(p):
 s=p.read_text()
 template=s.splitlines()[19]
 block='\n'.join(s.splitlines()[119:124])
 assert 'GEN3:R314' in template and 'GEN3:R314' in block
 ids=[]
 for i,n in enumerate(['PCLK','VSYNC','HREF']):
  part=block.replace('(label "B4REF"','(global_label "SRC_'+n+'"(shape bidirectional)').replace('"GND"','"'+n+'"')
  s=s.replace('(global_label "'+n+'"','(global_label "SRC_'+n+'"')
  part=re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+ident(i,m[1])+'"',part)
  part=re.sub(r'\((xy|at) ([\d.]+) ([\d.]+)',lambda m:'('+m[1]+' '+str(round(float(m[2])-240.03+80.01*i,3))+' '+str(round(float(m[3])+17.78,3)),part)
  def change(t):return t.replace('R314','R'+str(315+i)).replace('"10k"','"22"').replace('C25744','C25092').replace('0402WGF1002TCE','0402WGF220JTCE')
  ids.append(re.search(r'\(symbol\(lib_id .*?\(uuid "([^"]+)"',part)[1])
  lib=p.parent/'GEN3.kicad_sym'
  a=lib.read_text();line=next(x for x in a.splitlines() if x.startswith('(symbol "R314"'));lib.write_text(a.replace(line,line+'\n'+change(line)))
  s=s.replace(template,template+'\n'+change(template)).replace(block,block+'\n'+change(part))
 p.write_text(s)
 return ids
