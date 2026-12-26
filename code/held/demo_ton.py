"""demo_ton.py: voices, noises, room and music of the demo. python3 demo_ton.py <sounds folder> <silent film> <finished film>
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
# ---- made noises
t_=lambda d:np.arange(int(d*SR))/SR
def rausch(d,lo,hi):
    n=int(d*SR);X=np.fft.rfft(NR.randn(n));h=np.fft.rfftfreq(n,1/SR);X*=1/(1+(lo/np.maximum(h,1))**6)/(1+(h/hi)**6);x=np.fft.irfft(X,n);return x/(np.abs(x).max()+1e-9)
def funke(f,db=-6.,pan=0.):
    """one tick of the igniter: a spark, with the metal of the stove round it"""
    t=t_(.09);x=rausch(.09,2500,11000)*np.exp(-t*420)+.5*np.sin(2*np.pi*3100*t)*np.exp(-t*190)+.45*np.sin(2*np.pi*1240*t)*np.exp(-t*120)+.3*np.sin(2*np.pi*410*t)*np.exp(-t*80);leg('ton',x*.5,f,db,pan);s('opengameart/lever-2',f,db-9,1.5,pan)
def wuff(f,db=0.,pan=0.,k=1.):
    """and it catches"""
    t=t_(1.3);y=rausch(1.3,50,900/k)*np.minimum(1,t/.05)*np.exp(-t*3.4)+.8*np.sin(2*np.pi*(44/k*t+38/k*(1-np.exp(-t*9))/9*2.2))*np.minimum(1,t/.02)*np.exp(-t*3.)+.35*rausch(1.3,1200,5200)*np.minimum(1,t/.07)*np.exp(-t*7.);leg('ton',np.tanh(y*1.4)*.42,f,db,pan);s('freesound/matchstick-1',f,db-9,.55/k**.5,pan,l=26,fo=.5);s('sci-fi-sounds/lowFrequency_explosion_001',f,db-4,1.1,pan)
def zuendung(f,db=-4.,st=2.,w=True,pan=0.,k=1.): [funke(f+i*st,db+i,pan) for i in range(3)];w and wuff(f+3*st,db+3,pan,k)
def frost(a,e,db=-10.,pan=0.):
    """his breath: air so cold that it rings"""
    d=(e-a)/FPS+.5;t=t_(d);u=np.clip(t/((e-a)/FPS),0,1);h=np.minimum(1,t/.12)*np.clip((d-t)/.5,0,1);y=rausch(d,1800,9000)*(.55+.25*np.sin(2*np.pi*23*t));y+=.10*sum(np.sin(2*np.pi*q*(t*(1+.03*u))+3*np.sin(2*np.pi*(5+i)*t)*.4)*(.6+.4*np.sin(2*np.pi*(2.1+i*.7)*t)) for i,q in enumerate((2093,2794,3322,4186,5588)));y+=.5*rausch(d,60,260);leg('ton',fx(y*h*.3,HighpassFilter(70),Reverb(room_size=.6,wet_level=.25,dry_level=.8)),a,db,pan)
def gummi(a,e,h0,h1,db=-8.,stufen=None,pan=0.):
    """he changes his size: a string being tightened or let go. stufen: pictures at which it jumps"""
    d=(e-a)/FPS;t=t_(d+.25);u=np.clip(t/d,0,1)
    if stufen: q=sum(1/(1+np.exp(-(t*FPS+a-z)*3.2)) for z in stufen)/len(stufen);u=q
    h=h0*(h1/h0)**u*(1+.012*np.sin(2*np.pi*9*t));p=2*np.pi*np.cumsum(h)/SR;y=(np.sin(p)+.5*np.sin(2*p+.4)+.33*np.sin(3*p)+.2*np.sin(5*p))*(.7+.3*np.sin(2*np.pi*30*t));y=np.tanh(y*1.3);y*=np.minimum(1,t/.02)*np.clip((d+.25-t)/.25,0,1);leg('ton',fx(y*.22,LowpassFilter(4200),Reverb(room_size=.35,wet_level=.18,dry_level=.85)),a,db,pan)
def pfiff(a,e,h0,h1,db=-14.,pan=0.,v=(1.,.1)): d=(e-a)/FPS;t=t_(d);h=h0*(h1/h0)**(t/d)*(1+.01*np.sin(2*np.pi*7*t));x=np.sin(2*np.pi*np.cumsum(h)/SR)+.12*rausch(d,1500,5000);leg('ton',x*.2*np.interp(t,[0,.04,d*.9,d],[0,v[0],v[1],0]),a,db,pan)
def ratsche(a,e,n,db=-10.,r=(1.,1.6),ein=1.):
    for i in range(n): u=(i/max(1,n-1));s('opengameart/clock_tick-1',a+(e-a)*u**ein,db,r[0]+(r[1]-r[0])*u);s('opengameart/lever-1',a+(e-a)*u**ein,db-5,(r[0]+(r[1]-r[0])*u)*1.2)
def rums(f,db=0.,r=1.,pan=0.,nach=.22): s('opengameart/ground_slam-1',f-.4,db,.62*r,pan,hall=nach,gr=.6);s('sci-fi-sounds/lowFrequency_explosion_000',f,db-1,1.1*r,pan,l=30,fo=.4);s('sci-fi-sounds/explosionCrunch_000',f,db-6,.72*r,pan,lp=3200,hall=nach,gr=.6);s('impact-sounds/impactMining_000',f,db-3,.7*r,pan)
def blech(f,db=0.,r=1.,pan=0.): s('impact-sounds/impactMetal_heavy_001',f,db,.55*r,pan,hall=.18);s('opengameart/clang-3',f,db-8,.7*r,pan,l=16,fo=.35)
def eis(f,db=0.,r=1.,pan=0.,l=None): s('opengameart/ice-%d'%R.choice((3,4)),f,db,r,pan,l=l);s('impact-sounds/impactGlass_heavy_00%d'%R.randrange(5),f,db-4,.8*r,pan);s('impact-sounds/impactGlass_medium_00%d'%R.randrange(5),f+1.5,db-8,1.3*r,pan)
def toene():
    # the air
    s('freesound/traffic-2',0,-29,1.,0,l=64,fo=1.4,b='luft');s('opengameart/wind-4',36,-25,.9,0,l=274,fi=1.2,fo=.2,b='luft');s('opengameart/wind-4',352,-24,1.1,0,l=316,fi=.1,fo=.1,ab=3,b='luft')
    s('freesound/fridge-1',668,-16,1.5,0,l=124,fi=.05,fo=.05,lp=700,b='luft');s('freesound/fridge-1',668,-20,3.1,0,l=124,fi=.05,fo=.05,lp=1500,b='luft');s('opengameart/wind-4',792,-27,.9,0,l=94,ab=6,b='luft')
    s('opengameart/wind-4',950,-21,.75,0,l=48,ab=2,b='luft');s('opengameart/wind-4',998,-27,1.,0,l=66,ab=5,b='luft');s('opengameart/wind-4',1064,-22,.75,0,l=88,ab=8,b='luft');s('freesound/traffic-2',1152,-25,1.,0,l=146,fi=.3,fo=.1,ab=4,b='luft');s('opengameart/bird-1',1154,-33,1.1,.4,l=140,fi=.3,fo=.2,b='luft')
    # 1
    for f,d in((6,-9),(20,-6),(32,-3)): rums(f,d,1.05,.35);blech(f+1,d-7,1.,.35)
    s('freesound/gate-2',30,-12,1.3,.3,l=9);frost(37,68,-3,-.1);eis(46,-9,.9,-.4);eis(55,-7,.8,-.5);eis(66,-3,.7,-.3);blech(76,-7,1.,.3)
    # 2, 3
    s('opengameart/eat-4',127,-9,.95,0);s('opengameart/eat-1',133,-13,.9,0);s('rpg-audio/creak1',193,-13,.8,0,hall=.1)
    # 5: click ... tick tick tick ... click ... crack
    s('opengameart/unlock-4',311,-5,.7,0);s('opengameart/lever-2',311.5,-4,.6);[funke(313+i*1.6,-7+i) for i in range(3)];s('opengameart/unlock-4',319,-3,.8,0);s('opengameart/lever-2',319.5,-2,.7)
    frost(320,330,-3);eis(322,0,.75);s('opengameart/ice-1',323,-4,.9);ratsche(336,345,9,-7,(1.6,.7),.8);s('opengameart/lever-2',346,0,.42);s('opengameart/clang-4',346,-6,.4)
    # 6, 7: down
    frost(352,358,-7,.2);gummi(357,380,190,1250,-9,(358,366,370,374,378));blech(368,-15,1.1,.5);s('opengameart/pop-3',379,-14,1.7)
    s('sci-fi-sounds/lowFrequency_explosion_000',408,-7,.9,l=20,fo=.5);s('rpg-audio/metalPot2',409,-17,1.5,-.5,hall=.15)
    # 8, 9
    s('rpg-audio/creak2',432,-15,.55,0,hall=.2);s('rpg-audio/creak1',479,-8,.42,0,hall=.25);[s('impact-sounds/footstep_concrete_00%d'%(i%5),493+i*3,-17,1.7,-.1-i*.05) for i in range(7)];s('opengameart/whoosh-1',502,-6,.55,0,l=14,fi=.5,lp=2600)
    rums(516,3,.85,.1,.34);eis(517,-6,.6,.2);s('opengameart/twig_snap-1',521,-14,.8,.4);s('impact-sounds/impactMining_002',526,-15,1.2,.5)
    # 11
    s('opengameart/whoosh-4',618,-18,1.5,0);s('impact-sounds/footstep_concrete_001',624,-12,1.3);s('opengameart/whoosh-4',626,-18,1.7,0);s('impact-sounds/impactMetal_light_002',638,-8,1.1,hall=.12);s('rpg-audio/creak3',645,-14,1.3);s('rpg-audio/cloth3',656,-11,1.2)
    # 12, 13
    [s('impact-sounds/impactMetal_light_00%d'%(i%5),670+i*2.2,-19,1.9,-.4+i*.08,hall=.4,gr=.7) for i in range(5)];s('freesound/drip-4',694,-19,1.,.4,l=30,hall=.45,gr=.8)
    s('rpg-audio/creak2',742,-9,.7,.2,hall=.3);s('rpg-audio/creak3',755,-6,.55,.2,hall=.3);s('rpg-audio/creak1',762,-5,.6,.2,hall=.3);ratsche(767,775,11,-5,(.9,1.8),.6);s('opengameart/lever-2',776,2,.34);blech(776,1,.8,.1);rums(776,-7,1.3);zuendung(779,-3,2.4,True,.1)
    # 14, 15: like a kettle
    s('freesound/frying_sizzle-2',800,-24,.8,0,l=66,fi=1.2,fo=.1);s('opengameart/bubbles-1',812,-18,.7,0,l=50,fi=.4,fo=.1);s('opengameart/hiss-1',812,-15,.8,-.4);s('opengameart/hiss-3',834,-12,.75,.4)
    s('opengameart/steam_whistle-2',826,-9,(.62,1.45),.1,l=40,fi=1.3,fo=.02,hall=.12);[s('rpg-audio/metalPot%d'%(1+i%3),850+i*2,-12+i*.8,.8+i*.03,(-.2,.2)[i%2],l=5) for i in range(8)]
    blech(866,3,.75,.2);rums(866,0,1.,.2);s('opengameart/splash-3',867,0,.72,-.3,l=22,fo=.35);s('opengameart/ocean_wave-4',866,-1,1.25,-.4,l=22,fo=.35);eis(868,-7,1.1,-.3)
    # 16: his fist, the ice, the knob
    eis(894,-3,1.05);ratsche(909,915,7,-5,(1.,1.7),.8);zuendung(910,-2,2.2,True)
    # 17, 18
    gummi(921,937,520,62,-5);s('opengameart/whoosh-1',921,-6,.42,0,l=22,fi=.25,lp=3000);rums(936,4,.75,0,.4);s('opengameart/dishes-1',938,-15,.8,.6,l=20,fo=.3);s('opengameart/whoosh-1',950,-10,.5,0,l=24,fi=.1,fo=.5);s('opengameart/bird-4',960,-25,1.2,-.6)
    # 20, 21
    s('opengameart/whoosh-1',1097,-9,.6,-.3,l=12,fi=.1,fo=.2,lp=3500);s('rpg-audio/creak2',1105,-13,.6,-.3);s('opengameart/whip-1',1117.4,0,.8,-.1);s('opengameart/slap-1',1118,-2,.55);blech(1118,2,1.05);s('impact-sounds/impactMining_004',1118,-1,.9);pfiff(1120,1142,900,3000,-16,.4)
    # 22, 23
    s('rpg-audio/metalClick',1153,-15,1.2,.3);s('opengameart/whoosh-1',1211,-8,.5,0,l=15,fi=.55,lp=3000)
    rums(1226,2,.9,0,.25);s('opengameart/clang-2',1226,1,.42,0,hall=.2);s('impact-sounds/impactBell_heavy_002',1226,0,.36,0,hall=.2);s('opengameart/car_crash-2',1226,-6,1.15,0,l=16,fo=.3);s('freesound/casing-3',1231,-13,.5,.5,l=26,fo=.5);s('impact-sounds/impactWood_light_002',1238,-13,1.,.45)
    # 24
    ratsche(1312,1331,14,-13,(.9,1.8),1.);s('opengameart/lever-2',1332,-3,.4);s('opengameart/ding-2',1364,1,1.52,hall=.18,gr=.5);s('opengameart/ding-2',1364,-7,3.04,hall=.18)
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
    sag('I1',60,0,P=[RAUM(.12,.35)],pan=.12);sag('L1',142,-.5,P=[RAUM()],pan=-.05);sag('I2',200,0,P=[RAUM(.12,.35)]);sag('L2',234,.5,P=[RAUM(.08,.22)])
    sag('L3',354,-.5,((0,.18,.42,.62,.85,1.),(0.,0.,2.,4.5,6.5,7.)),P=[RAUM(.08,.25)])
    sag('I3',430,.5,-2.,P=[LowShelfFilter(180,3.),Reverb(room_size=.7,damping=.5,wet_level=.2,dry_level=.85)])
    sag('L4',542,0,2.5,P=[HighpassFilter(170),RAUM(.08,.3)]);sag('L5',684,0,2.5,P=[HighpassFilter(170),Reverb(room_size=.55,damping=.2,wet_level=.2,dry_level=.85)]);sag('L6',738,0,2.5,P=[HighpassFilter(170),Reverb(room_size=.55,damping=.2,wet_level=.2,dry_level=.85)])
    sag('I4',802,0,P=[RAUM(.12,.35)]);sag('L7',894,1.,P=[RAUM(.1,.25)])
    sag('I5',1004,-1.5,4.,P=[HighpassFilter(260),RAUM(.1,.5)])
    riese=[LowShelfFilter(170,5.),Delay(.17,.12,.16),Reverb(room_size=.85,damping=.45,wet_level=.2,dry_level=.86)]
    sag('L8',1070,.5,-2.5,P=riese);sag('V1',1156,-.5,P=[RAUM(.06,.2)]);sag('L9',1250,0,-2.5,P=riese)
def misch(film,ziel,musik=TD+'musik.wav'):
    mu,_=sf.read(musik,dtype='float32');mu=np.pad(mu,((0,max(0,L-len(mu))),(0,0)))[:L];mu=mu*(10**(np.interp(np.arange(L)/SR*FPS,[a for a,_ in KU],[b for _,b in KU])/20.))[:,None].astype(np.float32);w=bus['wort'];t=bus['ton'];lu=bus['luft']
    e=np.sqrt(np.convolve((w**2).mean(1),np.ones(2400)/2400,'same')[::240]);g=np.clip((20*np.log10(e+1e-6)+42)/14,0,1);k=np.exp(-np.arange(80)/22.);g=np.array([max(g[max(0,i-j)]*k[j] for j in range(0,80,2)) for i in range(len(g))]);g=np.maximum(g,np.pad(g,(0,10))[10:]);g=np.convolve(np.pad(g,6,'edge'),np.ones(13)/13,'valid');G=np.interp(np.arange(L),np.arange(len(g))*240,g)[:,None]
    m2=mu*10**(-G*11.5/20);mitte=Pedalboard([PeakFilter(2200,-5,.6)])(mu.T,SR).T;m2=m2*(1-G)+mitte*10**(-G*11.5/20)*G;e2=np.sqrt(np.convolve((t**2).mean(1),np.ones(2400)/2400,'same'));q=np.clip((20*np.log10(e2+1e-6)+22)/12,0,1);q=np.convolve(q,np.ones(4800)/4800,'same')[:,None]
    o=w*1.+t*10**(-G*4.5/20)*.95+lu*1.9*10**(-G*3/20)+m2*10**(-q*2.5/20)*MU
    o=Pedalboard([HighpassFilter(32),Compressor(-13,1.7,18,160)])(o.T.astype(np.float32),SR).T;n=int(N/FPS*SR);o=o[:n];o[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]
    sf.write('/tmp/o.wav',o,SR,subtype='FLOAT');lu_=lambda f:float([l for l in subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.splitlines() if l.strip().startswith('I:')][-1].split()[1])
    for _ in range(3): d=-15.8-lu_('/tmp/o.wav');o=begrenz(o*10**(d/20),.80);sf.write('/tmp/o.wav',o,SR,subtype='FLOAT')
    subprocess.run(['ffmpeg','-v','error','-y','-i',film,'-i','/tmp/o.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',ziel],check=True)
    db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
    for nm,a,l_ in WO: i,j=int(a/FPS*SR),int((a+l_)/FPS*SR);print(nm.ljust(3),'voice %.0f  rest %.0f'%(db(w[i:j]),db((o[i:j]*0+t[i:j]*10**(-G[i:j]*4.5/20)*.95+m2[i:j]*MU*10**(-q[i:j]*2.5/20)))))
MU=.92
KU=((0,0),(126,0),(228,-1),(306,0),(352,-.5),(492,0),(536,2),(606,2),(612,3.5),(664,3.5),(670,1),(734,0),(776,1),(792,0),(866,0),(886,1),(920,0),(936,0),(948,3),(994,3),(1000,1),(1112,0),(1118,1.5),(1150,1.5),(1156,0),(1226,0),(1290,1),(1298,3.),(1336,3.5),(1392,3.5))
WO=[('I1',60,61),('L1',142,38),('I2',200,23),('L2',234,60),('L3',354,46),('I3',430,53),('L4',542,57),('L5',684,44),('L6',738,28),('I4',802,44),('L7',894,16),('I5',1004,53),('L8',1070,35),('V1',1156,49),('L9',1250,34)]
if __name__=='__main__': D=sys.argv[1].rstrip('/')+'/';toene();worte();misch(sys.argv[2],sys.argv[3])
