"""Staging still: python3 sheet2.py out.png"""
import sys
from cast import *; import harbour as hb
p=Pen(1920,1080,'#000000'); p.lw=4.2
hb.back(p.c,camx=700)
hb.shadow(p,230,980,190,40); hb.shadow(p,640,1000,420,70); hb.shadow(p,1560,985,900,90)
with p.push(230,980,.66): wick(p)
with p.push(640,1000,.92): boot(p,1.4); gale(p,arms=False,brow=1,mouth=2,head=(-20,0,-6))
with p.push(1600,990,-.86,.86): dredger(p,claw=(560,-560,6))
with p.push(640,1000,.92): 
    with piv(p,-250,-560,-58): pass
hb.back(p.c,camx=700,only=('front',))
p.save(sys.argv[1] if len(sys.argv)>1 else 'staging.png')
