# Hardware verification on 30 December 2026

**Release remains blocked.** These results cover design files and simulations on Ubuntu. The review did not use a physical board, camera, battery pack or wearable device.

## P1E in KiCad 9.0.8

The rerun used a copy of the complete P1E package. Both saved copper fills and a fresh fill of both zones produced zero DRC violations, zero unrouted pads and zero schematic parity errors. The board contains four copper layers, 105 footprints and 171 vias. The 84 catalogue entries plus 21 test points account for all 105 R3 component references.

The electrical check returned ten errors on U1. Inspect FB1 through FB4, LX1 through LX4, GPIO1 and SW against the chosen PMIC startup configuration. No suppression or schematic change was applied. A via in pad at U1.41 and 0.13 mm sections on USB5 and V33 still need review.

- [Saved copper DRC](P1E-DRC.rpt)
- [Refilled copper DRC](P1E-refilled-DRC.rpt)
- [Electrical check](P1E-ERC.rpt)
- [Power routing estimates](../Cyclope-P1E/Dossier/test-reports/puissance.csv)

## Earlier simulation evidence

The 14 v04 benches account for 286 cases. The shared v04 and v05 result CSVs match byte for byte. Six added benches contribute 86 more cases, for 372 in total. The TI reference and completed switching test are separate. At 3.2 V open circuit, the latter reports 3.2044 to 3.4122 V between 1.4 and 2.4 ms. Its simulated input drops to 2.7206 V under stress. This single window cannot establish the pack operating envelope.

The 21 R3 decks and logs in the register match their respective study copies. The three USB return benches show 12 unintended recoveries in 18 cases without inhibition and none in 18 with inhibition imposed. The camera fault sweep in Limite.csv exceeds the study threshold of 1.575 V in 6 of 18 cases, peaking at 1.7984 V. The separate regulator is a candidate for the next schematic.

## Independent R4 replay

The three supplied decks were run again under LTspice 26.2.1 using an isolated working copy. All six logged measurements per run matched the archived results at the precision written by LTspice. The [comparison table](TPS3424-replay.csv) covers 900 values across 150 runs. The 72 fine-step runs repeat the original scenarios. They are a numerical check.

| Scenario | Outcome in the original nine cases per scenario |
| --- | --- |
| Acknowledgement at 250 ms | 9 stayed on |
| Acknowledgement at 520 ms | 6 stayed on, 3 shut down |
| Acknowledgement at 650 ms | All shut down |
| No acknowledgement | All shut down |
| Short 80 ms press | None started |
| Held 2.7 s press | All started and then shut down |
| Menu press while running | All signalled the interrupt and stayed on |
| USB return after shutdown | None restarted |

All 72 verdicts agreed after reducing the maximum simulation step from 500 to 250 microseconds. The remaining six runs start with a held button. All three unguarded profiles started prematurely. All three guarded profiles waited for the later gesture. The model assumes a working guard and prescribed acknowledgement timing. The first programming sequence, actual logic thresholds, hardware latch and off-state behavior still require bench evidence.

