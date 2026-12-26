"""the noises people make: yelps, cheers, a long fall"""
from cast3 import *
Z4=dict(E1=(KL,["Whoa!","Whoa! Whoa!","Waah!"]),E2=(KL,["Woo-hoo!","Yeah! Woo-hoo!","Whoo-hoo-hoo!"]),E3=(T2+F+'.wav',["No, no, no, nooooo!","Nooooooo!","Waaaaaaah!"]),E4=(KL,["Hnnngh!","Nnngh! Come on!","Ugh! Hnnn!"]),E5=(T2+F+'.wav',["Huh?","Hm?","Uh oh."]))
if __name__=='__main__':
    for z in sys.argv[1:]:
        r,S=Z4[z]
        for j,s in enumerate(S):
            for k in range(6):
                x,sr=pk(s,r,31*k+7,10,(.6,.75,.9)[k%3])
                if len(x)>sr*.2: sf.write(f'{T2}n_{z}_9{j}{k:02d}.wav',x/max(1e-6,abs(x).max())*.7,sr)
        print(z,'done',flush=True)
