# Cyclope GEN 3 hardware working branch

[GEN3 monocarte · spécification en vigueur](Cyclope-P1H/49-specification/README.md)

[Historique P1G et parcours étudiant](Cyclope-P1G/README.md)

30 December 2026 | Engineering review | **Hold fabrication, power-up with camera and wear trials.**

The physical reference is **P1E**. The design under study is [P1H](Cyclope-P1H/README.md). Open [P1A.kicad_pro](Cyclope-P1E/Dossier/P1A.kicad_pro) in KiCad 9. The original filenames and local library references remain intact. [P1F R3](Cyclope-P1F/Documents-R3/00-Lire.md) proposes the next hardware changes. [R4](Cyclope-P1F/Simulations/TPS3424/Rapport.pdf) tests the power button in simulation. Neither study changes the P1E schematic or PCB.

## Start here

1. Review the [schematic PDF](Cyclope-P1E/Dossier/Schema.pdf), [power nets](Cyclope-P1E/Dossier/Reseaux.csv) and [component mapping](Cyclope-P1F/Documents-R3/05-Composants.csv). P1E uses an AXP2101, a TPS259474 input switch, a TPS63802 converter and an ESP32-S3-WROOM-1-N16R8.
2. Check the [R3 system requirements](Cyclope-P1F/Documents-R3/01-Systeme.md), [function and test matrix](Cyclope-P1F/Documents-R3/06-Tracabilite.csv), [work allocation](Cyclope-P1F/Documents-R3/09-Allocation.csv) and [failure analysis](Cyclope-P1F/Documents-R3/03-AMDEC.csv). The [single HTML document](Cyclope-P1F/Documents-R3/Cyclope-P1F.html) collects the chapters for offline reading. The original engineering records are in French.
3. Read the [verification results](test-reports/README.md) before using the [simulation register](Cyclope-P1F/Simulations/Rapport/Index.csv) or the [R4 decks](Cyclope-P1F/Simulations/TPS3424). The register covers the earlier 21 decks, with 18 retained and three exploratory. R4 adds three separate decks.
4. For earlier work, see the [two-enclosure study](GEN3-LTspice-v05/README.md), [completed switching test](GEN3-LTspice-v05/rapports/Decoupage.md), [interconnect](Cyclope-Liaison-20261230/Liaison.md), [thermal study](Cyclope-Thermique/Etude.md), [P1 concept](Cyclope-P1/Etude.md) and [P1E regulator experiments](P1E-integration/Resultats/LISEZ-MOI.md).

## Decisions for the next board

The current study puts the electronics and protected battery in a single enclosure on one temple. The two-enclosure design remains a fallback if mass, heat or RF tests fail. Keep the variant BOMs separate. The receiver must identify a stale or missing frame. A missing frame can never establish that a crossing is clear.

| Function | What the next review needs to resolve |
| --- | --- |
| F1 Charging | Verify USB source limits, pack identification, temperature sensing, overvoltage behavior and fault recovery before relying on firmware. |
| F2 Power-up | Confirm the factory AXP2101 settings and power-good behavior. A blank ESP32 must stay powered long enough for first programming. |
| F3 Image capture | Resolve 1.8 V versus 2.8 V camera I/O. Evaluate a separate fixed 1.5 V core supply and isolate inactive interfaces. |
| F4 Transmission | Check antenna clearance near the head and the receiver response to lost or stale frames. |
| F5 Temperature | Verify enclosure temperatures and the independent response to sensor or processor failure. |
| F6 Mounting | Check load on the frame, cable retention, cell clearance and camera alignment. |
| F7 Shutdown | Require a deliberate press even after USB insertion, charge recovery or a button held at power-up. |
| F8 Accessible controls | Separate startup, a menu press and shutdown. Test acknowledgement timing, button bounce and a held press. |
| F9 Service | Resolve U1 connectivity, programming access, via treatment, USB impedance and narrow power tracks. |

Each function has a mechanical, electrical and ESP32 firmware assignment. The 27 assignments and all 26 open failure modes remain traceable in R3. The highest recorded risk priority number is 540 for M1, heat at the contact surface.

## Simulation inputs and provenance

[Models.csv](Models.csv) lists every library path, source and SHA-256 digest. The project keeps the relative paths expected by LTspice. Several benches use local adaptations of vendor models. See the [v05 model notes](GEN3-LTspice-v05/rapports/Modeles.md) for logic and symbol changes. The model files retain their original notices. Public download availability alone does not establish an open-source license. The TPD1E10B06 file retains an NDA notice and matches the library in the [public TI download](https://www.ti.com/product/TPD1E10B06) SLVMEA8 byte for byte.

[TPS3424_etude.lib](Cyclope-P1F/Simulations/TPS3424/TPS3424_etude.lib) is a Cyclope behavioral approximation. The R4 decks use a 3.3 V supply and a simplified KILL threshold. They cannot establish 5 V compatibility, the actual ESP32 boot time or the PMIC response.

Use a disposable copy for simulations. Keep each deck beside its libraries. In LTspice 26.2.1, run Marche.cir, Precision.cir and Maintien.cir from the R4 folder. The supplied verifier.py extracts fresh CSV files from the logs and overwrites the local copies. The original raw waveforms and simulation databases stay on the Ubuntu machine. The two matrix decks include their generated 172-case parameter file.

## Scope of this snapshot

This branch keeps the GEN 3 HW history through the original Ubuntu v05 commit, then adds the v04 inputs, later switching results and companion studies. Earlier P1F documentation folders support the revision scripts. Use Documents-R3 for the current allocation. This snapshot leaves the existing firmware, vision, 3D, mobile, Raspberry Pi and earlier hardware trees intact.

The public copy omits duplicate archives, intermediate layouts, vendor document downloads, procurement workspaces, binary simulator outputs and caches. Machine-specific paths were removed from log headers, netlist metadata and render metadata. The original Sources.ubuntu.sha256 files identify the full Ubuntu evidence sets. Sources.sha256 in each documentation folder covers the distributed subset with normalized paths. Run `sha256sum -c SHA256SUMS` here after cloning with Git line ending conversion disabled. The digest list covers all files in this directory except itself.

