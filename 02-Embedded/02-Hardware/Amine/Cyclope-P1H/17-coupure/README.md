# H17 · Coupure du 3,3 V et retours caméra

**Décision.** Écarter la réserve dédiée caméra avec les liaisons directes H16 et écarter le LM66100 seul comme garantie de coupure. Poursuivre la protection commune en donnant la priorité à une alerte en amont du TPS63802 et à la réduction matérielle de la charge. Ne pas ajouter ces composants à la BOM produit. Les 96 cas LTspice incluent des essais en échec.

[Bilan](bilan.txt) · [Retours](communH17.csv) · [Source et défaut](sourceH17.csv) · [Courant inverse](diodeH17.csv) · [AMDEC](AMDEC.csv) · [Schéma du témoin écarté](Reserve.pdf)

## 1. Étendre H15 à l’ESP

Les TLV755P reprennent les modèles TI de H15, résistance de distribution 250 mΩ, 1 µF par sortie, 100 nF par charge. Le banc démarre les LDO ensemble à vide pour créer un état initial. Seule la perte de source est étudiée. La source commune chute de 3,3 à 0 V en 2 µs à partir de 2,1 ms, puis revient à 5 ms. La variante directe impose une limite de ±2 A à la liaison. Les autres liaisons protégées supposent une diode idéale de 25 mV et 60 mΩ, sans délai inverse. Toutes les variantes ont 34 µF effectifs cumulés. La répartition est de 24 + 10 µF si la caméra est séparée et 31 + 3 µF si la réserve est commune.

La charge caméra de 122,5 mA tombe en veille après 0,1 µs et un délai de 1, 5 ou 20 µs. Les EN sont commandés bas indépendamment du firmware selon H15. L’arrêt mémorisé est imposé par les sources du banc. La charge ESP de 200 ou 500 mA descend à 1 mA après environ 2 ou 50 µs supplémentaires. Le second cas maintient aussi les onze retours DVP actifs. Ni le délai de réduction de courant ni le niveau des sorties après reset ne sont établis par une mesure.

|Topologie|Réponse ESP rapide, cas satisfaisants sur 6|Réponse lente et DVP maintenu, sur 6|
|---|---:|---:|
|0 · Bus commun direct|0|0|
|1 · Réserve protégée caméra seule|0|0|
|2 · Réserve commune protégée idéale|5|0|
|3 · Idem avec ouverture DVP idéale au défaut détecté|5|0|

Les quatre commandes relâchées sont représentées par des rappels de 2,2 kΩ vers DOVDD et des clamps de 0,3 V + 50 Ω. Les onze sorties hautes utilisent 100 Ω chacune et une limite arbitraire de 8 mA par broche. Les 88 mA observés sont la saturation du modèle. Aucune valeur admissible d’injection n’est supposée. MCLK isolée, USB, I²C de gestion et protections internes réelles sont exclus.

Le filtre contrôle les rails jusqu’à la réaction, le maintien ESP ≥3 V jusqu’à 50 µs après celle-ci, la tension inverse sous 0,3 V, l’injection simulée sous 1 µA par groupe, le passage sous 100 mV dans l’ordre cœur, analogique, E/S et l’absence de reprise des sorties au retour du bus. Les [50 µs de la fiche ESP32-S3, tableau 2-13](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) qualifient le temps bas de CHIP_PU. Exiger en plus le maintien du rail pendant cette fenêtre est une hypothèse conservatrice de vérification. Il reste à démontrer le vrai signal CHIP_PU, la coupure de MCLK et le maintien de RESETB avant perte du cœur.

**Exemple de lecture.** À 500 mA, réaction à 5 µs et défaut prolongé, la tension ESP passe sous 3 V après 2,75 µs avec la [réserve caméra](trace1.csv) et 14,89 µs avec la [réserve commune](trace2.csv). Dans le premier cas DOVDD alimente l’ESP, dans le second la tension passe encore trop tôt sous 3 V pour notre filtre. Les traces donnent le temps depuis la panne en µs, les tensions en V et les courants vod et vdvp en A. Les autres traces concernent le [direct](trace0.csv) et la [coupure DVP](trace3.csv).

## 2. Pourquoi le choix de la diode ne suffit pas

Le [LM66100DCKR](https://www.ti.com/lit/ds/symlink/lm66100.pdf) a une limite continue de 1,5 A. La limite impulsionnelle de 2,5 A est soumise à une durée et à un rapport cyclique. Le temps de coupure typique de 2 µs à 3,6 V ne protège pas de tout défaut de même durée. CE est reliée à la sortie pour activer le blocage inverse.

- **18 cas de rampe imposée.** 80 mΩ de source, 10/34/68 µF en aval, 200 ou 620 mA. Résistance apparente du modèle de 100 à 101 mΩ à l’arrondi. Sept cas franchissent 2,5 A en inverse ou à la remontée. Les valeurs au-delà des limites ne prédisent pas le courant physique. Un essai ne retrouve pas 3,2 V à 1,99 ms. Le drapeau retour_3V2 garde cet écart visible.
- **24 cas avec capacités réparties.** 24 µF en sortie de conversion et 10 µF en aval. Source idéale limitée à 1,3 A et résistance 20 mΩ. lost=0 retire la source, lost=1 ajoute 1 Ω de défaut, lost=2 ajoute 100 mΩ. À 3,3 V et 620 mA, le LM donne respectivement 3,145 / 2,820 / 2,128 V minimum pendant les 5 premières µs. À 100 mΩ, la pointe inverse simulée atteint 4,445 A. À 3,094 V en entrée, même la perte sans court-circuit passe sous 3 V avec 620 mA. Ce point bas est une sensibilité inspirée du creux H07. Il ne représente pas une cosimulation du convertisseur. Une valeur négative dans reverse signifie que le courant est resté direct.
- **Dimensionnement par charge.** Pour la [borne idéale](reserve.csv), Q = (Iesp + 0,1225) × délai + Iesp × temps de délestage + 0,001 × reste de la fenêtre de 50 µs. Avec 3,15 V au déclenchement, 500 mA et 5 µs de réaction, la capacité minimale Q/0,15 vaut 27,74 µF en délestant après 2 µs et 187,42 µF après 50 µs. Ces bornes négligent l’ESR, les appels transitoires et les pertes inverses. Une augmentation aveugle de la capacité accroît aussi l’appel au démarrage.

L’alerte sur SYS doit précéder la chute du 3,3 V pour une extinction commandée. Un court-circuit aval peut rendre ce délai nul. Vérifier séparément la limitation de courant, l’absence d’injection et le redémarrage verrouillé, même quand la séquence nominale est physiquement impossible. Ne pas considérer les seuils de détection comme validés avant les essais radio.

## 3. KiCad et catalogue

[Relevé JLCPCB](catalogue.csv) de trois références. LM66100 C2869734, MAX40200 C2649430 et TPS2116 C3235557. Les deux dernières sont uniquement des pistes de comparaison, sans validation ni sélection. Le témoin LM avec découplages C52923 et C45783 représente 0,126 à 0,235 USD et environ 28,16 mm² de placement. Vérifier les capacités effectives et éviter de compter deux fois les capacités H07/H15. Le port J0 n’est pas physique.

[ERC](erc.rpt) avec **une erreur conservée**. KiCad signale la sortie drain ouvert ST à la masse du port virtuel. La table des broches TI recommande précisément GND si ST est inutilisée. Le rapport reste en échec avec cette modélisation. Aucune dérogation produit. [DRC](drc.rpt) sans écart géométrique ou de parité du témoin après espacement des condensateurs. Six connexions manquantes car la projection est non routée sur la cible unique 42 × 19 mm, quatre couches, deux passifs impériaux 0402 et 0805.

## 4. Reproduction

1. Reprendre les bibliothèques TLV75515P_TRANS et TLV75528P_TRANS préparées par [H15](../15-ldo/README.md). Télécharger le [modèle TI SLVMD40B](https://www.ti.com/lit/zip/slvmd40b). Lancer python3 modele.py chemin/lm.zip calcul. Vérifier la somme et le brochage CE GND IN NC OUT ST. Le modèle Final 1.10 ne couvre ni les fuites ni la température.
2. La bibliothèque TI appelle ZX absent de l’archive. Le fichier zx17.lib recrée la [fonction de résistance variable](https://fs-micro.com/post/show.html?id=696) pour la référence 1 Ω des deux instances. [Six contrôles](zxH17.csv) vérifient tension et sens du courant pour ±10 mA. Le modèle reste une adaptation. L’avertissement LTspice sur le coefficient d’émission de diode est conservé. Les itérations initiales peuvent nécessiter Gmin ou une montée progressive des sources. Les résultats avec relâchement des tolérances en cours de calcul sont rejetés.
3. Depuis H17, exécuter generer.py et bilan_charge.py avec Python 3. Copier les quatre .cir et zx17.lib dans calcul. Lancer LTspice 26.2.1 en mode -b sur chaque fichier. Rapatrier les logs en normalisant les chemins et fins de ligne. Exécuter python3 -B controle.py calcul/communH17.raw avec NumPy. Le lecteur de mesures reste celui de P1G/05-verrou. Unités SI sauf indication explicite.
4. Sous KiCad 9.0.8, lancer schema.py puis placement.py. Le script attend le diagnostic ST déjà décrit. Les fichiers d’origine et le routage produit sont inchangés. Aucun essai physique effectué.
