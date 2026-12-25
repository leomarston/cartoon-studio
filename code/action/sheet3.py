import sys
from keys import *
p=Pen(1920,1080,'#54777c'); p.lw=4
k=.62
for i,f in enumerate((lambda:grab(p,0),lambda:grab(p,1),lambda:hooded(p),lambda:bag(p,'tri','sq',0),lambda:bag(p,'tri','sq',1),
    lambda:bag(p,'sq','pear',1,bootrot=10),lambda:bag(p,'pear','rnd',1,bootrot=25),lambda:bag(p,'rnd','full',1,bootrot=30),lambda:bag(p,'full','star',.6,hole=.45,brown=False),lambda:bag(p,'full','star',.9,hole=.62,brown=False))):
    with p.push(190+385*(i%5),500+540*(i//5),k): f()
p.save(sys.argv[1] if len(sys.argv)>1 else 'keys.png')
