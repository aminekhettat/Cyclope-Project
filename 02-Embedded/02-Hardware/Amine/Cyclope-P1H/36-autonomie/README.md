# H36 · Deux heures au porté, résistance de batterie et budget par image

**Décision.** Comparer d’abord le profil 0 à 5 images/s, au repos équivalent à 5 mA sous 3,7 V, avec et sans plaque. Le plafond de 200 ms concerne toute la trame. La cadence, les courants de la radio, le niveau de charge après réduction thermique et la tenue de la cellule sont encore à mesurer. La cible de deux heures reste ouverte.

[Profils et autonomie](electrique.csv) · [Températures](comparatif.csv) · [Cas B](detail_B.csv) · [Temps par image](budget.csv) · [Essais LTspice](essais.md) · [AMDEC](AMDEC.csv)

## 1. Hypothèses communes et vérification

Le [contrat R3](../../Cyclope-P1F/Documents-R3/01-Systeme.md) laisse le seuil de coupure à confirmer sur batterie réelle. L’étude combine les profils de [105](../../Cyclope-P1G/105-chronometrage/README.md), les huit nœuds de [H06](../06-aluminium/README.md), le stress radio de [H18](../18-sys/README.md) et les faisceaux de [H35](../35-pack/README.md). Ni conversion de la tension de terminaison en capacité, ni estimation du pourcentage réel donné par la jauge. Les états initiaux 60, 80 et 100 % sont des hypothèses indépendantes. Une température élevée qui réduit la tension de fin de charge justifie de mesurer la capacité réellement récupérée.

|Profil|Images/s|Capture ms|Émission ms|Attente de base équivalente à 3,7 V|
|---|---:|---:|---:|---:|
|0|5|15|8|5 mA|
|1|5|15|8|20 mA|
|2|5|40|20|20 mA|
|3|10|40|20|20 mA|
|4|5|80|80|20 mA|

Les essais ajoutent 0, 40 ou 80 mA en attente. La capture consomme 740 mW et l’émission 1 184 mW en entrée de conversion. Les 100 premières µs d’émission sont remplacées par une pointe équivalente de 500 ou 858 mA sous 3,3 V à 84 % de rendement. Cette pointe représente un cumul de charges, sans trace réelle de synchronisation. Les puissances incluent les hypothèses du lot 105, sans majoration pour un nouveau logiciel. L’encodage JPEG doit être mesuré et inclus dans le budget.

La LP112442 fournit ici 1,25 Ah × 0,8 = 1 Ah utile avant application de la fraction de charge initiale. La résistance interne vaut 120, 220 ou 400 mΩ. On décompose les 70 mΩ communs du cas nominal H06 en 40 mΩ de chemin hors faisceau et 30 mΩ de connectique et fils, ensuite portés à 50 ou 70 mΩ. Le BATFET vaut par hypothèse 50 mΩ sur R (BQ24074) et A (AXP2101), 15 mΩ sur B (BQ25628). Ni valeur garantie à froid ni effet dynamique de la protection du pack. Le bilan de puissance vérifie à chaque pas que la charge utile et les pertes résistives correspondent à la puissance prélevée à la source.

[Calcul Python](autonomie.py) avec NumPy et SciPy, intégration prédiction-correction de la charge, courbe à vide H06, racine de tension haute du modèle à puissance constante. Le modèle thermique est intégré par exponentielle matricielle. La conduction du blindage conserve le modèle H06 avec pâte et isolant. Les écarts de contact relevés en H20 restent à corriger. Aucune charge simultanée au porté. Air à 25 ou 35 °C, convection 8 W/(m²·K), côté pince à 55 % avec liaison à un support à 34 °C. Départ à température ambiante, donc aucune preuve pour un départ à chaud juste après charge.

2 430 décharges et 14 580 évaluations thermiques, dont des cas qui ne tiennent pas deux heures. La température est calculée en poursuivant la charge fictive même après défaillance afin d’exposer les risques. Les secondes et q_fin ne constituent alors pas une prévision de décharge réelle. Les colonnes s3116, s3150 et s3200 indiquent la durée avant franchissement de chaque seuil de SYS ou épuisement, arrondie au pas inférieur et plafonnée à deux heures. La [comparaison](convergence.csv) entre pas de 10 et 5 secondes donne un écart maximal de 5 s. Sur la plaque du plan à 35 °C l’écart de température maximal est inférieur à 0,001 °C. Cette convergence ne réduit pas les incertitudes physiques.

## 2. Interprétation et critère électrique

Sur les 135 combinaisons par ligne à 35 °C et 858 mA de pointe, chaque triplet donne les résultats dans l’ordre 60 / 80 / 100 % de charge initiale. Les comptes combinés sont identiques sur les trois géométries dans cette grille discrète, même si les températures diffèrent.

|Architecture|Deux heures sous contrainte SYS > 3,20 V|Avec flanc peau < 37,35 °C|Avec flanc peau < 35,56 °C|
|---|---|---|---|
|R ou A|71 / 110 / 131|12 / 18 / 18|0 / 0 / 0|
|B|83 / 117 / 135|16 / 18 / 18|0 / 0 / 0|

Ce sont des nombres de scénarios et non des probabilités. Ces températures sont les critères d’étude repris de H06. La colonne peau examine uniquement le flanc côté pince. Elle ne suffit pas pour autoriser le port. Exemple B avec plaque du plan à 35 °C, charge initiale 80 %, 400 mΩ de cellule, 70 mΩ de faisceau et pointe 858 mA. Pour le profil 0 sans surconsommation, le flanc atteint 36,35 °C et le point local 37,12 °C. En profil 1, le flanc reste à 36,99 °C mais le point local atteint 38,04 °C. Mesurer aussi la façade et le retour métallique pour les deux orientations du produit.

## 3. Allocation de temps à l’équipe firmware

Le [calcul inverse](enveloppe.py) utilise le courant maximal P / 3,20 V par phase quand SYS tient. Il impose le niveau de charge final nécessaire pour maintenir 3,20 V durant la pointe de 858 mA. La puissance de chaque phase inclut les pertes I²R majorées. Le régime thermique établi impose la même limite aux trois surfaces. À 35 °C, la température du support est portée à 35 °C dans ce calcul pour majorer l’état initial. Ce modèle moyen ne borne pas les gradients locaux réels. Le profil de repos désigne le courant moyen de toute l’électronique pendant l’attente.

Pour B à 35 °C avec les résistances maximales, la tension à vide doit rester au-dessus de 3,753 V dans le modèle, soit 54,50 % de charge sur la courbe supposée. En partant à 80 %, capture de 15 ms, attente équivalente à 5 mA, plafond d’étude à 37,35 °C, le temps total d’émission disponible par image est le suivant.

|Géométrie|5 images/s|10 images/s|Surface limitante|
|---|---:|---:|---|
|Sans plaque|13,52 ms|2,12 ms|Flanc peau|
|Plaque du plan|8,50 ms|Aucune solution dans le modèle|Point local|
|Plaque courte|8,29 ms|Aucune solution dans le modèle|Point local|

Une valeur inférieure à 0,1 ms dans borne_ms ne couvre même pas la pointe imposée. Avec une charge initiale de 60 %, le plafond électrique seul tombe à 2,45 ms à 5 images/s. La recommandation de tester 8 ms vise un profil à charge suffisante. À 8 ms, un JPEG de 20 000 octets hypothétiques exige 20 Mbit/s utiles pendant l’envoi, hors en-têtes et reprises. Mesurer la longueur réelle après recadrage et la durée radio au shunt, distincte du temps de retour de la fonction réseau. Aucune conclusion de compatibilité BLE ou Wi-Fi sur ce seul exemple.

## 4. Écart firmware et test sur poste

Le fichier esp32_s3_ai_camera_vv.ino de la branche locale de suivi CYCLOPE_GEN3_ESP32CAMSW, révision 756007d, demande XCLK à 20 MHz et JPEG XGA (lignes 83 à 88). Les lignes 254 et 255 visent 640 × 640. La route HTTPS appelle le recadrage ligne 480 puis envoie le JPEG et attend encore 200 ms ligne 526. La route HTTP envoie le tampon brut ligne 235 et attend également 200 ms. Distinguer les deux routes dans les essais. L’écart d’horloge avec les simulations caméra de 24 MHz doit être traité avec le brochage de H16.

Le [module C++11](cadence.hpp) propose une vérification d’échéance avant acquisition. L’appeler depuis une tâche unique avec une horloge monotone sur 64 bits. Sur ATTENDRE, utiliser une attente interruptible puis réévaluer les autorisations. Sur INTERDIT ou HORLOGE_INVALIDE interrompre la capture, exécuter l’arrêt sûr et invalider le flux. L’autorisation doit rester extérieure et verrouillée en cas de panne. Le module ne commute aucun GPIO et ne borne pas une écriture réseau bloquante. Prévoir un délai maximal indépendant, la libération de tous les tampons, l’arrêt prioritaire et la détection des images périmées côté téléphone.

[Tests sur poste](test_cadence.cpp) et [résultats](cadence.csv). À 23 ms d’activité simulée la boucle actuelle plafonne à 4,48 départs/s. Le module atteint 5 départs/s dans une horloge idéale sur deux heures sans retard injecté. Si chaque tour prend 248 ms, il plafonne à 4,03. Aucune trame n’est générée ni reçue dans cet essai. La correction de cadence augmente l’activité si on ne réduit pas d’abord les durées, d’où le contrôle thermique concomitant. Pas de modification de la branche logicielle ni de validation sur ESP.

Exécuter python3 autonomie.py, python3 enveloppe.py, puis compiler test_cadence.cpp avec g++ -std=c++11 -O2 -Wall -Wextra -Werror -pedantic -fsanitize=undefined. Les résultats matériels à fournir seront les horodatages de capture, d’encodage, d’envoi et de réception, le taux de trames valides, le courant à la batterie et les températures simultanées pendant deux heures. Aucune nouvelle variante de schéma, de placement ou de routage dans ce lot.
