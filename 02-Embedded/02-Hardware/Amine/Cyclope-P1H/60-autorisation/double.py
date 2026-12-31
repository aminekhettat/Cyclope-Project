from pathlib import Path
src=Path('front60.inc').read_text()
s=src.replace('Apermit one 0 arm 0 clear nq aq 0 DFLOP Vhigh=1 Td=15n','''Afirst one 0 arm 0 clear inv aq 0 DFLOP Vhigh=1 Td=40n
Asecond aq 0 arm 0 clear nq bq 0 DFLOP Vhigh=1 Td=40n''')
s=s.replace('V(nq)*V(v)','V(nq)*3.3').replace('V(aq)*V(v)','V(aq)*3.3')
s=s.replace('if(slow,65,20)','if(slow,135,35)').replace('M2 pwd run','Rg run gate {rg}\nM2 pwd gate').replace('Cgs2 run','Cgs2 gate').replace('Cgd2 run','Cgd2 gate')
Path('double60.inc').write_text(s)
s=Path('frontH60.cir').read_text().replace('front60.inc','double60.inc\n.param rg=1000')
s=s[:s.index('Vgo go')] + '''.param second=if(test==5,55m,if(test==2,2m,11.4m))
Vgo go 0 PWL(0 0 {permit} 0 {permit+10n} 3.3 {permit+50u} 3.3 {permit+50.01u} 0 {second} 0 {second+10n} 3.3 {max(second+1m,drop)} 3.3 {max(second+1m,drop)+10n} 0)
''' + s[s.index('.param release'):]
s=s.replace('0 7 1\n.param rp','0 9 1\n.param rp').replace('if(test==5,55m,if(test==2,2m,11.4m))','if(test==5,55m,if(test==2,2m,if(test==8,40m,if(test==9,10.1m,11.4m))))').replace('if(test==1,0,1)','if(test==1,0,if(test==9,0,1))')
s=s.replace('7,10m)','7,10m,8,10m,9,10m)')
Path('doubleH60.cir').write_text(s)
s=Path('chuteH60.cir').read_text().replace('front60.inc','double60.inc').replace('.step param rp list 1515 2222','.param rp=1515\n.step param rg list .1 470 1000 2200').replace('.202u 3.3)', '.202u 3.3 .32u 3.3 .322u 0 .45u 0 .452u 3.3)')
s=s.replace('fault 0 3','fault 0 1')
Path('grilleH60.cir').write_text(s)
# Allow at least 1.5 us from the second clock edge to settling before the shutdown test.
s=s.replace('0 1 1u 1 1.002u','0 1 2u 1 2.002u').replace('at=.98u','at=1.98u').replace('=.95u','=1.95u').replace('from=3u','from=4u')
Path('grilleH60.cir').write_text(s)
Path('brocheH60.cir').write_text(s.replace('double60.inc','broche60.inc'))
src=Path('double60.inc').read_text().replace('DOVDD supplies the logic.', 'HCS74 on V33, clock on DOVDD.')
Path('double60.inc').write_text(src)
Path('broche60.inc').write_text(src.replace('gpio=if(slow,135,35)','gpio=if(slow,65,20)'))
