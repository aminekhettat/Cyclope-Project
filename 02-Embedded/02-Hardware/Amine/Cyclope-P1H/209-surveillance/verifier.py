import csv
from collections import Counter
def read(p):
 with open(p) as f:return list(csv.reader(f,delimiter=';'))[1:]
obs=read('Observations.csv')
refs=read('../208-rebond/Rearmement.csv')
assert len(obs)==len(refs)==720
stats=Counter()
for row,ref in zip(obs,refs):
 assert row[:3]==ref[:3]
 v,w,pre,tx,cut,restart=map(int,row[3:])
 assert max(abs(v-float(ref[3])*1000),abs(w-float(ref[4])*1000))<=.500001
 assert pre==(v>=3205) and tx==(pre and w>=3205)
 assert cut==1-tx and not restart
 stats[row[0],row[1],pre,tx]+=1
print(stats)
print('Refus avant',sum(n for (*_,pre,tx),n in stats.items() if not pre),'coupures',sum(n for (*_,pre,tx),n in stats.items() if not tx))
