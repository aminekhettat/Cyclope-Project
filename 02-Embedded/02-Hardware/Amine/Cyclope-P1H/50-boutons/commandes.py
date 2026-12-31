"""Modèle temporel déterministe, entrée brute échantillonnée en ms."""
class Commandes:
    def __init__(self):
        self.raw=self.keys=self.t=self.session=0
        self.change=[0]*3
        self.down=[None]*3
        self.wait={}
        self.long=set()
        self.on=self.armed=self.force=False
        self.events=[]
        self.free=0
        self.skip=0
        self.seq=0

    def link(self,session):
        self.session=session
        self.seq=0
        self.wait.clear()
        self.skip=self.keys|self.raw

    def emit(self,b,g,d):
        if self.session and self.on and not self.skip&b:
            self.seq+=1
            self.events.append((self.session,self.seq,self.t,b,g,d))

    def step(self,mask):
        self.t+=1
        t=self.t
        if self.keys&1:
            d=t-self.down[0]
            if d>=8000:
                self.force=True
                self.on=self.armed=False
                self.wait.clear()
            elif d>=2000 and self.armed:
                self.armed=False
                self.on=not self.on
                self.long.add(1)
                self.wait.clear()
        for i,b in ((1,2),(2,4)):
            if self.keys&b:
                if t-self.down[i]>=1000 and b not in self.long:
                    self.wait.pop(b,None)
                    self.long.add(b)
                    self.emit(b,'long',1000)
        for b in (2,4):
            if not self.keys&b and b in self.wait and t-self.wait[b][0]>350:
                self.emit(b,'simple',self.wait.pop(b)[1])

        for i,b in enumerate((1,2,4)):
            if (mask^self.raw)&b:self.change[i]=t
            if (mask^self.keys)&b and t-self.change[i]>=30:
                self.keys^=b
                if mask&b:
                    self.down[i]=t
                    if i==0:
                        if not self.armed:self.skip|=1
                        self.wait.clear()
                        self.skip|=self.keys&6
                    elif not self.on or self.keys&1:self.skip|=b
                else:
                    d=t-self.down[i]
                    if b not in self.long and not self.skip&b and self.on:
                        if i==0:self.emit(b,'simple',d)
                        elif b in self.wait:
                            del self.wait[b]
                            self.emit(b,'double',d)
                        else:self.wait[b]=(t,d)
                    self.long.discard(b)
                    self.down[i]=None
                    self.skip&=~b
        self.raw=mask
        self.skip&=mask|self.keys
        if not (mask|self.keys)&1:
            self.free+=1
            if self.free>=50:self.armed=True
        else:self.free=0
    def hold(self,mask,ms):
        for _ in range(ms):self.step(mask)
