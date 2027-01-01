# H105 · À quel moment isoler la vidéo de l’OV3660 ?

**Décision de banc.** Tester les trois OE actifs hauts des TXU0104 sur le RESETB physique commun au capteur, au drain de GPIO12 et au transistor KILL de [H60](../60-autorisation/README.md). Conserver le rappel de 1,5 kΩ vers DOVDD commuté, la porte XCLK sur RUN, le rappel de RUN et la commande PWDN. Aucun ajout à la projection H103. Le changement de connexion reste à qualifier. Le schéma produit est intact.

[Délais](delais.csv) · [Pannes](defauts.csv) · [Défauts de broche](autorite.csv) · [Banc logiciel](coupure.hpp) · [AMDEC](AMDEC.csv)

## 1. Arrêt prévu

Dans le premier [banc LTspice](oeH105.cir) à chronologie comprimée, RUN monte à 1 µs, Q2 à 2 µs et le drain de reset est relâché à 3 µs. GPIO12 redemande le reset à 5 µs. Les deux sorties de bascule retombent à 6 µs. Les intervalles entre commandes servent à séparer les événements. Conserver les temporisations réelles du [contrat H60](../60-autorisation/interface.md).

|Commande des trois OE|État au premier front puis au deuxième avant libération de GPIO12|Estimation de libération des sorties après ordre de reset|
|---|---|---:|
|RUN|Actif puis actif|1 053 à 1 058 ns|
|Q2|Inactif puis actif|1 053 à 1 058 ns|
|RESETB|Inactif puis inactif|50 à 68 ns|

L’écart proche de 1 µs provient du décalage imposé entre l’arrêt logiciel et la remise à zéro des bascules. Les deux premières variantes ne réagissent pas à GPIO12 seul. Avec RESETB, l’autorisation des trois circuits suit aussi le transistor KILL et ne nécessite aucune nouvelle sortie du WROOM.

**Limites des 48 scénarios.** DOVDD de 2,70 ou 2,884 V, 1,5 kΩ ±1 %, hypothèse de rappel interne haut de 10 ou 100 kΩ, 40 ou 150 pF, drain à 20 ou 65 Ω. Pour les trois OE sur RESETB, ajouter 10,5 pF et balayer les fuites cumulées de −0,3 à +6 µA. Le maximum bas est de 138,1 mV et le minimum haut à 4,9 µs de 2,690 V. Le franchissement potentiel de 1,08 V précède le repère de 80 % du reset de 74 à 266 ns. Maintenir la capture inhibée pendant toute l’initialisation. Les repères de 20 et 80 % correspondent aux rampes étudiées. Le [tableau 8-4 OV3660](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) ne garantit pas ces seuils à DOVDD de 2,8 V.

Les [caractéristiques du TXU0104](https://www.ti.com/lit/ds/symlink/txu0104.pdf) fournissent les repères de Schmitt aux points voisins. La libération estimée ajoute 48 ns après le passage à 0,56 V, par sensibilité au délai OE vers B publié à VCCA de 2,5 V ±0,2 V. Les 68 ns ne sont pas une garantie à 2,8 V. Seule la commande externe est simulée ici. Au banc, contrôler l’impédance de chacune des onze sorties, avec une charge de mesure adaptée, avant de fixer le délai. Un niveau bas seul ne prouve pas une haute impédance.

## 2. Perte de rail et défauts de commande

Le [second banc](pertesH105.cir) reprend les deux bascules H60 et les scénarios H96 de perte IO, AV ou de retrait EN, avec deux dispersions. Il ajoute les charges de trois OE et leurs rappels internes de 5 MΩ typiques. Les modèles MOS élémentaires donnent des avertissements de géométrie. Les défauts débutent à 5 µs. Le retour des rails est terminé à 32,01 µs. L’observation à 33 µs précède les fronts suivants.

- GPIO12 relâché, OE reste bas dans 2 cas sur 12, ceux où EN a effectivement effacé les deux bascules. Après retour de IO ou AV, l’autorisation peut rester ou redevenir haute sans nouvelle demande.
- GPIO12 imposé bas à 7 µs et maintenu, OE est bas dans 12 cas sur 12, même après deux nouveaux fronts. Les 2 µs sont une injection d’essai, sans preuve du temps de détection par le processeur. GPIO11 est volontairement maintenu haut. XCLK revient haut dans 10 cas sur 12 malgré OE bas. Il faut donc aussi couper l’horloge et annuler RUN.
- EN bas ne représente pas un effondrement réel du cœur avec EN encore haut. Une chute de V33 invalide aussi les hypothèses sur les GPIO et les bascules. La fiche du traducteur spécifie un isolement sous 100 mV sur un rail si l’autre reste valide. La transition intermédiaire et la reprise exigent un contrôle physique. Ni la perte isolée du cœur ni celle de V33 ne sont qualifiées ici.

Le [troisième banc](arbitreH105.cir) applique 16 scénarios. Le drain ouvert défaillant laisse le reset haut sans KILL. Le blocage à zéro interdit le démarrage. Une liaison parasite de 100 Ω au rail et un rappel matériel bas modélisé à 5 Ω peuvent conduire 29,59 mA depuis la source malgré un niveau logique bas. Ce cas virtuel ne constitue pas un essai à reproduire par court-circuit sur module. Qualifier les limites de courant avant tout essai de défaut.

## 3. Allocation au logiciel

Sur la branche fonctionnelle CYCLOPE_GEN3_ESP32CAMSW, la séquence de banc doit acquérir l’exclusivité des GPIO et interdire tout nouveau départ. À l’arrêt normal, terminer la trame, utiliser [H90](../90-repos/README.md) si le module est qualifié et si les rails sont valides, puis appliquer le reset physique. En défaut, sauter les échanges optionnels. Vérifier la libération de la vidéo, arrêter GPIO11 bas, relâcher PWDN, ramener GPIO38 bas, puis couper et vérifier le cœur, AV et IO dans cet ordre. Chaque action doit avoir une échéance bornée. Journaliser les échecs et refuser le réarmement automatique.

Le [banc C++](essais.cpp) parcourt 16 384 combinaisons d’échecs des 14 commandes, trois scénarios de lecture des rails et deux motifs d’arrêt. Les 98 304 scénarios vérifient l’ordre, la remontée des erreurs et le maintien des commandes obligatoires après une panne. Une seule combinaison représente le succès nominal intégral. La compilation Xtensa produit 247 octets de code pour l’adaptateur testé. Il manque le raccordement des opérations physiques, le test des échéances et la preuve sur carte. Aucun firmware déployé.

## 4. Reproduire et vérifier

Lancer autorisation.py, defaut.py et verrouillage.py avant les trois fichiers cir sous LTspice 26.2.1. Exécuter controle.py et comparer à verification.txt. Lancer bash test.sh avec g++ et xtensa-esp32s3-elf-g++ disponibles, puis comparer à essais.txt. Les scripts contrôlent les tensions stationnaires et la montée RC par calcul indépendant.
