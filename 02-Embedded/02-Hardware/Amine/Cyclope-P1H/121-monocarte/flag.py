def source(uid,path):
 name='PWR_FLAG'
 x,y=345.44,238.76
 lib='(symbol "BS:PWR_FLAG"(power)(pin_numbers hide)(pin_names hide)(in_bom no)(on_board no)(property "Reference" "#FLG"(at 0 0 0)(effects(font(size 1.27 1.27)) hide))(property "Value" "PWR_FLAG"(at 0 4 0)(effects(font(size 1.27 1.27))))(symbol "PWR_FLAG_1_1"(polyline(pts(xy 0 0)(xy -1.27 1.27)(xy 0 2.54)(xy 1.27 1.27)(xy 0 0))(stroke(width .2)(type default))(fill(type none)))(pin power_out line(at 0 0 90)(length 0)(name "pwr"(effects(font(size 1 1))))(number "1"(effects(font(size 1 1)))))))'
 body=f'(symbol(lib_id "BS:PWR_FLAG")(at {x} {y} 0)(unit 1)(in_bom no)(on_board no)(uuid "{uid("flag")}")(property "Reference" "#FLG01"(at {x} {y} 0)(effects(font(size 1 1)) hide))(property "Value" "PWR_FLAG"(at {x} 234 0)(effects(font(size 1 1))))(pin "1"(uuid "{uid("flagpin")}"))(instances(project "Cyclope"(path "{path}"(reference "#FLG01")(unit 1)))))'
 body+=f'(global_label "VIN_D"(shape input)(at {x} {y} 0)(effects(font(size 1.05 1.05))(justify left))(uuid "{uid("flagnet")}"))'
 return lib,body
