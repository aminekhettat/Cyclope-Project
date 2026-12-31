# H54 · Configuration de B2 et de la liaison de service

**Option retenue pour les essais d’intégration** sous réserve du brochage complet. Le point faible de H51 est le partage de l’entrée de réception UART0 avec B2. Le [module ESP32-S3](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) expose GPIO44 sur sa broche 36. Les deux modes sont exclusifs. Conserver l’USB natif sur GPIO19 et 20 pour le flash et le débogage. B1 et le secours AXP ne passent pas par ce sélecteur. R33 est retirée du trajet RESETB dans cette proposition. On évite ainsi d’ouvrir cette commande au cours d’une intervention. La tenue de RESETB pendant les défauts reste à démontrer séparément.

|Configuration|R21 sur GPIO44|R34 entre B2 et GPIO44|R33 entre TP1 et GPIO44|Accès|
|---|---|---|---|---|
|Produit|4,7 kΩ à V33|1 kΩ|Non montée|B2 sur TP8, TP1 isolé. Utiliser USB.|
|Maintenance série|4,7 kΩ à V33|Non montée|0 Ω|TP1 avec sortie du banc 3,3 V via 1 kΩ, B2 indisponible.|
|Deux résistances présentes|4,7 kΩ|1 kΩ|0 Ω|Refus de montage, erreur de niveau possible sur appui.|
|Deux résistances absentes|4,7 kΩ|Non montée|Non montée|Touche et réception absentes, rejet au contrôle fonctionnel.|

Configurer hors tension. Contrôler à l’ohmmètre les ponts et la masse commune avant connexion du banc. Le pilote de test doit rester en haute impédance tant que V33 est absent. Le niveau d’entrée hors alimentation, les impulsions ROM et les courants de retour nécessitent un essai réel. La TVS [D7](https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf) reste côté contact. L’accès interne de service doit être protégé pendant la manipulation.

## Résultats LTspice

[Extraction](bilan.txt). Huit bancs et 534 conditions, en comptant les variantes de référence rejouées. Modèles de résistances, contact et source de Thévenin. Seuils [ESP32-S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) de 0,25 et 0,75 fois VDD. Pas de modèle interne du processeur, du convertisseur série ou de décharge IEC. Les contacts et rappels internes balaient des hypothèses, sans probabilités de panne.

- [Conflit initial](service.csv) et [fronts de référence](uart.csv). Avec un pont quasi nul vers la touche et une sortie de banc modélisée à 20 Ω, un appui face au niveau haut donne jusqu’à 163 mA théoriques. La limitation de courant de l’adaptateur réel est inconnue. Ce cas ne doit pas être reproduit en court-circuit sur banc.
- [Comparaison à 10 kΩ](b2.csv), [erreur de montage](conflit.csv) et [temps](tempo.csv). Le rappel de 10 kΩ en présence d’une résistance interne supposée de 30 kΩ à la masse peut perdre la garantie haute de 8,8 mV. Une résistance série de 1,5 kΩ déjà au catalogue de la carte était économique, mais échoue au niveau bas avec le nouveau rappel de 4,7 kΩ et un rappel haut parasite.
- [Rappel de 4,7 kΩ](robuste.csv). À 3 et 3,6 V, contact 10 Ω, résistances à ±1 %, fuites ou rappel parasite de 30 kΩ, les 32 coins avec R34 de 1 kΩ donnent des marges minimales de 144 et 339 mV. Jusqu’à 716 µA pendant le maintien. Le cas à 22 Ω présente une meilleure marge logique mais limite beaucoup moins le courant en cas de configuration accidentelle en sortie.
- [Modes de service](mode.csv) et [chronogrammes](front.csv). À 115 200 bit/s, charge de 30 à 300 pF, source de 3,3 V via 1 020 Ω et R34 ouverte, franchissements au plus tard 0,651 µs à la descente et 0,367 µs à la montée pour une demi-période de bit de 4,34 µs. Marge statique minimale de 211 mV avec le pilote protégé. Ces essais ne couvrent pas les débits de flash rapides.

## Validation KiCad et nomenclature

[Feuille de banc](Signal.pdf) · [Projet de contrôle](KiCad/Signal.kicad_pro) · [ERC](erc.rpt) · [DRC](drc.rpt) · [DRC exploratoire à 0,20 mm](drc-020.rpt). J0 est la frontière logique, sans composant supplémentaire. Les cinq empreintes de composants et les deux points de test sont projetées temporairement sur quatre couches dans le contour initial. Dix-sept connexions de broches vérifiées, aucun écart ERC, géométrique ou de parité. Neuf liaisons ouvertes attendues sur le bloc sans pistes. Aucune carte auxiliaire, aucune modification du schéma ou du routage produit.

[Projection des 105 pièces montées](projection.csv) et [47 fiches JLCPCB](catalogue.csv). Les 47 références sont indiquées en stock lors du relevé. La résistance de 1 kΩ ajoute un code par rapport à H51. La position optionnelle R33 de 0 Ω est non montée en produit et utilise le code déjà employé par R32. Les montants de 9,96 à 16,33 USD sont une somme de bornes de prix du catalogue, hors PCB, assemblage, stock réservé, batterie, optique et compléments de sécurité. Cette liste reste impropre à la commande. Le prix indicatif de placement.py inclut aussi le composant de service à titre de comparaison.

Rejouer les huit .cir sous LTspice, puis python3 -B controle.py. Pour rafraîchir la consultation publique, utiliser python3 catalogue.py avec un répertoire de cache neuf et python3 disponibilite.py. Pour le contrôle KiCad, lancer python3 schema.py puis python3 placement.py. Le témoin P1E est intact.

## Contrôle de la sérigraphie sur la projection

Tous les composants, R33 non montée comprise, et les deux points de test ont leur référence complète sur F.Silkscreen. Vérification des sept [champs relus](serigraphie.csv) dans la carte temporaire après sauvegarde. Hauteur nominale 1 mm, trait 0,15 mm. Le [rendu KiCad avec retrait des ouvertures de masque](etude.svg) montre les sept repères sans texte de signal. La couleur affichée par KiCad est celle de la couche, la sérigraphie demandée au fabricant sera blanche. Ce dessin de travail ne représente pas encore le circuit complet. Les mentions produit seront réparties après routage.

Deux [écarts de parité initiaux](avant-parite.rpt) provenaient de TP1 et TP8, considérés comme des composants à acheter côté schéma alors que les empreintes sont de simples pastilles. Leurs symboles sont désormais exclus des achats et restent inclus au circuit. Le [rapport final](verification.txt) confirme la correction sans dérogation.
