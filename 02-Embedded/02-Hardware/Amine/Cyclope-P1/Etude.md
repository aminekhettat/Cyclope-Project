# Cyclope GEN3 • Révision P1 du 30 décembre 2026

Le monobloc protégé devient priorité 1 pour l’étude. Garder les deux boîtiers directs en repli si masse, radio ou température échouent. Conserver les études antérieures comme témoins. Prochain engagement proposé limité à une maquette sur banc avec alimentation limitée, hors port humain.

## Analyse fonctionnelle et système

Le dispositif porté sur une branche doit fournir des images exploitables au récepteur radio. La source USB, la monture, le porteur, l’ambiance et le récepteur sont externes. La perception distante et la navigation ne sont pas qualifiées. En cas d’usage de sécurité, réévaluer la gravité des pertes d’image et fournir une alerte indépendante.

1. F1, charger à l’arrêt hors port. J1 reçoit le 5 V, le gestionnaire U1 alimente le pack protégé. Inhiber la charge en température interdite ou sonde ouverte ou court-circuitée. Vérifier ces trois défauts et le courant annoncé USB avant activation. Risques T2, M6.
2. F2, démarrer et protéger sur la carte commune. SW1 déclenche la logique autonome. U2 coupe en défaut même sans logiciel. Vérifier à batterie basse et sur défaut simulé, sans boucle de redémarrage ni dépassement des limites pack. Risques M9, T5, T8, T10.
3. F3, saisir devant le porteur. Alimenter CAM1 dans l’ordre confirmé puis libérer RESET. Vérifier tension sur chaque domaine, première image, résolution réelle et bruit sur mire à chaud. Contrôler que la coque ne vignette pas. Risques T3, T9, M4, M8.
4. F4, transmettre sans image périmée. U4 horodate les images. Tester 5 puis 10 images/s au récepteur sur fantôme de tête, batterie basse, avec rotations. Relever pertes et délai, signaler toute rupture. Critères d’usage à convenir. Risque M3.
5. F5, protéger la peau et la cellule en continu. Limiter la cadence puis couper indépendamment du processeur. Mesurer sur mannequin à 25 et 35 °C, sonde au point de contact, port USB, cellule et caméra. Bloquer les essais portés avant démonstration des limites de contact selon matériau et durée, et des limites du pack. Risque M1.
6. F6, tenir la visée pendant les mouvements. Régler la pince au centre de masse, reprendre les efforts sur coque. Vérifier absence de glissement, de compression et de perte de continuité après vibrations. Risques M2, M4, M5.
7. F7, éteindre sans réalimentation par les signaux. Désactiver les interfaces avant les rails. Mesurer courants inverses, veille et retour en service dans tous les ordres d’alimentation. Risques T6, M7.

## Ébauche de schéma par réseaux

- J1 VBUS → protection surtension, ESD et limitation selon courant autorisé → U1 AXP2101. CC1 et CC2 avec chacune 5,1 kΩ à la masse et détection du courant. BAT1 protégé 1S avec CTN vers TS. Vérifier configuration OTP, seuils et charge avant branchement cellule.
- VSYS → U2 TPS2553 → U3 TPS63802 avec L1 470 nH → 3,3 V U4 ESP32-S3-WROOM-1-N16R8. R5 maintient EN bas, autorisation depuis domaine toujours alimenté. FAULT vers verrou matériel et diagnostic. Revalider R3 15 kΩ, la plage étudiée 1,61 à 1,80 A ne garantit pas la sécurité du pack. Mesurer démarrage, délestage et pointe RF. Vérifier 3,0 à 3,6 V aux bornes U4 en dynamique. Contrôler saturation et courant efficace L1 à chaud.
- 3,3 V → U5 TLV75515 vers pin 10. U6 2,8 V vers 4 et éventuellement 11 après confirmation. Prévoir option 1,8 V séparée et inhibée par défaut. Ne pas relier deux régulateurs ensemble. Découplages au connecteur et aux régulateurs selon fiches. Masse continue aux contacts 2 et 15.
- CAM1.csv transcrit les contacts du module. D0 à D7, PCLK, HREF et VSYNC vers U4 via adaptation rapide selon seuils et chronogrammes. MCLK, RESET et PWDN en sens inverse. SCCB bidirectionnel séparé du bus PMIC. Isoler les signaux hors tension. Vérifier J2 face des contacts, numérotation et épaisseur avant attribution des GPIO et choix des traducteurs.

## Revue des composants

BOM-P1.csv reprend les références de Cyclope-Complement-30dec. Les codes et stocks historiques ne valent pas validation d’achat. La décision finale figure en dernière colonne. Retirer W1 et J3/J4 donne 49 unités sur 52 connues avant ajouts. Réexaminer D1/D2 de liaison sans sacrifier la protection des accès externes. Conserver U2 et ses résistances. Les 44 cas de Cyclope-Mono-aO32 ne modélisaient pas la limitation active.
- Essayer TLV75528PDBVR à la place du XC6206 fixe pour commander le rail et le décharger. Refaire empreinte et vérifier décharge avec signaux actifs, bruit, courant au repos et démarrage sur charge réelle.
- Comparer TCA9406 à Q1/Q2 sur I²C PMIC si A vaut 1,8 V et B 3,3 V. Haute impédance si OE bas ou alimentation nulle. Recalculer les tirages avec les 10 kΩ internes. Mesurer fronts et fuites en extinction. Ne pas l’employer pour DVP.
- Passer R9/R10 à 511 et 91 kΩ à 0,1 %. L’étude Architecture précédente réduit l’intervalle statique de 3,220–3,398 à 3,269–3,346 V. Ces modifications visent des causes identifiées. Aucun gain de taux de panne mesuré.

## Implantation

P1.kicad_pcb contient un contour de 42 × 19 mm, des volumes projetés et des chemins graphiques Eco1. Sur la face A, adaptation et LDO à l’avant, U4 au centre avec antenne en débord, puissance près du pack. Au dos, J2, USB et bouton. Prévoir quatre couches, signaux courts sur faces externes, masse continue en couche 2, distribution en couche 3. Garder la boucle U3/L1 et ses condensateurs compacte, éloigner FB, TS et horloges du nœud commuté. Grouper DVP avec PCLK sur référence continue, calculer les écarts de délai après choix des buffers. Dégager l’antenne de tout métal et valider sur monture. DRC du dessin uniquement. Aucune empreinte, piste cuivre ou validation ERC. Densité à revoir avec auxiliaires.

## Caméra et mécanique

Source https://www.iadiy.com/dvp-esp32-camera-module-ov3660 et IADIY.pdf v0.9 page 3. Aucun STEP ni poids identifié sur cette page. Le dessin indique DOVDD 2,8 V, le site propose aussi 1,8 V. La fiche juxtapose 1280 × 800 et 2048 × 1536, angle 80° et dessin 65°. Confirmer variante, filtre IR, séquence et champ avant gel.
Camera.blend reconstruit le gabarit 8 × 8 × 4,25 mm, longueur développée totale 21 mm, bout de nappe 12,5 × 4,5 mm à 24 contacts au pas de 0,5 mm. Rayon supposé 2 mm. Acier 8 × 8 × 0,2 mm à 7,85 g/cm³ soit 0,10 g. Budget support et capteur 0,23 g, optique 0,38 g, nappe et renfort 0,19 g. Total supposé 0,90 g à peser. Une erreur de +1 g à l’avant décale le centre d’environ 1,2 mm vers l’avant.
Cyclope-P1.blend s’ouvre en coupe. Alt H réaffiche les pièces cachées dans la vue. X part de l’objectif vers le pack, Y va vers la branche et Z vers le haut. Enveloppe 100 × 29 × 16 mm hors pince. Pack fictif 44 × 22 × 9 mm, capacité non établie. masses.csv inclut 1,66 g de réserve. Avec 22 g, total 44,55 g et centre X 57,72 mm. Avec 17 à 27 g, prévoir réglage X de 55 à 60 mm. Décalage transversal d’environ 11 mm par rapport à la branche, couple statique proche de 4,8 mN·m. L’équilibre latéral reste à tester. Coque, jeux de montage, bouton, joint USB et fixation à détailler.
Diffuseur plié de 0,5 mm estimé à 0,81 g, à isoler. La plaque antérieure de 1,73 g donnait 45 °C à l’avant après 20 minutes à 25 °C et 55 °C à 35 °C selon Cyclope-Thermique, h=13. Ces résultats ne prédisent pas la nouvelle géométrie. Recalibrer le modèle avant décision sur le radiateur.

## AMDEC de conception

AMDEC.csv reprend T2, T3, T5, T6, T8, T9 et T10 de la revue précédente à titre conservatoire. T1 et T4 liés au port interboîtiers sortent du périmètre, M6 couvre l’USB restant. M7 remplace T7. Priorité sécurité à M1, M2, M6 et T2. Notes de 1 à 10, S gravité, O occurrence, D difficulté de détection. NPR = S × O × D, criticité = S × O. Agir dès 100 ou S ≥ 9. Cibles Oc et Dc après actions à gravité constante. Les notes sont des jugements provisoires sans statistique terrain. Vérifier chaque action avant réduction de note.

Fiches TI archivées depuis https://www.ti.com/lit/ds/symlink/tlv755p.pdf et https://www.ti.com/lit/ds/symlink/tca9406.pdf
