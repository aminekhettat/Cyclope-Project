"""Rejeu ngspice H94 inchangé sur le cas 0 à 400 mA."""
import sys
sys.path.insert(0,'../94-capture')
from recouper import run
run([(400,'formes.csv')])
