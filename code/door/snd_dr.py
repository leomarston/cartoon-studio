"""snd_dr.py: The Door. Epic when he is alone with it, nothing at all when anybody else looks."""
import sys,subprocess,ast;sys.path[:0]=['/home/claude/show/pen','/home/claude/show/toon']
from snd_kit import *
o=ast.literal_eval(subprocess.run(['python3','/home/claude/show/door/dr.py','len'],capture_output=True,text=True).stdout.split(' ',2)[2]);N=o[-1][1]+o[-1][2]
A={k:a for k,a,d in o};D={k:d for k,a,d in o}
IM='impact-sounds/';RP='rpg-audio/';FS='freesound/';OG='opengameart/';CA='casino-audio/'
def music():
    b=Band('dr',N);n,ch,seq=b.n,b.ch,b.seq
    # afternoon
    for i,(c,p) in enumerate((('G2','B3 D4 G4'),('E2','G3 B3 E4'),('C3','E4 G4 C5'),('D3','F#3 A3 D4'))): f=i*12; n('ub',f,9,c,66); ch('gt',f+6.5,4,p,44)
    for f,p in((0,'D5'),(12,'B4'),(24,'G4'),(36,'A4')): n('gt',f,9,p,62)
    a=A[2]; n('cb',a+4,34,'D2',56); n('tim',a+10,3,'D2',56); n('tim',a+14,3,'D2',62); n('jk',a+22,3,0,80); n('hn',a+26,14,'D4',70); n('hn',a+26,14,'A3',66)
    a=A[3]; n('fl',a+18,5,'G5',58); n('tu',a+24,5,'G2',78)
    # how far
    a=A[4]; n('pz',a+4,4,'E4',50); ch('tr',a+20,44,'E4 F4 B4',66); ch('tb',a+24,26,'E2 B2',70); seq('hp',a+20,1.6,'E6 B5 F5 E5 B4 F4 E4 B3 F3 E3',56,8.); n('gong',a+30,34,0,44)
    a=A[5]; n('pz',a+8,4,'E3',58); n('pz',a+14,4,'F3',60); [n('js',a+22+k*2,1.6,0,44+k*5) for k in range(11)]; [n('tim',a+22+k*2,1.8,'D2',46+k*5) for k in range(11)]
    a=A[6]; [n('js',a+k*2,1.6,0,80+k*3) for k in range(8)]; ch('tb',a+16,6,'D2 A2 D3',100); n('jc',a+16,14,0,90)
    # the theme: he alone against the world
    TH=((0,6,'D4'),(6,3,'D4'),(9,3,'E4'),(12,9,'F#4'),(21,3,'D4'),(24,9,'A4'),(33,3,'G4'),(36,12,'F#4'),(48,6,'B4'),(54,6,'A4'),(60,6,'G4'),(66,6,'E4'),(72,12,'F#4'),(84,12,'A4'))
    BA=('D2','D2','G2','D2','B2','G2','E2','A2')
    def theme(f0,f1,k=0,v=84,l=('hn','tp'),dr=1):
        for f,d,p in TH:
            if f0+f<f1: q=up(p,k); n(l[0],f0+f,min(d,f1-f0-f)*.95,q,v); n(l[1],f0+f,min(d,f1-f0-f)*.95,q,v-10)
        for i in range(int((f1-f0)/12)+1):
            f=f0+i*12
            if f<f1-2:
                n('cb',f,10,up(BA[i%8],k),78); ch('sl',f,min(12,f1-f),{'D2':'D3 A3 F#4','G2':'D3 G3 B3','B2':'D3 F#3 B3','E2':'E3 G3 B3','A2':'E3 A3 C#4'}[BA[i%8]] if not k else up('D3',k)+' '+up('A3',k)+' '+up('F#4',k),58)
                if dr: [n('tim' if q==0 else 'js',f+q*3,2.4,'D2' if q==0 else 0,(74,40,56,44)[q]) for q in range(4) if f+q*3<f1-1]
    theme(A[6]+22,A[8]-1)
    # seen from the couch: nothing
    a=A[8]; n('pz',a+27,3,'C4',44)
    a=A[9]; n('bn',a+62,10,'D3',50)
    # desert
    a=A[10]; f1=a+D[10]
    for f,d,p in((2,14,'E5'),(16,5,'G5'),(22,5,'F#5'),(28,16,'D5'),(46,8,'B4'),(76,8,'E5'),(84,5,'D5')): n('whi',a+f,d,p,66)
    ch('ch',a,89,'E3 B3',40); [n('gt',a+f,8,p,64) for f,p in((0,'E3'),(12,'B3'),(24,'D3'),(36,'A3'),(52,'E3'),(76,'E3'))]; n('pz',a+112,3,'C4',44); [n('clv',a+f,2,0,42) for f in(56,60,64)]; n('vn',a+54,32,'B5',42)
    # mountain
    a=A[11]
    for k in range(5): n('hn',a+k*10+5,5,('D4','E4','F#4','A4','B4')[k],80); n('tim',a+k*10+5,4,'D2',72); ch('sl',a+k*10,10,('D3 A3','E3 B3','F#3 C#4','A3 E4','B3 F#4')[k],60)
    ch('tb',a+58,24,'D3 A3 D4 F#4',88); n('tp',a+58,8,'A4',92); n('tp',a+66,16,'D5',96); n('jc',a+58,30,0,86); ch('sl',a+58,25,'D4 F#4 A4 D5',76); [n('tim',a+58+i*2,2,'D2',60+i*2) for i in range(12)]
    seq('xy',a+85,1.6,'D6 C6 A5 G5 F5 D5 C5 A4 G4 F4 D4',64,1.6)
    # fire
    a=A[12]
    for i,(p,c) in enumerate((('D4','D3'),('F#4','A3'),('A4','F#3'),('G4','G2'),('B4','D3'),('A4','B2'),('F#4','D3'),('E4','A2'),('D4','D3'))):
        if i*18<128: n('gt',a+4+i*18,16,p,62); n('gt',a+13+i*18,9,c,46)
    n('cel',a+34,8,'B5',46); n('cel',a+92,8,'D6',50); n('cel',a+98,8,'F#6',50); ch('sl',a+84,60,'D3 F#3 A3',44); n('ob',a+116,28,'A4',54)
    a=A[13]; n('bn',a+10,12,'D3',46); n('bn',a+34,12,'C#3',46)
    # the door
    a=A[14]; ch('sl',a,30,'D3 A3',52); seq('hp',a+26,1.4,'D4 A4 D5 F#5 A5 D6',60,4.); ch('ch',a+28,30,'D4 A4 D5',62); n('tim',a+28,8,'D2',66); n('bn',a+62,10,'G#2',62)
    a=A[15]; [n('pz',a+k*4,3,up('D3',k if k<8 else k-5),50+k) for k in range(18) if k!=8]; [n('pzb',a+k*8,3,up('D2',k),50) for k in range(9) if k!=4]; ch('tr',a+60,18,'A4 A#4',56); n('jk',a+82,3,0,86)
    a=A[16]; n('vn',a+4,24,'D6',34); n('pz',a+33,4,'A3',52); n('bn',a+62,8,'D3',52); n('tbf',a+76,10,'C#3',56); n('xy',a+104,3,'G5',46)
    a=A[17]; n('tu',a+13,5,'D2',96); n('bd',a+13,6,0,104); n('tu',a+34,6,'A1',74); n('pz',a+42,3,'E4',58); n('bn',a+66,4,'A2',66); n('bn',a+78,8,'D2',72); n('vn',a+116,22,'D6',34)
    a=A[18]; n('pz',a+18,3,'E4',46); n('vn',a+21,20,'B5',40); n('cl',a+40,14,'C4',54)
    a=A[19]; ch('tr',a+18,34,'E4 F4 B4',62); ch('tb',a+22,22,'E2 B2',66); n('jk',a+70,3,0,86); [n('js',a+74+k*2,1.6,0,50+k*4) for k in range(13)]; [n('tim',a+74+k*2,1.8,'D2',50+k*4) for k in range(13)]; ch('tb',a+100,15,'D2 A2 D3',100); n('jc',a+100,22,0,88)
    b.save()
NN='C C# D D# E F F# G G# A A# B'.split()
def up(p,k): m=NN.index(p[:-1])+12*int(p[-1])+k;return NN[m%12]+str(m//12)
def mix():
    k=Kit('dr',N);P=k.P
    a=A[1]-12; P(a+26,'balloon_squeak',-17,.55,-.4); P(a+27,'rumble_01',-14,1.7,-.4); P(a+34,'rumble_01',-17,2.0,-.4); P(a+53,OG+'doorbell-1',-9,1.0,.7); P(a+78,RP+'cloth2',-22,.8,-.4); P(a+98,OG+'breath-1',-18,.75,-.4)
    a=A[2]; P(a+10,'rubber_stretch_02',-12,.9,0); P(a+22,'snap_rope_01',-6,1.1,0); P(a+22,'slap_01',-12,1.3,0)
    a=A[3]; P(a+18,'boing_03',-14,1.3,-.1); P(a+24,'splat_01',-9,1.1,.1); P(a+26,'rubber_stretch_03',-20,1.8,.1)
    a=A[4]; P(a+20,'whoosh_long_02',-10,.6,0); P(a+30,'rubber_stretch_01',-14,1.3,0); P(a+58,'rubber_stretch_04',-22,1.8,0)
    a=A[5]; P(a+12,'gulp_02',-9,1.2,0); P(a+22,'vacuum_on_01',-13,1.25,0); P(a+22,'wheels_rattle_01',-14,1.4,0)
    a=A[6]; P(a,'wheels_rattle_01',-13,1.6,-.3); P(a+15,'whoosh_long_01',-7,1.5,0); P(a+17,'twang_string_01',-12,.9,0)
    a=A[7]
    for f in(30,72): P(a+f,'swish_03',-7,.9,.1); P(a+f,'snap_01',-10,.7,.2); P(a+f+8,'thud_02',-12,.8,.4)
    P(a,OG+'forest-1',-20,1.0,0)
    a=A[8]
    for q in range(6): P(a+4+q*10,'snap_02',-25,2.2,.4)
    a=A[9]; P(a+2,OG+'doorbell-1',-6,1.0,-.2); P(a+15,OG+'doorbell-1',-6,1.0,-.2); P(a+36,RP+'cloth1',-18,.9,.2); [P(a+38+q*6,OG+'clock_tick-1',-20,1.5,.1) for q in range(4)]; P(a+63,OG+'breath-2',-15,.9,.2)
    a=A[10]; [P(a+f,FS+'bee-1',-22,.8,p) for f,p in((0,.5),(40,-.3))]; P(a+64,'gulp_03',-13,1.3,-.1); P(a+90,FS+'bee-1',-34,1.5,.4); [P(a+f,'rubber_stretch_0%d'%(1+f//9%4),-27,2.2,-.2) for f in range(0,50,9)]
    a=A[11]; [P(a+q*10+5,'dig-1' if 0 else IM+'impactMining_00%d'%q,-14,1.3,-.3+q*.08) for q in range(5)]; P(a+58,IM+'impactWood_medium_000',-9,1.0,.1); P(a+60,RP+'cloth4',-16,1.0,.1); P(a+85,'slide_whistle_down_02',-11,1.0,.2); P(a+86,'zip_05',-14,.6,.3); P(a+107,'crash_bin_01',-18,1.1,.8)
    a=A[12]; P(a,OG+'campfire-1',-15,1.0,0); P(a+4,OG+'crickets-1',-24,1.0,.4); P(a+28,'squeak_toy_02',-26,1.7,.6); P(a+54,'squeak_toy_04',-26,1.9,.5); P(a+86,'swish_01',-20,1.6,.2); P(a+92,'pop_01',-20,1.6,.4); [P(a+95+q*6,'crunch_0%d'%(1+q%4),-21,1.8,.4) for q in range(3)]
    a=A[13]; P(a+4,FS+'snore-1',-9,1.0,.2); P(a+36,FS+'snore-2',-10,1.0,.2)
    a=A[14]; P(a+28,'rubber_stretch_01',-14,1.2,0); P(a+60,'slide_whistle_down_03',-18,1.1,0)
    a=A[15]; [P(a+q*8,'rubber_stretch_0%d'%(1+q%4),-20,1.5+q*.06,.1) for q in range(9) if q!=4]; P(a+31,'rubber_stretch_03',-11,1.9,.1); P(a+78,'creak_1',-8,1.2,-.4); P(a+82,RP+'metalLatch',-6,1.0,-.4)
    a=A[16]; P(a,RP+'doorOpen_1',-6,.8,.2); P(a+28,'steam_puff_01',-20,1.3,-.3); P(a+61,RP+'cloth3',-16,.8,-.2); P(a+75,'creak_1',-14,1.7,-.1); P(a+77,'steam_puff_01',-11,.9,0); [P(a+f,CA+'card-fan-1',-26,1.8,.2) for f in(82,94,106)]
    a=A[17]; P(a+9,'whoosh_long_01',-9,.8,.1); P(a+13,IM+'impactWood_heavy_000',-3,.7,.4); P(a+13,'thud_03',-5,.8,.4); P(a+24,'creak_1',-10,.7,-.3); P(a+30,'whoosh_long_02',-13,.7,.1); P(a+42,CA+'card-slide-3',-10,.7,.5); P(a+67,'whoosh_long_02',-10,.9,0); P(a+78,'body_fall_02',-8,.9,-.5); P(a+80,'creak_1',-15,.8,-.5); P(a+99,'crunch_nut_01',-9,.8,0); P(a+101,'steam_puff_01',-20,1.4,0); [P(a+105+q*8,'crunch_0%d'%(1+q),-15,.85,0) for q in range(4)]; [P(a+f,CA+'card-fan-1',-27,1.8,0) for f in(118,128,138)]
    a=A[18]; [P(a+4+q*9,'crunch_0%d'%(1+q%4),-25,.85,-.7) for q in range(5)]; P(a+40,'rubber_stretch_04',-20,1.3,.1)
    a=A[19]; [P(a+2+q*9,'crunch_0%d'%(1+q%4),-27,.85,0) for q in range(2)]; P(a+18,'whoosh_long_02',-10,.6,0); P(a+24,'rubber_stretch_01',-14,1.3,0); P(a+60,'rubber_stretch_02',-13,.9,0); P(a+70,'snap_rope_01',-6,1.1,0); P(a+76,'vacuum_on_01',-13,1.25,0); P(a+76,'wheels_rattle_01',-14,1.4,0); P(a+99,'whoosh_long_01',-9,1.5,0)
    L=dict(zip(range(1,20),(-25,-22,-25,-21,-22,-19,-18,-34,-30,-22,-18,-24,-30,-24,-24,-31,-26,-31,-21)))
    k.out([('s%d'%q,D[q],L[q]) for q in range(1,20)])
if __name__=='__main__': music();mix()
