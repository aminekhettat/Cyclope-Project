"""Étude continue de la sortie 2Y. Limite à vérifier indépendamment du modèle temporel."""
import csv
with open('marges.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('SYS_V R11_kohm charge_haute_uA sous_100uA marge_EN_V marge_KILL_V VOL_admis_V marge_bas_KILL_V'.split())
 for v in [3.16,3.3,3.6,3.7,4.2,4.5,4.8,5.0,5.4]:
  for r in [10,100]:
   # Borne DC avec PG bas supposé à zéro pour le courant et 0,4 V pour la logique.
   load=1000*v*(1/(r*.99)+1/((56+47)*.99))+1
   ok=load<=100
   en=(v-.1-56.56*.001)*46.53/(46.53+56.56)
   kill=v-.1-r*1.01*.000225
   w.writerow([v,r,round(load,4),int(ok),round(en-1.2,5) if ok else '',round(kill-.7*v,5) if ok else '',.4,round(.3*v-.4,4)])
