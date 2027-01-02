import sys
from pathlib import Path
sys.path.insert(0,'../238-druid')
import profils
profils.src=Path('Contours')
profils.compare('Contours')
