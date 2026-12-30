# Fonctions, modèles et essais d’acceptation

Le porteur demande une scène récente et une confirmation accessible. Le chargeur intervient hors port. Le récepteur externe doit signaler toute perte de service. La matrice Mesures/CycleV.csv associe chaque exigence mécanique, électrique ou logicielle à sa fonction, aux blocs, aux risques, aux pièces P1E, au protocole et aux modèles partiels de cette fonction. Les indices V renvoient à Entrees/06-Tracabilite.csv. Une ligne de simulation ne vaut pas acceptation de l’ensemble des exigences associées.

|ID et agent|Action, objet, lieu et moment|Résultat utile et effet indésirable|Preuve numérique et épreuve restante|
|---|---|---|---|
|F1 · J1, U2, chargeur|Limiter l’énergie de la source à l’insertion et charger le pack hors port|Recharge à l’arrêt. Risque de point chaud et de reprise en faute.|Branchement, Rampe, USB, OV, Humidite, Verrou, ChargeLineaire. V1 sur émulateur avec défauts puis V9a.|
|F2 · verrou et U3|Convertir VSYS lors d’une demande volontaire|3,3 V stable. Risque de rebouclage ou de saturation de L1.|Inhibition, Source et conversion TPS63802. V2 au module entre 3,0 et 3,6 V sous 858 mA, PG bloqué inclus.|
|F3 · séquenceur et caméra|Polariser, synchroniser puis recadrer la scène au début et pendant le flux|Image 640 × 640 exploitable. Risque de surtension et de perte de champ.|Camera, CourtCore, Sequence, GPIO. V3 sur charges, puis mire et vérification du cadrage utile.|
|F4 · ESP et récepteur|Transmettre et dater la dernière scène en marche|Assistance récente. Risque d’annonce périmée ou de chauffage radio.|Radio, Fraicheur, Silence. V4 en rotation, pertes, réordonnancement, coupure complète et reconnexion.|
|F5 · enveloppe et surveillance|Distribuer la chaleur et interrompre les apports en charge et en marche|Protection contre le contact chaud. Une coupure précoce supprime le service.|thermique, DeuxHeures, Sonde. V5 et V5a avec CPU figé, sonde décollée et thermométrie indépendante.|
|F6 · pince et coque|Positionner et protéger le système sur chaque branche|Visée tenue sans intrusion. Les efforts peuvent comprimer la cellule ou contraindre la nappe.|Volume, Vibration, Joint et JointRevise. V6a, V6b et V9a, contrôle optique et continuité après vieillissement.|
|F7 · logique permanente|Couper et désarmer la conversion sur arrêt ou faute|Pas de reprise spontanée. Une alimentation de veille consomme du courant.|Cable, Temoin, Memoire, Coupure, Etirement, Vidange et Rearmement. V7 chronogrammes, courant résiduel, défaut maintenu puis ordre neuf.|
|F8 · boutons et retour|Traduire un geste du porteur en une seule commande au repos et en marche|Utilisation sans vision. Effort parasite et confusion entre marche et arrêt.|Gestes et Rearmement. V8a sur maquettes gauche et droite, mesure d’effort et confirmation hors réseau.|
|F9 · poste de service|Contrôler la révision, programmer et récupérer volontairement sur banc|Réparabilité sans démarrage par câble. Le port peut réalimenter les domaines arrêtés.|Gestes, GPIO, compilation, ERC et DRC. V9 sur carte vierge et programme invalide, retrait brutal et reprise filaire.|

## Nouveaux contrôles à inscrire au dossier de définition

|Extension|Responsabilité principale et interfaces|Critère vérifiable|
|---|---|---|
|F1-E · Humidité et charge|Électronique avec coque et utilisateur|Aucune charge sur condition humide détectée. Aucune dissipation dangereuse côté connecteur, y compris en amont de U2.|
|F3-E · Court-circuit du régulateur|Électronique avec fournisseur caméra|Sous défaillance unique, aucune excursion au-delà des limites du module sur les trois rails et les signaux.|
|F4-E · Péremption|Logiciel ESP et contrat récepteur|Alerte accessible même si le réseau devient silencieux. Aucune restitution périmée.|
|F5-E · Dissipation|Thermique avec électricité, logiciel et CAO|Deux heures de fonctionnement nominal dans toutes les conditions de port spécifiées, températures de contact et pack conformes. Arrêt autonome en défaut.|
|F6-E · Étanchéité|CAO avec F1 et fabrication|Témoins secs, fonctions conservées après projections, sueur, cycles et vibrations selon protocole à figer.|
|F6-G · Encombrement|CAO avec fabrication et fournisseur pack|Aucune interférence aux tolérances, pack sans compression, champ et dégagement antenne conservés.|
|F6-V · Vibrations|CAO avec optique et firmware|Zéro décrochage, interruption ou commande parasite. Dérive angulaire sous la limite déduite de la mire recadrée.|
|F7-E · Mémorisation|Électronique avec F2 et F8|Aucun redémarrage après une faute qualifiée ou un câble. Défaut prioritaire même si une demande arrive simultanément.|
|F9-E · Service volontaire|Fabrication avec embarqué|Programmation possible sur carte vierge. Câble seul sans effet. Retrait du moyen d’autorisation suivi du retour au repos.|

Mesures/Gestes.csv croise état initial du bouton, câble, défaut, cavalier et durée du premier geste. Le geste d’arrêt forcé est émis uniquement si la marche est active à 2,5 s. Le test vérifie l’unicité du départ et l’arrêt final. La simulation ne modélise pas encore le menu, la mémoire flash, les durées réelles de boot, le retour tactile ni le courant de l’outil de programmation.
