"""lennon_noten.py: the tune for "Lennon the Kid", 470 pictures. Loud, tiny, loud. SF2=... python3 lennon_noten.py"""
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../pen']
import band;from band import Band
band.I.update(sy=(38,.0,1.0,.12),eg=(30,-.3,.62,.2),eg2=(29,.35,.55,.2),tp=(61,.2,1.0,.4),hn=(60,-.3,1.,.45),tub=(58,.1,1.2,.3),tim=(47,.1,1.4,.4),taiko=(116,0,1.5,.4),st=(48,-.15,.8,.4),box=(10,.1,1.0,.5),cel=(8,.15,.9,.5),xy=(13,.3,.9,.22),spc=(45,-.1,1.1,.35),vc=(42,.2,1.05,.4),harf=(46,-.3,.9,.5),fl=(73,.25,.8,.4),org=(16,.1,.5,.35))
N=470;S1,S2,S3,S4,S4B,S2U,S4C,S5,S6,S7=0,74,132,166,206,236,268,284,314,384
def noten():
    b=Band('lennon',N);n=b.n;ch=b.ch;mid=band.mid
    def groove(a,e,v=1.,q=6,tr=0,fill=1):
        R='E2 E2 r E2 G2 r A2 Bb2 E2 E2 r E2 D2 r E2 G2'.split()
        for j,f in enumerate(range(a,e,q)):
            p=R[j%16];p!='r' and n('sy',f,q*.9,mid(p)+tr,96*v);n('jh',f,1.5,0,(50 if j%2==0 else 34)*v);j%8 in(0,3) and n('jk',f,3,0,112*v);j%8==4 and n('js',f,3,0,108*v);j%8==7 and n('jk',f,3,0,80*v)
            if j%8 in(0,3,6): [n(g,f,q*(2.4 if j%8==6 else 1.6),mid(p2)+tr,78*v) for g in('eg','eg2') for p2 in('E3','B3','E4')]
        fill and [n('js',e-9+i*2.4,2,0,80+i*8) for i in range(4)]
    roll=lambda a,e,v=30,v2=112,i='tim',p='E2',s=1.2: [n(i,a+j*s,s*1.4,p,v+(v2-v)*j/max(1,int((e-a)/s))) for j in range(int((e-a)/s))]
    def schlag(f,k='E2 B2 E3',v=120,l=10): ch('tp',f,l,k,v);ch('hn',f,l,k,v-10);ch('tub',f,l,k.split()[0],v);n('taiko',f,8,'C3',122);n('jk',f,4,0,120);n('tim',f,8,k.split()[0],112);n('jc',f,20,0,96)
    TH=[(0,12,'B4'),(12,12,'E5'),(24,6,'D5'),(30,18,'E5')]
    # here he is
    schlag(0);groove(0,72);[(n('tp',12+f,d*.95,p,92),n('hn',12+f,d*.95,mid(p)-12,80)) for f,d,p in((0,6,'E4'),(6,6,'G4'),(12,12,'A4'),(24,6,'B4'),(30,12,'E5'))];n('cel',37,8,'E7',70)
    # down
    schlag(S2,'E2 B2',112,6);n('sy',S2,58,'E1',70);[(n('xy',S2+8+i*12,4,p,96),n('tub',S2+8+i*12,6,q,92),n('js',S2+8+i*12,2,0,70)) for i,(p,q) in enumerate((('E6','E3'),('C#6','C#3'),('A5','A2'),('E5','E2')))];roll(S2+44,S3,30,116)
    schlag(S3,'E3 B3 E4',116,5);[n('fl',S3+4+i*.9,1.6,mid('E7')-i*2,72) for i in range(18)];[n('harf',S3+4+i*.9,3,mid('E6')-i*2,60) for i in range(18)];n('cel',S3+20,10,'E7',74);n('tri',S3+20,8,0,40)
    # the same tune, his size
    [n('box',S4+2+f*.62,d*.7,mid(p)+24,74) for f,d,p in TH];[n('box',S4+2+f,4,p,46) for f,p in((0,'E5'),(7.5,'B5'),(15,'E5'),(22,'B5'))];[n('vc',S4+22+i*1.4,2,mid('Bb1')+(i%2),26+i*2.2) for i in range(32)];n('tub',S4+32,10,'Bb1',70)
    [n('st',S4B+i*1.3,2,mid('Bb3')+(i%2),40+i*2) for i in range(12)];n('bn' if 0 else 'hn',S4B+4,8,'F2',80);[(n('jk',S4B+16+i*4,3,0,86+i*6),n('jh',S4B+18+i*4,2,0,50)) for i in range(4)];n('sy',S4B+16,14,'E2',84)
    # up
    [(n('xy',S2U+4+i*7,4,p,98),n('tub',S2U+4+i*7,6,q,96),n('taiko',S2U+4+i*7,4,'C3',90)) for i,(p,q) in enumerate((('E5','E2'),('A5','A2'),('C#6','C#3'),('E6','E3')))];[n('js',S2U+4+i*1.75,2,0,40+i*3) for i in range(25)];roll(S2U+20,S5,40,122)
    [n('st',S4C+i*.9,2,mid('E4')+i,80) for i in range(17)];[n('tp',S5+i*1.7,2,mid('E3')+i*2,100) for i in range(8)];[n('tub',S5+i*1.7,2,mid('E2')+i,96) for i in range(8)];schlag(S5+14,'E1 E2 B2',126,16);n('gong',S5+14,40,0,96)
    # everything's big now
    for k,(f,c) in enumerate(((0,'E2 B2 E3 G#3'),(24,'C2 G2 C3 E3'),(48,'D2 A2 D3 F#3'))): ch('hn',S6+f,23,c,96);n('tub',S6+f,22,c.split()[0],110);n('taiko',S6+f,8,'C3',118);n('taiko',S6+f+12,8,'C3',96);n('tim',S6+f,10,c.split()[0],104);n('jc',S6+f,24,0,84);ch('st',S6+f,23,' '.join(p[:-1]+str(int(p[-1])+2) for p in c.split()[1:]),66);n('sy',S6+f,22,c.split()[0],80);n('js',S6+f+12,3,0,108)
    [(n('tp',S6+f,d*.96,p,112),n('tp',S6+f,d*.96,mid(p)-12,96)) for f,d,p in((0,12,'B4'),(12,12,'E5'),(24,6,'D5'),(30,18,'E5'),(48,6,'F#5'),(54,14,'A5'))]
    # the name, letter by letter
    [(n('xy',S7+2+i*3,4,p,100),n('spc',S7+2+i*3,4,mid(p)-12,100),n('jk',S7+2+i*3,3,0,96+i*4),n('tp',S7+2+i*3,3,p,84+i*5)) for i,p in enumerate(('E4','G4','A4','B4','D5','E5'))];[n('st',S7+16+i*.9,2,mid('E4')+i,60+i*2) for i in range(20)];roll(S7+18,S7+34,40,120)
    schlag(S7+34,'E2 B2 E3 G#3',124,5);schlag(S7+40,'A2 E3 A3 C#4',122,5);schlag(S7+46,'E2 B2 E3 G#3 B3 E4',126,26);[n(g,S7+46,26,p,92) for g in('eg','eg2') for p in('E3','B3','E4')];n('sy',S7+46,24,'E1',100);ch('st',S7+46,28,'E4 G#4 B4 E5',84);b.save()
if __name__=='__main__': noten()
