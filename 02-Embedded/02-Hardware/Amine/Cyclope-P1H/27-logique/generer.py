from pathlib import Path
src=Path('../23-kill/pilote100H23.cir').read_text()
s=src.replace('H23 H12 guard','H27 NAND logic').replace('Rextra sys pb {rp}','* No external R86')
s=s[:s.index('* Two Schmitt')]+"""* positive key via NAND1 then gated active low PB via NAND2
Bkeyhi keyhi 0 V=if(V(raw)>.60*V(sys),0,1)
Bbutton b1 0 V=if(V(keyhi)*V(set)>.5,.1,V(sys)-.1)
Rout b1 pb 250
"""+s[s.index('Vone one'):]
s=s.replace('101000,50','1010000,50').replace('225n','225n')
s=s[:s.index('Bdem b2')]+"""* NAND3 + NAND4 driven low unless both inputs active
Bneg neg 0 V=if(V(rst)*V(run)>.5,0,1)
Bdem series 0 V=if(V(neg)>.5,.1,V(sys)-.1)
Rseries series enpin 222200
Roff enpin 0 178200
Cen enpin 0 100p
Ien enpin 0 1u
Ben en 0 V=if(V(enpin)>1.13,1,0)
"""+s[s.index('.tran'):]
s=s.replace('.end','''.meas tran von max V(enpin) from 4.5 to 4.69
.meas tran vk max V(kp) from 4.5 to 4.69
.end''')
Path('nandH27.cir').write_text(s)
s=Path('../12-verrou/rampesH12.cir').read_text().replace('ratio list 0 1','ratio list 0 1 2 3').replace('if(ratio,56000,1)','table(ratio,0,56k,1,390k,2,180k,3,220k)').replace('if(ratio,47000,39000)','table(ratio,0,47k,1,390k,2,150k,3,180k)')
s=s.replace('3.06,0),0)','3.06,.1),.1)').replace('.end','''.meas tran last max V(en) from={timing*2.99} to={timing*3}
.end''')
Path('rampeH27.cir').write_text(s)
s=s.replace('56k,1,390k,2,180k,3,220k','150k,1,160k,2,160k,3,180k').replace('47k,1,390k,2,150k,3,180k','130k,1,133k,2,137k,3,150k')
Path('choixH27.cir').write_text(s)
s=Path('nandH27.cir').read_text().replace('222200','161600').replace('178200','135630').replace('1010000','2222000')
s=s.replace('Ileakk kp 0 225n','Ileakk kp 0 225n').replace('R11 series','R11 series')
Path('retenuH27.cir').write_text(s)
Path('margeH27.cir').write_text(s.replace('2222000','1616000'))
Path('humiditeH27.cir').write_text(Path('fuiteH27.cir').read_text().replace('2,2.2Meg','2,1.6Meg').replace('225n 325n 425n 1u','225n 325n 425n 525n'))
