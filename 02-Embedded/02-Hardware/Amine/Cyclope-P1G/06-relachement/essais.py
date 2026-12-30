from pathlib import Path
src=Path('../05-verrou/verrou.cir').read_text()
s=src.replace('nrun 0 press','nrun 0 nhold').replace('C9 timer 0 {2.2u*k}','C9 timer 0 {10u*k}').replace('qualified press.','qualified release.').replace('FROM 9.5 TO 12','FROM 11 TO 12').replace('V(press)','V(nhold) V(press)')
s=s.replace('.end\n','''.meas tran avant MAX V(en) FROM 0 TO 2.499
.meas tran pointe MAX V(en) FROM 0 TO 12
.end
''')
Path('geste.cir').write_text(s)
s=s.replace('.step param cas 0 7 1','.step param cas list 1 2 4 5 6 7').replace('.step param alim list 2.8 3.2','.param alim=3\n.step param tempocoin list -1 0 1\n.param kt=table(tempocoin,-1,.55,0,1,1,1.15) st=table(tempocoin,-1,.45,0,.60,1,.72)').replace('timer 0 {10u*k}', 'timer 0 {10u*kt}').replace('V(timer)>seuil','V(timer)>st')
Path('croise.cir').write_text(s)
s=Path('geste.cir').read_text().replace('.step param cas 0 7 1','.param cas=2').replace('6.8 {again} 6.8001','19 {again} 19.0001').replace('2,12,3,','2,22,3,').replace('0 12 0 500u','0 18 0 500u').replace('FROM 11 TO 12','FROM 16 TO 18').replace('.end\n','''.meas tran arret WHEN V(en)=0.4 FALL=1
.meas tran residu MAX V(en) FROM 8 TO 18
.end
''')
Path('coince.cir').write_text(s)
