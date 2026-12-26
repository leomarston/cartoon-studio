"""demo_noten.py: the score of the demo, to the picture. Two tunes: his (B E D E, up it goes) and the fridge's (E F E Bb, going nowhere). SAMP=... python3 demo_noten.py"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from orch import *
AB=dict(a1=0,a2=126,a3=188,a4=228,a5=306,a6=352,a7=386,a8=422,a9=492,a10=536,a11=610,a12=668,a13=734,a14=792,a15=850,a16=886,a17=922,a18=950,a19=998,a20=1064,a21=1112,a22=1152,a23=1210,a24=1298);N=1392
TH=((0,12,'B4'),(12,12,'E5'),(24,6,'D5'),(30,18,'E5'))
o=Orch(N);n,ch,gt,bs,dr,pk,tim,lauf=o.n,o.ch,o.gt,o.bs,o.dr,o.pk,o.tim,o.lauf
up=lambda p,k: mid(p)+k
def tutti(f,k,l=8,v=116,git=True,hoch=True,cy=True):
    """everybody at once. k: low to high"""
    k=k.split();ch('tb_st' if l<9 else 'tb',f,l,k[:3],v);ch('hn_st' if l<9 else 'hn',f,l,k[1:],v);n('tu_st' if l<9 else 'tu',f,l,up(k[0],-12) if mid(k[0])>40 else k[0],v);ch('vc_sp' if l<9 else 'vc',f,l,k[:2],v);tim(f,k[0],v);pk('bd',f,v,l=30)
    if hoch: ch('tp_st' if l<9 else 'tp',f,l,[up(p,12) for p in k[-3:]],v-6);ch('vn_sp' if l<9 else 'vn',f,l,[up(p,24) for p in k[-2:]],v-6)
    if cy: pk('cy',f,v-14,l=max(30,l*3))
    if git: gt(f,l,[up(k[0],0),up(k[0],7),up(k[0],12)] if mid(k[0])>=40 else [mid(k[0])+12,mid(k[0])+19,mid(k[0])+24],v);bs(f,l,up(k[0],-12) if mid(k[0])>=40 else k[0],v);dr('k',f,120);dr('c',f,112)
def groove(a,e,riff,v=1.,q=3,snare=True,hat='h',choked=True):
    """sixteenths. riff: root for each (r = rest, X = open power chord)"""
    R=riff.split();i=0;f=a
    while f<e:
        p=R[i%len(R)]
        if p!='r':
            w=p.endswith('!');p=p.rstrip('!');r=mid(p);gt(f,q*(3.4 if w else .8),[r,r+7,r+12] if w else [r,r+7],(118 if w else 92)*v,st=not w);bs(f,q*(3. if w else .85),r-12,(112 if w else 98)*v)
        s=i%16
        if s in(0,6,10): dr('k',f,118*v)
        if snare and s in(4,12): dr('s',f,122*v)
        if snare and s in(7,15): dr('s',f,40*v)
        if i%2==0: dr(hat,f,(96 if i%4==0 else 70)*v)
        i+=1;f+=q
def fuell(a,e,v=(70,124),q=1.5):
    """a fill that leads up to e"""
    m=int((e-a)/q)
    for i in range(m): u=i/max(1,m-1);dr('s' if u<.45 else '1' if u<.62 else '2' if u<.82 else '3',a+i*q,v[0]+(v[1]-v[0])*u)
    dr('k',e-3,110)
def wirbel(a,e,v0=30,v1=116,q=.75):
    for i in range(int((e-a)/q)): u=i*q/(e-a);dr('s',a+i*q,v0+(v1-v0)*u**1.4)
# 1 ---------------------------------------- something heavy is coming
for i in range(12): f=i*3;n('vc_sp',f,2,('E2','E2','F2','E2')[i%4],70+i*3);n('cb_pz',f,3,('E1','E1','F1','E1')[i%4],70+i*2) if i%2==0 else 0
for f,k in((6,'E2 B2 E3'),(20,'F2 C3 F3'),(32,'E2 B2 E3')): tutti(f,k,7,112 if f<32 else 124,git=False,hoch=False,cy=f==32);pk('bdm',f,110)
n('tu',34,30,'E1',96);ch('tb',36,30,'E2 Bb2',86,cr=(.5,1.15));ch('vn_tr',36,34,'E5 F5',96,cr=(.25,1.2));ch('va_tr',36,34,'Bb4 B4',88,cr=(.25,1.1));pk('su',68,112,l=34,ende=True)
for i,p in enumerate('E6 B5 F6 E6 Bb6 F6 B6 E7 F6 B6 E7'.split()): n('glk',38+i*3,8,p,52+i*3)
tutti(68,'E2 B2 E3',5,104,git=False,hoch=False,cy=False);n('cb',69,52,'E1',74);n('vc_tr',69,52,'E2',62);n('bn',76,14,'E2',60);n('bn',92,8,'F2',60);n('bn',102,16,'E2',66)
[n('glk',72+i*11,10,p,38) for i,p in enumerate(('F6','E6','Bb5','F6'))]
tutti(121,'E2 Bb2 E3',4,122,git=False,hoch=True,cy=False)
# 2, 3 ------------------------------------- nobody's impressed
[(n('bn_st',190+i*4,3,p,92),n('vc_pz',190+i*4,3,p,84)) for i,p in enumerate(('E3','F3','E3'))];n('cl_st',224,3,'Bb3',86)
# 4 ---------------------------------------- who?
tutti(228,'E2 B2 E3',6,116,hoch=True)
groove(234,260,'E2 E2 E2 r E2 E2 G2 r A2',.62,snare=False,hat='t');gt(258,9,'E2 B2 E3',112);bs(258,9,'E1',108);dr('k',258,116);dr('c',258,92,l=40)
groove(264,294,'E2 E2 G2 E2 E2 A2 E2 Bb2 A2 G2',.80,hat='h');[n('hn',f_,d_,up(p_,-12),74,cr=(.8,1.)) for f_,d_,p_ in((264,12,'B4'),(276,12,'E5'))]
gt(294,11,'G2 D3 G3',116);bs(294,11,'G1',108);dr('c',294,100);fuell(296,306);ch('hn',294,12,'G3 B3 D4',92,cr=(.5,1.1))
# 5 ---------------------------------------- click, click, crack
for f,k in((312,'E2 B2 E3'),(320,'A2 E3 A3')): tutti(f,k,6,106 if f<320 else 116,cy=False);dr('o',f,90,l=5)
pk('cyt',322,96,l=9);ch('vn_tr',323,24,'E6 F6',74,cr=(1.,.3));[n('glk',323+i*1.5,14,p,66-i*4) for i,p in enumerate('E7 B6 F6 E6 Bb5 E5'.split())]
lauf('vn_sp',336,346,'E6','E4',(84,104));lauf('cl_st',336,346,'E6','E4',(80,96));n('tu_st',346,4,'E1',112);tim(346,'E2',112);n('bn_st',346,4,'E2',104)
# 6, 7 ------------------------------------- down, down, down
for i,(f,p) in enumerate(((358,'E5'),(366,'C5'),(370,'A4'),(374,'F4'),(378,'E4'))): n('xy',f,6,up(p,12),104-i*8);n('vn_pz',f,4,p,104-i*6);n('va_pz',f,4,up(p,-5),96-i*6);n('bn_st',f,3,up(p,-12) if i<3 else up(p,-12),88-i*4)
lauf('fl_st',380,392,'E6','E7',(70,40));n('vn_pz',408,4,'E6',60);n('glk',408,14,'E7',44)
n('cb',408,16,'E1',90,cr=(.15,1.1));n('vc_tr',408,16,'F2',88,cr=(.15,1.1))
# 8, 9 ------------------------------------- where did you go
n('cb',424,56,'E1',82);n('vc_tr',424,56,'E2',66);[n('bn_st',f,3,p,82) for f,p in((426,'E2'),(486-60+4,'F2'),(434+4,'E2'))];n('bn',462,14,'Bb2',66);n('va_tr',452,28,'Bb3',52)
ch('tb',478,15,'E2 F2 Bb2',104,cr=(.25,1.25));ch('vn_tr',478,15,'E5 F5',92,cr=(.2,1.1));tim(480,'E2',100);tim(486,'E2',108)
for i in range(16): f=492+i*1.5;n('vn_sp',f,1.4,mid('E5')+(0,1,3,1)[i%4]+i//4*2,84+i*2);n('va_sp',f,1.4,mid('E4')+(0,1,3,1)[i%4]+i//4*2,84+i*2);n('vc_sp',f,1.4,mid('E3')+i//4*2,80+i*2) if i%2==0 else None
tutti(516,'E2 F2 B2 E3',5,127,git=False,hoch=False);pk('gol',516,104,l=26);pk('bdm',516,124)
# 10 --------------------------------------- his tune, his size
[n('glk',546+f*.95,d*1.6,up(p,12),64) for f,d,p in TH];[n('harp',546+f,14,p,46) for f,p in((0,'E4'),(11.4,'B4'),(22.8,'G4'),(34,'E4'))]
[(n('vc_pz',586+i*6,4,p,74+i*5),n('cb_pz',586+i*6,4,up(p,-12),80+i*5)) for i,p in enumerate(('E3','G3','A3','B3'))];[dr('t',586+i*3,60+i*5) for i in range(8)];[dr('x',592+i*6,70+i*9) for i in range(3)]
# 11 --------------------------------------- up
for i in range(18):
    f=610+i*3
    if f<657: n('vc_sp',f,2,mid('E3')+(0,0,3,0,5,0,7,3)[i%8],88+i);n('va_pz',f,2,mid('E4')+(0,7,3,7)[i%4],72) if i%2 else None;dr('t',f,74 if i%2 else 92);(dr('x',f,92) if i%4==2 else None);(bs(f,4,mid('E2')+(0,3,5,7)[i//4%4]-12*0,92),dr('k',f,96)) if i%4==0 else None
lauf('vn_sp',616,624,'E4','E5',(76,100));lauf('vn_sp',632,638,'G4','G5',(80,106));n('vn_pz',639,3,'G5',100);n('tp_st',639,2,'G4',70);lauf('fl_st',652,662,'E5','E6',(76,96));n('vn_pz',662,4,'E6',92)
# 12 --------------------------------------- in there
ch('vn_tr',666,50,'E5 B5',50,cr=(.6,.9));n('cb',666,48,'E1',54);[n('glk',670+i*6,16,p,44) for i,p in enumerate('E6 F6 B6 E7 B6 F6 E6'.split())];[n('harp',670+i*6,20,p,40) for i,p in enumerate('E4 B4 F5 B5 E5 B4 E4'.split())]
pk('bt',700,72,l=34);[n('hn',704+f*.5,d*.55,up(p,-12),92) for f,d,p in TH];ch('tb',704,24,'E2 B2',80,cr=(.4,1.1));wirbel(720,734,24,90,1.);tim(728,'E2',90);tim(731,'E2',104)
# 13 --------------------------------------- come on
for i in range(14): f=734+i*3;gt(f,2.2,['E2','B2'] if i<7 else ['F2','C3'],74+i*3,st=True);bs(f,2.4,'E1' if i<7 else 'F1',80+i*2);n('vc_sp',f,2,'E2' if i<7 else 'F2',76+i*3);n('va_sp',f+1.5,2,'B3' if i<7 else 'C4',70+i*3);dr('k',f,90+i*2) if i%2==0 else dr('t',f,80)
ch('tb',746,28,'E2 B2 E3',90,cr=(.25,1.2));ch('hn',746,28,'E3 G3 B3',90,cr=(.2,1.2));ch('vn_tr',752,22,'E5 G5',92,cr=(.2,1.2));wirbel(758,775,30,122);pk('su',775,116,l=26,ende=True);[tim(764+i*3,'E2',88+i*8) for i in range(4)]
tutti(775,'E2 B2 E3 G#3',14,127);[n('tp_st',778+i*3,2.5,p,104) for i,p in enumerate(('E4','G#4','B4','E5'))]
# 14, 15 ----------------------------------- it's getting warm in here
for i in range(9):
    f=794+i*6;k=i//2;n('tu_st',f,3,mid('E2')+k if i%2==0 else mid('B1')+k,90+i*3);(ch('va_pz',f+3,3,[mid('E4')+k,mid('G4')+k],78+i*3),n('bn_st',f+3,2.5,mid('G3')+k,84+i*3));dr('t',f+3,70+i*4)
[n('cl_st',802+i*12+j*3,2.4,mid('E4')+i+(0,1,0,6)[j],78+i*6) for i in range(4) for j in range(4)]
ch('vn_tr',824,42,'E5 F5',92,cr=(.1,1.3));ch('tb',838,28,'E2 F2 Bb2',96,cr=(.15,1.3));wirbel(838,865,24,124);[tim(844+i*3,mid('E2')+i%2,84+i*5) for i in range(7)];pk('su',866,120,l=30,ende=True)
tutti(866,'E2 B2 E3 G#3',10,126);lauf('vn_sp',867,882,'E4','E6',(100,84));lauf('fl_st',868,882,'E5','E7',(96,80));lauf('xy',868,882,'E5','E7',(90,70))
# 16 --------------------------------------- my turn
gt(886,6,'E2 B2 E3',122);bs(886,6,'E1',112);dr('k',886,122);dr('s',886,120);dr('c',886,110,l=6);pk('bdm',886,100)
[dr('t',892+i*3,58+i*5) for i in range(6)];gt(908,3,'E2 B2',100,st=True);bs(908,3,'E1',100);fuell(910,922,(84,126))
ch('hn',910,12,'E3 G3 B3',100,cr=(.3,1.2));ch('vn_tr',910,12,'E5 G5',96,cr=(.3,1.2))
# 17, 18 ----------------------------------- here he is
tutti(922,'E2 B2 E3 G3',10,118);tutti(929,'G2 D3 G3 B3',6,120,cy=False);wirbel(925,936,60,122);lauf('vn_sp',923,936,'E4','E6',(90,118))
tutti(936,'A2 E3 A3 C#4',12,127);pk('go',936,92,l=60);fuell(942,950,(96,126))
for f,k,l in((950,'E2 B2 E3 G#3',12),(962,'C2 G2 C3 E3',12),(974,'D2 A2 D3 F#3',6),(980,'E2 B2 E3 G#3',17)):
    q=k.split();ch('tb',f,l,q[:3],112);n('tu',f,l,up(q[0],0),112);ch('vc',f,l,q[1:3],104);ch('va',f,l,[up(q[3],12)],96);r=mid(q[0]);r=r if r>=40 else r+12;gt(f,l*.97,[r,r+7,r+12],118);bs(f,l*.95,r-12,112);tim(f,q[0] if mid(q[0])>=38 else r,116);pk('bd',f,108,l=26);dr('k',f,122);dr('c',f,104);dr('o',f+6,96,l=6) if l>6 else 0
for f in(956,968,977,986,992): dr('s',f,122)
for f in(959,971,983): dr('k',f,112)
for f,d,p in TH: a=950+f;n('tp',a,d*.93,p,122);n('hn',a,d*.93,up(p,-12),118);n('hn',a,d*.93,up(p,-5) if 0 else up(p,-12),100);n('vn',a-1,d,up(p,12),116);n('vn',a-1,d,p,104);gt(a,d*.95,[p],116,lead=True);n('xy',a,6,up(p,12),62)
fuell(990,998,(90,120))
# 19 --------------------------------------- somebody's small now
pk('cyt',998,60,l=8);[(n('bn_st',1000+i*5,3.4,p,86),n('vc_pz',1000+i*5,3,p,70)) for i,p in enumerate(('E3','F3','E3','Bb2'))];[n('glk',1000+i*5,8,up(p,36),40) for i,p in enumerate(('E3','F3','E3','Bb2'))]
[(n('vn_pz',1026+i*8,3,p,62),n('va_pz',1026+i*8,3,up(p,-8),58)) for i,p in enumerate(('Bb4','A4','Ab4','G4'))];n('bn',1058,6,'E2',70)
# 20 --------------------------------------- just chill
ch('hn',1066,22,'E3 G#3 B3',58);n('cb',1066,30,'E1',56);[dr('t',1094+i*3,54+i*8) for i in range(6)];[gt(1100+i*3,2,['E2','B2'],66+i*8,st=True) for i in range(4)];[bs(1100+i*3,2.2,'E1',76+i*6) for i in range(4)]
# 21 --------------------------------------- flick
tutti(1118,'E2 B2 E3 G#3',5,126);lauf('vn_sp',1119,1138,'E4','E7',(110,58),d=1.6);lauf('fl_st',1119,1138,'E5','B7',(100,50));n('glk',1144,26,'E7',92);pk('tri',1144,96);n('harp',1144,20,'E6',60)
# 22 --------------------------------------- and the man with the hot dogs
for i in range(8): f=1154+i*6;n('tu_st',f,3.4,('E2','B1','E2','B1','A1','E2','B1','B1')[i],78);k=('E4','E4','E4','E4','A3','A3','F#4','F#4')[i];n('va_pz',f+3,2.6,k,58);n('vn_pz',f+3,2.6,('B4','B4','B4','B4','C#5','C#5','A4','A4')[i],54)
[n('cl_st',f,2.4,p,48) for f,p in((1160,'E5'),(1163,'D#5'),(1166,'E5'),(1172,'G#5'),(1178,'E5'))]
lauf('vn_sp',1212,1225,'E6','E4',(60,104));lauf('cl_st',1212,1225,'E6','E4',(60,96));tutti(1226,'E1 E2 B2',4,120,git=False,hoch=False,cy=False);pk('bdm',1226,126)
n('bn_st',1244,3,'E3',58);n('cl_st',1286,3,'B4',66);fuell(1288,1298,(88,124))
# 24 --------------------------------------- the name
for i,(p,r) in enumerate((('E4','E2'),('G4','G2'),('A4','A2'),('B4','B2'),('D5','G2'),('E5','A2'))): f=1300+i*3;n('tp_st',f,2.6,p,104+i*4);n('hn_st',f,2.6,up(p,-12),104+i*4);n('xy',f,4,up(p,12),80);gt(f,2.6,[mid(r),mid(r)+7,mid(r)+12],106,st=True);bs(f,2.6,up(r,-12),104);dr('k' if i%2==0 else 's',f,112+i*2);dr('h',f,90)
groove(1318,1330,'E2! r r r G2 A2',.95);wirbel(1320,1331,60,118);ch('hn',1318,13,'E3 A3 B3',96,cr=(.4,1.2));lauf('vn_sp',1318,1331,'E4','E6',(84,118))
tutti(1332,'A2 E3 A3 C#4',5,122);tutti(1338,'E2 B2 E3 G#3',30,127);n('tp',1338,30,'E5',118);gt(1338,30,['E4','B4'],112,lead=True);[n('glk',1338+i*1.5,20,p,70) for i,p in enumerate(('E6','G#6','B6','E7'))]
if __name__=='__main__': print(o.misch('/home/claude/test/demo/musik.wav'))
