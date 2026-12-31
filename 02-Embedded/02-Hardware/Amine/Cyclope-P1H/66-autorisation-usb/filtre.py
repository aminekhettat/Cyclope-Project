from pathlib import Path
src=Path('commandeH66.cir').read_text()
s=src.replace('.step param ce list 50p 100n','.step param ce list 220n 470n 1u').replace('Qp en base','Rdelay output en {10000*(1+.01*corner)}\nQp output base').replace('Rpd en 0 10k','Rpd en 0 {10000*(1-.01*corner)}').replace('Cen en 0 {ce}','Cen en 0 {ce}').replace('Ileak 0 en .5u','Ileak 0 en {-.5u*corner}')
s=s.replace('1,5m','1,15m').replace('8m {vlogic} 8.5m','35m {vlogic} 35.5m').replace('4,8.5m','4,35.5m').replace('0 9m 0 2u','0 36m 0 10u').replace('to=8m','to=14m').replace('at=4m','at=14m').replace('at=5.1m','at=18m').replace('at=7.5m','at=30m').replace('from=3m to=4m','from=13m to=14m')
Path('filtreH66.cir').write_text(s)
