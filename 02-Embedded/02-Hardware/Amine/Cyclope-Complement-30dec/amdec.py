import csv
def lire(f):
 return list(csv.DictReader(open(f+'.csv'),delimiter=';'))
risques={r['ID']:r for r in lire('Risques')}
liens={'T1':'F2Defaut','T2':'F1Sonde','T3':'F6Niveaux','T4':'F3Insertion','T5':'F4Reserve','T6':'F5Veille','T7':'F5Retour','T8':'F4Reserve, F7Direct et F7USB','T9':'F6Sequence','T10':'F4Marges'}
with open('fmea-cyclope-2026-12-30.md','w') as f:
 def p(s):print(s+'\n',file=f)
 p("""# AMDEC de conception Cyclope GEN3 du 30 décembre 2026

Du pack au capteur, y compris les conducteurs et l’utilisateur. Cotation provisoire reprise de Risques.csv, inchangée dans l’attente de mesures. Les notes reflètent des hypothèses de conception sans statistiques terrain. S de 1 sans effet à 10 danger sans préavis, O de 1 cause éliminée à 10 quasi certaine, D de 1 détection quasi certaine à 10 aucune. Action si NPR ≥ 100 ou S ≥ 9. Échelles détaillées dans Architecture.md.

Priorité aux brûlures T1 et T2 même si T3 dépasse T2 en indice. À défaut de mesure ou d’alerte indépendante, reclasser la perte d’image si l’usage engage la sécurité du porteur. Les cibles supposent une prévention prouvée et des essais de défaut automatiques. Ne pas les utiliser pour autoriser le port.""")
 for q in sorted(lire('Priorites'),key=lambda a:-int(a['NPR'])):
  i=q['ID']
  _,mode,cause,ctrl,s,o,d,oc,dc,action,pilote,conf=risques[i].values()
  assert [int(q[k]) for k in ['NPR','Criticité','NPR_cible']]==[int(s)*int(o)*int(d),int(s)*int(o),int(s)*int(oc)*int(dc)]
  p('## '+i+' — '+mode+(' — sécurité' if int(s)>=9 else ''))
  p(f'{cause}. {ctrl}. Confiance {conf}.')
  p(f"S {s}, O {o}, D {d}. NPR {q['NPR']}, criticité {q['Criticité']}.")
  p(f'{action}. Pilote proposé — {pilote}. Viser O {oc} et D {dc} à gravité inchangée, soit un NPR de {q["NPR_cible"]}. Banc {liens[i]}. Essai physique ouvert, voir {i} dans Architecture.md.')
 p("""## Variante USB à examiner avant sélection

Perte de télémétrie si la caméra, alimentée par le pack, reste périphérique USB. Un pont USB périphérique sur batterie requiert une caméra hôte. Vérifier la permutation des rôles de données par USB PD, le démarrage sans processeur, la compatibilité des deux contrôleurs et les deux orientations. Bloquer les retours de courant en cas de branchement à un chargeur. Le retrait, une énumération impossible ou un bus bloqué doivent laisser la protection batterie autonome active. Responsable proposé électronique et firmware. Risques supplémentaires non cotés en attente du schéma CC et de la politique de rôles.""")
