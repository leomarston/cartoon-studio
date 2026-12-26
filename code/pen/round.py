"""round.py: all of him from the front, from behind, and flat on his back seen from the ceiling. Between his feet is (0,0), up is minus (from the ceiling: (0,0) is his middle).
q: hd=dict for turn.front, S=[neck,middle,seat], la/ra=([shoulder,elbow,wrist],hand,angle), lf/rf=([hip,knee,ankle],angle,1|-1 which way the foot points), w=fat. python3 round.py -> /tmp/round.jpg"""
from turn import *
import turn as TN
from pose import spine
def torso(S,w=1.,flat=1.):
    A=spine(S,41) if not isinstance(S,list) or len(S)>=3 else S;P=np.array(A[0] if isinstance(A,tuple) else A)[:, :2];n=len(P);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;N=np.c_[-d[:,1],d[:,0]];K=[(0,50),(.18,78),(.45,112),(.72,122),(.92,92),(1.,40)];u=np.linspace(0,1,n);r=np.interp(u,[k[0] for k in K],[k[1] for k in K])*w;i=[0,6,13,20,27,33,37,40]
    a=[tuple(P[k]+N[k]*r[k]) for k in i];b=[tuple(P[k]-N[k]*r[k]) for k in i[::-1]];e=P[-1]+d[-1]*20;return [(*map(float,p),) for p in a]+[(float(e[0]),float(e[1]))]+[(*map(float,p),) for p in b],P,N,r,i
Z0=dict(S=[(0,-440),(0,-290),(0,-140)],w=1.,hd={},hs=1.,noff=(0.,14.),la=([(-66,-410),(-120,-320),(-118,-220)],'fist',96.),ra=([(66,-410),(120,-320),(118,-220)],'fist',84.),lf=([(-46,-140),(-50,-90),(-52,-46)],0.,-1),rf=([(46,-140),(50,-90),(52,-46)],0.,1),back=False,over=())
def him2(c,q,seed=7):
    q={**Z0,**q};I=Pen(c,4.1,seed);bd,P,N,r,i=torso(q['S'],q['w']);B=q['back']
    def arm(A,sg): cl=G if sg<0 else GS;K=[tuple(p[:2]) for p in A[0]];limb(I,K,(54,48,42,36),cl,(GS,1) if sg<0 else None,((.3,.9),(.3,.9)));hand(I,A[1],*K[-1],A[2],cl,-1 if sg<0 and A[1]!='tray' else 1,q.get('v'+('l' if sg<0 else 'r'),(0,0)))
    def leg(A,sg): cl=G if sg<0 else GS;K=[tuple(p[:2]) for p in A[0]];limb(I,K,(58,50,40),cl,(GS,1) if sg<0 else None);foot(I,*K[-1],A[1],cl,A[2])
    ov=q['over'];'la' in ov or arm(q['la'],-1);'ra' in ov or arm(q['ra'],1);leg(q['lf'],-1);leg(q['rf'],1);I.fill(bd,G)
    n=len(i);c_=lambda k:[tuple(P[j]+N[j]*r[j]*k) for j in i]
    def in_():
        if not B: I.fill([(*c_(.56)[0],0)]+c_(.60)[1:-1]+[tuple(P[-1])]+c_(-.60)[-2:0:-1]+[(*c_(-.56)[0],0)],GL)
        I.fill([(*c_(-1.4)[0],0)]+c_(-1.5)[1:]+[tuple(P[-1]+(P[-1]-P[-2])*12)]+[(*c_(-.76)[-1],0)]+c_(-.78)[-2::-1],GS)
    I.clip(bd,in_);I.line(bd);x,y=q['S'][0][:2];x+=q['noff'][0];y+=q['noff'][1];c.save();c.translate(x,y);c.scale(1.02*q['hs'],1.02*q['hs']);(TN.back if B else front)(c,q['hd'],0,0) if not B else backhead(c,q['hd']);c.restore();'la' in ov and arm(q['la'],-1);'ra' in ov and arm(q['ra'],1)
def backhead(c,q):
    q={**Q0,**q};I=Pen(c,4.1,3);M=lambda P:[(-a[0],)+tuple(a[1:]) for a in P];T=lambda P:place(P,0,0,math.radians(q['rot']),1.);e=T(M(ER));I.fill(e,G);I.line(e);e=T(M(EA if q['ear']=='arch' else EU));I.fill(e,G);I.line(e);o=T(M(FO));I.fill(o,G);I.clip(o,lambda:I.fill(T([(-200,-330,0),(-84,-300),(-92,-200),(-96,-90),(-40,30,0),(-200,60,0)]),GS));I.line(o,closed=True);q['cap'] and capf(I,T(M(CF)),T)
STERN=dict(S=[(0,-150),(0,10),(6,150)],w=1.02,noff=(0.,20.),hd=dict(lid=(.98,.98),mouth='yell',jaw=26.,ear='up'),la=([(-66,-130),(-180,-190),(-300,-236)],'splay',206.),ra=([(66,-130),(190,-170),(310,-200)],'splay',-30.),lf=([(-46,140),(-130,210),(-190,300)],70.,-1),rf=([(52,140),(150,200),(220,290)],64.,1))
if __name__=='__main__':
    L=[{},dict(back=True),STERN,dict(STERN,hd=dict(lid=(-1.2,-1.2),pop=1.15,pr=5.,mouth='smile',ear='arch'),ra=([(66,-120),(150,-20),(60,60)],'tray',-20.),over=('ra',))]
    Sf=skia.Surface(2600,900);c=Sf.getCanvas();c.clear(0xFFD6E2E6)
    for k,q in enumerate(L): c.save();c.translate(320+650*k,820 if k<2 else 470);c.scale(.9,.9);him2(c,q);c.restore()
    cv2.imwrite('/tmp/round.jpg',Sf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,88])
