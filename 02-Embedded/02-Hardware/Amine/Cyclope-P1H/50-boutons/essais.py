from commandes import Commandes
import csv
rows=[]
def check(name,condition):
    rows.append((name,'OK' if condition else 'ÉCHEC'))
    assert condition,name
def boot():
    a=Commandes()
    a.hold(0,50)
    a.hold(1,2031)
    a.hold(0,100)
    assert a.on
    a.link(1)
    return a
def actions(a):
    return [e[4] for e in a.events]
for d in (49,50,51):
    a=Commandes()
    a.hold(0,d)
    a.hold(1,2500)
    check(f'armement {d}',a.on==(d>=50))
for d in (1999,2000,2001):
    for state in (False,True):
        a=boot() if state else Commandes()
        a.hold(0,100)
        a.hold(1,d)
        a.hold(0,100)
        check(f'B1 {state} {d}',a.on==(state^(d>=2000)) and actions(a)==(['simple'] if state and d<2000 else []))
for d in (7999,8000,8001):
    a=boot()
    a.hold(1,d)
    a.hold(0,100)
    check(f'secours théorique {d}',not a.on and a.force==(d>=8000))
for b in (2,4):
    for d in (29,30,31,999,1000,1001):
        a=boot()
        a.hold(b,d)
        a.hold(0,500)
        check(f'touche {b} durée {d}',actions(a)==([] if d<=30 else ['simple'] if d<1000 else ['long']))
    for gap in (349,350,351):
        a=boot()
        for _ in range(2):
            a.hold(b,80)
            a.hold(0,gap)
        a.hold(0,500)
        check(f'double {b} délai {gap}',actions(a)==(['double'] if gap<=350 else ['simple','simple']))
    for where in (10,60,200,380):
        a=boot()
        a.hold(b,min(80,where))
        a.hold(0,max(0,where-80))
        a.link(2)
        a.hold(0,500)
        check(f'rupture {b} à {where}',not a.events)
    a=boot()
    a.hold(b,80)
    a.hold(0,100)
    a.hold(b|1,2500)
    a.hold(0,500)
    check(f'priorité marche {b}',not a.events and not a.on)
a=Commandes()
a.hold(1,10000)
check('reset touche coincée',not a.on and not a.armed)
a.hold(0,100)
a.hold(1,2100)
check('nouvelle demande',a.on)
a.hold(1,2000)
check('pas de seconde transition',a.on)
with open('gestes.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow(['Stimulus','Modèle'])
    w.writerows(rows)
print(len(rows))
