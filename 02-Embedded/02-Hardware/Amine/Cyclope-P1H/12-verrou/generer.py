from pathlib import Path
src=Path('../08-verrou/ensembleH08.cir').read_text()
s=src[:src.index('Rgood')].replace('* H08','* H12').replace('.18,1,.30,2,.42','.14,1,.30,2,.56').replace('.35,1,.65,2,1.2','.47,1,.65,2,1.0')
s=s.replace('.param rp=47000 leakage=1u capacity=1u','.step param bias list 0 1\n.param drive=if(bias,.8,1) ilo=if(bias,3u,0)\n.param rp=47000 capacity=1u')
s+='''* Push-pull reset max and min levels are sensitivity conditions
Bsafe safe 0 V=if(V(bad)>.5,bias*.30,drive*supply)
Rqual safe rel 47k
Crel rel 0 {capacity*eff}
Rstop rel raw 1k
Skey raw 0 key 0 switch
.model switch SW(Ron=2 Roff=1e12 Vt=.5)
Rpb sys pb 1Meg
Rextra sys pb {rp}
Cpb pb 0 220p
* Two Schmitt 3-state buffers. Thresholds illustrative, no timing guarantee.
Bbutton b1 0 V=if(V(raw)>.60*supply,supply,0)
S1 b1 pb set 0 buffer
.model buffer SW(Ron=75 Roff=1e12 Vt=.5)
Boff pb 0 I=ilo*(1-V(set))
Vone one 0 1
Bclock clk 0 V=if(V(rel)>supply*trh,1,0)
Aarm one 0 clk 0 bad narm set 0 DFLOP Vhigh=1 Td=100n
'''
s+=src[src.index('Bpush'):src.index('Ben en')]
s+='''Bdem b2 0 V=V(rst)*supply
S2 b2 enpin run 0 buffer
Roff enpin 0 47k
Cen enpin 0 100p
Bfloat 0 enpin I=ilo*(1-V(run))
Ben en 0 V=if(V(enpin)>1.07,1,0)
'''
s+=src[src.index('.tran'):].replace('V(en) V(set)','V(en) V(enpin) V(set)').replace('.end\n','.meas tran offvolts max V(enpin) from 3.81 to 4.19\n.end\n')
Path('ensembleH12.cir').write_text(s)
# The logical state machine is unchanged. Reuse 12 histories and include a finite EN discharge.
a=Path('../08-verrou/verrouH08.cir').read_text()
a=a.replace('Ben en 0 V=', 'Ben active 0 V=').replace('.ends LATCH','Rdis active en 47k\nCen en 0 100p\n.ends LATCH')
Path('logiqueH12.cir').write_text(a)
s=s.replace('Rqual safe rel 47k','Rqual safe rel 39390\nIleak rel 0 {bias*2u}').replace('.47,1,.65,2,1.0','.35,1,.47,2,.56').replace('rp=47000','rp=39390').replace('enpin 0 47k','enpin 0 39390').replace('Td=100n','Td=100n Trise=1n Tfall=1n')
s=s.replace('supply=table(edge,0,3.2,1,3.7,2,4.8)','supply=table(edge,0,4.8,1,3.7,2,3.16)')
Path('corrigeH12.cir').write_text(s)
s=s.replace('S2 b2 enpin','S2 b2 series').replace('Roff enpin 0 39390','Rseries series enpin 56560\nRoff enpin 0 46530').replace('Bfloat 0 enpin I=ilo*(1-V(run))','Bfloat 0 series I=ilo*(1-V(run))\nIen 0 enpin 1u')
Path('retenuH12.cir').write_text(s)
Path('communH12.cir').write_text(s.replace('39390','47470'))
