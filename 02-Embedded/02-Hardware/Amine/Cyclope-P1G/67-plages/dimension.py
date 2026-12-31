from itertools import combinations_with_replacement,product
from math import log
def temp(r):return 1/(1/298.15+log(r/10)/3380)-273.15
rs=[1,1.5,2.2,2.55,3.3,4.7,5.1,10,47,68,100,511]
def candidats(p):
 for a,b in combinations_with_replacement(rs,2):
  for c,d in product(rs,repeat=2):
   total=a+b+c+d
   if total<90:continue
   lo,hi=d/total,(d+c)/total
   hot=temp(p*lo/(1-lo))
   cold=temp(p*hi/(1-hi))
   if -15<cold<-1 and 36.8<hot<38:
    yield [p,a,b,c,d,lo,hi,hot,cold]
if __name__=='__main__':
 for p in (68,100,10):
  g=list(candidats(p))
  print(p,len(g))
  for x in sorted(g,key=lambda x:abs(x[7]-37.45)+abs(x[8]+4)*.06+100/sum(x[1:5]))[:6]:print([round(k,4) for k in x])
def coins():
 import csv
 with open('coins.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow('face alimentation rappel haut1 haut2 milieu bas R25 beta erreur_chaud erreur_ouvert chaud_V ouvert_V chaud_C froid_C'.split())
  for l,p,a,b,c,d in [('A',100,10,100,47,10),('B',10,10,47,100,100)]:
   for v,kp,ka,kb,kc,kd,k25,kt,eh,eo in product((2.7,2.9),*[(.99,1.01)]*7,(-.003,.003),(-.003,.003)):
    r=p*kp;u=a*ka+b*kb;m=c*kc;g=d*kd
    lo=g/(u+m+g)+eh/v;hi=(g+m)/(u+m+g)+eo/v
    def t(s):return 1/(1/298.15+log((r*s/(1-s))/(10*k25))/(3380*kt))-273.15
    w.writerow([l,v,kp,ka,kb,kc,kd,k25,kt,eh,eo,lo*v,hi*v,t(lo),t(hi)])
if __name__=='__main__':coins()
