"""Staging still: python3 sheet2.py out.png"""
import sys
from cast import *; import harbour as hb
p=Pen(1920,1080,'#000000'); p.lw=4.2
hb.back(p.c,camx=700)
hb.shadow(p,300,980,190,40); hb.shadow(p,700,1000,420,70); hb.shadow(p,1560,985,900,90)
with p.push(300,980,.62): wick(p)
with p.push(700,1000,.92): boot(p); gale(p)
with p.push(1560,990,-.86,.86): dredger(p)
hb.back(p.c,camx=700,only=('front',))
p.save(sys.argv[1] if len(sys.argv)>1 else 'staging.png')
