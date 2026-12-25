import sys
from keys import *
p=Pen(1920,1080,'#54777c'); p.lw=4
with p.push(280,260,.75): dive(p)
with p.push(640,420,.8): roll(p,30)
with p.push(960,520,.6): twister(p,20); boot(p)
with p.push(1500,520,.6): twister(p,200); boot(p)
with p.push(420,980,1.6): crab(p,1,1)
with p.push(1000,980,1.6): crab(p,.3,0)
with p.push(1450,860,1.3): fish(p,1)
p.save(sys.argv[1] if len(sys.argv)>1 else 'more.png')
