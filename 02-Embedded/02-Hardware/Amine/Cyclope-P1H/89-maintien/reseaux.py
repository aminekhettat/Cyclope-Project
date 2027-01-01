"""Trois réseaux 4 × 0402. Couplage hypothétique entre deux voies adjacentes."""
from pathlib import Path
src=Path('avchH89.cir').read_text().splitlines()
out=['* H89 fast corner. R tolerance and array coupling.']+[s for s in src if s.startswith(('Vu2 ','Vf2 '))]
groups=['VSYNC HREF D7 D6','PCLK D5 D4 D0','D3 D1 D2']
out+=['Vlo lo 0 0','Vhi hi 0 3.6']
for k,pattern in enumerate(('ufuf','fufu','ulul','lulu','fhfh','hfhf')):
 for g in groups:
  prev=None
  for i,s in enumerate(g.split()):
   dr=pattern[i]
   tag=('u' if dr in 'ul' else 'f')+'21'+s
   st=next(j for j,x in enumerate(src) if x.startswith('R'+tag+' '))
   n='x'+str(k)+s
   for x in src[st:st+7]:
    x=x.replace(tag,n)
    if dr in 'lh':x=x.replace('su2 ','lo ').replace('sf2 ','hi ')
    if x.startswith('Rt'):x=x.replace('22.01','{rs}')
    out.append(x)
   if prev:out.append(f'Cm{n} t{prev} t{n} {{cm}}')
   prev=n
out+=['.step param test 0 3 1','.param rs=if(test<2,20.9,23.1) cm=table(test,0,.1p,1,.5p,2,.1p,3,.5p)','.options plotwinsize=0','.tran 0 10n 0 5p','.end']
Path('reseauxH89.cir').write_text('\n'.join(out)+'\n')
