.param initial=if(cas==11,.1,1.5) gain=if(cas==12,1,20)
.param usb=table(cas,1,5,2,5,3,5,4,5,5,4.75,6,5.25,7,5,8,5,9,5,10,5.6,11,5,12,5)
.param plafond=table(cas,1,.1,2,.5,3,1,4,1.5,5,1,6,1,7,1.5,8,1.5,9,1,10,1,11,.1,12,1)
.param ctpf=3300
.param wireR=if(cas==5,.55,.18)
.param imax=3334/2550*if(cas==7,.9/1.01,if(cas==8,1.1/.99,1))
.param peak=if(cas<4,.355,.5) fcam=if(cas<4,1,150/98)
.param ri=table(temp,-10,.32,0,.22,25,.12,45,.10,55,.10)
.param ron=table(temp,-10,.025,25,.03,55,.04) eta=if(temp<10,.85,.9)
.param ich=if(temp<0,0,if(temp>45,0,if(vb<3,.125,if(cas==7,.9,.3))))
.options numdgt=7 method=gear reltol=.001
.tran 0 40m 0 15u
.save V(in) V(bus) V(bat) V(sys) V(rail) V(amp) V(chg) V(vio) V(avdd) V(dvdd)
.meas tran iramp MAX V(amp) FROM 2m TO 7m
.meas tran iboot MAX V(amp) FROM 1m TO 15m
.meas tran ipic MAX V(amp) FROM 15m TO 31m
.meas tran iusb AVG V(amp) FROM 26m TO 31m
.meas tran charge AVG V(chg) FROM 26m TO 31m
.meas tran vusb AVG V(bus) FROM 26m TO 31m
.meas tran vmin MIN V(rail) FROM 23m TO 31m
.meas tran retrait MIN V(rail) FROM 32.1m TO 37m
.meas tran vana MIN V(avdd) FROM 23m TO 37m
.meas tran vcore MIN V(dvdd) FROM 23m TO 37m
.meas tran tv PARAM temp
.meas tran batt PARAM vb
.meas tran profil PARAM cas
.meas tran ipre AVG V(amp) FROM 13m TO 14.9m
.meas tran tpeak MAX V(rail) FROM 0 TO 39.9m
.meas tran vio_min MIN V(vio) FROM 23m TO 37m
.nodeset V(sys)={vb-.02} V(bat)={vb-.01} V(rail)=3.295

.meas tran vsmin MIN V(sys) FROM 23m TO 37m
.meas tran batmin MIN V(bat) FROM 23m TO 37m
.meas tran ibat AVG (({vb}-V(bat))/{ri}) FROM 34m TO 37m
.meas tran transition MIN V(rail) FROM 31m TO 32.1m
