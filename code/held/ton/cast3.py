"""second casting for the lines that were not good enough; '|' = say more, keep only the part after the longest pause"""
from cast2 import *
F='ref_ice_fenrir'
Z3=dict(L2=(KL,["I'm Lennon the Kid! And I'm turning up the heat!","It's Lennon! Lennon the Kid! And I'm turning up the heat!"]),L3=(KL,["No, no, no! Wrong way!","Oh no, no, no, no! That's the wrong way!"]),
 L8=(KR,["Sure! You just gotta chill.","Sure, man! Just chill out."]),I1=(T2+F+'.wav',["Nobody move! Ha ha! Nobody can!","Nobody move... because nobody can!"]),
 I2=(T2+F+'.wav',["What is this? | A little kid?","Wait a minute. | A child?"]),I3=(T2+F+'.wav',["Where did you go, little bug?","Now, where did you go, little bug?"]))
def teil(x,sr):
    e=np.sqrt(np.convolve(x*x,np.ones(int(.03*sr))/int(.03*sr),'same'));l=e<e.max()*.04;best=(0,0);i=0
    while i<len(x):
        j=i
        while j<len(x) and l[j]==l[i]: j+=1
        if l[i] and i>0 and j<len(x) and j-i>best[0]: best=(j-i,j)
        i=j
    return x[max(0,best[1]-int(.12*sr)):] if best[0]>.1*sr else x[:0]
if __name__=='__main__':
    for z in sys.argv[1:]:
        r,S=Z3[z]
        for j,s in enumerate(S):
            for k in range(14):
                x,sr=pk(s.replace('| ',''),r,31*k+7,10,(.6,.75,.9)[k%3])
                if '|' in s: x=teil(x,sr)
                if len(x)>sr*.25: sf.write(f'{T2}n_{z}_9{j}{k:02d}.wav',x/max(1e-6,abs(x).max())*.7,sr)
        print(z,'done',flush=True)
