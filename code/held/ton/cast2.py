from pock import *
KL,KR='/home/claude/stimme/t2/ref_kid_laut.wav','/home/claude/ohr/t/b_sarah_120.wav';T2='/home/claude/stimme/t2/'
Z=dict(L1=(KR,["Dude... You left your door open.","Dude. You left your door open."]),L2=(KL,["Lennon! The Kid! And I'm turning up the heat!","Lennon! The Kid! And I'm turning up... the heat!"]),L3=(KL,["No, no, no! Wrong way! Wrong way!","No no no no! Wrong way! Wrong way!"]),
 L4=(KR,["Okay... Small. I can work with small!","Okay. Small. I can work with small."]),L5=(KL,["No way! He's got one too!","No way! He has got one too!"]),L6=(KL,["Come on! Come on!","Come on, come on, come on!"]),L7=(KL,["My turn!","My turn."]),L8=(KR,["Sure! Just... chill.","Sure. Just... chill."]),L9=(KR,["Uh... keep the change?","Um... keep the change?"]),
 I1=(('ref_ice_onyx','ref_ice_george','ref_ice_fenrir'),["Nobody move! Ha ha ha! Nobody can!","Nobody... move. Nobody can."]),I2=(('ref_ice_onyx','ref_ice_george','ref_ice_fenrir'),["A child?","A child?!"]),I3=(('ref_ice_onyx','ref_ice_george','ref_ice_fenrir'),["Where did you go... little bug?"]),I4=(('ref_ice_onyx','ref_ice_george','ref_ice_fenrir'),["Why... am I... warm?","Why am I warm?"]),I5=(('ref_ice_onyx','ref_ice_george','ref_ice_fenrir'),["Uh... could we talk about this?"]),
 V1=(('ref_mann_puck','ref_mann_michael','ref_mann_adam'),["Hey, kid! That's four fifty for the hot dog!"]))
if __name__=='__main__':
    for z in sys.argv[1:]:
        r,S=Z[z];R=[r] if isinstance(r,str) else [T2+q+'.wav' for q in r]
        for i,q in enumerate(R):
            for j,s in enumerate(S):
                for k in range(24//(len(R)*len(S))):
                    x,sr=pk(s,q,17*k+3,10,.7 if k%2 else .85)
                    if len(x)>sr*.25: sf.write(f'{T2}n_{z}_{i}{j}{k:02d}.wav',x/max(1e-6,abs(x).max())*.7,sr)
        print(z,'done',flush=True)
