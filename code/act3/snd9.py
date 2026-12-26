"""Soup: a bank job, a wrong shower and two boots with a mind of their own"""
import sys
src=open('/home/claude/show/act3/snd2.py').read(); src=src[:src.index('def part_one()')].replace('ep4.py','op.py').replace("Band('pl2'","Band('pl9'"); exec(src)
import random
R=random.Random(9); CH='E5 D#5 D5 C#5 D5 C#5 C5 B4 C5 C#5 D5 D#5 E5 F5 E5 D#5'.split()
def flies(f0,f1,v=80,o=0,st=1.25,i='st',z=None):
    """a great many small notes next door to each other"""
    k=0
    while f0+k*st<f1-.5: n(i,f0+k*st,st*.95,up(CH[k%16],o+(0,0,2,-2)[k//16%4]),v+((z or v)-v)*(k*st)/(f1-f0)+(6 if k%4==0 else 0)); k+=1
def swarm(f0,f1,v=70): ch('tr',f0,f1-f0,'E3 F3 A#3 B3',v); [n('tim',f0+k*2.5,2.5,'E2',v-16+k%4*3) for k in range(int((f1-f0)/2.5))]

def music():
    a=A['o1']; ch('gt',a+2,6,'G3 B3 E4',66); n('pz',a+2,5,'E3',74); hit(a+10,'E2 B2 E3 G3',108,5); hit(a+20,'E2 B2 E3 G3 B3',112,5); roll(a+24,a+44,40,116); [n('st',a+26+k*1.5,1.5,up('E4',k*2),70+k*5) for k in range(12)]
    a=A['o2']; b_=a+60; theme(a,b_,10,(('bs',0),('tp',12)),112); drums(a,b_,10,110,False); bass(a,b_,10,106); gtr(a,b_,10,94); strings(a,b_,10,72)
    a=A['o3']; hit(a,'E2 B2 E3',104,4); ch('tr',a+4,20,'E4 A#4 D5',74); [n('hp',a+6+k*1.2,3,up('E4',(0,3,7,10,12,15,19,22,24,27,31,34)[k]),74) for k in range(12)]; roll(a+12,a+24,50,116)
    for i,(q,c,m_) in enumerate((('q1','E2 B2 E3 G3 B3 E4',(('rec',0),('pic',12))),('q2','F2 C3 F3 A3 C4 F4',(('bn',-12),('tu',-24))),('q3','G2 D3 G3 B3 D4 G4',(('bs',0),('egd',0))),('q4','A2 E3 A3 C4 E4 A4',(('sax',0),('mt',0))),('q5','B2 F#3 B3 D#4 F#4 B4',(('cl',0),('tb',-12))))):
        a=A[q]; hit(a,c,116+i*2,6); drums(a,a+18,9,104,False)
        for i_,o in m_: [n(i_,a+4+f,d,up(p,o+i),98) for f,d,p in((0,2.4,'E4'),(2.5,2.4,'G4'),(5,2.4,'A4'),(7.5,6,'B4'))]
    a=A['o5']; [(n('tu',a+k*12,8,('E2','F2','E2','A#2','E2')[k],118),n('tb',a+k*12,8,('E3','F3','E3','A#3','E3')[k],108),ch('egd',a+k*12,10,('E2 B2 E3','F2 C3 F3','E2 B2 E3','A#2 F3 A#3','E2 B2 E3')[k],108),n('bd',a+k*12,6,0,118),n('js',a+k*12+6,3,0,104),n('tim',a+k*12,6,'E2',100)) for k in range(5)]; ch('tr',a,60,'E4 F4 A#4',58); roll(a+50,a+64,50,112)
    a=A['o6']; theme(a,a+24,10,(('bs',0),('tp',12)),114); drums(a,a+24,5,110,False); strings(a,a+24,5,90); hit(a+26,'E1 E2 B2 E3 G3 B3 E4 E5',126,16); n('gong',a+26,36,0,110); n('cym',a+26,20,0,120)
    a=A['o7']; T2=((0,3,'E4'),(3,1,'G4'),(4,2,'A4'),(6,2,'B4'),(8,3,'E5'),(11,1,'D5'),(12,4,'B4'),(16,1,'C5'),(17,1,'B4'),(18,1,'A4'),(19,1,'G4'),(20,1,'A4'),(21,1,'B4'),(22,3,'E5')); f0=a+4
    for e_,d,p in T2: [n(i,f0+e_*5,d*4.6,up(p,o),v) for i,o,v in(('bs',0,112),('tp',12,96),('st',12,84),('hn',0,84))]
    drums(f0,f0+100,10,110,True); bass(f0,f0+100,10,106); gtr(f0,f0+100,10,94); [n('xy',a+36+k*3,2.6,up('E5',(0,3,5,7,10,12)[k]),84) for k in range(6)]; [n('xy',a+56+k*3,2.6,up('G5',(0,3,5,7,9)[k]),88) for k in range(5)]
    hit(f0+110,'E2 B2 E3 G#3 B3 E4',122,9); hit(f0+118,'E2 B2 E3 G#3 B3 E4 G#4 B4',126,22); n('tri',f0+118,20,0,70); n('jwb',f0+132,2,2,70); n('pz',f0+136,4,'E3',88)
    b.save()
def mix():
    from fcs import FC
    k=Kit('pl9',N); F=FC(k)
    a=A['o1']; F(a+10,'metal_case_closed',2,.8); F(a+10,'body_fall_with_lots_of_bass',0,1.); F(a+20,'metal_hit_floor_medium',-3,.9); F(a+28,'woosh',-2,.7)
    a=A['o2']; F(a,'woosh',-4,.6,-.3); F(a+34,'woosh',-5,.7,.3)
    a=A['o3']; F(a+4,'metal_latch',-2,.9); F(a+8,'woosh',-5,.5,cut=16,fo=.2)
    [F(A[q],'woosh',-3,.7+.08*i) for i,q in enumerate(('q1','q2','q3','q4','q5'))]; F(A['q2']+3,'fudge_pop',-3,.8); F(A['q4']+4,'squishy_and_wet',-4,.9,cut=12); F(A['q5']+2,'splash_big',-3,.9)
    a=A['o5']; [(F(a+k*12,'body_fall_with_lots_of_bass',2,.6,room=.5),F(a+k*12,'metal_hit_floor_large',-3,.5,room=.6)) for k in range(5)]
    a=A['o6']; F(a,'woosh',-2,.5); F(a+14,'woosh',0,.7); F(a+26,'punch',5,.6,room=.6); F(a+26,'metal_hit_floor_large',4,.45,room=.8); F(a+26,'crashing_through_debris',-1,.7,room=.6)
    a=A['o7']; [F(a+36+k*3,'wood_hit',-5,.8+.05*k,-.4+k*.16) for k in range(6)]; [F(a+56+k*3,'wood_hit',-4,.7+.05*k,-.3+k*.16) for k in range(5)]; F(a+108,'mouth_sounds' if 0 else 'fudge_pop',-6,1.6,.1)
    lv={q:-14.5 for q in ORD}; lv.update(o1=-17,o3=-17,o5=-15,o7=-13.5); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.25)
music(); mix()
