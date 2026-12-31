from pathlib import Path
src=next(Path('..').glob('18-*/cibleH18.cir')).read_text()
s='''* H35 AC/DC harness resistance stress, no wire inductance
.step param pathcase 0 2 1
.step param harness 0 2 1
.param test=0
.param source=3.32
.param rest=table(pathcase,0,.06,1,.15,2,.46)
.param rc=table(harness,0,.01,1,.02,2,.02)
.param rw=table(harness,0,.01,1,.01,2,.03)
.param rpath=rest+2*rc+rw
'''+src[src.index('.param cbulk'):]
s=s.replace('.param test=0','.include TPS63802_TRANS.LIB\n.param test=0').replace('.end\n','''.meas tran ipeak MAX (-I(Vsys)) FROM 570u TO 675u
.meas tran irms RMS I(Vsys) FROM 570u TO 675u
.meas tran imoy AVG (-I(Vsys)) FROM 570u TO 675u
.end
''')
Path('packH35.cir').write_text(s)
