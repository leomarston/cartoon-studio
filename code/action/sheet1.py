from cast import *
p=Pen(1500,1080,'#4d6f74'); p.lw=4.2
with p.push(480,1000,2.0): wick(p)
p.sil='#10151c'
with p.push(1200,1000,1.0): wick(p)
p.save('/tmp/wick.png')
