"""orch.py: a real band and orchestra, played note by note from recordings. All of it is public domain (CC0):
VSCO 2 CE (orchestra), Karoryfer Black And Green Guitars, Karoryfer Big Rusty Drums. SAMP=folder with the three clones"""
import os,re,glob,random,numpy as np,soundfile as sf
from pedalboard import Pedalboard,Distortion,HighpassFilter,LowpassFilter,PeakFilter,LowShelfFilter,HighShelfFilter,Compressor,Reverb,Limiter,Gain,Chorus,Delay
SR=48000;FPS=24.;B=os.environ.get('SAMP','/home/claude/samp')+'/';V=B+'VSCO-2-CE/';G=B+'karoryfer.black-and-green-guitars/Samples/';D=B+'karoryfer.big-rusty-drums/Samples/';P1=V+'VSCO 1 Percussion/'
# name: (folder, semitones to add to the name in the file, gain, pan, bus)
T=dict(hn_st=('Brass/F Horn/stac',12,1.,-.3),hn=('Brass/F Horn/sus',12,.8,-.3),tb_st=('Brass/Tenor Trombone/stac',12,1.,.3),tb=('Brass/Tenor Trombone/sus',12,.8,.3),tp_st=('Brass/Trumpet/stac',12,.9,.15),tp=('Brass/Trumpet/sus',12,.8,.15),tu_st=('Brass/Tuba/stac',12,1.1,.1),tu=('Brass/Tuba/sus',12,.9,.1),
 vn_sp=('Strings/Violin Section/Spic',12,.8,-.45),vn_tr=('Strings/Violin Section/Trem',12,.7,-.45),vn=('Strings/Violin Section/susVib',12,.8,-.45),vn_pz=('Strings/Violin Section/Pizz',12,.9,-.4),va=('Strings/Viola Section/susvib',12,.7,.2),va_sp=('Strings/Viola Section/spic',12,.8,.2),va_tr=('Strings/Viola Section/trem',12,.7,.2),va_pz=('Strings/Viola Section/pizz',12,.9,.15),
 vc=('Strings/Cello Section/susvib',12,.9,.4),vc_sp=('Strings/Cello Section/spic',12,1.,.4),vc_tr=('Strings/Cello Section/trem',0,.8,.4),vc_pz=('Strings/Cello Section/pizzT',12,1.,.35),cb=('Strings/Solo Contrabass/SusVib',12,.9,.25),cb_pz=('Strings/Solo Contrabass/Pizz',12,1.1,.2),harp=('Strings/Harp',0,.8,-.25),
 glk=('Percussion/Glock',12,.55,-.1),xy=('Percussion/Xylo',12,.7,.25),mar=('Percussion/Marimba',12,.8,.2),bn_st=('Woodwinds/Bassoon/stac',12,1.,.05),bn=('Woodwinds/Bassoon/vib',12,.9,.05),cl_st=('Woodwinds/Clarinet/stac',12,.8,-.1),fl_st=('Woodwinds/Flute/stac',12,.7,-.15),fl=('Woodwinds/Flute/susvib',12,.6,-.15))
S='C C# D D# E F F# G G# A A# B'.split();FL=dict(Db='C#',Eb='D#',Gb='F#',Ab='G#',Bb='A#')
LAY={'pppp':0,'ppp':1,'pp':2,'p':3,'mp':4,'mf':5,'f':6,'ff':7,'fff':8}
def mid(p):
    if not isinstance(p,str): return p
    n=p[:-1];return S.index(FL.get(n,n))+12*(int(p[-1])+1)
def _note(f):
    m=re.findall(r'_([A-Ga-g][#b]?)(\d)(?=[_.])',f);n,o=m[0];n=n[0].upper()+n[1:];return S.index(FL.get(n,n))+12*(int(o)+1)
def _lay(f):
    m=re.search(r'_v(\d+)(?=[_.])|_(pppp|ppp|pp|p|mp|mf|f|ff|fff)(?=[_.])',f);return 0 if not m else int(m[1]) if m[1] else LAY[m[2]]
_c={}
def lade(f):
    if f not in _c:
        x,sr=sf.read(f,dtype='float32',always_2d=True);x=x.mean(1);a=abs(x);w=480;e=np.convolve(a,np.ones(w)/w,'same');on=int(np.argmax(e>.22*e.max()));on=max(0,on-int(.012*sr));_c[f]=(x[on:],sr,float(np.sqrt(np.convolve(x*x,np.ones(4800)/4800,'same').max())))
    return _c[f]
def begrenz(o,decke=.79,weg=.12):
    """catches the peaks and touches nothing else. o: samples x 2"""
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    w=int(.004*SR);p=maximum_filter1d(np.abs(o).max(1),2*w+1);g=np.minimum(1.,decke/np.maximum(p,1e-9));k=int(.001*SR);G=g[:len(g)//k*k].reshape(-1,k).min(1);a=np.exp(-k/SR/weg);q=1.
    for i in range(len(G)): q=min(G[i],1-(1-q)*a);G[i]=q
    G=np.interp(np.arange(len(o)),(np.arange(len(G))+.5)*k,G);return np.clip(o*uniform_filter1d(np.minimum(G,g),2*w+1)[:,None],-decke,decke).astype(np.float32)
class Inst:
    def __init__(s,ordner,off,filt=None):
        F=[f for f in sorted(glob.glob(ordner+'/*')) if f[-4:] in('.wav','flac') and re.search(r'_([A-Ga-g][#b]?)(\d)(?=[_.])',os.path.basename(f))]
        s.m={}
        for f in F: b=os.path.basename(f);s.m.setdefault(_note(b)+off,{}).setdefault(_lay(b),[]).append(f)
        k=sorted(s.m);z=k[len(k)//2];s.ref=lade(s.m[z][max(s.m[z])][0])[2]
    def __call__(s,p,v,R):
        k=min(s.m,key=lambda q:(abs(q-p),q>p));L=sorted(s.m[k]);l=L[min(len(L)-1,int(v/127.*len(L)))];f=R.choice(s.m[k][l]);x,sr,r=lade(f);return x,2**((p-k)/12.)*sr/SR,.13/max(r*.75+s.ref*.25,1e-6)
def spiel(x,q,n):
    m=min(n,int((len(x)-2)/q));t=np.arange(m)*q;i=t.astype(np.int64);f=(t-i).astype(np.float32);a=x[np.maximum(i-1,0)];b=x[i];c=x[i+1];d=x[np.minimum(i+2,len(x)-1)];return b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a)))
BUS=('orch','perc','gl','gr','lead','bass','drum','trocken')
class Orch:
    def __init__(s,n,seed=5): s.N=n;s.L=int((n/FPS+3.)*SR);s.b={k:np.zeros((s.L,2),np.float32) for k in BUS};s.R=random.Random(seed);s.I={}
    def leg(s,bus,x,f,pan=0.,g=1.):
        a=int(round(f/FPS*SR));o=0
        if a<0: o=-a;a=0
        e=min(s.L,a+len(x)-o)
        if e>a: s.b[bus][a:e,0]+=x[o:o+e-a]*(g*np.cos((pan+1)*np.pi/4)*1.3);s.b[bus][a:e,1]+=x[o:o+e-a]*(g*np.sin((pan+1)*np.pi/4)*1.3)
    def n(s,i,f,d,p,v=90,cr=None,rel=.18,bus=None,at=.004):
        """instrument, picture, how many pictures, pitch, how hard (0 to 127). cr=(gain at the start, gain at the end)"""
        p=mid(p)
        if i not in s.I: o,off,g,pan=T[i];s.I[i]=(Inst(V+o,off),g,pan)
        I,g,pan=s.I[i];x,q,nm=I(p,v,s.R);n=int((d/FPS+rel)*SR);y=spiel(x,q*2**(s.R.uniform(-3,3)/1200.),n).copy()
        if not len(y): return
        k=min(len(y),int(rel*SR));y[-k:]*=np.linspace(1,0,k)**1.5;k=min(len(y),int(at*SR));y[:k]*=np.linspace(0,1,k)
        if cr: y*=np.interp(np.arange(len(y)),[0,d/FPS*SR],cr)**1.5
        s.leg(bus or('perc' if i in('glk','xy','mar') else 'orch'),y,f,pan,g*nm*(v/100.)**1.3)
    def ch(s,i,f,d,ps,v=90,**k): [s.n(i,f,d,p,v,**k) for p in(ps.split() if isinstance(ps,str) else ps)]
    def gt(s,f,d,ps,v=100,st=False,lead=False):
        """electric guitar, two of them, left and right. st: short and choked"""
        for k,w,bus in(('gg','green','gl'),('gb','black','gr')):
            nm=k+('s' if st else '')
            if nm not in s.I: s.I[nm]=Inst(G+w+('/stac' if st else '/ord'),-12)
            for p in(ps.split() if isinstance(ps,str) else ps):
                x,q,g=s.I[nm](mid(p),v,s.R);y=spiel(x,q*2**(s.R.uniform(-5,5)/1200.),int((d/FPS+.03)*SR)).copy();k2=min(len(y),int(.03*SR));y[-k2:]*=np.linspace(1,0,k2);s.leg('lead' if lead else bus,y,f+s.R.uniform(0,.10 if k=='gb' else .04),(-.25 if k=='gg' else .25) if lead else 0.,g*(v/100.)**1.2)
    def bs(s,f,d,p,v=100):
        """the electric bass: the guitar an octave down, with a round tone under it"""
        if 'ggo' not in s.I: s.I['ggo']=Inst(G+'green/ord',-12)
        p=mid(p);x,q,g=s.I['ggo'](max(40,p+12),v,s.R);n=int((d/FPS+.04)*SR);y=spiel(x,q*2**((p-max(40,p+12))/12.) if p<40 or True else q,n).copy();t=np.arange(len(y))/SR;h=440*2**((p-69)/12.);y=y*g*.8+.17*np.sin(2*np.pi*h*t+.6*np.sin(2*np.pi*h*t))*np.exp(-t*1.2);k=min(len(y),int(.04*SR));y[-k:]*=np.linspace(1,0,k);y[:96]*=np.linspace(0,1,96);s.leg('bass',y.astype(np.float32),f,0.,(v/100.)**1.2)
    def _r(s,muster):
        k=('g',muster)
        if k not in s.I: s.I[k]=sorted(glob.glob(muster))
        return s.R.choice(s.I[k])
    def dr(s,w,f,v=100,l=None):
        """drum kit. k kick, s snare, r rimshot, x side stick, h hi-hat shut, t tight, o hi-hat open, c crash, C crash choked, n china, 1 2 3 toms from high to low"""
        A={'k':('kick_24/kick/%s/k_vl%d_rr*',('kick','oh'),(1.,.5),14,0.,1.9),'s':('snare_14/center/%s/sn_center_vl%d_rr*',('top','btm','oh'),(1.,.45,.9),10,.05,1.35),'r':('snare_14/rimshot/%s/sn_rims_vl%d_rr*',('top','btm','oh'),(1.,.4,1.),6,.05,1.25),'x':('snare_14/sidestick/%s/sn_ss_vl%d_rr*',('top','oh'),(1.,.8),4,.05,.9),'h':('hihat_14/cl/%s/ht_cl_vl%d_rr*',('cl','oh'),(.6,.7),6,.35,.5),'t':('hihat_14/tc/%s/ht_tc_vl%d_rr*',('cl','oh'),(.7,.6),8,.35,.5),'o':('hihat_14/open/%s/ht_open_vl%d_rr*',('cl','oh'),(.6,.7),6,.35,.5),'c':('crash_17/cr/%s/cr_vl%d_rr*',('cl','oh'),(.6,1.),5,-.4,.75),'n':('china_18/cn/%s/cn_vl%d_rr*',('cl','oh'),(.6,1.),5,.5,.7),'1':('tom_14/center/%s/t14_vl%d_rr*',('cl','oh'),(1.,.6),6,-.3,1.3),'2':('tom_18/center/%s/t18_vl%d_rr*',('cl','oh'),(1.,.6),8,.2,1.4),'3':('tom_22/center/%s/t22_vl%d_rr*',('cl','oh'),(1.,.6),7,.45,1.5)}[w]
        mu,mics,gs,nv,pan,g=A;vl=max(1,min(nv,int(np.ceil(v/127.*nv))));rr=s.R.randint(1,4);k=('dr',w)
        if k not in s.I: s.I[k]=max(np.abs(lade(sorted(glob.glob(D+mu%(mics[0],nv)))[0])[0]).max(),1e-6)
        for m,q in zip(mics,gs):
            F=sorted(glob.glob(D+mu%(m,vl)));x,sr,_=lade(F[rr%len(F)]);y=spiel(x,sr/SR,int(((l/FPS) if l else 4.)*SR)).copy();j=min(len(y),int(.03*SR));y[-j:]*=np.linspace(1,0,j);s.leg('drum',y,f,pan*(1. if m!='oh' else .6),.42*g*q/s.I[k]*(v/110.)**.6)
    def pk(s,w,f,v=100,rate=1.,l=None,cr=None,ende=False):
        """orchestra percussion. ende: the sound is to END at picture f (for rolls that lead up to something)"""
        mu,g,pan={'bd':(P1+'drums/bass/bdrum_fff_*.wav',1.5,0.),'bdm':(P1+'drums/bass/bdrum_muted_fff_*.wav',1.3,0.),'bdr':(P1+'drums/bass/bdrum_roll_long1.wav',.9,0.),'cy':(P1+'varMetal/Cymbals/clash/crash_hit_fff_loose*.wav',.75,.1),'cyt':(P1+'varMetal/Cymbals/clash/crash_hit_ff_tight.wav',.7,.1),'su':(P1+'varMetal/Cymbals/susp/susp_hit_softmall_roll2_cresc.wav',.6,-.2),'sus':(P1+'varMetal/Cymbals/susp/susp_hit_softmall_f.wav',.5,-.2),'go':(P1+'varMetal/Gong/gong_hit_fff.wav',1.1,.2),'gol':(P1+'varMetal/Gong/gong_smack_low_1.wav',1.1,.2),'tri':(P1+'varMetal/triangle/2/triangle2_hit_mp.wav',.35,.3),'bt':(P1+'varMetal/various/bell_tree_scrape1.wav',.4,-.3),'ten':(P1+'drums/tenor/tenor_lower/tenor_fff_*.wav',1.1,-.2),'scr':(P1+'varMetal/Cymbals/susp/susp_FX_scrape_1.wav',.5,.3),
            't1':(V+'Percussion/Timpani/Timpani1_Hit_v3*.wav',1.2,.2),'t2':(V+'Percussion/Timpani/Timpani2_Hit_v4*.wav',1.2,.2),'t3':(V+'Percussion/Timpani/Timpani3_Hit_v4*.wav',1.2,.2),'t4':(V+'Percussion/Timpani/Timpani4_Hit_v4*.wav',1.2,.2),'t5':(V+'Percussion/Timpani/Timpani5_Hit_v4*.wav',1.2,.2),'tr1':(V+'Percussion/Timpani/Rolls/Timpani1_Roll_v5*.wav',.9,.2),'tr3':(V+'Percussion/Timpani/Rolls/Timpani3_Roll_v5*.wav',.9,.2)}[w]
        x,sr,r=lade(s._r(mu));y=spiel(x,rate*sr/SR,int((l/FPS if l else 6.)*SR)).copy();y*=.16/max(r,1e-6)
        if ende:
            i=int(np.argmax(np.convolve(abs(y),np.ones(2400)/2400,'same'))) if w=='su' else len(y);y=y[max(0,i-int((l or 48)/FPS*SR)):i].copy() if w=='su' else y;f=f-len(y)/SR*FPS
        if cr: y*=np.interp(np.arange(len(y)),[0,len(y)-1],cr)**1.6
        j=min(len(y),int((.012 if ende else .12)*SR));y[-j:]*=np.linspace(1,0,j);j=min(len(y),240);y[:j]*=np.linspace(0,1,j);s.leg('perc',y,f,pan,g*(v/100.)**1.2)
    def tim(s,f,p='E2',v=110,l=None): s.pk('t1',f,v,2**((mid(p)-41.5)/12.),l)
    def lauf(s,i,f,e,p,q,v=(70,110),schritt=1.5,d=None,leiter=(0,2,3,5,7,8,11)):
        """a run up or down a scale from p to q"""
        p,q=mid(p),mid(q);r=p%12 if False else 4;L=[z for z in range(min(p,q),max(p,q)+1) if (z-r)%12 in leiter];L=L if q>p else L[::-1];n=len(L)
        for k,z in enumerate(L): u=k/max(1,n-1);s.n(i,f+(e-f)*u,d or max(1.4,(e-f)/n*1.2),z,v[0]+(v[1]-v[0])*u,rel=.08)
    def misch(s,weg,kurve=None):
        """mix the band and write it. weg: file"""
        b=s.b;amp=lambda dr:Pedalboard([HighpassFilter(95),PeakFilter(750,-3,.8),Gain(4),Distortion(dr),HighpassFilter(80),PeakFilter(120,2.5,.9),PeakFilter(420,-3.5,1.),PeakFilter(2300,4.5,.8),LowpassFilter(5200),LowpassFilter(5600),LowpassFilter(8000),Compressor(-16,2.5,12,120)])
        def n(x,db): r=np.sqrt((np.sort((x**2).mean(1).reshape(-1,s.L//(s.L//2400))[...].mean(1) if False else np.convolve((x**2).mean(1),np.ones(2400)/2400,'same')[::2400])[::-1][:40]).mean()+1e-12);return x*(10**(db/20.)/max(r,1e-6)) if r>1e-5 else x
        L=lambda x,pb:pb(x.T.astype(np.float32),SR).T
        gl=L(b['gl'][:,:1]*2.2,amp(27));gr=L(b['gr'][:,:1]*2.2,amp(25));git=np.zeros((s.L,2),np.float32);git[:,0]=gl[:,0]*1.+gr[:,0]*.18;git[:,1]=gr[:,0]*1.+gl[:,0]*.18
        ld=L(b['lead']*2.,Pedalboard([HighpassFilter(160),Gain(5),Distortion(26),PeakFilter(1500,4,.8),LowpassFilter(5200),LowpassFilter(6000),Compressor(-18,3,8,150),Delay(.25,.22,.16),Reverb(room_size=.35,wet_level=.14,dry_level=.86)]))
        ba=L(b['bass'],Pedalboard([HighpassFilter(38),Compressor(-20,4,6,90),Gain(5),Distortion(9),LowpassFilter(2600),PeakFilter(90,2,.8)]))
        dr=L(b['drum'],Pedalboard([HighpassFilter(32),PeakFilter(62,3,.9),PeakFilter(330,-3.5,.9),PeakFilter(4200,2.5,.8),Compressor(-16,4,9,95),Gain(2),Reverb(room_size=.28,damping=.5,wet_level=.13,dry_level=.87,width=1.)]))
        hall=lambda w,r:Pedalboard([HighpassFilter(60),Reverb(room_size=r,damping=.42,wet_level=w,dry_level=1.-w*.6,width=1.)])
        orc=L(b['orch'],Pedalboard([HighpassFilter(38),PeakFilter(300,-1.5,.8),PeakFilter(3200,2.,.8),Compressor(-18,2.,20,200),hall(.24,.62)[0],hall(.24,.62)[1]]));per=L(b['perc'],Pedalboard([hall(.22,.66)[0],hall(.22,.66)[1]]))
        o=n(git,-24.)+n(ld,-24.)+n(ba,-25.5)+n(dr,-20.5)+n(orc,-20.)+n(per,-21.5)
        o=L(o,Pedalboard([Compressor(-15,1.8,25,180),Gain(1.5),HighShelfFilter(7000,1.5)]));o=o[:int(s.N/FPS*SR)+SR//2]
        if kurve: o=o*(10**(np.interp(np.arange(len(o))/SR*FPS,[a for a,_ in kurve],[g for _,g in kurve])/20.))[:,None]
        o=begrenz(o,.89);sf.write(weg,o.astype(np.float32),SR,subtype='FLOAT');return {k:round(float(20*np.log10(np.sqrt((v**2).mean())+1e-9)),1) for k,v in dict(git=git,lead=ld,bass=ba,drum=dr,orch=orc,perc=per,alles=o).items()}
