"""Rejeu indépendant des enveloppes mécaniques H70. Aucun schéma de production."""
import csv,math,tempfile,subprocess,sys,os,json
from pathlib import Path
src=Path('../70-acces-marquage').resolve()
base=Path.cwd()
sys.path.insert(0,str(src))
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 work=root/'Cyclope-P1H/essai'
 work.mkdir(parents=True)
 for name in ['35-pack','01-faisabilite','69-surface']:
  (work.parent/name).symlink_to(src.parent/name,target_is_directory=True)
 (root/'Cyclope-P1E').symlink_to(src.parents[1]/'Cyclope-P1E',target_is_directory=True)
 os.chdir(work)
 from verifier import verify,o,k,box,union,xy,graphic,write,read,pos
 subprocess.run([sys.executable,'-B',src/'projection.py',root],check=True,capture_output=True)
 pcb=root/'essai/P1A.kicad_pcb'
 board=k.LoadBoard(str(pcb))
 corridor=verify(board)
 o.fixed.update(['J3','D6','D7','D8'])
 def area(s):
  return o.available(s,'Interfaces',.15,.25)
 assert abs(area('F').area-390.238)<.001 and abs(area('B').area-399.612)<.001
 f=o.fp
 # Les deux protections restent sur le même réseau et sur la même face.
 gaps=[];balances=[]
 for height in [12,12.5,13,13.25]:
  for move in [False,True]:
   for r,x in [('D7',32.1),('D8',29.9)]:
    f[r].SetPosition(pos(x,5.15 if move else 5.8))
   tongue=box(19,7,37,height)
   o.region=o.rfq['Carte'].union(tongue)
   o.rebuild(board)
   o.parts['B'].append(('J3','Fils',corridor.intersection(o.region)))
   rf=box(29,height-6.5,33,height)
   for side in ['F','B']:
    o.parts[side]=[(r,t,g) for r,t,g in o.parts[side] if r!='U4']
    o.parts[side].append(('ANT1','RF',rf))
   o.fixed.add('ANT1')
   minimum=100
   for r in ['SW2','SW3','D7','D8','J3','J2','SW1','D6','D9','J1']:
    body=o.rect(f[r].GetBoundingBox(False,False))
    delta=body.distance(rf)
    minimum=min(minimum,delta)
    gaps.append([height,int(move),r,round(delta,4),round(body.intersection(rf).area,4)])
   for variant in ['PICO','R8']:
    # Tout le réseau d’adaptation reste provisionné. Une demi-zone de garde
    # supplémentaire couvre l’incertitude d’implantation du guide RF.
    free=sum(area(s).area for s in o.faces)
    reservation=81+6*1.9+3*1.9+7+20
    labels=11*4
    if variant=='R8':
     reservation+=7*8+5*4+12*1.9
     labels+=14*4
    count=120+11+(14 if variant=='R8' else 0)
    balances.append([height,int(move),variant,round(minimum,4),round(free,3),round(reservation,3),labels,count,round(free-489.319-520.844-reservation-labels,3)])
 os.chdir(base)
 write('gardes','Z_mm TVS_déplacées Repère Jeu_antenne_mm Recouvrement_mm2',gaps)
 write('enveloppe','Z_mm TVS_déplacées Cas Jeu_min_mm Surface_libre_mm2 Réserve_U4_mm2 Noms_ajoutés_mm2 Positions_max Solde_mm2',balances)
