# H337 · Coupure unique sur le rail V33

Le graphe est extrait du cuivre de H333 après remplissage dans une copie temporaire. Chaque métallisation est retirée séparément du parcours entre les couches. Le calcul vérifie la présence de toutes les pastilles au départ et après chaque rétablissement. Les anneaux restent conducteurs sur leur propre couche. Le scénario représente la perte complète de conduction verticale, sans fissure progressive ni ouverture de la piste voisine.

Le tableau AMDEC indique la continuité depuis U3.6. Une continuité conservée ne garantit ni la tension ni la stabilité de la régulation après panne. Examiner séparément R9 ouvert, la perte de la piste FB, la perte du retour de R10 et une dérive du convertisseur. Le [risque documenté en H284](../284-retour/README.md) reste ouvert tant que la réaction du convertisseur et la protection des charges ne sont pas démontrées.

## Diagnostic de H333

Les [27 ouvertures](Coupures.csv) affectent chacune au moins un contact parmi les 41 de V33. Le [tableau AMDEC](AMDEC.csv) distingue les trois pertes suivantes. Les numéros sont les indices de l’essai sur H333.

| Indice | X et Y en mm | Effet de la perte de métallisation |
|---|---|---|
| 13 | 109,949 et 77,089 | Seule R9.1 est isolée. Le WROOM reste alimentable. |
| 1 | 115,125 et 80,660 | 37 contacts isolés dont R9, U4, C10 et C11. C8 et C9 restent avec U3. |
| 18 | 88,250 et 65,631 | Seule l’alimentation U4.2 est isolée. Vérifier la réinjection par les signaux. |

**Le cas 13 bloque la qualification de sécurité.** La [fiche TI, page 6](https://www.ti.com/lit/ds/symlink/tps63802.pdf#page=6) donne un seuil de détection de surtension en sortie compris entre 5,5 et 5,9 V. Sa limite basse dépasse de 1,9 V la [limite absolue de U4, page 27](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf#page=27). La perte de retour peut entraîner une commande excessive. Le calcul de connexité ne prédit pas la tension réellement atteinte. Le MAX811T et la décision logicielle ne bornent pas cette tension.

Pour une révision ultérieure, comparer une prise de tension directe en amont et une liaison redondante sans point de rupture vertical commun. Une redondance de vias seule ne couvre pas la rupture du composant R9. Qualifier une limitation indépendante si la réponse intrinsèque reste insuffisante. Évaluer les cas R9 ouvert, FB interrompu et masse de R10 ouverte sur modèle de défaut puis sur charge factice protégée après autorisation. Ne pas exposer U4 à cet essai.

Reproduire avec `python3 cpu.py defauts python3 coupures.py` en environnement jetable. [Journal](ChargeCPU.csv).
