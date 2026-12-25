"""Model sheet with silhouettes: python3 sheet1.py out.png"""
import sys
from cast import *
p=Pen(1920,1080,'#54777c'); p.lw=4.2
def three(y,k):
    with p.push(170*k/.7,y,.86*k): wick(p)
    with p.push(690*k/.7,y,.95*k): boot(p); gale(p)
    with p.push(1480*k/.7,y,-.9*k,.9*k): dredger(p)
three(735,.72)
p.sil='#10151c'; p.push(560,0); three(1050,.36); p.pop()
p.save(sys.argv[1] if len(sys.argv)>1 else 'models.png')
