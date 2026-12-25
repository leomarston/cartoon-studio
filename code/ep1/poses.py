"""whole-body poses for the moments that count. P[name] = parameters for fluff(); add your own look, eyes and hands on top"""
P=dict(
 # everything hangs: forehead nearly on the knees, arms round himself
 grief=dict(sy=.76,sx=1.10,bend=.34,lean=.10,turn=1.05,nod=-.85,earN=(-1.55,1.5,1.05),earF=(1.35,1.2,1.0),hN=(38,-40,'flat',.4),hF=(20,-22,'flat',2.6),eN=.9,eF=-1.1,over='F',fN=(-30,0,0.),fF=(52,-2,-.1),mouth='flat',eye=(.55,.52),lida=(-.18,.18)),
 # he makes himself small and looks at nobody
 small=dict(sy=.72,sx=1.02,bend=.18,turn=.15,nod=-.7,stance=0.,fN=(-40,0,0.),fF=(40,0,0.),earN=(-1.75,1.2,.95),earF=(1.75,1.2,.95),hN=(-6,-30,'fist',.2),hF=(8,-28,'fist',2.9),eN=.7,eF=-.7,over='F',mouth='flat',eye=(.62,.6),lida=(-.22,.22),look=(0.,.8)),
 # on his knees, nose to the ground
 kneel=dict(sy=.80,sx=.98,bend=.62,lean=.22,turn=1.3,nod=-.6,earN=(-.35,-1.6,1.1),earF=(.95,1.4,1.05),hN=(30,-6,'flat',.3),hF=(150,-6,'flat',.2),eN=.5,eF=-.4,fN=(-74,-2,.35),fF=(-30,-1,.35),mouth='flat',look=(.4,.8),lida=(-.2,.2),lid=(.1,.1)),
 # hands over the eyes
 hide=dict(sy=.84,sx=1.04,bend=.20,turn=.35,nod=-.45,earN=(-1.2,1.6,1.),earF=(1.1,1.5,1.),hN=(-22,-150,'flat',.6),hF=(84,-150,'flat',2.6),eN=.9,eF=-.9,over='F',mouth='wobble',m=.6,look=(0.,.3)),
 # chest out, chin up, now or never
 brave=dict(sy=1.16,sx=1.06,taper=-.22,lean=-.10,bend=-.16,turn=1.25,nod=.30,earN=(-1.15,-.9,1.1),earF=(-.85,-.9,1.1),hN=(-104,-66,'fist',1.6),hF=(100,-64,'fist',1.4),eN=-1.3,eF=1.3,mouth='flat',lid=(.26,.26),lida=(.24,-.24),brow=(.05,.05),browa=(.42,-.42),look=(.8,-.05)),
 # with all his strength
 strain=dict(sy=.92,sx=1.12,bend=-.20,lean=-.30,turn=.9,nod=.1,mouth='grit',eye=(.05,.05),brow=(.0,.0),browa=(.35,-.35),earN=(.2,.6,1.05),earF=(.7,.6,1.05),fN=(20,-1,-.25),fF=(96,-2,-.35),hN=(48,-92,'fist',.2),hF=(94,-90,'fist',2.8),eN=.5,eF=-.5,over='F'),
 # flat on his belly, creeping
 creep=dict(sy=.52,sx=1.30,bend=.55,lean=.55,turn=1.5,nod=.5,earN=(-1.5,-.4,1.),earF=(-1.25,-.4,1.),hN=(60,-4,'flat',.1),hF=(190,-6,'flat',.1),eN=.4,eF=-.3,fN=(-120,-2,.5),fF=(-70,-1,.4),mouth='flat',look=(.9,.1)),
 # tall as he can
 stretch=dict(sy=1.30,sx=.84,taper=-.05,turn=1.2,nod=.6,earN=(-.12,-.1,1.2),earF=(.10,.1,1.2),hN=(-60,-20,'open',.3),hF=(120,-330,'open',-.6),eN=.5,eF=.3,fN=(-22,8,.45),fF=(28,8,.45),mouth='flat',look=(.6,-.9),up=10))
DEF=dict(sx=1.,sy=1.,bend=0.,lean=0.,taper=.10,turn=1.,nod=0.,stance=1.,earN=(-.30,.45,1.),earF=(.16,.35,.96),eye=(1.,1.),look=(.15,.1),lid=(0.,0.),lida=(0.,0.),brow=(0.,0.),browa=(0.,0.),hN=(-86,-26,'rest',0.),hF=(112,-34,'rest',0.),eN=1.,eF=-1.,fN=(-26,0,0.),fF=(44,-3,0.),up=0.,over='',mouth='smile',m=1.)
def blend(a,b,k,keep=()):
    """from pose a to pose b, k 0..1. What cannot be mixed (mouth, kind of hand, what lies in front) changes half way. keep = names that stay as in a"""
    if k<=0: return dict(a)
    r=dict(a)
    for n in b:
        if n in keep: continue
        u,v=a.get(n),b[n]
        if u is None: u=DEF.get(n,v)
        if isinstance(v,(int,float)) and isinstance(u,(int,float)): r[n]=u+(v-u)*k
        elif isinstance(v,tuple) and isinstance(u,tuple) and len(u)>=len(v): r[n]=tuple(x+(y-x)*k if isinstance(y,(int,float)) and isinstance(x,(int,float)) else (y if k>.5 else x) for x,y in zip(u,v))
        else: r[n]=v if k>.5 else u
    return r
if __name__=='__main__':
    import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
    from fluff2 import *
    import cv2
    F=[]
    for k,q in P.items(): fr=Frame('#8A6A58');shadow_=fr.c.drawPath(circle(960,990,300,26),fillp('#5E4438'));fluff(fr.c,930,985,2.5,7.5,1,seed=1,**{**dict(btn=0,hide='c'),**q});f=np.ascontiguousarray(fr.arr());cv2.putText(f,k,(560,80),0,2.4,(255,255,255),6);F.append(cv2.resize(f[:,420:1500],(480,480),interpolation=cv2.INTER_AREA))
    cv2.imwrite('look.png',cv2.cvtColor(np.vstack([np.hstack(F[i:i+4]) for i in range(0,8,4)]),cv2.COLOR_RGB2BGR))
