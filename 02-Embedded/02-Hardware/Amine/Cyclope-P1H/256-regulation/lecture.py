import sys
from pathlib import Path
sys.path.insert(0,'../156-distribution')
import charge_cpu
charge_cpu.log=Path('ChargeLecture.csv').resolve()
charge_cpu.run(sys.argv[1],sys.argv[2:])
