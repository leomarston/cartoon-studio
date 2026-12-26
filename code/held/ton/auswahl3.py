"""the jury for the second casting; each reading has its own words"""
from auswahl import *
T3=dict(L2=["i'm lennon the kid and i'm turning up the heat","it's lennon lennon the kid and i'm turning up the heat"],L3=['no no no wrong way',"oh no no no no that's the wrong way"],L8=['sure you just gotta chill','sure man just chill out'],I1=['nobody move nobody can','nobody move because nobody can'],I2=['a little kid','a child'],I3=['where did you go little bug','now where did you go little bug'])
M3=dict(MAX,L3=2.5,L2=2.95,L8=1.8)
R=json.load(open('jury3.json')) if os.path.exists('jury3.json') else {}
for z in sys.argv[1:]:
    F=[]
    for f in sorted(glob.glob(f't2/n_{z}_9*.wav')):
        x,sr=sf.read(f,dtype='float32');x=schnitt(x,sr);g=f.replace('n_','s_');sf.write(g,x,sr);F.append(g) if .3<len(x)/sr<M3[z]*1.12 else 0
    a,b=wert(F),wert(F,'nisqa.tar');Q=[]
    for f,n,c in zip(F,a,b):
        x,sr=sf.read(f);h=hoer(np.pad(x,12000),sr);h2=re.sub("lemon|lenin|lenon|lennen|london|linen|lenan|lanen","lennon",h.lower());h2=re.sub(r"\b(ha|haha)\b",'',h2).replace('got to','gotta');e=fehler(T3[z][int(os.path.basename(f).split('_')[2][1])],h2);g,_=pw.harvest(x.astype(np.float64),sr,f0_floor=60,f0_ceil=600);v=g[g>0];s=12*np.log2(v) if len(v)>5 else np.zeros(2);md=float(np.median(v)) if len(v)>5 else 0;ra=float(np.percentile(s,92)-np.percentile(s,8))
        p=n*.9+c-3.5*e+min(ra,16)*.05-max(0,len(x)/sr/M3[z]-1)*8+(-abs(md-(265 if z in('L2','L3') else 235))/90. if z[0]=='L' else -max(0,md-105)/40.);Q.append((round(p,2),os.path.basename(f),round(len(x)/sr,2),n,c,round(md),round(ra,1),round(e,2),h))
    Q.sort(reverse=True);R[z]=Q;print(z,len(F),*['\n   '+' '.join(map(str,q)) for q in Q[:6]],flush=True);json.dump(R,open('jury3.json','w'))
