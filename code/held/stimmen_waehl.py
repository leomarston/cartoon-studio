"""waehl.py: the chosen takes, cut tight, treated, and a mouth for every second picture"""
from casting import *
from scipy.signal import butter,sosfilt,fftconvolve
import subprocess
W_=dict(L1='14',L2='12',L3='11',L4='12',L5='14',L6='13',L7='12',L8='12',L9='04',I1='10',I2='00',I3='14',I4='12',I5='11',V1='11')
TEMPO=dict(L1=1.08,L2=1.14,L3=1.16,L4=1.10,L5=1.08,L6=1.0,L7=1.06,L8=1.0,L9=1.0,I1=1.02,I2=1.,I3=1.05,I4=1.,I5=1.08,V1=1.08);OUT='/home/claude/test/demo/'
def huell(x,sr,t=.02): n=int(sr*t);return np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))
R={}
for z,k in W_.items():
    x,sr=sf.read(f't/{z}_{k}.wav');e=huell(x,sr);q=np.where(e>e.max()*(.028 if z[0]!='I' else .008))[0];x=x[max(0,q[0]-int(.03*sr)):q[-1]+int((.12 if z[0]!='I' else .3)*sr)]
    # long holes inside a line get shorter
    e=huell(x,sr,.03);leer=e<e.max()*.03;o=[];i=0;MAX=int((.34 if z[0]!='I' else .5)*sr)
    while i<len(x):
        j=i
        while j<len(x) and leer[j]==leer[i]: j+=1
        o.append(x[i:j] if not leer[i] or j-i<MAX else np.concatenate([x[i:i+MAX//2],x[j-MAX//2:j]]));i=j
    x=np.concatenate(o);sf.write('/tmp/a.wav',x,sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/a.wav','-ar','48000','-af',f'atempo={TEMPO[z]}','/tmp/b.wav'],check=True);x,sr=sf.read('/tmp/b.wav')
    # a studio: no rumble, a little air, a compressor
    x=sosfilt(butter(2,85 if z[0]!='I' else 45,'high',fs=sr,output='sos'),x);e=huell(x,sr,.012);ref=np.percentile(e[e>e.max()*.05],75);g=np.minimum(3.2,(ref/(e+ref*.05))**.42);g=np.convolve(g,np.ones(960)/960,'same');x=x*g
    hi=sosfilt(butter(1,4200,'high',fs=sr,output='sos'),x);x=x+hi*(.35 if z[0]!='I' else .5)
    if z[0]=='I':
        # he's a steel box: two short echoes of the walls, a buzz under it, a sub that follows
        b=x.copy();ir=np.zeros(int(.09*sr));r=np.random.RandomState(3)
        for t,a in((.0031,.55),(.0049,-.42),(.0083,.38),(.0127,-.30),(.0190,.22),(.0284,-.16),(.041,.12)): ir[int(t*sr)]+=a
        w=fftconvolve(b,ir)[:len(b)];n=np.arange(len(b))/sr;f=np.sin(2*np.pi*52*n);x=b*.82+w*.62+b*f*.34;tief=sosfilt(butter(2,[45,130],'band',fs=sr,output='sos'),x);x=x+tief*.7
    x=x/np.abs(x).max()*.7;sf.write(OUT+z+'.wav',x.astype(np.float32),sr)
    # mouth: 0 shut, 1 a bit, 2 wide open, 4 round
    F=int(np.ceil(len(x)/sr*24));M=[];e=huell(x,sr,.03);m=np.percentile(e,92)
    for i in range(0,F,2):
        a,c=int(i/24*sr),int((i+2)/24*sr);s=x[a:c];v=np.sqrt((s**2).mean()) if len(s) else 0;sp=np.abs(np.fft.rfft(s*np.hanning(len(s)),4096)) if len(s)>50 else np.zeros(2049);fr=np.fft.rfftfreq(4096,1/sr);lo=sp[(fr>250)&(fr<900)].sum();mi=sp[(fr>1100)&(fr<2900)].sum();M.append(0 if v<m*.22 else 4 if v<m*.75 and lo>mi*2.6 else 2 if v>m*.70 else 1)
    R[z]=dict(sek=round(len(x)/sr,3),bild=F,mund=M,hoert=hoer(x,sr));print(z,R[z]['sek'],R[z]['hoert'],''.join(map(str,M)))
json.dump(R,open(OUT+'stimmen.json','w'));print('sum',sum(r['sek'] for r in R.values()))
