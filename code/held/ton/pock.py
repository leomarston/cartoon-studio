from casting import *
import sys
p=None
def pk(text,ref,seed=0,steps=8,temp=.7,speed=1.):
    global p
    if p is None: p=pocket()
    g=so.GenerationConfig();x,sr=sf.read(ref,dtype='float32');x=x if x.ndim==1 else x.mean(1);g.reference_audio=x.tolist();g.reference_sample_rate=sr;g.num_steps=steps;g.speed=speed;g.extra={'seed':str(seed),'temperature':str(temp)};a=p.generate(text,g);return np.array(a.samples,np.float32),a.sample_rate
if __name__=='__main__':
    O='/home/claude/ohr/t/';t=time.time()
    for rn in('sarah_100','sarah_120','jessica_112','aoede_112'):
        for z,s in (('L1',"Dude... You left your door open."),('L2',"Lennon! The Kid! And I'm turning up the heat!"),('L5',"No way! He's got one too!")):
            for k in range(2): x,sr=pk(s,O+f'b_{rn}.wav',k);sf.write(f't2/q_{rn}_{z}_{k}.wav',x/max(1e-6,abs(x).max())*.7,sr)
    print('%.0fs'%(time.time()-t))
