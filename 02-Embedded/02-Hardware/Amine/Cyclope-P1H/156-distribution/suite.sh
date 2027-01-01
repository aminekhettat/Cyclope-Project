set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
H='0.16 0.08 0.04' python3 reprise.py Lignes.csv USB5 VBUS VSYS LX1 LX2 AL1 AL2 DOVDD AVDD VIN_D DVDD VRTC LED_A CHGLED
H='0.25 0.16 0.11' python3 reprise.py Plan33.csv V33
H='0.025 0.015' python3 reprise.py BoucleLX.csv LX1 LX2
H='0.010 0.0075' python3 reprise.py FinLX.csv LX1 LX2
H='0.30 0.20 0.14' python3 reprise.py Retour.csv GND
python3 charge_cpu.py convergence python3 convergence.py
