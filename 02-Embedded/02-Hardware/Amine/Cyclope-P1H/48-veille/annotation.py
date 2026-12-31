# Le chemin V33 → D481 → VIN_D alimente physiquement U153. Repère de puissance KiCad à sa broche 1.
assert expected['D481','1']==expected['U153','1']=='VIN_D' and expected['D481','2']=='V33'
raw=Path('/usr/share/kicad/symbols/power.kicad_sym').read_text().split('\n\t(symbol "PWR_FLAG"',1)[1]
lib.append('(symbol "Alim:PWR_FLAG"'+raw.split('\n\t(symbol "',1)[0].strip('\n'))
items.append(f'(symbol(lib_id "Alim:PWR_FLAG")(at 132.08 167.64 0)(unit 1)(in_bom no)(on_board no)(uuid "{uid("flag")}")'+prop('Reference','#FLG01',132.08,162.56,True)+prop('Value','PWR_FLAG',132.08,163.83)+f'(pin "1"(uuid "{uid("flagpin")}"))(instances(project "Signal"(path "/{sheet}"(reference "#FLG01")(unit 1)))))')
