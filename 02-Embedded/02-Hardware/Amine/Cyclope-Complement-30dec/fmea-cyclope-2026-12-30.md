# AMDEC de conception Cyclope GEN3 du 30 décembre 2026

Du pack au capteur, y compris les conducteurs et l’utilisateur. Cotation provisoire reprise de Risques.csv, inchangée dans l’attente de mesures. Les notes reflètent des hypothèses de conception sans statistiques terrain. S de 1 sans effet à 10 danger sans préavis, O de 1 cause éliminée à 10 quasi certaine, D de 1 détection quasi certaine à 10 aucune. Action si NPR ≥ 100 ou S ≥ 9. Échelles détaillées dans Architecture.md.

Priorité aux brûlures T1 et T2 même si T3 dépasse T2 en indice. À défaut de mesure ou d’alerte indépendante, reclasser la perte d’image si l’usage engage la sécurité du porteur. Les cibles supposent une prévention prouvée et des essais de défaut automatiques. Ne pas les utiliser pour autoriser le port.

## T1 — Point chaud sans alerte avec brûlure possible — sécurité

Humidité ou usure occasionnelle du port. Limiteur aveugle au défaut résistif sous seuil. Confiance faible.

S 10, O 4, D 9. NPR 360, criticité 40.

Port hors tension au repos et coupure thermique locale indépendante avec injection de défaut. Pilote proposé — Mécanique et électronique. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 60. Banc F2Defaut. Essai physique ouvert, voir T1 dans Architecture.md.

## T3 — Entrée caméra survoltée et acquisition perdue

Variante IO inconnue à chaque intégration. Revue BOM seule sans brochage confirmé. Confiance faible.

S 8, O 5, D 8. NPR 320, criticité 40.

Adaptation par direction et contrôle des niveaux sur charge fictive. Pilote proposé — Électronique caméra. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 48. Banc F6Niveaux. Essai physique ouvert, voir T3 dans Architecture.md.

## T2 — Charge hors plage avec blessure thermique possible sans préavis — sécurité

Mauvaise configuration TS ou rupture de sonde supposée rare. Sonde nominale simulée sans défaut ni qualification du pack. Confiance faible.

S 10, O 3, D 9. NPR 270, criticité 30.

Pack protégé et inhibition autonome avec essais de défaut TS. Pilote proposé — Batterie. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 60. Banc F1Sonde. Essai physique ouvert, voir T2 dans Architecture.md.

## T4 — Destruction possible du convertisseur et perte image

Insertion rapide occasionnelle sous tension. Rampe simulée câble fixe sans rebonds réels. Confiance moyenne.

S 8, O 4, D 7. NPR 224, criticité 32.

Interverrouillage et limitation locale de pente avec essais de rebond. Pilote proposé — Électronique puissance. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 48. Banc F3Insertion. Essai physique ouvert, voir T4 dans Architecture.md.

## T5 — Acquisition interrompue par limitation

Appels combinés en fin de cycle. FAULT temporisé peut manquer la pointe simulée. Confiance moyenne.

S 7, O 5, D 6. NPR 210, criticité 35.

Décaler radio et capture puis mesurer le courant crête. Pilote proposé — Embarqué. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 42. Banc F4Reserve. Essai physique ouvert, voir T5 dans Architecture.md.

## T6 — Veille parasite et redémarrage incertain

Diode de corps active à chaque veille avec tirages maintenus. Veille révèle le trajet mais ignore IRQ et diodes internes. Confiance moyenne.

S 6, O 7, D 5. NPR 210, criticité 42.

Isolation hors tension et mesure de toutes les injections. Pilote proposé — Électronique interfaces. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 36. Banc F5Veille. Essai physique ouvert, voir T6 dans Architecture.md.

## T7 — Bus bloqué et perte de télémétrie

Retour commun chargé lors de pointes récurrentes. Modèles divergents sans contrôle différentiel réel. Confiance faible.

S 7, O 5, D 6. NPR 210, criticité 35.

Réduire impédance de masse et capacité puis contrôler les deux extrémités. Pilote proposé — Électronique interfaces. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 42. Banc F5Retour. Essai physique ouvert, voir T7 dans Architecture.md.

## T8 — Coupure SYS et perte complète de service

Pack vieilli et pointe occasionnelle en fin de décharge. Reserve révèle le creux sans simuler la coupure réelle. Confiance moyenne.

S 8, O 5, D 5. NPR 200, criticité 40.

Prévoir la chute avant la pointe et tester la transition en mode réduit. Pilote proposé — Système et embarqué. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 48. Banc F4Reserve, F7Direct et F7USB. Essai physique ouvert, voir T8 dans Architecture.md.

## T9 — Initialisation impossible et absence image

Appel précoce plausible à chaque changement de module. Sequence couvre trois répartitions sans module réel. Confiance moyenne.

S 8, O 5, D 5. NPR 200, criticité 40.

Verrouillage par tensions valides et capture de la première trame. Pilote proposé — Caméra et embarqué. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 48. Banc F6Sequence. Essai physique ouvert, voir T9 dans Architecture.md.

## T10 — Surtension ESP et acquisition perdue

Cumul rare des tolérances et délestage. Marges donne 3,536 V sans preuve de stabilité. Confiance faible.

S 8, O 3, D 6. NPR 144, criticité 24.

Pont précis et essai de délestage à vide et à froid. Pilote proposé — Conversion. Viser O 2 et D 3 à gravité inchangée, soit un NPR de 48. Banc F4Marges. Essai physique ouvert, voir T10 dans Architecture.md.

## Variante USB à examiner avant sélection

Perte de télémétrie si la caméra, alimentée par le pack, reste périphérique USB. Un pont USB périphérique sur batterie requiert une caméra hôte. Vérifier la permutation des rôles de données par USB PD, le démarrage sans processeur, la compatibilité des deux contrôleurs et les deux orientations. Bloquer les retours de courant en cas de branchement à un chargeur. Le retrait, une énumération impossible ou un bus bloqué doivent laisser la protection batterie autonome active. Responsable proposé électronique et firmware. Risques supplémentaires non cotés en attente du schéma CC et de la politique de rôles.

