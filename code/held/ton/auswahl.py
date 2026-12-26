"""auswahl.py: the jury. Every take trimmed, then judged: right words, natural, clean, lively, a kid's pitch"""
import sys,glob,json,os;sys.path[:0]=['/home/claude/ohr','/home/claude/stimme']
from ohr import *;from wert import wert;import pyworld as pw,re
from casting import hoer,fehler
MAX=dict(L1=1.95,L2=2.95,L3=2.85,L4=2.8,L5=2.05,L6=1.7,L7=1.15,L8=1.8,L9=1.95,I1=2.9,I2=1.15,I3=2.5,I4=2.0,I5=2.4,V1=2.2)
T=dict(L1='dude you left your door open',L2="lennon the kid and i'm turning up the heat",L3='no no no wrong way wrong way',L4='okay small i can work with small',L5="no way he's got one too",L6='come on come on',L7='my turn',L8='sure just chill',L9='uh keep the change',I1='nobody move nobody can',I2='a child',I3='where did you go little bug',I4='why am i warm',I5='uh could we talk about this',V1="hey kid that's four fifty for the hot dog")
def schnitt(x,sr,loch=.26):
    e=np.sqrt(np.convolve(x*x,np.ones(int(.02*sr))/int(.02*sr),'same'));q=np.where(e>e.max()*.02)[0];x=x[max(0,q[0]-int(.10*sr)):q[-1]+int(.16*sr)].copy();k=int(.015*sr);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);e=np.sqrt(np.convolve(x*x,np.ones(int(.03*sr))/int(.03*sr),'same'));l=e<e.max()*.03;o=[];i=0;M=int(loch*sr)
    while i<len(x):
        j=i
        while j<len(x) and l[j]==l[i]: j+=1
        if l[i] and j-i>M: a=x[i:i+M//2].copy();b=x[j-M//2:j].copy();n=min(len(a),len(b),int(.01*sr));a[-n:]*=np.linspace(1,0,n);b[:n]*=np.linspace(0,1,n);o+=[a,b]
        else: o.append(x[i:j])
        i=j
    return np.concatenate(o)
if __name__=='__main__':
    R=json.load(open('jury.json')) if os.path.exists('jury.json') else {}
    for z in sys.argv[1:]:
        F=[]
        for f in sorted(glob.glob(f't2/n_{z}_*.wav')):
            x,sr=sf.read(f,dtype='float32');x=schnitt(x,sr);g=f.replace('n_','s_');sf.write(g,x,sr);F.append(g) if .3<len(x)/sr<MAX[z]*1.12 else 0
        if not F: print(z,'nothing short enough');continue
        a,b=wert(F),wert(F,'nisqa.tar');Q=[]
        for f,n,c in zip(F,a,b):
            x,sr=sf.read(f);h=hoer(np.pad(x,12000),sr);t=T[z];h2=re.sub(r'\$?4[.:]?50|450','four fifty',h.lower().replace('$',''));h2=re.sub("lemon|lenin|lenon|lennen|london|linen","lennon",h2);h2=re.sub(r"\b(ha|haha|um|oh|ah|i'll)\b",lambda m:'uh' if m[0] in('um','oh','ah',"i'll") and z in('L9','I5') else '',h2);h2=h2.replace('can we','could we').replace('ok ','okay ');e=fehler(t,h2);g,_=pw.harvest(x.astype(np.float64),sr,f0_floor=60,f0_ceil=600);v=g[g>0];s=12*np.log2(v) if len(v)>5 else np.zeros(2);md=float(np.median(v)) if len(v)>5 else 0;ra=float(np.percentile(s,92)-np.percentile(s,8));k=tag(np.pad(x,sr//4),sr,0);ch=max(k['Child speech, kid speaking'],k['Children shouting'])
            p=n*.9+c*1.0-3.5*e+min(ra,16)*.05-(max(0,len(x)/sr/MAX[z]-1)*8)+(min(1,ch*6)*.6-abs(md-(265 if z in('L2','L3','L5','L6','L7') else 235))/90. if z[0]=='L' else -max(0,md-(105 if z[0]=='I' else 165))/40.);Q.append((round(p,2),os.path.basename(f),round(len(x)/sr,2),n,c,round(md),round(ra,1),round(ch,3),round(e,2),h))
        Q.sort(reverse=True);R[z]=Q;print(z,len(F),*['\n   '+' '.join(map(str,q)) for q in Q[:4]],flush=True);json.dump(R,open('jury.json','w'))
