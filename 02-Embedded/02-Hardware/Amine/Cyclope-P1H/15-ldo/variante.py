from pathlib import Path
p=Path('tripleH15.cir').read_text()
p=p.replace('.include triple15.lib','.include TLV75515P_TRANS.lib\n.include TLV75528P_TRANS.lib').replace('.step param corner list -1 0 1','.step param corner list 0 1').replace('Rpath local pin .08','Rpath local pin {if(corner,.25,.08)}').replace('Vio eio','Vio eio').replace('Vrun active','Rio eio 0 10k\nRa ea 0 10k\nRd ed 0 10k\nVrun active')
a=p.index('.subckt channel');b=p.index('.ends')+5
sub=p[a:b]
new=''
for v in ('15','28'):
 new+=sub.replace('subckt channel','subckt channel'+v).replace('Xreg bus 0 en nc local TPS7A20_ADJ_TRANS PARAMS: V_out={nominal+err*corner}','Xreg en 0 bus local nc TLV755'+v+'P_TRANS')+'\n'
p=p[:a]+new+p[b:]
p=p.replace('channel params: nominal=1.5 err=.03 load=64m','channel15 params: load=64m').replace('channel params: nominal=2.8 err=.042 load=','channel28 params: load=').replace('nominal=1.5 err=.03 load=64m','load=64m')
Path('tlvH15.cir').write_text(p)
