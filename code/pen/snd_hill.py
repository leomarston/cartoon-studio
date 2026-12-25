"""snd_hill.py: the band and the sounds for the hill that is a cat. python3 snd_hill.py mx"""
from snd_kit import *
N=800
def music():
    b=Band('hill',N);n,seq,ch=b.n,b.seq,b.ch;S=10.5
    # he marches, and so does a very small brass band that is just as cross
    for k in range(14):
        f=k*S
        if f>146: break
        n('tu',f,5,('E2','B1','E2','B1','A1','E2','A1','B1','C2','G1','C2','G1','B1','B1')[k],84);n('bd',f,2,0,60);n('sn',f+S/2,1.5,0,44);k%4==3 and [n('sn',f+S/2+q*1.75,1.2,0,36+4*q) for q in range(3)]
        k%2 and ch('bn',f+S/2,3,('B2 E3','B2 E3','C3 E3','C3 E3','E3 G3','E3 G3','D#3 A3')[k//2],58)
    seq('bn',0,S/2,'E3 r G3 E3 B3 r B3 A3 G3 r F#3 G3 E3 r r r A3 r C4 A3 E4 r E4 D4 C4 r B3 r',86,S*.38)
    # and stops, one beat after him
    n('tu',152,8,'A#1',60);n('pz',168,4,'E3',44);n('cl',171,9,'A#3',50)
    # it's a cat
    ch('tr',182,26,'E3 A#3 D4 F4',84);ch('bs',184,5,'E2 A#2 E3',78);n('gong',183,22,0,54);n('hp',188,10,'E6',50);n('cel',192,12,'F6',44)
    # on tiptoe: one step is twenty-seven pictures, and the band puts its foot down with him
    for k in range(3):
        f=222+27*k;ch('st',f+2,13,('E5','F5','F#5')[k],36);seq('pz',f+14.5,1.6,('E3 G3','F3 G#3','F#3 A3')[k],80,2.);n('cb',f+15,7,('E2','F2','F#2')[k],54);n('xy',f+15,2,('B5','C6','C#6')[k],44);n('tri',f+20,5,0,26)
    seq('cl',301,1.5,'C5 B4 A#4 A4 G#4 G4 F#4 F4 E4 D#4 D4',66,1.6);n('tmb',318,3,0,60)
    # the tail looks for something
    for f,p in((322,'E3'),(326,'F3')): n('pz',f,2.6,p,70)
    n('jc',334,4,0,84);ch('egd',331,4,'E2 B2',84);n('jk',334,3,0,104);[n('bng',342+q*2,2,q%2,58+3*q) for q in range(6)];ch('egd',356,5,'G2 D3',86);n('jc',358,5,0,80);n('jk',358,3,0,104);[n('bng',362+q*1.6,2,q%2,62+4*q) for q in range(6)];ch('egd',373,5,'Bb2 F3',90);n('jc',374,5,0,90);n('jk',374,3,0,110)
    n('tim',391,8,'E2',58);[n('wb',396+q*4,1.5,q%2,34) for q in range(2)]
    # she's awake
    ch('tr',407,30,'E4 F4 B4',56);n('gong',408,16,0,40);n('ub',416,10,'F1',60)
    # so he strokes her
    seq('cel',441,5.25,'E5 G5 B5 A5 G5 E5',46,6.);seq('hp',441,10.5,'C4+G4 A3+E4 D4+A4',48,12);n('cl',441,20,'E4',44);n('cl',462,10,'D4',40)
    # what that does
    [seq('mar',474+q*1.5,1.5,('C3','G3')[q%2],44+1.2*q,1.4) for q in range(20)];n('tu',474,26,'C2',56)
    seq('fl',502,1.25,'G6 F6 E6 D6 C6 B5 A5 G5 F5 E5 D5 C5 B4 A4 G4 E4',70,1.4);n('tb',522,5,'C3',70);n('jk',522,3,0,80)
    # and there he stays. A lullaby for somebody who has other plans
    n('cui',538,6,1,62);T=9.
    seq('gt',548,T/2,'C3 G3 C4 E4 G4 E4 C4 G3 A2 E3 A3 C4 E4 C4 A3 E3 F2',62,T*.9);seq('oca',566,T,'E5 r D5 C5 r A4 G4',52,T*.95);ch('rh',622,14,'F3 A3 C4 E4',36)
    # a plan
    n('pz',617,3,'G4',56);n('pz',621,4,'C5',62);seq('st',634,2,'G3 A3 B3 C4 D4',56,2.4,3);n('pz',645,3,'G4',60)
    seq('pz',646,2.6,'E4 F4 G4 A4 B4 C5 D5',60,2.2);n('jk',669,3,0,96);ch('bs',669,3,'G2 D3 F3',84);n('jc',682,5,0,70);n('tu',683,5,'G1',84)
    # and the band is on his side again
    for k in range(9):
        f=700+k*12.5
        if f>N-4: break
        n('tu',f,5,('C2','G1','C2','G1','F1','C2','G1','G1','C2')[k],82-3*k);n('jk',f,2,0,60-3*k);n('jr',f+6.25,2,0,44-2*k);n('jr',f+10.4,1.5,0,34);ch('gt',f+6.25,4,('E4 G4 C5','D4 G4 B4','E4 G4 C5','D4 G4 B4','F4 A4 C5','E4 G4 C5','D4 F4 B4','D4 F4 B4','E4 G4 C5')[k],58-3*k)
    seq('pic',700,12.5/3,'G5 r E5 G5 r C6 B5 r G5 D6 r r C6 r A5 F5 r A5 G5 r r',54,3.4);seq('bn',729,3.1,'E3 r F3 E3 r D3 E3',50,3.)
    b.save()
def purr(np,SR,d,seed=2):
    """twenty-six small knocks a second, in and out"""
    from scipy.signal import butter,sosfilt
    r=np.random.RandomState(seed);L=int(d*SR);t=np.arange(L)/SR;y=np.zeros(L);x=0.
    while x<d-.06:
        in_=(x%1.25)<.62;f=26. if in_ else 23.;k=int(x*SR);m=int(.055*SR);q=np.arange(m)/SR;g=(1. if in_ else .72)*r.uniform(.8,1.1);z=(np.sin(2*np.pi*(92 if in_ else 78)*q)*np.exp(-q/.014)+.55*np.sin(2*np.pi*213*q+1)*np.exp(-q/.009)+.30*r.randn(m)*np.exp(-q/.006))*g;y[k:k+m]+=z[:L-k];x+=1/f*r.uniform(.95,1.05)
    y=sosfilt(butter(2,[60,1800],'band',fs=SR,output='sos'),y);e=.55+.45*np.abs(np.sin(np.pi*t/.625));return y*e/np.abs(y).max()*.6
def breath(np,SR,d,out=True,seed=1):
    """a big animal asleep"""
    from scipy.signal import butter,sosfilt
    r=np.random.RandomState(seed);L=int(d*SR);t=np.arange(L)/SR;w=sosfilt(butter(2,[(170 if out else 420),(900 if out else 1900)],'band',fs=SR,output='sos'),r.randn(L));e=np.sin(np.pi*np.clip(t/d,0,1)**(.6 if out else 1.3))**1.5;return w*e/np.abs(w).max()*.5
def mix():
    k=Kit('hill',N);P,foot,np,SR=k.P,k.foot,k.np,k.SR
    f=0
    for q in range(15):
        f=q*10.5+2
        if f<30: foot(f,2,-.1)
        elif f<150: P(f,IM+'impactSoft_medium_00%d'%(q%5),-6,1.15,0,cut=6);P(f,RP+'cloth%d'%(1+q%4),-16,1.3,0,cut=6)
    for f in(150,152): P(f,IM+'impactSoft_medium_002',-9,1.,0,cut=6)
    # she sleeps: in (short), out (long)
    for q in range(9):
        f=20+q*62.
        if f>520: break
        g=(-20+8*min(1.,q/3.)) if f<390 else -13;k.raw(f,breath(np,SR,.95,False,q),g+2);k.raw(f+25,breath(np,SR,1.45,True,q),g+4)
    P(165,'rubber_stretch_01',-14,1.3,0,cut=8);P(180,OG+'whoosh-4',-4,.8,0);P(190,OG+'heartbeat-1',-8,1.,0);P(206,OG+'heartbeat-1',-7,1.,0)
    for q in range(3): f=222+27*q;P(f+2,'rubber_stretch_0%d'%(1+q),-16,1.5+.1*q,.1*q,cut=12);P(f+14,IM+'impactSoft_medium_00%d'%q,-8,1.3,.1*q,cut=6);P(f+15,OG+'spring-%d'%(1+q),-20,1.2,.1*q,cut=6,lp=2400)
    P(301,OG+'breath-3',-8,1.5,0,cut=6);P(303,RP+'cloth3',-5,1.2,0);P(318,IM+'impactSoft_medium_001',-3,1.,.1);P(319,OG+'spring-3',-13,1.2,.1,cut=9)
    for f,pn,pp in((330,-.3,1.1),(354,-.2,1.3),(371,.4,1.),(386,-.2,1.5)): P(f-2,OG+'whoosh-4',-1,pp,pn);P(f,'swish_03',-7,.9,pn)
    P(329,OG+'pop-2',-9,1.3,0);P(334,IM+'impactSoft_heavy_001',-3,1.1,0);P(343,IM+'impactSoft_medium_003',-5,1.1,0);P(355,'rubber_stretch_02',-9,1.4,0,cut=8);P(371,OG+'pop-2',-8,1.5,0);P(372,OG+'spring-5',-10,1.3,0,cut=12);P(389,IM+'impactSoft_medium_004',-4,1.,0);P(392,RP+'cloth1',-8,1.,0);P(393,OG+'pop-4',-13,.9,0)
    for f in(406,420,433): P(f,OG+'heartbeat-1',-6,1.05,0)
    P(407,'rubber_stretch_04',-13,.8,0,cut=7);P(408,OG+'pop-1',-12,.7,0)
    for q,f in enumerate((445,452.5,460,467.5)): P(f,RP+'cloth%d'%(1+q%4),-9,1.5,(-.1,.1)[q%2],cut=6)
    pr=purr(np,SR,13.);e=np.interp(np.arange(len(pr))/SR*24,[0,14,24,58,75,200,312],[0,.5,1.,1.,.36,.30,0]);k.raw(456,pr*e,0.5);P(474,'wheels_rattle_02',-15,1.2,0,cut=28)
    P(505,RP+'cloth3',-5,1.4,.1);P(506,'slide_whistle_down_02',-17,1.2,.1,cut=16);P(522,IM+'impactSoft_heavy_002',0,1.1,.15);P(522,'squeak_toy_04',-12,.9,.15,cut=6);P(528,OG+'breath-2',-13,1.4,.15,cut=9)
    P(537,OG+'whoosh-4',-9,.8,.1);P(541,IM+'impactSoft_heavy_003',-1,.9,.1);P(543,'squeak_toy_03',-7,1.,.1,cut=8);[P(f,OG+('clock_tick-3','clock_tick-4')[q%2],-15+3*sin_(q),1.+.02*q,-.5) for q,f in enumerate(range(556,618,6))];P(575,OG+'breath-2',-17,1.1,.1,cut=16)
    P(613,'squeak_toy_05',-19,1.3,.1,cut=3);P(631,'rubber_stretch_03',-5,1.,.3,cut=14,p2=1.6);P(642,RP+'cloth4',-8,1.5,.5,cut=5);P(645,'rubber_stretch_02',-6,1.5,.4,cut=16,p2=.9);P(661,RP+'cloth2',-6,1.3,.2,cut=6);P(667,OG+'pop-2',-3,1.,.2);P(668,OG+'whoosh-4',-5,1.5,.2);P(671,'squeak_toy_03',-15,.8,.1,cut=5);P(682,IM+'impactSoft_heavy_001',-1,1.15,.25);P(682,'bonk_cowbell_01',-26,2.6,.25,cut=8);P(691,RP+'cloth1',-11,1.2,.25)
    for q in range(8):
        f=704+q*12.5
        if f<N: foot(f,0,.3+.05*q,True);P(f+1,IM+'impactTin_medium_00%d'%(q%4),-17,2.1,.3+.05*q,cut=7)
    P(729,'rubber_stretch_04',-17,.7,-.2,cut=6)
    k.out([('march',150,-24),('stop',32,-32),('cat',40,-26),('tiptoe',80,-30),('slide',26,-27),('tail',72,-23),('awake',40,-29),('stroke',30,-28),('purr',32,-29),('fall',24,-25),('trapped',90,-28),('plan',52,-27),('out',32,-24),('strut',100,-24)])
sin_=lambda q:0.
if __name__=='__main__': ('m' in sys.argv[1]) and music();('x' in sys.argv[1]) and mix()
