# H62 · Régulation caméra et surveillance programmable

**Décision.** Conserver les résultats du démarrage séquencé. Ne pas intégrer les deux LDO TPS7A20 et le superviseur TPS389006 comme architecture de série. Les essais montrent des risques de courant inverse et une marge insuffisante entre détection locale et tension à la caméra. Le superviseur augmente aussi le coût de la carte. La consigne de référence reste 2,8 V. La variante à 2,85 V n’est qu’une comparaison.

[Critères préalables](exigences.md) · [Interface matérielle et firmware](interface.md) · [AMDEC](AMDEC.csv) · [Budget](budget.csv) · [Changements proposés](delta.csv)

## 1. Comparatif avant implantation

Les deux LDO commandés remplaceraient U151 et U152 et les deux sorties ALDO correspondantes. Les condensateurs d’entrée et de sortie restent présents. Les capacités CT disparaissent. Le cœur reste sur TLV75515P avec la diode d’entrée H48. Le superviseur ne remplace ni les mesures amont ni l’arrêt matériel du cœur.

| Candidat | Observation discriminante |
|---|---|
| [TPS650330-Q1](https://www.ti.com/lit/ds/symlink/tps650330-q1.pdf) et [TPS650350-Q1](https://www.ti.com/lit/ds/symlink/tps650350-q1.pdf) | Leur premier convertisseur demande au moins 4 V. L’architecture complète de référence ne fonctionne donc pas directement sur V33. Aucun mode de contournement qualifié ici. |
| [TPS7A26](https://www.ti.com/lit/ds/symlink/tps7a26.pdf) | Le seuil descendant PG peut atteindre seulement 84 % de la consigne. À 2,8 V cela donne 2,352 V. |
| [TPS7A96](https://www.ti.com/lit/ds/symlink/tps7a96.pdf) | Entrée de seuil réglable de 190 à 210 mV à la montée, avant hystérésis et tolérances du pont. Cette dispersion seule excède la marge disponible. Prix indicatif supérieur à 8 USD par voie. |
| [TLV755P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) | Disponible en 2,8 V et 1,5 V. La précision annoncée est conditionnée par le boîtier, la température, la charge de référence et la tension d’entrée. H15 et H48 restent les témoins. |
| [TPS7A20](https://www.ti.com/lit/ds/symlink/tps7a20.pdf) | Précision de ±1,5 % pour les références IO et analogique testées à partir de VOUT nominal + 300 mV et de 1 à 300 mA. Pour le cœur à 1,5 V, ±30 mV en DQN ou ±40 mV en DBV. |
| [TPS389006ADJRTER](https://www.ti.com/lit/ds/symlink/tps389006.pdf) | Six voies, deux comparateurs rapides par voie, lecture ADC et NIRQ à drain ouvert. Les tables 12-1 et 12-2 imposent de reprogrammer les valeurs de démarrage avant emploi. La fonction de surveillance n’est pas autonome sur une carte vierge. |

Le [relevé JLCPCB](catalogue.csv) indique le TPS7A2028PDBVR C2869847 indisponible. Le C2873380 en DQN offre la consigne demandée. C2866495 en DBV est à 2,85 V. Aucun achat ni changement de consigne. La variante de départ H60 compte 114 poses et 48 codes. Avec NIRQ, son découplage, la liaison vers CLR, le filtre 47 kΩ et 100 nF sur D2 et les suppressions CT, le minimum passe à 117 poses et 49 codes. La colonne coût ne comprend pas les éventuelles résistances d’adresse, protections supplémentaires, adaptations du bus et restrictions de stock. Vérifier l’adresse et les broches auxiliaires avant chiffrage définitif.

En 2,8 V, l’estimation est de 21,76 à 31,42 USD contre 10,95 à 18,10 pour H60. Le superviseur seul représente 7,78 à 8,21 USD. La ligne TLV est une comparaison de prix. Aucun gain de place n’est revendiqué sans placement. Le courant de veille du moniteur, 200 µA typiques annoncés, ajouterait environ 4,8 mAh par jour sur son rail s’il reste dans cet état. Cette valeur ne représente pas le courant batterie.

## 2. Fenêtre de tension à la caméra

[Calcul exhaustif des seuils](fenetres.csv). Les tables 7.5, 8-89 et 8-90 donnent la plage et le pas. Utiliser l’échelle 4 sur les trois voies pour traiter aussi la surtension du cœur au-dessus de 1,475 V. Balayer les valeurs de 0,8 à 5,5 V par pas de 20 mV. Les colonnes de code indiquent l’indice depuis 0,8 V, à confirmer sur silicium. Retenir la paire qui maximise la plus petite marge dans chaque direction. Une ligne en échec contient encore le meilleur compromis numérique.

Pour une alarme basse, retrancher au seuil l’erreur du comparateur, la chute I × R et la limite de service. Pour la libération, retrancher à la tension minimale locale le seuil majoré de son erreur et de l’hystérésis. Pour l’alarme haute, considérer la tension maximale à vide et inverser les inégalités. Le calcul ne crédite aucune compensation de nappe. L’erreur HF vaut ±7,5 mV à 1,44 V et ±0,6 % à 2,72 V. Le chiffre de ±6 mV ne couvre pas ces tensions.

- À 2,8 V avec seuil IO à 2,72 V, le budget statique de détection est de 2,656 mV pour 80 mΩ à 12,8 mA. Il devient négatif à 294,212 mΩ. Un seuil à 2,74 V demanderait jusqu’à 2,77244 V pour libérer le défaut, au-dessus du minimum local garanti de 2,758 V.
- À 2,85 V avec seuil IO à 2,74 V, la marge statique atteint 19,794 mV à 294,212 mΩ. L’entrée doit rester au-dessus de 3,15 V et la nappe et le module doivent accepter la consigne.
- À 1,5 V, un seuil à 1,44 V laisse 7,5 mV pour le chemin électrique et la dynamique. À 80 mA le plafond statique est de 93,75 mΩ. À 80 mΩ il reste 1,1 mV. Passer à 1,46 V peut bloquer le démarrage. La résistance doit inclure contacts, cuivre chaud et retour de masse commun. Mesurer les deux extrémités sous charge avant tout arbitrage.
- Les limites de tension sont celles de H49. Confirmer la compatibilité module et nappe, la chute de masse et les niveaux logiques. La tension de service et la limite de dommage du capteur sont distinctes.

## 3. Simulations LTspice

[48 transitoires de régulation](rails.csv). Les sorties restent dans les intervalles pendant les fenêtres mesurées, y compris au saut de charge de 12,8 mA, 35 mA et 80 mA. Seuls les 24 cas aux sources de 3,3 et 3,2143 V conservent la marge d’entrée considérée pendant le creux. Les 24 cas à 3,094 et 2,95 V sont hors conditions de précision. La perturbation simultanée est volontaire et ne reproduit pas un protocole SCCB.

[Montée initiale](montee.csv). Les 48 cas franchissent les minima dans le bon ordre, mais les commandes suivantes à 500 et 900 µs sont déjà présentes avant que la voie précédente ne franchisse son minimum. [Nouveau banc](depart.csv) avec commandes à 0,1, 1,4 et 2,8 ms et détection du dernier franchissement. Les 24 cas satisfont les fenêtres mesurées. Les marges minimales avant la commande suivante valent 304,8 µs et 655,2 µs. Le cœur franchit 1,425 V au plus tard à 3,195 ms. Ce sont des essais d’alimentation. Le saut de charge à 4,5 ms est imposé par des sources de courant, sans commande du capteur. En usage, attendre la stabilité réelle puis respecter les délais de H60.

[48 défauts DOVDD](reprise.csv). Le modèle analytique de NIRQ impose le seuil descendant le plus bas puis une latence de 0,75 ou 5 µs. La fiche donne 750 ns en échelle 4 pour une excursion de 400 mV autour du seuil. Ce délai n’est pas garanti pour notre creux de 2,8 à 2,68 V. Le niveau d’alarme est ensuite relâché après le retour de la source. Les 48 cas restent inhibés sans nouvel ordre. Seuls 14 sur 48 mettent les trois signaux en sécurité avant 2,7 V. Aucun ne réussit avec une descente de 2 µs. Le banc force le déclenchement de NIRQ et ne simule ni BIST, ni filtrage interne, ni logiciel.

[48 effondrements du 3,3 V](inverse.csv). La section 6.3.7 du TPS7A20 limite le retour de courte durée à 5 % de 300 mA, soit 15 mA. La première fenêtre exploratoire commençait avant la fin de la montée. Les essais archivés vérifient la tension à 1,39 ms avant une coupure à 2 ms. Scénarios 0 à 3, respectivement arrêt anticipé de 600 µs puis chute en 2 µs, arrêt simultané en chute de 2 µs, arrêt simultané en chute de 200 µs, puis arrêt tardif après chute de 200 µs. Charges de 80 Ω et 100 kΩ. Le [contrôle de polarité](polarite.csv) isole les échantillons où la sortie dépasse l’entrée de plus de 1 mV. Six cas sur seize dépassent alors 15 mA avec le modèle TI seul. Les variantes avec une diode de sensibilité et une résistance de 0,5 ou 3 Ω donnent huit dépassements sur seize chacune. Les pics hors domaine ne constituent pas une estimation physique de tenue. Mesurer la charge réinjectée, la durée et les courants de chaque LDO sur prototype.

## 4. Reproduction

Exécuter python3 modele.py pour générer la variante de logique H60 et le départ espacé. Lancer les cinq fichiers .cir en mode batch sous LTspice 26.2.1, avec logique62.inc et les modèles locaux suivants dans le dossier du banc.

| Fichier | SHA-256 |
|---|---|
| triple15.lib, adaptation du TPS7A20 de [H15](../15-ldo/modele.py) | f3573355a77e0bfb4b9d0bf83d5df5e8b541734154e9dc8a88d920ca141b1281 |
| TLV75515P_TRANS.lib | da29f863afa4b2319a1597f9700053a7df002e03bdbac7741534891d4acb0197 |

Les journaux conservés permettent de rejouer python3 -B controle.py, python3 fenetres.py et python3 budget.py. Après simulation, exécuter python3 montee.py avec le répertoire des fichiers RAW en argument pour recalculer la montée et la polarité. Les 168 transitoires conservés utilisent des modèles nominaux à 27 °C. Les écarts de consigne injectés et les résistances de trajet sont des sensibilités, sans validation thermique ou statistique. Les modèles de transistors de la chaîne logique restent génériques. La séquence complète avec le firmware et la parité KiCad de cette hypothèse ne sont pas validées.
