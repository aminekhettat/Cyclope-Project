"""Construire le plan des mesures sans écraser un relevé de laboratoire."""
from pathlib import Path
import csv
with open('mesures.csv','x',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('ID;Coupon;SYS_Volts;Bouton;C4;Fuite_ohm;Carte_numero;Repetition;Operateur;Date_UTC;Instrument;Limite_source_mA;Temperature_C;Courant_pointe_mA;Temps_AON_10_90_us;Tension_AON_stable_V;Alerte_depuis_defaut_us;AON_sous_400mV_depuis_alerte_us;EN_max_retour_V;Redemarrage;Fichier_trace;Observations'.split(';'))
 i=0
 for fuite in ('absente',100):
  for etat in ('intact','ouvert','court-circuit'):
   for carte in ('100','102'):
    for tension in (3.2,4.4):
     for bouton in ('relâché','maintenu'):
      i+=1
      w.writerow([f'REG{i:02}',carte,tension,bouton,etat,fuite]+['']*16)
assert i==48
