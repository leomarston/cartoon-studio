"""python3 remote_sound.py <folder with the sounds> <silent film> <film with sound>
Two programmes on a very small loudspeaker: the sea, and somebody on a horse. In the end they make both themselves, and then there's no loudspeaker in between any more"""
import sys
from foley import *
HL=408;N=HL+374
m=Mix(sys.argv[1],N,5);p,step=m.p,m.step
PRESS=[(0,'sea'),(140,'west'),(232,'sea'),(262,'west'),(276,'sea'),(290,'west'),(303,'sea'),(313,'west'),(323,'sea'),(333,'west'),(345,'sea'),(357,'west'),(369,'sea'),(HL-3,None)]
def clop(f,db,r=1.,**k): p(I+'impactWood_medium_00%d'%m.R.randrange(5),f,db,(1.75+m.R.uniform(-.08,.08))*r,**k)
for i,((a,n),(b,_)) in enumerate(zip(PRESS,PRESS[1:])):
    if n=='sea':
        f=a;j=0
        while f<b: p(G+('ocean_wave-4','ocean_wave-1')[j%2],f,-8,.95,0,cut=b-f,frm=(.25 if j==0 else 0.),fade=.03 if b-f<70 else .5,tv=True);f+=52;j+=1
        for f in(40,96) if a==0 else (244,) if a==232 else (): p(G+'seagull-4',f,-15,.95,.1,cut=b-f,tv=True)
    else:
        f=a+1
        while f<b:
            for q,d in((0,-4),(2.4,-8),(5.2,-3)):
                if f+q<b: clop(f+q,d-3,tv=True)
            f+=11
        if b-a>40: p(G+'horse-1',a+3,-7,1.,0,cut=b-a-3,tv=True);p(F+'trumpet-3',a+40,-9,1.12,0,cut=b-a-40,tv=True);p(F+'trumpet-3',a+72,-10,1.26,0,cut=b-a-72,tv=True)
        else: p(F+'trumpet-3',a+1,-10,1.12+.09*(i%3),0,cut=b-a-1,tv=True)
def tok(f,db=0.): p(I+'impactWood_light_000',f-.6,db-1,1.15);p(G+'lever-2',f-.4,db-3,1.);p(Q+'bookPlace3',f+3.4,db-13,1.5)
for f,_ in PRESS[1:-1]: tok(f,0 if f<300 else 1)
# wide: fingers on tiptoe, somebody asleep between them
for i in range(5): p(I+'impactSoft_medium_00%d'%i,72+i*5,-19,1.8,.3)
p(Q+'cloth4',66,-15,1.2,.4);p(Q+'cloth4',98,-14,1.3,.35);p(F+'snore-1',14,-19,.92,0,frm=.7,cut=70,fade=.4,fin=.3);p(F+'snore-1',240,-21,.92,0,frm=.7,cut=48,fade=.3,fin=.3)
# she rides
for i in range(8): p(I+'impactSoft_medium_00%d'%(i%5),153+i*11,-13,1.3,.4)
p(G+'pop-5',164,-15,1.3,-.4);p(Q+'cloth3',177,-12,.8,-.4);p(Q+'creak3',182,-15,.6,-.4);p(Q+'cloth3',204,-12,.85,-.4);p(G+'breath-3',213,-10,.9,-.4,cut=11,fade=.2);p(Q+'cloth2',223,-9,.9,-.1)
p(F+'gasp-1',233,-10,1.75,.4);p(G+'spring-3',235,-15,.8,.4);p(G+'pop-2',242,-14,.7,.4)
p(Q+'drawKnife1',254,-13,1.1,.1);p(G+'whoosh-4',257,-15,1.5,.1);p(Q+'cloth4',266,-13,.9,-.3);p(Q+'cloth2',283,-14,.8);p(Q+'creak3',292,-10,.55)
for i in range(13): p(Q+'cloth%d'%(1+i%4),301+i*5.4,-13+i*.25,1.2+.03*i,-.3 if i%2 else .3);p(G+'whoosh-4',302+i*5.4,-21,1.6+.04*i,-.3 if i%2 else .3)
# he's awake
p(Q+'creak2',317,-8,.6,0);p(G+'drum-5',340,-10,.8);p(G+'roar-5',342,-13,.6,0);p(Q+'creak1',374,-5,.5,0);p(G+'roar-3',375,-7,.62,0,cut=16,fade=.1,fin=.2);p(F+'gasp-1',381,-8,1.,-.4);p(F+'gasp-1',384,-11,1.7,.4);p(Q+'cloth2',388,-6,1.2,-.4);p(G+'whoosh-4',389,-8,1.4,0)
p(Q+'doorClose_2',393,5,.75);p(G+'ground_slam-1',393,3,.9);p(I+'impactTin_medium_003',394.5,-6,.9);p(I+'impactPlank_medium_002',393.5,0,.8);p(G+'lever-1',399,-9,.8);p(K+'dice-shake-2',398,-12,.8,0,cut=9);p(G+'eat-2',401,-6,.7,cut=8)
p(G+'pop-3',HL-3,-1,1.6);p(G+'electric-1',HL-4,-16,1.2,0,cut=6,tv=True)
# dark
D=HL
for f,x in((14,-.4),(17,-.4),(22,.4),(34,-.4),(48,.4)): p(G+'pop-4',D+f,-17,1.5 if x<0 else 2.,x)
for i,f in enumerate((10,26,43)): p(G+'eat-%d'%(4,1,2)[i],D+f,-7,.72,0)
p(G+'lever-1',D+51,-4,1.1);p(G+'electric-1',D+52,-19,1.4,0,cut=8);p(G+'ding-1',D+58,-13,.8);p(F+'gasp-1',D+60,-13,1.7,.4)
# on the wall. No loudspeaker now
W_=HL+72
p(Q+'cloth3',W_+8,-10,.8,-.4)
for f,n,x in((22,'ocean_wave-1',-.3),(70,'ocean_wave-4',.1),(118,'ocean_wave-1',-.1),(160,'ocean_wave-3',-.2)): p(G+n,W_+f,-9,.86,x,fade=.8,fin=.5)
p(Q+'cloth4',W_+50,-13,1.,.5);f=W_+60;i=0
while f<W_+182:
    x=.55-(f-W_-60)/122*1.1
    for q,d in((0,-6),(2.9,-10),(6.3,-5)): clop(f+q,d-(3 if f<W_+66 else 0),.88,pan=x)
    f+=13
p(F+'gasp-2',W_+66,-11,1.6,.5);p(G+'spring-5',W_+70,-13,1.2,.5);p(I+'impactSoft_medium_001',W_+82,-8,1.2,.4);p(G+'horse-1',W_+84,-12,1.35,.3);p(G+'seagull-4',W_+124,-19,.9,.4)
# all three
A=HL+256
p(G+'ocean_wave-4',A-6,-17,.8,0,fade=1.5,fin=.8);p(F+'snore-1',A+50,-12,.92,0,frm=.7,cut=58,fade=.8,fin=.4)
for f in(6,28,48): p(G+'eat-1',A+f,-15,.7,0)
p(Q+'cloth4',A+52,-16,.9,.3);p(F+'burp-2',A+70,-13,.9,0);p(G+'lever-1',A+86,-11,.9)
lu,lv=m.out(sys.argv[2],sys.argv[3],-17.,.07,.16,.55);print('loudness',lu);print(lv)
