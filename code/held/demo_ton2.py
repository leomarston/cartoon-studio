"""demo_ton2.py: voices, noises, room and music of the demo. python3 demo_ton2.py <sounds folder> <silent film> <finished film>
The rule: a noise only where something in the story HAPPENS, and then a big one. His sound is an oven: tick tick tick, whoomp."""
import sys,os,subprocess,random,numpy as np,soundfile as sf
from pedalboard import Pedalboard,Distortion,HighpassFilter,LowpassFilter,PeakFilter,LowShelfFilter,HighShelfFilter,Compressor,Reverb,Limiter,Gain,Delay,time_stretch
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from orch import begrenz
SR=48000;FPS=24.;N=1392;TD='/home/claude/test/demo/';L=int((N/FPS+1)*SR);R=random.Random(4);NR=np.random.RandomState(4)
A=dict(a1=0,a2=126,a3=188,a4=228,a5=306,a6=352,a7=386,a8=422,a9=492,a10=536,a11=610,a12=668,a13=734,a14=792,a15=850,a16=886,a17=922,a18=950,a19=998,a20=1064,a21=1112,a22=1152,a23=1210,a24=1298)
bus={k:np.zeros((L,2),np.float32) for k in('wort','ton','luft')};_c={}
fx=lambda x,*pb:Pedalboard(list(pb))(np.atleast_2d(x.astype(np.float32)),SR)
def leg(b,x,f,db=0.,pan=0.):
    x=np.atleast_2d(x);x=x if x.shape[0]<3 else x.T;l=x[0];r=x[-1];a=int(round(f/FPS*SR));o=max(0,-a);a=max(0,a);e=min(L,a+x.shape[1]-o);g=10**(db/20.)
    if e>a: bus[b][a:e,0]+=l[o:o+e-a]*g*np.cos((pan+1)*np.pi/4)*1.414;bus[b][a:e,1]+=r[o:o+e-a]*g*np.sin((pan+1)*np.pi/4)*1.414
def lade(n):
    if n not in _c:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+n+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32);e=np.sqrt(np.convolve(x*x,np.ones(2400)/2400,'same'));_c[n]=x/(e.max()+1e-9)*.2
    return _c[n]
def s(n,f,db=0.,r=1.,pan=0.,l=None,fi=0.,fo=.03,hp=None,lp=None,hall=0.,gr=.5,ab=0.,b='ton'):
    """one recorded noise. r: speed (lower = heavier); a pair glides. l: pictures. hall: how much room"""
    x=lade(n)[int(ab*SR):]
    if isinstance(r,tuple): m=int(l/FPS*SR);q=np.cumsum(np.linspace(r[0],r[1],m));x=np.interp(q%(len(x)-1),np.arange(len(x)),x)
    elif r!=1.: x=np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
    if l: x=np.tile(x,int(np.ceil(l/FPS*SR/len(x))))[:int(l/FPS*SR)] if b=='luft' else x[:int(l/FPS*SR)]
    x=x.copy();k=min(len(x)//2,int(fo*SR));x[-k:]*=np.linspace(1,0,k) if k else 1
    if fi: k=min(len(x)-1,int(fi*SR));x[:k]*=np.linspace(0,1,k)
    P=[]
    if hp: P+=[HighpassFilter(hp)]
    if lp: P+=[LowpassFilter(lp),LowpassFilter(lp)]
    if hall: P+=[Reverb(room_size=gr,damping=.4,wet_level=hall,dry_level=1.-hall*.4)];x=np.pad(x,(0,int(1.2*SR)));x=np.stack([x,x])
    leg(b,fx(x,*P) if P else x,f,db,pan)
# ---- recorded with a microphone: FilmCow Recorded SFX (free to use in films; not in this repository). FC=its folder
import glob
FC=os.environ.get('FC','/home/claude/samp/filmcow')+'/';_q={};_fl={}
def _datei(n):
    if n not in _fl:
        F=glob.glob(FC+'*/'+glob.escape(n)+'.wav');_fl[n]=F[0] if F else (_ for _ in ()).throw(SystemExit('no such sound: '+n))
    return _fl[n]
def hol(n):
    """mono, from its first real moment, as loud as the others"""
    if n not in _q:
        x,sr=sf.read(_datei(n),dtype='float32',always_2d=True);x=x.mean(1);x=np.interp(np.arange(int(len(x)*SR/sr))*sr/SR,np.arange(len(x)),x) if sr!=SR else x;x=Pedalboard([HighpassFilter(52),HighpassFilter(52),HighpassFilter(38)])(x.astype(np.float32),SR);e=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same'));on=int(np.argmax(e>.12*e.max()));x=x[max(0,on-int(.004*SR)):];e=np.sqrt(np.convolve(x*x,np.ones(2400)/2400,'same'));_q[n]=(x/(e.max()+1e-9)*.2).astype(np.float32)
    return _q[n]
def q(n,f,db=0.,r=1.,pan=0.,l=None,fi=0.,fo=.04,hp=None,lp=None,hall=0.,gr=.45,ab=0.,b='ton',dick=0.):
    """r: speed, a pair glides; lower is bigger. dick: weight added under it (shelf, dB)"""
    x=hol(n)[int(ab*SR):]
    if isinstance(r,tuple): m=int(l/FPS*SR);p=np.cumsum(np.linspace(r[0],r[1],m));x=np.interp(p[p<len(x)-1],np.arange(len(x)),x)
    elif r!=1.: x=np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
    if l: x=(np.tile(x,int(np.ceil(l/FPS*SR/len(x)))) if b=='luft' else x)[:int(l/FPS*SR)]
    x=np.array(x,np.float32);k=min(len(x)//2,int(fo*SR));
    if k: x[-k:]*=np.linspace(1,0,k)
    if fi: k=min(len(x)-1,int(fi*SR));x[:k]*=np.linspace(0,1,k)
    P=[]
    if hp: P+=[HighpassFilter(hp)]
    if lp: P+=[LowpassFilter(lp),LowpassFilter(lp)]
    if dick: P+=[LowShelfFilter(150,dick)]
    if hall: P+=[Reverb(room_size=gr,damping=.45,wet_level=hall,dry_level=1.-hall*.4)];x=np.pad(x,(0,int(1.3*SR)));x=np.stack([x,x])
    leg(b,fx(x,*P) if P else x,f,db,pan)
W=lambda n,k: '%s %d'%(n,R.randint(1,k))
# ---- things that happen more than once
def tritt(f,db=0.,pan=0.,r=1.):
    """a fridge puts its foot down"""
    q(W('metal hit floor large',5),f,db-5,.52*r,pan,l=26,fo=.5,lp=5200,hall=.10,dick=5);q(W('body fall with lots of bass',5),f-.6,db-2,1.15*r,pan,l=22,fo=.4,dick=3);q(W('metal hatch',6),f,db-9,.62*r,pan,l=14,fo=.3);q('silverware chaos %d'%R.randint(1,20),f+1,db-20,.8,pan,l=8,fo=.2)
def gross(f,db=0.,pan=0.,r=1.):
    """something really big lands"""
    q(W('body fall with lots of bass',5),f-.6,db-1,.80*r,pan,l=24,fo=.6,dick=4,hall=.14,gr=.7);q('water cooler slam %d'%R.randint(1,7),f,db-3,.62*r,pan,l=20,fo=.5,hall=.14,gr=.7);q(W('crashing through debris',14),f,db-8,.75*r,pan,l=24,fo=.5);s('sci-fi-sounds/lowFrequency_explosion_000',f,db-5,1.05*r,pan,l=24,fo=.6)
def scherben(f,db=0.,pan=0.,r=1.,klein=0):
    """ice breaks"""
    s('opengameart/ice-%d'%R.choice((3,4)),f,db-1,.9*r,pan)if not klein else None;q(W('glass and junk hit',4),f,db-5,1.15*r,pan,l=20,fo=.3,hp=500);q(W('ceramic statue breaking',5),f+.4,db-6,1.5*r,pan,l=22,fo=.4,hp=700);q('glass full of beads %d'%R.randint(1,40),f+2,db-14,1.2*r,pan,l=16,fo=.3)
def knopf(f,db=0.,n=1,r=1.):
    """the knob on his chest: a real stove knob, near"""
    q('knob clicky turn %d'%R.randint(1,28),f,db,r*.62,0,l=5*n,fo=.05);q(W('lever big',3),f,db-6,.8*r,0,l=6)
def funke_(f,db=0.): q('match lighting unsuccessful 1' if 0 else 'match lighting unsuccessful',f,db-4,1.5,0,l=2.2,fo=.02);q('clicky button %d'%R.randint(1,14),f,db-2,1.25);q(W('small metal case closed',3),f,db-10,1.7,l=4)
def zuend(f,db=0.,st=2.2,w=1,k=1.):
    """tick tick tick, whoomp: a gas ring. This is HIM"""
    [funke_(f+i*st,db-1+i) for i in range(3)]
    if w: g=f+3*st;q('match %d'%R.choice((1,2)),g,db+1,.55/k,0,l=26,fo=.6,dick=8);s('freesound/matchstick-1',g,db-3,.5/k,0,l=30,fo=.7);q('air duster 6',g,db-9,.32/k,0,l=22,fi=.03,fo=.6,lp=2600);q('body fall with lots of bass 4',g,db-3,.9/k,0,l=16,fo=.3);s('opengameart/campfire-1',g+2,db-12,.9/k,0,l=24,fi=.1,fo=.5)
def frost_(a,e,db=0.,pan=0.):
    """freezing: compressed air, breath of a cold store, and everything creaks"""
    d=e-a;q('air duster 6',a,db-2,(.75,.60),pan,l=d+4,fi=.03,fo=.25);q('gas leak',a,db-6,(1.1,.8),pan,l=d+6,fi=.05,fo=.3);s('opengameart/wind-1',a,db-6,1.7,pan,l=d+10,fi=.1,fo=.4,ab=1.);[q('glass sliding %d'%R.randint(1,18),a+3+i*(d/5.),db-12+i,.9+.1*i,pan-.2,l=12,fo=.2,hp=900) for i in range(5)];[s('opengameart/ice-%d'%(1+i%2),a+4+i*(d/3.),db-9+i*2,.8,pan-.4) for i in range(3)]
def ofentuer(f,auf=1,db=0.,pan=0.):
    if auf: q(W('rusty oven',9),f,db,1.55,pan,l=11,fo=.12,dick=3);q(W('metal latch',8),f,db-6,.8,pan)
    else: q(W('metal hatch',3),f-1,db+1,.85,pan,l=22,fo=.4,dick=4);q('closet door close %d'%R.randint(1,4),f,db-4,.7,pan,l=14,fo=.2);q(W('metal hits metal',12),f,db-14,.7,pan,l=16,fo=.4)
def quietsch_(f,db=0.,r=.6,pan=0.,l=12): q('chair squeak %d'%R.randint(1,20),f,db,r,pan,l=l,fo=.1,dick=3,hall=.12);q('rusty oven %d'%R.choice((1,4,6)),f,db-6,.8*r/.6,pan,l=l,fi=.05,fo=.15)
def stoff(f,db=0.,r=1.2,l=8): q('clothing movement %d'%R.randint(1,20),f,db-6,r,0,l=l,fi=.01,fo=.12)
def husch(f,db=0.,r=1.,l=9): q(W('swoosh',9),f,db-3,r,0,l=l,fo=.12)
def sohle(f,db=0.,r=1.3): q('footstep dirt %d'%R.randint(1,28),f,db,r,0,l=5,fo=.06);q('footstep leaves %d'%R.randint(1,40),f,db-12,r,0,l=4,fo=.05)
def toene():
    # the air of each place
    s('freesound/traffic-2',0,-30,1.,0,l=60,fo=1.4,b='luft');q('ambience - woods near suburbs',0,-31,1.,.3,l=50,fo=.8,b='luft');s('opengameart/wind-4',44,-24,.9,0,l=270,fi=1.0,fo=.2,b='luft');q('cold storage fan',60,-30,.8,0,l=246,fi=1.,fo=.2,b='luft')
    s('opengameart/wind-4',352,-23,1.1,0,l=316,fi=.1,fo=.1,ab=3,b='luft');q('cold storage fan',668,-14,.9,0,l=124,fi=.04,fo=.04,b='luft');q('ambience - small motor and water dripping 1',668,-18,.8,0,l=124,fi=.04,fo=.04,b='luft');s('opengameart/wind-4',792,-27,.9,0,l=94,ab=6,b='luft')
    s('opengameart/wind-4',950,-19,.75,0,l=48,ab=2,b='luft');s('opengameart/wind-4',998,-27,1.,0,l=66,ab=5,b='luft');s('opengameart/wind-4',1064,-20,.75,0,l=88,ab=8,b='luft');s('freesound/traffic-2',1152,-25,1.,0,l=146,fi=.3,fo=.1,ab=4,b='luft');q('ambience - woods near suburbs',1152,-28,1.,.4,l=146,fi=.3,fo=.2,ab=9,b='luft')
    # 1: he comes
    for f,d in((6,-6),(20,-3),(33,0)): tritt(f,d,.4-f*.01);quietsch_(f+5,-17,.55,.3,8)
    tritt(42,-10,.25,1.15);ofentuer(43,1,-6,.3);frost_(49,71,-1,-.15);scherben(58,-9,-.5,.9);scherben(68,-6,-.3,.75);ofentuer(75,0,-3,.3);[q(W('shelves rattling',6),80+i*6,-18,1.2,.3,l=5) for i in range(4)];quietsch_(100,-15,.6,.3,12)
    # 2, 3: lunch
    q('cat eating',126,-7,1.05,0,l=12,ab=3.,fo=.05);q('bag of tortilla chips 2',128,-22,1.2,0,l=8);stoff(152,-4,1.1,9);quietsch_(190,-7,.75,0,9);tritt(197,-16,0,1.3)
    # 4: up, behind the back, there
    husch(236,-7,1.1);stoff(243,-8);q('catch ball 7',260,-6,1.1,.3);stoff(270,-6,1.,8);q('punch soft thud 3',277,-6,1.);knopf(277,-3)
    # 5
    knopf(311,3,1,1.);[funke_(312.6+i*2,-1+i) for i in range(3)];knopf(319,4,1,1.12);frost_(320,332,2);scherben(322,3,0,.8);s('opengameart/ice-1',323,-1,.9);q('knob clicky turn 1',335,2,(.95,.6),0,l=11,fo=.05);q('metal switch 3',346,1,.6);q(W('lever big',3),346,1,.55)
    # 6, 7: it gets small
    frost_(352,359,-5,.2);[(q('balloon %d'%(5+i*3),z_,-9-i,1.0+.28*i,-.2,l=6,fo=.05),q('rubber wobble %d'%(3+i*4),z_,-8-i,.9+.3*i,-.2,l=7,fo=.08)) for i,z_ in enumerate((358,366,370,374,378))];ofentuer(368,0,-12,.5);q('fudge pop 4',380,-13,1.6);[quietsch_(370+i*5,-22,.7,.5,4) for i in range(3)]
    stoff(388,-9,1.5,14);tritt(408,-7,0,.7);q('bottles dropped 3',409,-15,1.4,-.5,l=14,fo=.3)
    # 8, 9: the boot
    quietsch_(430,-13,.5,0,18);quietsch_(452,-14,.46,0,16);quietsch_(478,-6,.42,0,14);husch(494,-12,1.4);[sohle(498+i*2.4,-13,1.7) for i in range(5)];q('metal sliding 4',500,-6,(.55,.8),0,l=16,fi=.4,fo=.03);husch(510,-10,1.2)
    gross(516,5,.1);tritt(516,2,.1,.75);scherben(517,-4,.2,.8);q('bottles dropped 6',518,-10,1.,-.5,l=20,fo=.4);q('body fall 6',528,-9,1.25,-.6);q('rocks handle 8',524,-13,1.1,.3,l=20,fo=.4);q('wood bark friction 4',532,-16,1.2,.5,l=16,fo=.4)
    # 10
    stoff(537,-3,1.3,10);sohle(546,-14);stoff(553,-10,1.1);stoff(564,-9,1.1);q('punch 11',585,-2,1.15);q('slap 5',585,-6,.9);stoff(600,-8);[sohle(604+i*2.4,-14,1.6) for i in range(3)]
    # 11: up
    [sohle(611+i*2.4,-11,1.6) for i in range(4)];stoff(620,-7,1.3);q('metal hit floor small 2',624,-9,1.2,.2,l=10,fo=.2);stoff(627,-9,1.5);q(W('metal hit',9),638,-6,1.4,0,l=14,fo=.3);quietsch_(640,-15,1.3,0,10);stoff(648,-7,1.4,10);q('metal sliding 6',653,-10,1.3,0,l=10,fo=.15);stoff(660,-9,1.6)
    # 12: a shelf of wire under his feet, everything rings
    [q('metal cup set down %d'%(1+i%6),669+i*3.4,-15,1.5,-.4+i*.1,l=8,fo=.2,hall=.35,gr=.75) for i in range(5)];stoff(691,-10);q('metal hits metal 5',698,-12,1.1,-.1,l=16,fo=.4,hall=.35,gr=.75);[q('metal cup set down %d'%(1+i%6),727+i*2.4,-14,1.7,-.2+i*.15,l=6,fo=.15,hall=.35,gr=.75) for i in range(3)]
    # 13: push
    for z_,d in((738,-8),(747,-6),(757,-4),(765,-3)): quietsch_(z_,d,.62,.2,9);q('metal dragged on floor %d'%R.randint(1,20),z_,d-7,.7,.2,l=8,fo=.1);q('footstep dirt 3',z_+3,d-10,1.4)
    q('knob clicky turn 7',768,4,(.45,1.0),.1,l=9,fo=.03);q('metal switch 5',776,5,.42,.1);q('metal hatch 1',776,2,.7,.1,l=20,fo=.4,dick=4);husch(770,-6,.9);q('body fall 2',781,-7,1.3,-.4);zuend(778,-1,2.2,1,1.2);stoff(784,-9)
    # 14, 15: a kettle
    s('freesound/frying_sizzle-2',800,-22,.8,0,l=66,fi=1.2,fo=.1);q('water moving through 3',808,-14,.8,0,l=58,fi=.5,fo=.1);[q('air duster %d'%(3+i%3),z_,-15+i*1.5,.8,(-.4,.4)[i%2],l=10,fo=.2) for i,z_ in enumerate((811,824,834,842))];s('opengameart/steam_whistle-2',826,-7,(.62,1.45),.1,l=40,fi=1.3,fo=.02,hall=.12)
    [q(W('shelves rattling',6),849+i*4,-9+i*1.5,1.1,.2,l=6) for i in range(5)];[q(W('metal hit floor medium',5),851+i*3.6,-14+i*1.6,.9,.2,l=8,fo=.1) for i in range(5)];quietsch_(852,-10,.5,.2,14)
    ofentuer(866,1,3,.2);gross(866,1,.1,1.15);q('metal hatch 2',866,3,.8,.3,l=26,fo=.5,ab=.55);q(W('splash big',10),866,4,.85,-.3,l=20,fo=.35,dick=4);q(W('splash big',10),869,2,1.05,-.5,l=17,fo=.3);s('opengameart/ocean_wave-4',866,-2,1.25,-.4,l=20,fo=.3);scherben(868,-6,-.3,1.1)
    # 16: his fist, the ice, the knob
    q('body fall 9',890.5,-2,1.05);sohle(891,-5,1.);stoff(888,-7,1.2);q('punch soft thud 5',895,-4,1.1);scherben(893,-5,0,1.1);stoff(906,-8);knopf(909,1,1,.9);q('knob clicky turn 12',911,3,(.6,1.05),0,l=6,fo=.03);zuend(908,1,2.1,1,1.)
    # 17, 18: the other way
    [(q('rubber wobble %d'%(20-i*4),z_,-6+i*1.5,.8-.16*i,0,l=9,fo=.1,dick=5),q('balloon %d'%(20-i*3),z_,-9+i,.75-.13*i,0,l=8,fo=.08)) for i,z_ in enumerate((924,927,930,933))];q('umbrella opening 2',922,-6,.5,0,l=16,fo=.2);gross(936,6,0,.85);q('glass and junk hit 2',939,-14,1.2,.6,l=20,fo=.4);q('car sedan door shut 2',938,-16,.9,-.6)
    q('metal sliding 2',950,-14,.45,0,l=20,fi=.05,fo=.5,lp=900);s('opengameart/whoosh-1',950,-10,.5,0,l=24,fi=.1,fo=.5);q('bushes 5',952,-18,1.2,0,l=20,fo=.4);stoff(972,-9,.7,14)
    # 19, 20: shaking knees
    [q(W('shelves rattling',6),1000+i*10,-20,1.7,0,l=7,fo=.1) for i in range(6)];q('water splashing small 4',1019,-18,1.1);q('water splashing small 9',1030,-18,1.1);stoff(1098,-5,.6,12);q('rope tighten 1',1106,-9,.8,-.3,l=10,fo=.05)
    # 21: off he goes
    q('bat hit 3',1118,5,.75);q('slap 3',1118,1,.7);q('metal hit floor large 3',1118,2,.9,.1,l=20,fo=.5,hall=.15);q('metal clang 2',1118.5,-1,.9,.2,l=20,fo=.4);q('slide whistle 12' if 0 else 'woosh 11',1118,-4,.8,l=10);s('opengameart/whoosh-4',1120,-9,.8,.4,l=14,fo=.3);q('glass ding 4',1144,-6,1.9,.5,l=26,fo=.8,hall=.3)
    # 22, 23: four fifty
    q('umbrella handling 6',1153,-10,1.1,0,l=8);q('spatula hit 10',1158,-7,1.3,.3);q('spatula hit 6',1161,-9,1.4,.3)
    husch(1211,-7,.55,14);q('metal sliding 1',1212,-8,(.5,.9),0,l=14,fi=.4,fo=.02);[sohle(1214+i*3,-11,1.) for i in range(2)];gross(1226,5,0,1.05);q('anvil hit 4',1226,-2,.42,0,l=22,fo=.6,hall=.12);q('metal hit floor large 2',1226,0,.62,0,l=22,fo=.6);q('crashing through debris 6',1226,2,.95,0,l=26,fo=.3);q('boxes knocked over 2',1227,-3,1.,0,l=24,fo=.4)
    q('metal spinning 13',1229,-11,(.42,.62),0,l=20,fi=.05,fo=.25);q('body fall 4',1236,-6,1.,.5);q('plastic cascade 4',1233,-14,1.1,.4,l=22,fo=.4);q('umbrella closing 2',1247,-13,1.2,.5,l=14)
    # 24
    [q('knob clicky turn %d'%(3+i),1312+i*7,-9+i*2,.7+.1*i,0,l=7,fo=.03) for i in range(3)];q('metal switch 6',1332,1,.5);q('oven ding 1',1363,3,1.,0,hall=.1)
# ---- voices
def st(n,semi=0.,dehn=1.):
    x,sr=sf.read(TD+n+'.wav',dtype='float32');x=x if x.ndim==1 else x.mean(1)
    if isinstance(semi,tuple): k=np.interp(np.arange(len(x)),[a*len(x) for a in semi[0]],semi[1]);x=time_stretch(np.asfortranarray(x[None]),SR,stretch_factor=np.ones(len(x)),pitch_shift_in_semitones=k,preserve_formants=False)[0]
    elif semi: x=time_stretch(x[None],SR,1.,semi,preserve_formants=False)[0]
    a=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same'));g=a>a.max()*.12;return x*(.13/np.sqrt((x[g]**2).mean()))
def sag(n,f,db=0.,semi=0.,pan=0.,P=(),dop=None):
    x=np.pad(st(n,semi),(0,int(1.6*SR)));x=np.stack([x,x]).astype(np.float32);x=Pedalboard([HighpassFilter(85),PeakFilter(260,-1.5,.9),PeakFilter(3300,2.5,.8),Compressor(-22,3.2,4,90),Gain(3)]+list(P))(x,SR);leg('wort',x,f,db,pan)
RAUM=lambda w=.07,g=.18:Reverb(room_size=g,damping=.55,wet_level=w,dry_level=1.-w*.5)
def worte():
    sag('I1',60,0,P=[RAUM(.12,.35)],pan=.12);sag('L1',142,0,P=[RAUM()],pan=-.05);sag('I2',200,0,P=[RAUM(.12,.35)]);sag('L2',234,1.,P=[RAUM(.09,.25)])
    sag('L3',356,.5,((0,.18,.42,.62,.85,1.),(0.,0.,1.5,3.5,5.,5.5)),P=[RAUM(.08,.25)])
    sag('I3',430,.5,-2.,P=[LowShelfFilter(180,3.),Reverb(room_size=.7,damping=.5,wet_level=.2,dry_level=.85)])
    sag('L4',542,0,1.2,P=[HighpassFilter(190),RAUM(.08,.3)]);sag('L5',684,.5,1.2,P=[HighpassFilter(190),Reverb(room_size=.55,damping=.2,wet_level=.2,dry_level=.85)]);sag('L6',738,.5,1.2,P=[HighpassFilter(190),Reverb(room_size=.55,damping=.2,wet_level=.2,dry_level=.85)])
    sag('I4',802,0,P=[RAUM(.12,.35)]);sag('L7',894,1.5,P=[RAUM(.1,.25)])
    sag('I5',1004,-1.,4.,P=[HighpassFilter(240),RAUM(.1,.5)])
    riese=[LowShelfFilter(180,6.),Delay(.17,.12,.15),Reverb(room_size=.85,damping=.45,wet_level=.2,dry_level=.86)]
    sag('L8',1070,.5,-3.,P=riese);sag('V1',1156,-.5,P=[RAUM(.06,.2)]);sag('L9',1250,.5,-3.,P=riese)
def misch(film,ziel,musik=TD+'musik.wav'):
    mu,_=sf.read(musik,dtype='float32');mu=np.pad(mu,((0,max(0,L-len(mu))),(0,0)))[:L];mu=mu*(10**(np.interp(np.arange(L)/SR*FPS,[a for a,_ in KU],[b for _,b in KU])/20.))[:,None].astype(np.float32);w=bus['wort'];t=bus['ton'];lu=bus['luft']
    e=np.sqrt(np.convolve((w**2).mean(1),np.ones(2400)/2400,'same')[::240]);g=np.clip((20*np.log10(e+1e-6)+42)/14,0,1);k=np.exp(-np.arange(80)/22.);g=np.array([max(g[max(0,i-j)]*k[j] for j in range(0,80,2)) for i in range(len(g))]);g=np.maximum(g,np.pad(g,(0,10))[10:]);g=np.convolve(np.pad(g,6,'edge'),np.ones(13)/13,'valid');G=np.interp(np.arange(L),np.arange(len(g))*240,g)[:,None]
    m2=mu*10**(-G*11.5/20);mitte=Pedalboard([PeakFilter(2200,-5,.6)])(mu.T,SR).T;m2=m2*(1-G)+mitte*10**(-G*11.5/20)*G;e2=np.sqrt(np.convolve((t**2).mean(1),np.ones(2400)/2400,'same'));q=np.clip((20*np.log10(e2+1e-6)+22)/12,0,1);q=np.convolve(q,np.ones(4800)/4800,'same')[:,None]
    o=w*1.+t*10**(-G*4.5/20)*.95+lu*1.9*10**(-G*3/20)+m2*10**(-q*2.5/20)*MU
    o=Pedalboard([HighpassFilter(32),Compressor(-13,1.7,18,160)])(o.T.astype(np.float32),SR).T;n=int(N/FPS*SR);o=o[:n];o[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]
    sf.write('/tmp/o.wav',o,SR,subtype='FLOAT');lu_=lambda f:float([l for l in subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.splitlines() if l.strip().startswith('I:')][-1].split()[1])
    for _ in range(3): d=-15.8-lu_('/tmp/o.wav');o=begrenz(o*10**(d/20),.70);sf.write('/tmp/o.wav',o,SR,subtype='FLOAT')
    subprocess.run(['ffmpeg','-v','error','-y','-i',film,'-i','/tmp/o.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',ziel],check=True)
    db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
    for nm,a,l_ in WO: i,j=int(a/FPS*SR),int((a+l_)/FPS*SR);print(nm.ljust(3),'voice %.0f  rest %.0f'%(db(w[i:j]),db((o[i:j]*0+t[i:j]*10**(-G[i:j]*4.5/20)*.95+m2[i:j]*MU*10**(-q[i:j]*2.5/20)))))
MU=.92
KU=((0,0),(126,0),(228,-1),(306,0),(352,-.5),(492,0),(536,2),(606,2),(612,3.5),(664,3.5),(670,1),(734,0),(776,1),(792,0),(866,0),(886,1),(920,0),(936,0),(948,3),(994,3),(1000,1),(1112,0),(1118,1.5),(1150,1.5),(1156,0),(1226,0),(1290,1),(1298,3.),(1336,3.5),(1392,3.5))
WO=[('I1', 60, 62), ('L1', 142, 33), ('I2', 200, 24), ('L2', 234, 48), ('L3', 356, 42), ('I3', 430, 53), ('L4', 542, 53), ('L5', 684, 31), ('L6', 738, 24), ('I4', 802, 44), ('L7', 894, 19), ('I5', 1004, 53), ('L8', 1070, 37), ('V1', 1156, 49), ('L9', 1250, 26)]
if __name__=='__main__': D=sys.argv[1].rstrip('/')+'/';toene();worte();misch(sys.argv[2],sys.argv[3])
