from modele import *
def capacitance(mode,length=21,radius=.05,height=.1):
 pcb=np.array([.006*routes[n] for n in names])
 m=matrix(mode,length,radius,height,0)-np.diag(55*pcb)
 c=(length*6)**2*.001*np.linalg.inv(m)
 # Relation LC = TD² I pour une propagation TEM homogène.
 assert np.allclose(m@c,np.eye(11)*(length*6)**2*.001)
 assert (c.sum(axis=1)>0).all() and (c-np.diag(c.diagonal())).max()<1e-10
 return c+np.diag(7.5+pcb*1000/55)
if __name__=='__main__':
 lines=[]
 for line in Path('nappeH116.cir').read_text().splitlines():
  if not line.startswith('C'):
   lines.append(line.replace('H116 11','H116 TEM 11').replace('5p','2p') if line.startswith(('.tran','*')) else line)
   continue
  j,i=map(int,line.split()[0][1:].split('x'))
  c=capacitance(list(cases())[j][0])
  lines.append(f'C{j}x{i} v{j}x{i} 0 {sum(c[i]):.10f}p')
  for k in range(i):
   if -c[i,k]>1e-9:lines.append(f'Cm{j}x{i}x{k} v{j}x{i} v{j}x{k} {-c[i,k]:.10f}p')
 Path('coupleH116.cir').write_text('\n'.join(lines)+'\n')
