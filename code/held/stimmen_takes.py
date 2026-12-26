"""takes.py: eight takes of every line, the lively ones that say the right words stay. python3 takes.py"""
from casting import *
# who: (voice, factor on the tape speed: size of the throat and pitch together)
WER=dict(L=(5,1.13),I=(9,.80),V=(7,.98))
Z=dict(L1=[("Dude... You left your door open.",1.0),("Dude! You left your door open.",1.0)],
 L2=[("Lennon... The Kid! And I'm turning up the heat!",1.05),("Lennon! The Kid. And I'm turning up the heat!",1.08)],
 L3=[("Whoa, no, no, no! Wrong way! Wrong way!",1.15),("No, no, no! Wrong way! Wrong way!",1.15)],
 L4=[("Okay... small. <breath> I can work with small.",1.0),("<sigh> Okay. Small. I can work with small!",1.0)],
 L5=[("No way... He's got one too!",1.0),("<breath> No way! He's got one too!",1.0)],
 L6=[("Come on... come on! Come on!",1.0),("<breath> Come on! Come on!",1.0)],
 L7=[("My turn!",1.0),("My turn.",.95)],
 L8=[("Sure. Just... chill.",.95),("Sure! Just... chill.",.95)],
 L9=[("<breath> Uh... keep the change?",1.0),("Uh... keep the change? <laugh>",1.0)],
 I1=[("Nobody move! <laugh> Nobody can.",.95),("Nobody... move. <laugh> Nobody can!",.95)],
 I2=[("A child?",.9),("Hm? A child?",.9)],
 I3=[("Where did you go... little bug?",.9),("Where did you go, little bug? <laugh>",.9)],
 I4=[("Why am I... warm?",.9),("Why... am I... warm?",.9)],
 I5=[("Could we... talk about this?",.95),("Uh... could we talk about this?",.95)],
 V1=[("Hey! That's four fifty for the hot dog!",1.1),("Hey, kid! That's four fifty for the hot dog!",1.1)])
if __name__=='__main__':
    s=supertonic();R={}
    for z,Ts in Z.items():
        sid,tape=WER[z[0]];L=[]
        for i,(t,v) in enumerate(Ts):
            for k in range(6):
                g=so.GenerationConfig();g.sid=sid;g.speed=v/tape*(1. if z[0]!='I' else 1.);g.num_steps=16;g.extra={'lang':'en','seed':str(100*i+k)}
                a=s.generate(t,g);x=np.array(a.samples,np.float32);sr=a.sample_rate;n=int(len(x)/tape);y=np.interp(np.arange(n)*tape,np.arange(len(x)),x).astype(np.float32);h=hoer(y,sr);e=fehler(re.sub('<.*?>','',t),h);m=melodie(y,sr);r=np.sqrt(np.convolve(y**2,np.ones(2205)/2205,'same'));r=r[r>r.max()*.02];d=20*np.log10(np.percentile(r,95)/np.percentile(r,15));L.append((round(e,2),-round(m[1]*1.+d*.12,2),i,k,round(n/sr,2),round(m[0]),round(m[1],1),h));sf.write(f't/{z}_{i}{k}.wav',y,sr)
        L.sort();R[z]=L;print(z,*[f'\n   {q}' for q in L[:4]],flush=True)
    json.dump(R,open('takes.json','w'))
