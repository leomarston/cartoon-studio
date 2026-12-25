"""He can't look. So he pulls his ears down over his eyes, one in each hand. Then he lifts one, like a curtain. By B, for i11. python3 hide.py"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
from fluff2 import *
import fluff2 as _F
WID=[15,22,27,29.5,29,27,22,14,5]
#      how the ear lies: from its root up, over, and down in front of the eye
DOWN=([(-24,-194),(-36,-214),(-32,-236),(-12,-244),(4,-226),(9,-196),(8,-164),(6,-134),(2,-106)],[(36,-194),(44,-214),(54,-230),(70,-226),(76,-202),(73,-172),(69,-144),(65,-120),(58,-98)])
MID=([(-24,-194),(-32,-222),(-34,-250),(-28,-276),(-14,-294),(6,-298),(24,-288),(36,-270),(42,-250)],[(36,-194),(46,-220),(58,-246),(74,-266),(94,-274),(112,-266),(122,-248),(126,-228),(126,-208)])      # half way: up and over
LIFT=[(36,-194),(48,-216),(66,-232),(88,-232),(106,-220),(120,-202),(130,-182),(138,-162),(144,-142)]
def spine(bx,by,a,bend,L):
    S=[];an=a-pi/2;x,y=bx,by;st=152*L/8
    for i in range(9): S.append((x,y));x+=cos(an)*st;y+=sin(an)*st;an+=bend*(.25+1.7*i/8)/8*1.35
    return S
def mixl(A,B,k): return [(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k) for a,b in zip(A,B)]
def lap(P,S,back=True):
    """an ear with this line down its middle, folded as sharply as you like. back = one sees the outside, no pink"""
    X=cr(S,False,5);u=np.linspace(0,8,len(X));W_=np.interp(u,range(9),WID)*1.08;d=np.gradient(X,axis=0);l=np.hypot(d[:,0],d[:,1])+1e-6;n=np.c_[-d[:,1]/l,d[:,0]/l]
    def sil(k,a=0):
        o=skia.OpBuilder();T=lambda q:P.warp(np.array(q)) if P.warp else np.array(q)
        for i in range(a,len(X)-1):
            r=max(1.5,W_[i]*k);o.add(topath(T([tuple(q) for q in ell_(X[i],r)])),skia.kUnion_PathOp);o.add(topath(T([X[i]+n[i]*r,X[i+1]+n[i+1]*W_[i+1]*k,X[i+1]-n[i+1]*W_[i+1]*k,X[i]-n[i]*r])),skia.kUnion_PathOp)
        e=X[-1]+d[-1]/l[-1]*11;o.add(topath(T([X[-2]+n[-2]*W_[-2]*k,e,X[-2]-n[-2]*W_[-2]*k])),skia.kUnion_PathOp);return o.resolve()
    B=sil(1.);c=P.c;c.drawPath(B,strokep(INK,P.w*1.9));c.drawPath(B,fillp(FU));c.save();c.clipPath(B,doAntiAlias=True);q=skia.Op(B,shift(B,-9,-7),skia.kDifference_PathOp);q and c.drawPath(q,fillp('#6B5796',.42));c.restore()
    if back: P.line([tuple(q) for q in S[4:8]],P.w*.65,(.4,.6))
    else: c.drawPath(sil(.54,3),fillp(PK))
def ell_(q,r): return [(q[0]+r*cos(a),q[1]+r*sin(a)) for a in np.linspace(0,2*pi,16,endpoint=False)]
def hide(c,x,y,s,w,k,peek=0.,flip=1,seed=0,**b):
    """k 0..1: the ears come down. peek 0..1: the far one is lifted"""
    p={**BASE,**b};nd=p['nod'] or 0.;eN_,eF_=p['earN'],p['earF']
    q={**b,'hide':p['hide']+'e','earF':(pi,0.,.45),'over':'n','hN':(-20,-90,'fist',0.),'hF':(20,-90,'fist',0.)}
    if k<.3: q={**b,'over':'nF' if 'F' in p['over'] else 'n','hN':(-20,-90,'fist',0.),'hF':(20,-90,'fist',0.),'over':'n'}
    if k<=.05: return fluff(c,x,y,s,w,flip,seed,**b)
    at=fluff(c,x,y,s,w,flip,seed,**q)
    c.save();c.translate(x,y-p['up']*s);c.scale(s*flip,s);W=bender(p['bend'],210.,0.,p['sx'],p['sy'],-p['taper'],p['lean']);P=Pen(c,w/s,W,seed);dy=-20*nd
    u=ez('io',max(0.,min(1.,(k-.25)/.75)));N0,F0=spine(-22,-198+6*nd,*eN_),spine(33,-196+6*nd,*eF_);D=[[(a,b_+dy*(i/8.)) for i,(a,b_) in enumerate(L)] for L in(DOWN[0],mixl(DOWN[1],LIFT,peek))];SN,SF=[mixl(a,m_,u*2) if u<.5 else mixl(m_,b_,u*2-1) for a,m_,b_ in((N0,MID[0],D[0]),(F0,MID[1],D[1]))]
    if k>=.3: lap(P,SF,peek<.6);lap(P,SN)
    P.warp=None;v=ez('io',min(1.,k/.45))
    for S,sh,h0,m,el in((SF,at(92,-58),p['hF'],1,.75 if k>.2 else p['eF']),(SN,at(-46,-86),p['hN'],-1,.9 if k>.2 else p['eN'])):
        t_=at(*S[-1]) if k>=.3 else at(*S[-2]);hx,hy=h0[0]+(t_[0]-h0[0])*v,h0[1]+(t_[1]-h0[1])*v;_F.arm(P,sh,(hx,hy+6*v),el,'fist' if v>.5 else h0[2],(-.5 if m<0 else .5)*v,m)
    c.restore();return at
if __name__=='__main__':
    F=[]
    for k,pk in((.25,0),(.5,0),(.75,0),(1,0),(1,.5),(1,1)):
        fr=Frame('#6B4C6A');hide(fr.c,930,985,2.7,7.5,k,pk,seed=1,btn=19,mouth='flat',sy=.86,sx=1.04,bend=.16,turn=.85,nod=-.35,look=(.0,.3) if pk==0 else (.95,.5),earN=(-.98,1.,1.),earF=(.75,1.,1.),hN=(-98,-36,'rest',.2),hF=(120,-40,'rest',-.1),hide='c',brow=(.02,.02),browa=(-.3,.3));F.append(fr.arr()[:,420:1500])
    import cv2;cv2.imwrite('/home/claude/render/hide.jpg',cv2.cvtColor(np.vstack([np.hstack([cv2.resize(np.ascontiguousarray(f),(600,600),interpolation=cv2.INTER_AREA) for f in F[i:i+3]]) for i in(0,3)]),cv2.COLOR_RGB2BGR))
