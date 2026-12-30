from pathlib import Path
exec(Path('../07-usb/tolerance.py').read_text().replace("Path('insertion.py')","Path('../07-usb/insertion.py')"))
