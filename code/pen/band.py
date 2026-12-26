"""band.py: a real band out of one file. Notes in pictures (24 a second), out comes a wav.
Once:  pip install tinysoundfont numpy scipy soundfile
       git clone --depth 1 https://github.com/mrbumpy409/GeneralUser-GS      (one .sf2, every instrument; or the TimGM6mb.sf2 inside the pip package pretty_midi)
Then:  SF2=/path/GeneralUser-GS.sf2 python3 yourscore.py
b=Band('stairs',1740); b.n('ub',178,12,'D2',80); b.seq('oca',178,7,'D5 r F#5 A5',60,6); b.ch('st',571,7,'D4 F#4 A4 D5',86); b.save('stairs.wav')
n(instrument, picture, how long, pitch, how loud 1..126)   seq(instrument, start, step, 'notes, r is a rest, + is together', loud, how long, louder by)   ch(instrument, picture, long, 'chord', loud)"""
import os,re,random,numpy as np
SR=48000;SF2=os.environ.get('SF2','GeneralUser-GS.sf2')
# name: (program, left..right, how loud, how much room)
I=dict(fl=(73,-.25,1.,.34),pic=(72,-.3,.62,.3),rec=(74,-.2,.8,.3),oca=(79,-.1,.8,.3),whi=(78,0,.6,.35),ob=(68,-.1,.85,.32),cl=(71,.15,.95,.3),bn=(70,.2,1.1,.28),sax=(66,.1,.8,.28),hn=(60,-.35,.95,.42),tp=(56,.3,.72,.3),mt=(59,.3,.7,.28),tb=(57,.4,.8,.3),tbf=(57,.4,.8,.3),tu=(58,.3,1.,.25),bs=(61,.1,.8,.3),
 tim=(47,.1,1.25,.36),hp=(46,-.45,.95,.36),cel=(8,-.35,.95,.4),gl=(9,.35,.55,.4),xy=(13,.3,.85,.22),mar=(12,.2,.9,.25),vib=(11,.2,.7,.35),kal=(108,-.1,.8,.25),tub=(14,.2,.7,.4),st=(48,-.15,.78,.36),sl=(49,.1,.8,.4),tr=(44,-.1,.72,.36),pz=(45,-.1,1.15,.3),pzb=(45,.25,1.3,.26),vn=(40,-.3,.8,.36),vc=(42,.2,1.05,.36),cb=(43,.35,1.1,.28),
 pno=(0,0,.8,.34),rh=(4,.1,.8,.25),gt=(24,-.12,.9,.22),gt2=(25,.3,.8,.24),eg=(27,.25,.7,.2),ub=(32,.05,1.2,.12),ac=(21,-.2,.6,.25),hca=(22,-.1,.6,.25),stk=(105,-.1,.8,.22),ch=(52,0,.5,.45))
# the drums have no pitch, write 0. name: (key, left..right, how loud)
D=dict(jk=(36,0,1.1),js=(38,.05,.8),jh=(42,.2,.6),jo=(46,.2,.6),jr=(51,.25,.6),jc=(49,-.2,.7),bd=(35,0,1.2),sn=(40,.05,.8),cym=(57,.1,.7),sus=(55,-.1,.6),wb=(76,.2,.8),clv=(75,-.2,.7),tri=(81,.35,.6),tam=(54,.3,.6),shk=(82,-.2,.6),cab=(69,.2,.6),cui=(78,.1,.9),clp=(39,0,.7),slp=(39,0,.9),scr=(55,-.1,.5),gong=(52,0,.9))
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def mid(s): m=re.match(r'([A-G])(#|b)?(-?\d)$',s);return NN[m[1]]+{'#':1,'b':-1,None:0}[m[2]]+12*(int(m[3])+1)
class Band:
    def __init__(s,name,N): s.name,s.N,s.E,s.r=name,N,[],random.Random(7)
    def n(s,i,f,d,p,v=90): s.E.append((i,f/24.,max(.04,d/24.),p,int(max(1,min(126,v+s.r.gauss(0,3))))))
    def seq(s,i,f0,st,notes,v=90,d=None,dv=0):
        for k,p in enumerate(notes.split()):
            if p!='r': [s.n(i,f0+k*st,(d or st*.9),q,v+dv*k) for q in p.split('+')]
    def ch(s,i,f,d,ps,v): [s.n(i,f,d,p,v) for p in ps.split()]
    def save(s,path=None,tail=1.5):
        import tinysoundfont as tsf,soundfile as sf;from scipy.signal import fftconvolve,butter,sosfilt
        n=int((s.N/24.+tail)*SR);dry=np.zeros((n,2));wet=np.zeros((n,2));by={}
        for e in s.E: by.setdefault(e[0],[]).append(e)
        for name,ev in by.items():
            dr=name in D;pg,pan,g,rv=(0,*D[name][1:],.2) if dr else I[name];y=tsf.Synth(samplerate=SR,gain=-6);f=y.sfload(SF2);c=9 if dr else 0;y.program_select(c,f,128 if dr else 0,pg);q=[]
            for _,t,d,p,v in ev: k=D[name][0] if dr else mid(p) if isinstance(p,str) else p;q+=[(int(t*SR),1,k,v),(int((t+d)*SR),0,k,0)]
            q.sort(key=lambda a:(a[0],a[1]));o=np.zeros((n,2),np.float32);pos=0
            for a,on,k,v in q+[(n,2,0,0)]:
                a=min(a,n)
                if a>pos: o[pos:a]=np.frombuffer(bytes(y.generate(a-pos)),np.float32).reshape(-1,2);pos=a
                if on==1: y.noteon(c,k,v)
                elif on==0: y.noteoff(c,k)
            a=(pan+1)*np.pi/4;m=np.stack([o[:,0]*np.cos(a)*1.3+o[:,1]*.12,o[:,1]*np.sin(a)*1.3+o[:,0]*.12],1)*g;dry+=m;wet+=m*rv
        r=np.random.RandomState(1);L=int(1.6*SR);t=np.arange(L)/SR;x=sosfilt(butter(1,[180,4200],'band',fs=SR,output='sos'),r.randn(L,2)*np.exp(-t*4.2)[:,None],axis=0);x/=np.sqrt((x**2).sum(0));w=np.stack([fftconvolve(wet[:,k],x[:,k])[:n] for k in(0,1)],1);o=dry+w*1.2;o*=.5/max(1e-6,np.abs(o).max());sf.write(path or s.name+'_music.wav',o,SR);print(path or s.name+'_music.wav',len(s.E),'notes')
