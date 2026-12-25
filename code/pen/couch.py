"""couch.py: him from the front, sitting. The bench's edge under him is (0,0). A strong pose that holds, a head that turns, a mouth that works.
python3 couch.py -> /tmp/couch.jpg"""
from act import *
import turn
from turn import front,EA,EAI
EUP=[(-100,-262,0),(-114,-316),(-134,-364),(-158,-408),(-186,-446),(-206,-468),(-222,-482,0),(-214,-424),(-198,-356),(-178,-308),(-154,-268),(-126,-222,0)];EUPI=[(-112,-262,0),(-126,-312),(-144,-354),(-166,-394),(-186,-424),(-204,-446),(-198,-398),(-186,-352),(-170,-316),(-148,-276),(-128,-246,0)]
EDN=[(-100,-262,0),(-140,-290),(-186,-280),(-222,-240),(-240,-190),(-244,-140),(-232,-78,0),(-214,-130),(-196,-172),(-172,-200),(-148,-206),(-126,-196,0)];EDNI=[(-112,-254,0),(-146,-272),(-184,-262),(-214,-226),(-230,-184),(-234,-120),(-216,-168),(-198,-204),(-176,-224),(-150,-228),(-126,-222,0)]
EARS=dict(arch=(EA,EAI),up=(EUP,EUPI),low=(EDN,EDNI))
SK=dict(sitz=[(-58,-330,0),(-102,-240),(-136,-130),(-126,-40),(-70,4),(0,10),(70,4),(126,-40),(136,-130),(102,-240),(58,-330,0)],
 lass=[(-62,-286,0),(-116,-214),(-158,-116),(-150,-30),(-84,8),(0,14),(84,8),(150,-30),(158,-116),(116,-214),(62,-286,0)],
 hoch=[(-54,-372,0),(-90,-272),(-118,-146),(-112,-44),(-64,4),(0,8),(64,4),(112,-44),(118,-146),(90,-272),(54,-372,0)])
FFT=[(-36,16),(-40,-10),(-24,-34),(4,-38),(30,-28),(40,-4),(32,22),(0,32),(-26,28)]
AL=dict( # arms: his, seen from us. l = on our left
 schoss=(((-68,-286),(-134,-170),(-46,-64),'fist',20.),((68,-286),(134,-170),(50,-70),'fist',160.)),
 ver=(((-68,-290),(-150,-186),(20,-196),'fist',4.),((68,-290),(150,-178),(-34,-168),'splay',184.)),
 kinn=(((-68,-286),(-134,-170),(10,-90),'fist',4.),((68,-286),(206,-176),(112,-262),'fist',-140.)),
 hueft=(((-68,-290),(-200,-206),(-120,-104),'fist',40.),((68,-290),(200,-206),(120,-104),'fist',140.)),
 achsel=(((-68,-290),(-170,-220),(-230,-330),'tray',-150.),((68,-290),(170,-220),(230,-330),'tray',-30.)),
 druck=(((-68,-286),(-134,-170),(-46,-64),'fist',20.),((68,-290),(210,-230),(262,-92),'point',84.)),
 zeig=(((-68,-290),(-150,-186),(-60,-120),'fist',20.),((68,-294),(190,-300),(300,-310),'point',-4.)))
C0=dict(sk='sitz',neck=(0,-318),rot=0.,face=0.,nod=0.,sq=(1.,1.),lean=0.,arms='schoss',foot=(0.,0.),q={})
QF=dict(lid=(.15,.15),px=0.,py=4.,pr=6.6,pop=1.,brow=(0.,0.),ba=(0.,0.),mouth='flat',ear='arch',jaw=0.,cap=True)
def fnorm(p,ref=None):
    p={**C0,**p};q={**QF,**p['q']};q['lid']=tuple(max(-1.3,x) for x in q['lid']);q['earP']=EARS[q['ear']];q['ear']='arch';a=AL[p['arms']] if isinstance(p['arms'],str) else p['arms'];return dict(sk=SK[p['sk']],neck=tuple(map(float,p['neck'])),rot=float(p['rot']),face=float(p['face']),nod=float(p['nod']),sq=p['sq'],lean=float(p['lean']),foot=p['foot'],q=q,la=pol(a[0],ref and ref['la']),ra=pol(a[1],ref and ref['ra']))
class Couch:
    def __init__(s,K,seed=7,alive=1.):
        s.K=[];r=None
        for k in K: p=fnorm(k[1],r);r=p;s.K.append((k[0],p)+tuple(k[2:]))
        s.T=Track(s.K);s.seed=seed;s.al=alive;s.S={}
    def run(s,f0,f1):
        w=v=w2=v2=0.;last=None;wr=None
        for t in range(f0-8,f1):
            B=s.T.at(t);E=s.T.at(t+2);H=s.T.at(t-1.5);A1=s.T.at(t-1);A2=s.T.at(t-2.6);A3=s.T.at(t-4.2);p=dict(B);q=dict(H['q'])
            for k in('px','py','pr'): q[k]=E['q'][k]
            for k in('lid','brow','ba','pop'): q[k]=B['q'][k]
            q['mouth']=B['q']['mouth'];p['rot'],p['face'],p['nod'],p['sq']=H['rot'],H['face'],H['nod'],H['sq'];b=sin(2*pi*t/46.)*s.al
            for k in('la','ra'): p[k]=dict(s=(B[k]['s'][0],B[k]['s'][1]-2.4*b),l1=B[k]['l1'],a1=A1[k]['a1']+b,l2=A2[k]['l2'],a2=A2[k]['a2']+1.4*sin(2*pi*(t-4)/46.)*s.al,h=A3[k]['h'],k=A2[k]['k'])
            p['neck']=(p['neck'][0]+p['lean'],p['neck'][1]-3.*b);p['rot']+=.8*sin(2*pi*(t-6)/61.)*s.al;p['sk']=[(a[0]*(1+.010*b)+p['lean']*max(0.,-a[1]/330),a[1]-(2.6*b if a[1]<-200 else 0))+tuple(a[2:]) for a in p['sk']]
            for k in('la','ra'): p[k]['s']=(p[k]['s'][0]+p['lean']*.85,p[k]['s'][1])
            c={k:car(p[k]) for k in('la','ra')};th=math.radians(p['rot']);tip=(p['neck'][0]+300*sin(th)+60*p['face'],p['neck'][1]-300*cos(th));vx,vy=(tip[0]-last[0],tip[1]-last[1]) if last else (0,0);last=tip
            tg=max(-1.,min(1.,-.020*vx+.016*vy));v+=.30*(tg-w)-.30*v;w+=v;tg2=max(-.7,min(.7,-.014*vx));v2+=.42*(tg2-w2)-.42*v2;w2+=v2;q['sw'],q['sw2']=w,w2
            p['va']={k:((c[k][2][0]-wr[k][0],c[k][2][1]-wr[k][1]) if wr else (0,0)) for k in c};wr={k:c[k][2] for k in c};p.update(c);p['q']=q
            if t>=f0: s.S[t]=p
        return s
    def draw(s,c,t,x=0.,y=0.,sc=1.,**k): c.save();c.translate(x,y);c.scale(sc,sc);couch(c,{**s.S[t],**k},s.seed);c.restore()
def couch(c,p,seed=7):
    I=Pen(c,4.1,seed);b=p['sk'];q={**p['q'],'seed':seed}
    for sg,f in zip((-1,1),p['foot']):
        F=[(sg*62,-14),(sg*(84),24),(sg*78+f*.6,98-abs(f)*.3)];limb(I,F,(56,46,38),G if sg<0 else GS);z=place(FFT,F[2][0],F[2][1]+14,math.radians(-f*.8));I.fill(z,G if sg<0 else GS);I.clip(z,lambda:I.fill(place([(-60,14),(0,20),(60,12),(60,60,0),(-60,60,0)],F[2][0],F[2][1]+14,0.),GL));I.line(z,closed=True)
    I.fill(b,G);mx=np.mean([a[0] for a in b]);I.clip(b,lambda:(I.fill([(mx+(a[0]-mx)*.60,a[1]*.90+(6 if a[1]>-60 else -30)) for a in b],GL),I.fill([(mx+90,-420,0),(mx+108,-220),(mx+92,-60),(mx+40,30,0),(mx+240,30,0),(mx+240,-420,0)],GS)));I.line(b)
    def arm_(k,c_):
        A=p[k];limb(I,A[:3],(50,44,38,34),c_,(GS,-1) if c_==G else None,((.2,.9),(.2,.9)));hand(I,A[3],*A[2],A[4],c_,1 if k=='ra' or A[3]!='tray' else -1,p.get('va',{}).get(k,(0,0)))
    nx,ny=p['neck'];f=p['face'];up=lambda k:p[k][2][1]<-250
    low=[k for k in('la','ra') if not up(k)];[arm_(k,G) for k in low]
    if abs(f)<.5: front(c,{**q,'tw':2*f,'sx':(1-.10*abs(2*f))*p['sq'][0],'rot':p['rot'],'nod':p['nod'],'s':p['sq'][1]},nx,ny)
    else:
        u=(abs(f)-.5)*2;sx=.86+.14*min(1.,u)
        def hd(c):
            h={**F0,'pr':q['pr'],'pop':q['pop'],'jaw':q['jaw'],'cap':q['cap'],'lid':q['lid'],'brow':(q['brow'][0]+q['ba'][0]*8,q['brow'][1]+q['ba'][1]*8),'px':max(-30,min(30,abs(q['px'])*1. if q['px']*f>0 else -abs(q['px']))),'py':q['py'],'sw':q['sw'],'sw2':q['sw2']};mk=q['mouth'];h['mouth']=dict(smile='smug',smirk='smug',hum0='flat',hum1='flat',chew0='chew0',chew1='chew1',frown='flat',ah='ajar',ooh='ajar',o='ajar').get(mk,mk);h['ear']='arch';h['earP']=None
            if q['earP'][0][5][1]<-420: h['ear']='up'
            elif q['earP'][0][5][1]>-240: h['ear']='low'
            head(c,Pen(c,4.1,seed),h,TT(nx*(1 if f>0 else -1),ny,p['rot']*(1 if f>0 else -1)+p['nod']*.4,sx*p['sq'][0],p['sq'][1]))
        c.save();c.scale(1 if f>0 else -1,1);hd(c);c.restore()
    [arm_(k,G) for k in('la','ra') if up(k)]
if __name__=='__main__':
    P=[dict(sk='lass',neck=(0,-276),q=dict(mouth='hum0',lid=(.3,.3))),dict(arms='ver',q=dict(mouth='frown',lid=(.12,.12),ba=(.8,.8),brow=(8,8))),dict(arms='kinn',rot=6,neck=(8,-310),q=dict(mouth='flat',lid=(.25,.25),px=20)),dict(arms='hueft',sk='hoch',neck=(0,-360),q=dict(mouth='grit',lid=(-.1,-.1),ba=(1.,1.),brow=(6,6))),dict(arms='achsel',nod=10,q=dict(mouth='smirk',lid=(.2,.2),brow=(-14,-14))),
       dict(arms='druck',face=.24,q=dict(mouth='flat',px=16,lid=(.1,.1))),dict(arms='druck',face=.46,q=dict(mouth='smirk',px=20,lid=(.2,.2))),dict(arms='ver',face=.7,q=dict(mouth='flat',px=20)),dict(arms='ver',face=1.,q=dict(mouth='flat',px=22,lid=(.0,.0))),dict(arms='zeig',sk='hoch',neck=(0,-360),face=1.,q=dict(mouth='yell',jaw=24,px=24,lid=(-1.2,-1.2),ear='up')),
       dict(q=dict(mouth='ah',lid=(-1.2,-1.2),brow=(-20,-20),ear='up',pop=1.06)),dict(q=dict(mouth='ooh',lid=(-.6,-.6),brow=(-16,-16),ear='low')),dict(face=-.3,q=dict(mouth='chew0',px=-20)),dict(face=-1,arms='schoss',q=dict(mouth='flat',px=-22)),dict(nod=30,q=dict(mouth='hum1',lid=(.5,.5)))]
    S=skia.Surface(2600,2700);c=S.getCanvas();c.clear(0xFFD6E2E6)
    for i,p in enumerate(P): k=Couch([(0,p)]).run(0,1);k.draw(c,0,520*(i%5)+240,900*(i//5)+760)
    cv2.imwrite('/tmp/couch.jpg',cv2.resize(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],None,fx=.6,fy=.6,interpolation=3),[1,88])
