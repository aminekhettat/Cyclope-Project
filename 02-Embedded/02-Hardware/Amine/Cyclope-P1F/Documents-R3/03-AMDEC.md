# AMDEC de conception P1F

Les 16 lignes P1 sont conservées et dix scénarios N ajoutés. Cotation de travail sans fréquence terrain. S de 1 (sans effet) à 10 (danger sans alerte), O de 1 (cause éliminée) à 10 (quasi certaine), D de 1 (détection quasi certaine) à 10 (indétectable). Les valeurs intermédiaires sont des appréciations. Action dès 100 ou S ≥ 9, sécurité traitée en premier. NPR = S × O × D. Criticité = S × O. Cible hypothétique à gravité inchangée avec Oc et Dc. Les résultats d’injection ne mesurent pas la probabilité. Aucun risque résiduel accepté.

## M1 – Brûlure sans alerte au contact

Sécurité. NPR 540. Gravité 10, occurrence 6, détection 9.

Cause envisagée — Dissipation prolongée par temps chaud. Contrôle et limites — Ancien modèle à 35 °C défavorable et aucune coupure qualifiée.

Limiter puissance et couper indépendamment sur sonde coque puis injecter panne CPU. Pilote proposé — Thermique. Vérifier par V5. Cible conditionnelle 60.

## M6 – Échauffement USB sans avertissement

Sécurité. NPR 360. Gravité 10, occurrence 4, détection 9.

Cause envisagée — Contamination occasionnelle du port de charge. Contrôle et limites — Aucune détection locale validée.

Capot et inhibition matérielle sur surchauffe avec test humidité. Pilote proposé — Charge. Vérifier par V1 V5. Cible conditionnelle 60.

## M2 – Cellule percée avec risque de feu sans alerte

Sécurité. NPR 300. Gravité 10, occurrence 3, détection 10.

Cause envisagée — Compression accidentelle par pince ou gonflement. Contrôle et limites — Volume indicatif sans butées qualifiées.

Isoler pack des efforts par nervures et contrôler jeux sur gabarit gonflé. Pilote proposé — Mécanique. Vérifier par V5 V6. Cible conditionnelle 60.

## N8 – Port en surcharge et échauffement

Sécurité. NPR 288. Gravité 9, occurrence 4, détection 8.

Cause envisagée — Limite USB insuffisante avant énumération ou TVS en défaut. Contrôle et limites — U2 ne garantit pas la pointe avant démarrage. Complément R2 — Port limité par les droits USB et le seuil bas de U2. Une consigne de 1,5 A dépasse le nominal de 1,307 A.

Limiter dès insertion, vérifier les droits de courant et injecter défaut avant U2. Pilote proposé — Électronique USB. Vérifier par V1 V9. Cible conditionnelle 54.

## T2 – Charge hors plage avec blessure thermique possible sans préavis

Sécurité. NPR 270. Gravité 10, occurrence 3, détection 9.

Cause envisagée — Mauvaise configuration TS ou rupture de sonde supposée rare. Contrôle et limites — Sonde nominale simulée sans défaut ni qualification du pack.

Pack protégé et inhibition autonome avec essais de défaut TS. Pilote proposé — Batterie. Vérifier par V1 V5. Cible conditionnelle 60.

## N6 – Image ancienne utilisée comme actuelle, blessure possible

Sécurité. NPR 270. Gravité 10, occurrence 3, détection 9.

Cause envisagée — Gel ou rejeu après rupture radio. Contrôle et limites — Pas de démonstration de détection au récepteur.

Invalider le flux et avertir sans écran, injecter délais et gel du récepteur. Pilote proposé — Logiciel récepteur. Vérifier par V4. Cible conditionnelle 60.

## N9 – Inversion ou défaut d’assemblage avec échauffement

Sécurité. NPR 216. Gravité 9, occurrence 3, détection 8.

Cause envisagée — Contrepartie pack câblée à l’envers. Contrôle et limites — Détrompage seul insuffisant.

Contrôle de polarité, gabarit et essai limité sans cellule avant montage. Pilote proposé — Industrialisation. Vérifier par V9. Cible conditionnelle 54.

## M3 – Perte de flux

Action. NPR 384. Gravité 8, occurrence 6, détection 8.

Cause envisagée — Désaccord antenne proche tête et métal. Contrôle et limites — Implantation seule exposition répétée.

Éloigner métal et tester débit en rotation sur fantôme. Pilote proposé — Radio. Vérifier par V4. Cible conditionnelle 72.

## M4 – Perte image par nappe rompue

Action. NPR 360. Gravité 8, occurrence 5, détection 9.

Cause envisagée — Pli permanent non qualifié. Contrôle et limites — Rayon modélisé sans essai.

Brider sans traction et tester continuité après vibrations. Pilote proposé — Intégration. Vérifier par V3 V6. Cible conditionnelle 48.

## N4 – Destruction du cœur caméra

Action. NPR 360. Gravité 8, occurrence 5, détection 9.

Cause envisagée — ALDO3 à 3,3 V sur J2.10. Contrôle et limites — Limite, 6 dépassements sur 18 cas provoqués. Complément R2 — Camera R2 à 27 °C avec cœur fixe dans la plage sur 12 essais. ALDO3 direct reste exclu.

Séparer V15 de U1 et alimenter via LDO fixe, éprouver hors caméra. Pilote proposé — Caméra. Vérifier par V3. Cible conditionnelle 48.

## T3 – Entrée caméra survoltée et acquisition perdue

Action. NPR 320. Gravité 8, occurrence 5, détection 8.

Cause envisagée — Variante IO inconnue à chaque intégration. Contrôle et limites — Revue BOM seule sans brochage confirmé. Complément R2 — Défaut injecté avec crête logique à 3,101 V. Limiter à la source avant ouverture.

Adaptation par direction et contrôle des niveaux sur charge fictive. Pilote proposé — Électronique caméra. Vérifier par V3. Cible conditionnelle 48.

## M5 – Chute et perte de visée

Action. NPR 320. Gravité 8, occurrence 5, détection 8.

Cause envisagée — Glissement sous efforts répétés. Contrôle et limites — Calcul statique seul.

Pince réglable antidérapante et cycles sur montures. Pilote proposé — Mécanique. Vérifier par V6. Cible conditionnelle 48.

## M9 – Perte du 3 V3 au démarrage

Action. NPR 320. Gravité 8, occurrence 5, détection 8.

Cause envisagée — ALDO4 inactif ou DCDC1 indisponible avant logiciel. Contrôle et limites — P1E dépend de VLOGIC. Cycle cas 6 et 7 sans démarrage. Complément R2 — Verrou R2 bloque les six démarrages avec DCDC1 absent ou PWROK bas. Un fil ouvert reste ambigu. R3 — Bouton fermé au départ, trois faux démarrages sur trois sans garde, zéro sur trois avec garde. Vérifier le matériel

Qualifier profil usine et PWROK sur chaque variante, vérifier séquence autonome et reset. Pilote proposé — Alimentation. Vérifier par V2. Cible conditionnelle 48.

## N1 – Réveil imprévu avec acquisition possible

Action. NPR 320. Gravité 8, occurrence 5, détection 8.

Cause envisagée — Insertion USB ou batterie en charge au-dessus de 3,3 V. Contrôle et limites — RetourUSB, profils 1 et 2 sans verrou. Complément R2 — Verrou R2 sans réveil sur 30 simulations logiques. La réalisation matérielle reste ouverte. R3 — Bouton fermé au départ, trois faux démarrages sur trois sans garde, zéro sur trois avec garde. Vérifier le matériel

Verrou autonome remis à zéro hors énergie, tester sans firmware et vérifier les rails caméra. Pilote proposé — Système. Vérifier par V1 V7 V9. Cible conditionnelle 48.

## N3 – Protection U1 et démarrage impossible

Action. NPR 320. Gravité 8, occurrence 5, détection 8.

Cause envisagée — DCDC actif sans boucle ou mauvais mode de charge. Contrôle et limites — Dix erreurs ERC, profil non garanti. Complément R2 — Inhibition R2. Une ligne ouverte ne prouve aucune validité. Exiger la mesure indépendante et vérifier les boucles U1.

Obtenir profil par lot, vérifier chaque voie et VMID avant tension. Pilote proposé — Électronique. Vérifier par V2. Cible conditionnelle 48.

## N5 – Alimentation partielle et dommage E/S

Action. NPR 320. Gravité 8, occurrence 5, détection 8.

Cause envisagée — Retour via horloge, reset ou bus avec VIO absent. Contrôle et limites — Lignes directes P1E, isolation idéale en simulation. Complément R2 — Camera R2 à 27 °C. Retour maximal de 129 mV sur une ligne sans isolation. Vérifier les autres lignes et les surtensions.

Adapter dans chaque sens avec haute impédance hors alimentation, mesurer sur J2. Pilote proposé — Interfaces. Vérifier par V3 V7. Cible conditionnelle 48.

## M8 – Image dégradée

Action. NPR 300. Gravité 6, occurrence 5, détection 10.

Cause envisagée — Capteur chauffé au-delà de la zone stable en usage soutenu. Contrôle et limites — Température capteur absente du modèle.

Écarter diffuseur et mesurer bruit et température sur mire. Pilote proposé — Optique. Vérifier par V3. Cible conditionnelle 36.

## N2 – Maintien sous tension après arrêt

Action. NPR 256. Gravité 8, occurrence 4, détection 8.

Cause envisagée — PWROK flottant et charge résiduelle de DCDC1. Contrôle et limites — Cycle 5, rail encore actif à 210 ms. Complément R2 — Vidange R2 donne 13,18 ms sous 0,4 V à 60 µF et 100 Ω, source isolée. Vérifier les retours parasites.

Décharge commandée et inhibition prioritaire, mesurer EN et courant résiduel. Pilote proposé — Alimentation. Vérifier par V1 V7. Cible conditionnelle 48.

## N7 – Arrêt inaccessible ou redémarrage au relâchement

Action. NPR 256. Gravité 8, occurrence 4, détection 8.

Cause envisagée — Bouton coincé, IRQ non acquittée ou appui mal décodé. Contrôle et limites — IRQ vers TP20 seul, aucun retour utilisateur démontré. R3 — Bouton fermé au départ, trois faux démarrages sur trois sans garde, zéro sur trois avec garde. Vérifier le matériel.

Arrêt forcé matériel, anti-rebond, relâchement obligatoire et essais tactiles. Pilote proposé — Interface utilisateur. Vérifier par V7 V8. Cible conditionnelle 48.

## M7 – Blocage I2C et perte télémétrie

Action. NPR 224. Gravité 7, occurrence 4, détection 8.

Cause envisagée — Parasites ponctuels de commutation. Contrôle et limites — Retour local prévu sans mesure.

Plan continu et vérification des fronts sous rafales. Pilote proposé — Carte. Vérifier par V7 V8. Cible conditionnelle 42.

## T5 – Acquisition interrompue par limitation

Action. NPR 210. Gravité 7, occurrence 5, détection 6.

Cause envisagée — Pointe radio et capture simultanées. Contrôle et limites — Fixe cas 10, pointe batterie simulée de 1,62 A. Courant du pack à confirmer. Complément R2 — Budget R2 estime un déficit maximal de 524 mA à 85 % avec 350 mA disponibles en acquisition.

Vérifier sur émulateur puis échelonner les charges. Pilote proposé — Embarqué. Vérifier par V2. Cible conditionnelle 42.

## T6 – Veille parasite et redémarrage incertain

Action. NPR 210. Gravité 6, occurrence 7, détection 5.

Cause envisagée — Injection par ligne active pendant extinction. Contrôle et limites — Cycle cas 12, 1,48 V possibles sur VIO dans le modèle.

Isoler signaux et rappels puis mesurer le courant inverse. Pilote proposé — Électronique interfaces. Vérifier par V7. Cible conditionnelle 36.

## T8 – Coupure SYS et perte complète de service

Action. NPR 200. Gravité 8, occurrence 5, détection 5.

Cause envisagée — Chute du trajet batterie, pack froid ou usé. Contrôle et limites — Fixe cas 10, entrée à 2,108 V hors domaine 2 A annoncé. Complément R2 — Batterie R2. 28 points calculés sous 2,3 V sur 216. Mesurer impédance pack et chute du trajet.

Mesurer impédance et seuil de coupure avec hystérésis, arrêter sans reboucler. Pilote proposé — Système et embarqué. Vérifier par V2. Cible conditionnelle 48.

## T9 – Initialisation impossible et absence image

Action. NPR 200. Gravité 8, occurrence 5, détection 5.

Cause envisagée — Libération prématurée du capteur. Contrôle et limites — Séquence électrique simulée sans PWDN ni transaction réelle.

Contrôler les délais et la première trame après chaque reprise. Pilote proposé — Caméra et embarqué. Vérifier par V3. Cible conditionnelle 48.

## T10 – Surtension ESP et acquisition perdue

Action. NPR 144. Gravité 8, occurrence 3, détection 6.

Cause envisagée — Délestage ou dérive du retour FB. Contrôle et limites — TI.cir atteint 3,463 V sur un cas. Aucune preuve tous lots. Complément R2 — Voir Charge R2 à 858 mA et calcul de tolérance. Délestage et dérives extrêmes non qualifiés.

Vérifier tolérances, défaut FB, coupure indépendante et transitoires au module. Pilote proposé — Conversion. Vérifier par V2. Cible conditionnelle 48.

## N10 – Charge indisponible après défaut USB

Action. NPR 168. Gravité 6, occurrence 4, détection 7. Cotation provisoire pour perte de disponibilité du service, exposition inconnue et défaut peu perceptible lorsque U4 est éteint. La fréquence simulée ne sert pas au calcul.

Cause envisagée — Hystérésis OV ou disjoncteur verrouillé malgré retour à 5 V. Contrôle et limites — USB R2, 16 retours à 5 V sur 32 bloqués après surtension, sans mesure physique.

Qualifier la reprise et signaler la charge indisponible sans allumer U4. Tester le retrait complet du câble. Pilote proposé — Électronique USB. Vérifier par V1 V9. Cible conditionnelle 36.
