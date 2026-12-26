"""snd_lc.py: Last Chip. Quiet room, recorded sounds, a lazy guitar that stops when it gets serious."""
import sys;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon']
from snd_kit import *
sys.path.insert(0,'/home/claude/show/last');sys.modules.pop('act',None);sys.modules.pop('cast',None)
import lc
N,o=lc.total();globals().update({k:a for k,(a,_,_) in zip(lc.NAMES,o)})
IM='impact-sounds/';RP='rpg-audio/';FS='freesound/';OG='opengameart/';CA='casino-audio/'
def windup(b,A,rv,n_,go):
    n,ch=b.n,b.ch
    for k in range(n_): n('js',A+rv+k*2,1.6,0,44+k*6); n('tim',A+rv+k*2,1.8,'G2',46+k*6)
    ch('tb',A+go,5,'G2 D3 G3',98); n('jc',A+go,14,0,86)
def music():
    b=Band('lc',N);n,ch,seq=b.n,b.ch,b.seq
    for i,(c,p) in enumerate((('G2','B3 D4 G4'),('E2','G3 B3 E4'),('C3','E4 G4 C5'),('D3','F#3 A3 D4'))): f=i*13; n('ub',f,9,c,74); ch('gt',f+6.5,4,p,50)
    for f,p in((0,'D5'),(6.5,'B4'),(13,'G4'),(19.5,'B4'),(26,'E5'),(32.5,'D5'),(39,'C5'),(45.5,'A4')): n('gt',f,6,p,72)
    n('cb',A2,A5+14-A2,'E2',50); n('pz',A3+8,6,'E3',60); n('pz',A4+7,6,'F3',60); n('pz',A4+14,8,'E3',64)
    n('pz',A5+16,3,'C3',74); n('fl',A5+27,4,'G5',62); n('tim',A5+38,5,'G2',80); windup(b,A5,44,10,64)
    n('pz',AB+12,4,'D#4',52); n('pz',AB+26,4,'D4',50)
    ch('sl',AC,42,'G3 D4 G4 B4',72); n('hn',AC,20,'D4',66); n('hn',AC+20,21,'G4',68); [n('tim',AC+i*3,3,'G2',40+i*2) for i in range(14)]
    n('bn',AD+16,8,'G2',62); n('bn',AD+36,6,'F#2',52); n('bn',AD+46,10,'C3',60); n('gt',AD+47,8,'G3+C4' if 0 else 'G3',56)
    n('gt',A6,8,'E4',58); n('gt',A6+11,8,'D4',54); n('gt',A6+22,8,'B3',52); n('gt',A7,10,'E3',52); n('gt',A7+16,10,'B2',48)
    ch('tr',A8,34,'B4 C5',44); n('pz',A8+36,3,'G5',66); n('pz',A8+52,4,'C3',56)
    n('bn',A9+28,8,'D3',58); n('bn',A9+42,8,'C#3',58); n('bn',A9+54,14,'C3',56)
    n('tri',A10B+40,10,0,58); n('gt',A10B+43,4,'G4',62); n('gt',A10B+48,4,'B4',64); n('gt',A10B+56,8,'D5',68)
    n('pz',A11,3,'C3',74); n('tim',A11+11,4,'G2',78); windup(b,A11,15,7,29); ch('tr',A11+54,14,'B4 C5',52); n('pz',A11+70,4,'C3',66); n('pz',A11+94,6,'G2',60)
    b.save()
def mix():
    k=Kit('lc',N);P=k.P
    # chewing: moose slow and wet, snail quick and dry
    for f in(3,15): P(f,'munch_01',-19,.82,-.45)
    P(10,'crunch_02',-9,1.12,.4); P(30,'crunch_nut_01',-8,.86,-.45); P(34,'crunch_04',-10,1.16,.4)
    for f in range(15,33,4): P(f,'crunch_01',-22,1.4,.42)
    for f in range(38,50,4): P(f,'crunch_03',-23,1.4,.42)
    for f,pan in((8,.3),(12,-.2),(24,.25),(26,-.25),(32,.3),(44,-.2)): P(f,RP+'cloth1',-24,1.2,pan)
    P(5,CA+'chip-lay-3',-20,1.1,.1); P(13,CA+'chip-lay-1',-17,.9,-.05); P(24,CA+'chip-lay-3',-18,1.0,.05); P(44,CA+'chip-lay-1',-17,.85,-.05)
    P(50,IM+'impactPlate_medium_000',-7,1.0,0); P(50,'bonk_wood_03',-14,1.3,0); P(64,'rubber_stretch_01',-23,1.7,-.4); P(69,'rubber_stretch_02',-23,2.1,.4)
    P(A2+8,RP+'cloth2',-20,.9,-.4); P(A2+9,'rubber_stretch_03',-24,1.8,.4); P(A2+20,CA+'chip-lay-1',-20,.7,-.3); P(A2+26,'thud_01' if 0 else RP+'cloth4',-14,.7,-.2); P(A2+26,IM+'impactPlate_light_002',-19,.8,-.2); P(A2+27,CA+'card-slide-3',-13,.6,-.2); P(A2+34,CA+'chip-lay-3',-17,.9,-.2); P(A2+32,'rubber_stretch_01',-22,2.0,.4); P(A3+8,'rubber_stretch_01',-19,1.5,-.2); P(A4+6,'rubber_stretch_04',-18,1.7,.1); P(A4+13,'rubber_stretch_04',-18,2.0,.2)
    P(A5+16,'rubber_stretch_02',-14,.9,.35); P(A5+26,'slide_whistle_up_01',-15,1.25,.35); P(A5+37,'whoosh_short_03',-11,.9,.4); P(A5+40,'rubber_stretch_01',-13,.7,.45)
    P(A5+44,'vacuum_on_01',-13,1.25,.45); P(A5+44,'wheels_rattle_01',-15,1.4,.45); P(A5+47,FS+'gasp-1',-12,.8,-.45); P(A5+63,'whoosh_long_01',-7,1.5,.2); P(A5+64,'zip_03',-11,.9,.2); P(A5+65,'twang_string_01',-12,.9,.2); P(A5+66,RP+'cloth4',-12,.9,-.5)
    for i,f in enumerate((A5+80,A5+88,A5+96,AC+4,AC+12,AC+20,AC+34)): P(f,'rubber_stretch_0%d'%(1+i%4),-27,2.3+.1*(i%3),.3)
    P(AB+12,'pop_01',-20,1.7,-.1); P(AB+26,'pop_02',-21,1.6,-.1); P(AB+33,RP+'cloth3',-17,.85,.2); P(AD+12,RP+'cloth2',-22,.8,0); P(AD+44,RP+'cloth3',-15,.8,0); P(AD+60,RP+'cloth1',-18,.8,0)
    for f in range(A6,A8,12): P(f,OG+'clock_tick-1',-19,1.0,.1)
    P(A6+14,OG+'breath-1',-17,.75,-.45); P(A7,OG+'crickets-1',-25,1.0,.3); P(A7+6,FS+'snore-1',-13,.85,-.35)
    for f in range(0,36,6): P(A8+f,'rubber_stretch_0%d'%(1+(f//6)%4),-27,2.4,.35)
    P(A8+16,FS+'snore-2',-9,.85,-.3)
    for f in(26,30,34): P(A8+f,CA+'chip-lay-3',-13,1.2,0)
    P(A8+35,'slurp_straw_01',-9,1.25,-.1); P(A8+42,'suck_pop_01',-6,.9,-.25); P(A8+42,'teeth_clack_01',-12,.8,-.25); P(A8+52,'rubber_stretch_03',-20,1.6,.2)
    for f in(60,67): P(A8+f,'munch_02',-16,.85,-.3)
    P(A9+4,FS+'snore-1',-18,.85,-.35); P(A9+15,'squeak_toy_03',-28,1.8,.1); P(A9+26,'slide_whistle_down_01',-18,1.1,-.1); P(A9+40,'slide_whistle_down_02',-18,.95,.15); P(A9+46,RP+'cloth2',-20,.8,.1)
    P(A10,OG+'crickets-1',-26,1.0,.3); P(A10+8,'slide_whistle_down_03',-19,1.2,.2); P(A10+13,'body_fall_01',-8,1.05,.25); P(A10+13,'splat_01',-14,.8,.25); P(A10+14,IM+'impactPlate_light_003',-20,1.1,0); P(A10+20,FS+'snore-1',-14,.85,-.3)
    P(A10B+2,OG+'breath-2',-13,.8,-.3); P(A10B+15,'steam_puff_01',-14,.9,-.25); P(A10B+15,'slurp_straw_03',-17,.8,-.2); P(A10B+28,'pop_03',-9,.8,-.1); P(A10B+34,IM+'impactPlate_light_001',-8,1.1,0); P(A10B+39,CA+'chip-lay-1',-14,1.1,0); P(A10B+42,'pop_01',-15,1.5,.2); P(A10B+43,'pop_02',-17,1.8,.2)
    P(A11,'rubber_stretch_02',-13,.9,.35); P(A11+10,'whoosh_short_03',-11,.9,.4); P(A11+15,'vacuum_on_01',-13,1.25,.45); P(A11+15,'wheels_rattle_01',-15,1.4,.45); P(A11+28,'whoosh_long_01',-7,1.5,.2); P(A11+30,'twang_string_01',-12,.9,.2)
    for i,f in enumerate((40,48)): P(A11+f,'rubber_stretch_0%d'%(1+i),-26,2.3,.4)
    P(A11+50,FS+'snore-2',-11,.85,-.3)
    for f in(56,60): P(A11+f,CA+'chip-lay-3',-14,1.2,0)
    P(A11+63,'slurp_straw_01',-9,1.25,-.1); P(A11+70,'suck_pop_01',-6,.9,-.25); P(A11+70,'teeth_clack_01',-12,.8,-.25); P(A11+84,'crunch_02',-11,.84,-.3); P(A11+91,'munch_02',-16,.85,-.3); P(A11+76,'squeak_toy_03',-26,1.9,.35)
    L=[('couch',0,-23),('bowl',A2,-27),('eyes',A3,-27),('wind',A5,-21),('still',A5+66,-30),('leap',AC,-19),('look',AD,-28),('hours',A6,-28),('nose',A8,-27),('sad',A9,-27),('out',A10,-28),('again',A11,-21),('end',A11+40,-28)]
    k.out([(a,(L[i+1][1] if i+1<len(L) else N)-f,v) for i,(a,f,v) in enumerate(L)])
if __name__=='__main__': music();mix()
