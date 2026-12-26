"""sofa1_noten.py: the score for "Not me", 760 pictures. SF2=... python3 sofa1_noten.py. A cheap organ, a guitar, a drum machine somebody found"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(git=(26,-.2,.85,.25),bs=(33,.05,1.15,.1),orgel=(16,.2,.5,.25),lead=(80,.1,.35,.25),dist=(29,.25,.6,.25),mute=(28,-.25,.9,.15))
N=760
def noten():
    b=Band('sofa1',N);n,seq,ch=b.n,b.seq,b.ch;mid=band.mid
    AK=(('C2','E3 G3 B3'),('A1','E3 G3 C4'),('F2','E3 A3 C4'),('G2','F3 A3 D4'))
    def matt(a,e,q=8.,v=1.,von=0,dr=1):
        for j in range(200):
            f=a+j*q
            if f>=e-1: break
            k=(j+von)%8;B,K=AK[((j+von)//8)%4]
            if k in(0,3): n('bs',f,q*1.6,B,86*v)
            if k==6: n('bs',f,q*.8,mid(B)+7,74*v)
            if k in(2,5): ch('git',f,q*1.1,K,58*v)
            if dr: k in(0,5) and n('jk',f,2,0,74*v);k in(2,6) and n('scr' if 0 else 'js',f,2,0,46*v);n('jh',f,1.5,0,(34 if k%2==0 else 22)*v)
    def zittern(i,a,e,p='D4',v=30,v2=60,s=1.5): m=mid(p);L=int((e-a)/s);[n(i,a+j*s,s*1.1,m+(j%2),v+(v2-v)*j/max(1,L)) for j in range(L)]
    matt(0,84,8.,.9);[n('orgel',f,l,p,60) for f,l,p in((16,14,'G4'),(32,6,'E4'),(40,20,'D4'),(64,16,'C4'))]
    # not me
    n('mute',124,3,'C3',60);n('mute',146,3,'C3',54);n('mute',154,3,'Eb3',54);n('mute',170,3,'C3',50);n('mute',176,3,'F#2',56);zittern('git',194,212,'C3',16,46,2.)
    ch('dist',214,7,'C3 G3 C4',96);n('jk',214,3,0,100);n('jc',214,14,0,60);n('bs',214,6,'C2',100);n('mute',242,3,'F#3',56);n('mute',246,3,'F3',52);n('clv',256,1,0,40);n('clv',266,1,0,40)
    # you. no, you
    for i in range(4): f=300+i*9;p=('C3 G3','Eb3 Bb3','C3 G3','F3 C4')[i];ch('dist',f,4,p,78+4*i);n('jk',f,2,0,92);n('js',f+4.5,2,0,70)
    for j in range(16): f=335+j*2.35;n('mute',f,2,mid('C3')+(0,3,5,6)[j%4]+(j//8)*2,72+j);n('js',f,1.5,0,44+3*j);j%2==0 and n('jk',f,1.5,0,70+2*j)
    # there it is
    ch('orgel',373,48,'F#2 C3',50);n('bs',373,20,'F#1',80);n('bs',398,24,'F#1',84);zittern('git',390,423,'F#3',18,60,1.8)
    # there's always a way
    n('bs',428,6,'C2',60);n('mute',436,3,'G2',56);n('mute',442,3,'G2',56);[n('lead',450+i*.6,1.2,mid('C4')+i*3,70) for i in range(5)];n('js',453,2,0,80);[n('git',f,l,p,72) for f,l,p in((460,3,'E4'),(463,3,'G4'),(466,9,'C5'))];ch('orgel',466,12,'C4 E4 G4',50);matt(470,484,7.,.9,0,1)
    [n('lead',484+i,1.6,mid('C6')-i*2,56) for i in range(10)];ch('dist',494,9,'C3 Gb3 C4',104);n('jk',494,4,0,110);n('jc',494,16,0,66);n('bs',494,9,'C2',104);n('mute',516,3,'F#2',50);n('mute',520,3,'C2',50)
    # four o'clock
    for j in range(24): f=552+j*2.6;v=min(1.,.5+j*.05);n('jk' if j%2==0 else 'js',f,2,0,86*v);ch('dist',f,2.6,('C3 G3','C3 G3','Eb3 Bb3','F3 C4')[(j//4)%4],82*v);n('bs',f,2.4,('C2','C2','Eb2','F2')[(j//4)%4],96*v)
    n('jc',571,20,0,96);n('jc',592,20,0,70);[n('lead',566+i*.9,1.5,mid('C5')+(0,3,7,10)[i%4]+(i//4),50) for i in range(28)];ch('dist',615,14,'C3 G3 C4',80)
    # well then
    matt(646,694,8.,.8);[n('orgel',f,l,p,56) for f,l,p in((654,10,'E4'),(664,6,'G4'),(670,18,'C4'))]
    ch('dist',710,8,'C3 G3 C4',100);n('jk',710,3,0,104);n('jc',710,16,0,64);n('bs',710,7,'C2',104);n('mute',730,3,'F3',54);n('mute',734,3,'C3',54);ch('git',747,5,'C3 G3 C4 E4',70);n('jk',747,3,0,90);b.save()
if __name__=='__main__': noten()
