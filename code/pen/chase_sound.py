"""chase_sound.py: recorded sounds (public domain: Kenney, OpenGameArt, Freesound, all from the npm package game-sound-effects 0.2.6), each put on the picture where it happens.
python3 chase_sound.py <folder with the sounds> <silent film> <film with sound>"""
import sys,subprocess,numpy as np,random
SR=48000;D,IN,OUT=sys.argv[1].rstrip('/')+'/',sys.argv[2],sys.argv[3];FPS=24.;N=634;L=int((N/FPS+.1)*SR);mix=np.zeros((L,2),np.float64);bed=np.zeros((L,2),np.float64);_c={}
def rd(n):
    if n not in _c:
        r=subprocess.run(['ffmpeg','-v','error','-i',D+n+'.mp3','-ac','1','-ar',str(SR),'-af','highpass=f=45','-f','f32le','-'],capture_output=True,check=True).stdout;x=np.frombuffer(r,np.float32).astype(np.float64);e=np.sqrt(np.convolve(x*x,np.ones(2400)/2400,'same'));_c[n]=x/(e.max()+1e-9)*.2
    return _c[n]
def p(n,f,db=0.,rate=1.,pan=0.,cut=None,frm=0.,fade=.02,env=None,to=None):
    """n starts at picture f. rate: faster and higher. cut: how long (pictures). env: (gain at start, at end)"""
    x=rd(n)[int(frm*SR):]
    if rate!=1.: x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
    if cut: x=x[:int(cut/FPS*SR)]
    x=x.copy();k=min(len(x)//2,int(fade*SR));x[-k:]*=np.linspace(1,0,k)
    if env: x*=np.linspace(env[0],env[1],len(x))**2
    a=int(f/FPS*SR);b=min(L,a+len(x))
    if a<0 or b<=a: return
    g=10**(db/20);x=x[:b-a]*g;t=mix if to is None else to;t[a:b,0]+=x*np.cos((pan+1)*np.pi/4)*1.2;t[a:b,1]+=x*np.sin((pan+1)*np.pi/4)*1.2
R=random.Random(3);G='opengameart/';F='freesound/';I='impact-sounds/';Q='rpg-audio/';K='casino-audio/'
tick=lambda a,b,db=-17.,st=12:[p(G+('clock_tick-3','clock_tick-4')[i%2],f,db,1.,-.5) for i,f in enumerate(range(a,b,st))]
def step(f,db=-9.,pan=0.,hi=False): p(I+'footstep_carpet_00%d'%R.randrange(5),f,db,(1.5 if hi else .95)*R.uniform(.94,1.06),pan);p(I+'impactWood_light_00%d'%R.randrange(5),f,db-(8 if hi else 5),(1.7 if hi else 1.)*R.uniform(.94,1.06),pan)
# 1 -------------------------------------------------- it falls, they look
tick(2,196);p(G+'whoosh-4',5,-15,.9);p(Q+'bookPlace2',13,3);p(I+'impactWood_light_000',13,0);p(G+'twig_snap-1',12,-2)
p(F+'gasp-1',14,-3,1.,-.5);p(G+'spring-3',15,-7,1.1,.5);step(22,-4,-.5);step(23,-5,-.5);p(I+'impactSoft_medium_001',22,-4,1.,-.5);step(21,-9,.5,True)
for i,(f,d) in enumerate(((28,0),(34,-4),(39,-6),(43.4,-6),(47,-7),(50,-7),(52.7,-8),(55.2,-8),(57.4,-9),(59.3,-9),(61,-10),(62.4,-10),(63.6,-11),(64.7,-12),(65.6,-13),(66.4,-14))): p(Q+('bookPlace1','bookPlace3','bookPlace2')[i%3],f,d,1.+.025*i,.15)
p(G+'whoosh-4',66,-19,.7);p(Q+'creak3',82,-7,.9,-.4);p(Q+'creak2',98,-12,.62,-.4);p(G+'whoosh-4',107,-10,1.3);p(Q+'drawKnife2',123,-9,1.,.3);p(Q+'creak3',137,-10,1.5,.3)
# 2 -------------------------------------------------- they jump
p(G+'heartbeat-1',154,-3);p(G+'heartbeat-1',177,-1)
for f in(159,164,169,177,182,187): p(K+'chips-handle-3',f,-14,.9,-.4 if f%2 else .4,cut=4)
p(Q+'cloth3',194,-6,.9,-.4);p(Q+'creak1',195,-8,1.,-.4);p(G+'whoosh-4',202,-5,1.,-.2);p(G+'whoosh-4',202,-8,1.7,.4);p(G+'paper-2',206,-4,1.4,.2,frm=.14);p(G+'pop-2',208,-6,1.2,.2)
p(F+'tire_skid-1',210,-12,1.5,.5);p(G+'whoosh-4',211,-6,1.4,.7)
p(G+'ground_slam-1',211.6,3);p(I+'impactSoft_heavy_000',212,1);p(I+'impactPlank_medium_001',212,-1);p(G+'breath-2',213,-4,.8,-.2);p(I+'impactPlank_medium_003',216,-12)
p(G+'pop-4',219,-9,1.,-.1);p(F+'gasp-1',220,-7,1.1,-.1)
for i in range(9): step(228+i*2.5-(i*i)*.03,-9+i*.4,-.2)
p(F+'tire_skid-2',232,-13,1.3,-.1,cut=14);p(G+'whoosh-4',238,-10,1.)
for i in range(5): step(239+i*3.6,-6,.1+.12*i)
# 3 -------------------------------------------------- past the sock and the boot. The steps are the beat: 11 pictures
B0=254
def beat(k,db=0.):
    f=B0+11*k;q=bed;p(G+'drum-3',f,-5+db,1.,0,to=q);p(G+'drum-1',f+5.5,-9+db,1.,.2,to=q)
    if k%4==3: p(G+'drum-1',f+2.75,-11+db,1.1,.2,to=q);p(G+'drum-2',f+8.25,-9+db,1.,-.2,to=q)
    if k%4==0: p(G+'drum-5',f,-5+db,1.2,0,cut=9,to=q)
    for j in range(4): p(F+'tambourine-%d'%(3 if j%2 else 1),f+j*2.75-(3.8 if j%2 else 0)*.0,(-19 if j%2 else -15)+db,1.05,.35,cut=5,to=q)
    if k%2: p(I+'impactWood_medium_002',f+5.5,-7+db,1.9,-.35,to=q);p(I+'impactWood_medium_002',f+8.25,-10+db,1.6,-.35,to=q)
    else: p(I+'impactWood_medium_002',f+2.75,-9+db,1.6,-.35,to=q)
for k in range(15): beat(k)
for i in range(18): step(B0+i*5.5,-6,-.35)
for i in range(32): (42<=i*3<56) or step(B0+i*3,-13,.45,True)
for t in(10.6,20.4,23.8,93.): p(G+'whoosh-4',B0+t-4,-7 if t<90 else -4,.85,.0)
p(G+'pop-1',B0+18,-9,1.3,.4);p(F+'gasp-2',B0+27,-6,1.6,.4);p(G+'spring-5',B0+40.5,-8,1.15,.4);p(G+'whoosh-4',B0+41,-4,1.15);p(G+'slap-1',B0+47,-5,1.1,.1);p(F+'gasp-1',B0+51,-6,.95,-.2)
for i in range(5): p(G+'wing_flap-2',B0+50+i*5,-8,1.2,-.3)
step(B0+56,-6,.5,True);p(G+'pop-2',B0+56,-11,1.4,.5);p(Q+'creak3',B0+73,-10,1.2,-.3)
# 4 -------------------------------------------------- at us
B4=350
p(G+'roar-1',B4+2,1,1.12,0,cut=43,env=(.28,1.1));p(G+'roar-4',B4+34,-3,1.25,0,cut=11,env=(.5,1.))
for i in range(11): step(B4+i*4.5,-11+i*1.1,0)
for i in range(15): step(B4+i*2,-15+i*.8,-.1,True)
p(G+'whoosh-4',B4+25,-1,.9,-.3);p(G+'whoosh-1',B4+30,-6,1.,0,cut=15,env=(.3,1.))
# 5 -------------------------------------------------- in there
B5=396
for k in range(3): beat(13+k)
for i in range(6): step(B5+i*5.5,-6,-.6+.2*i)
for i in range(9): step(B5+i*3,-12,-.3+.12*i,True)
p(Q+'creak1',B5+27,-6,.8,.5);p(Q+'doorClose_2',B5+31,4,.8,.4);p(G+'ground_slam-1',B5+31,3,.85,.4);p(I+'impactWood_heavy_002',B5+31.5,2,.8,.4);p(I+'impactTin_medium_003',B5+35,-10,.8,.5)
tick(B5+38,B5+72,-16);p(Q+'creak3',B5+45,-8,.8,.5)
for i,(t,n) in enumerate(((44,1),(54,4),(64,2))): p(G+'eat-%d'%n,B5+t-2,0,.85,.4)
p(F+'../opengameart/bubbles-1',B5+71,-3,.85,.4,cut=13);p(Q+'creak2',B5+72,-8,1.2,.5,cut=12)
p(F+'burp-4',B5+82.5,4,.88,.3);p(G+'whoosh-4',B5+85,-6,.8,.1);p(G+'spring-2',B5+90,-12,1.2,0);[p(G+'wing_flap-2',B5+t,-13,1.7,-.1) for t in(92,96,100,104)]
p(G+'ground_slam-1',B5+98.6,2,1.,-.4);p(I+'impactSoft_heavy_001',B5+99,0,1.,-.4);p(I+'impactPlank_medium_000',B5+99,-2,1.,-.4)
p(I+'impactPunch_medium_002',B5+107,1,1.,-.3);p(F+'gasp-2',B5+107,-3,.8,-.4);p(G+'spring-1',B5+108,-8,1.2,-.3)
p(Q+'doorClose_4',B5+110,-5,.8,.5);tick(B5+113,B5+158,-17)
p(I+'impactTin_medium_000',B5+126,2,1.1,-.3);p(I+'impactPlate_light_003',B5+126,-5,1.6,-.3);p(I+'impactTin_medium_002',B5+130,-9,1.3,-.3);p(I+'impactTin_medium_002',B5+132.5,-14,1.4,-.3)
p(K+'chip-lay-1',B5+137,-9,1.,-.3);p(K+'chip-lay-3',B5+149,-1,1.3,-.5);p(K+'chip-lay-1',B5+154.5,-10,1.2,-.5)
p(F+'gasp-1',B5+152,-5,1.25,-.4);p(G+'heartbeat-1',B5+158,-2);p(Q+'drawKnife3',B5+171,-10,1.1,.2);p(G+'zombie-4',B5+174,-10,1.1,-.4)
p(G+'drumroll-1',B5+158,-3,1.,0,cut=37,env=(.35,1.1));p(Q+'cloth2',B5+190,-6,1.,0)
# dark
Z=B5+195
for t,n,d,r in((0,G+'ground_slam-2',1,1.),(1,F+'tire_skid-1',-9,1.4),(3,G+'slap-1',-2,1.),(5,I+'impactTin_medium_003',-3,1.1),(6.5,I+'impactPunch_medium_001',-1,1.),(8,G+'slap-1',-3,1.3),(9,I+'impactPlank_medium_002',-1,1.1),(10.5,F+'gasp-2',-5,1.5),(12,I+'impactPunch_heavy_002',0,1.),(13.5,I+'impactTin_medium_001',-5,1.4)): p(n,Z+t,d,r,R.uniform(-.4,.4))
p(G+'eat-4',Z+25,-1,1.1,0);p(F+'burp-1',Z+33,-8,1.5,.2,cut=9)
# ----------------------------------------------------- one small room for all of it
wet=np.zeros_like(mix);rr=np.random.RandomState(1);n=int(.30*SR);t=np.arange(n)/SR
def conv(x,h): m=len(x)+len(h);m2=1<<(m-1).bit_length();return np.fft.irfft(np.fft.rfft(x,m2)*np.fft.rfft(h,m2),m2)[:len(x)]
for ch in(0,1): h=rr.randn(n)*np.exp(-t/.075)*(t>.006);h=np.convolve(h,np.ones(9)/9,'same');h/=np.sqrt((h*h).sum());wet[:,ch]=conv(mix[:,ch]+.35*bed[:,ch],h)
o=mix+bed*.8+wet*.16;d_=int(Z/FPS*SR)
o=np.tanh(o*1.25)/1.25;k=int(.25*SR);o[-k:]*=np.linspace(1,0,k)[:,None]
raw='/tmp/chase.f32';o.astype(np.float32).tofile(raw)
m=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i',raw,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;lu=float([l for l in m.splitlines() if l.strip().startswith('I:')][-1].split()[1]);gain=-15.-lu
subprocess.run(['ffmpeg','-v','error','-y','-i',IN,'-f','f32le','-ar',str(SR),'-ac','2','-i',raw,'-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={gain:.2f}dB,alimiter=limit=0.78:level=false','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
print('loudness before',lu,'gain',round(gain,1));e=np.sqrt((o**2).mean(1));w=int(SR/FPS*6);[print(f'{i*6:4d}','#'*int(max(0,60+20*np.log10(np.sqrt((e[i*w:(i+1)*w]**2).mean())+1e-6)))) for i in range(len(e)//w)]
