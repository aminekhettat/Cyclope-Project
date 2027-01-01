set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
H='0.16 0.08 0.04' nice -n 12 python3 cuivre4.py Lignes.csv USB5 VBUS VSYS LX1 LX2 AL1 AL2 DOVDD AVDD VIN_D DVDD VRTC LED_A CHGLED
H='0.25 0.16 0.11' nice -n 12 python3 cuivre4.py Plan33.csv V33
H='0.025 0.015' nice -n 12 python3 cuivre4.py BoucleLX.csv LX1 LX2
H='0.010 0.0075' nice -n 12 python3 cuivre4.py FinLX.csv LX1 LX2
H='0.30 0.20 0.14' nice -n 12 python3 cuivre4.py Retour.csv GND
python3 convergence.py
