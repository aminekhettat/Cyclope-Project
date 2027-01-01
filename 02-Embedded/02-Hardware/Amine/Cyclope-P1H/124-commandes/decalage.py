from pathlib import Path
src=Path('base')
s=src.read_text().replace('T EN_CORE 1 489 357 477 357 130','T EN_CORE 1 489 357 477 357 130\nT EN_CORE 1 477 357 476 356 130').replace('T EN_CORE 0 477 357','T EN_CORE 0 476 356').replace('T EN_CORE 2 494 374 477 357','T EN_CORE 2 494 374 476 356').replace('V EN_CORE 477 357','V EN_CORE 476 356')
src.write_text(s)
