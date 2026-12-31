# Reproduction de H35

Utiliser une copie de travail. Les scripts écrivent leurs résultats dans le dossier courant. Les deux originaux Blender sont ouverts en lecture. Les unités CAO sont en mm.

1. Relever les fichiers du 30 décembre comme dans H01. Exécuter python3 enveloppe.py avec le chemin du fichier Cyclope-batteries-P1-30dec.csv. Les deux calculs enveloppe.csv et pack.csv utilisent des sondes et un centrage différents.
2. Exécuter python3 catalogue.py avec un dossier temporaire pour les fiches publiques JLCPCB. Cette commande renouvelle le relevé. Document JST eACH-1.pdf SHA-256 d1f9e9375b1c0dfc4814d5f633997484d84da6c0b03f712104df3bbdf462131b. Document P9-JT-Thermistor.pdf b430302b8002752e077803c594dac29ce98e86361444394faba51096d723b266. Liens dans le rapport.
3. Exécuter python3 sonde.py puis python3 mf55.py avec le chemin de la fiche Shiheng en PDF. Le script contrôle son empreinte et appelle pdftotext. Exécuter LTspice 26.2.1 en mode -b sur mf55H35.cir. Normaliser chemins et fins de ligne du journal avant python3 controle.py. La valeur de pathcase suit les quatre courants dans l’ordre du rapport. Les valeurs 0, 1, 2 de age correspondent respectivement à −3 %, nominal et +3 %. Les huit coins croisent les courbes extrêmes, la tolérance de la résistance et les seuils thermiques.
4. Exécuter python3 generation.py. Copier le modèle TPS63802_TRANS.LIB de Cyclope-P1F/Complement dans le dossier de calcul. Son empreinte est celle de H07. Exécuter LTspice -b sur packH35.cir. La grille ordonne pathcase (60, 150, 460 mΩ hors faisceau) puis harness (30, 50, 70 mΩ). Le circuit regroupe ces résistances en série. L’inductance des fils et le comportement de la protection du pack ne sont pas représentés. Exécuter python3 traces.py avec le chemin du RAW binaire correspondant. Seuls les cas de 760 µs terminés sont exploités. En cours de calcul, le dernier est exclu. Après achèvement, vérifier les neuf lignes avec les mesures du journal complet.
5. Avec KiCad 9.0.8 et pcbnew, exécuter python3 charge.py puis python3 placement.py. Le premier régénère BQ et le second crée une copie temporaire de P1E. Les rapports du second sont filtrés aux erreurs. Comparer les ERC à H19 sans la date. Les deux exercices sont distincts et ne représentent pas un schéma global.
6. Avec NumPy, exécuter python3 trajet.py puis python3 synthese.py. Utiliser Blender 5.0.1 pour créer les maquettes, depuis ce répertoire.

```bash
blender -b --factory-startup --disable-autoexec "$D/Cyclope-RFQ/Integration.blend" --python-exit-code 1 -P controle_cao.py
blender -b --factory-startup --disable-autoexec Pack.blend --python-exit-code 1 -P variante.py
```

D désigne le dossier parent du répertoire Cyclope-RFQ. Les boîtes en filaire superposent les réserves et les obstacles pour inspection. Les objets de la coupe RFQ ne sont pas des solides de fabrication. Dans MF55.blend, les enveloppes dilatées sont superposées à la cellule initiale. La terminaison côté protection n’est pas détaillée.
