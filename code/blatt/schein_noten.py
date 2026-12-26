"""schein_noten.py: the score for "The slip", 404 pictures. SF2=... python3 schein_noten.py
A standoff for tuba and plucked strings. It stops when he shouts, because everything does"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(tub=(58,.2,1.1,.3),spc=(45,-.1,1.15,.35),kla=(71,-.2,.95,.3),wah=(59,.3,.75,.3),tim=(47,.1,1.3,.4),xy=(13,.3,.85,.22));N=404
def noten():
    b=Band('schein',N);n=b.n;ch=b.ch
    def gang(a,e,v=1.,q=8):
        for j,f in enumerate(range(a,e,q)):
            [n('tub',f,5,('C2','G1','C2','Eb2')[j//2%4],78*v),n('jk',f,3,0,50*v)] if j%2==0 else [ch('spc',f,3,('Eb3 G3','D3 G3','Eb3 G3','F3 Ab3')[j//2%4],58*v),n('js',f,2,0,24*v)];n('jh',f,1.5,0,26*v)
    gang(0,16);[n('tim',16+i*1.2,1.6,'C2',24+i*8) for i in range(10)]
    ch('tub',30,4,'C2 F#2',120);n('tim',30,8,'C2',112);n('jc',30,20,0,86);[n('tim',34+i*1.2,1.6,'C2',84-i) for i in range(26)]
    n('clv',80,3,0,50);n('bn',86,5,'G2',58);n('bn',92,4,'Eb2',56);[n('spc',f,3,p,66) for f,p in((96,'C4'),(98,'Eb4'),(100,'G4'))];n('tri',100,8,0,40);n('kla',107,8,'Gb3',58)
    for i,f in enumerate(range(114,176,8)): n('spc',f,3,('C3','Eb3','F3','Gb3','F3','Eb3','D3','Db3')[i%8],58+i);n('jh',f+4,1.5,0,20)
    [n('kla',154+i*4,4,p,60) for i,p in enumerate(('C4','B3','Bb3'))];ch('tub',183,3,'C2 C3',112);n('jk',183,3,0,100)
    for i,f in enumerate(range(192,228,8)): n('wb',f,2,0,60);n('wb',f+4,2,0,40);n('tub',f,4,('C2','G1')[i%2],70)
    n('bn',229,5,'G2',62);n('bn',234,6,'C2',66);ch('spc',243,4,'C3 Eb3 G3',62);n('kla',244,9,'C4',56)
    n('bn',262,5,'G2',50);n('clv',268,2,0,40);n('bn',284,5,'Eb2',50);n('spc',294,3,'C4',64);n('spc',297,3,'Eb4',66);n('spc',300,3,'G4',72);n('tri',300,8,0,40);gang(306,328,.8)
    ch('tub',340,8,'C2 G2',108);n('tim',340,8,'C2',100);n('jk',340,4,0,96);[n('wah',351+i*5,5.2,p,70-i*5) for i,p in enumerate(('Eb4','D4','Db4'))];n('wah',366,16,'C4',52);n('spc',390,3,'G3',66);n('spc',395,5,'C3',78);n('tub',395,6,'C2',82);b.save()
if __name__=='__main__': noten()
