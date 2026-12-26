"""title_sound.py <folder with the sounds> <silent card> <card with sound>: A's four notes (snd_title.py), played on what we recorded"""
import sys
from foley import *
U='interface-sounds/';m=Mix(sys.argv[1],60,8);p=m.p
hz=lambda n:440*2**((n-69)/12.)
def zupf(n,f,db): p(U+'pluck_001',f,db,hz(n)/440.,-.05);p(U+'drop_003',f,db-5,hz(n)/738.,0)
def glock(n,f,db,x=.2): p(U+'drop_003',f,db,hz(n)/738.,x);p(G+'chime-3',f,db-8,hz(n)/467.,x);p(U+'glass_001',f,db-12,hz(n)/1917.,x)
zupf(36,8,-2);zupf(48,8,-6)                                      # the eyes
for n,f,db in((67,18,-9),(64,19,-14)): p(F+'trumpet-3',f,db,hz(n)/588.,-.15,cut=9,fade=.06,fin=.015,tv=True)
glock(88,28,-6);glock(84,28,-10)                                 # the lamp
zupf(48,40,-4);zupf(55,40,-7);glock(79,40,-13);p(F+'tambourine-1',40,-17,1.4,.3,cut=4);p(I+'impactSoft_medium_001',40,-12,1.,0)      # everybody sits
print(m.out(sys.argv[2],sys.argv[3],-18.,.08,.2,.2))
