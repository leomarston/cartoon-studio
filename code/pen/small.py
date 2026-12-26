"""small.py: the small one, with a body that bends. The floor under it is (0,0). python3 small.py -> /tmp/small.jpg"""
from slip import *
D_,DS_,DT_='#85746A','#6A5B55','#4E423F'
BR0=[((x[0]-1130),(x[1]-858))+tuple(x[2:]) for x in BD]
S0=dict(h=1.,wb=1.,wm=1.,wt=1.,bend=0.,sp=1.,up=0.,btn=(-32,-4,0.),l=1.,r=1.,sl=0.,ear=0.,la=((-70,-52),(-56,-28),(-16,-40),0.),ra=((74,-150),(118,-184),(170,-160),70.),legs=(((-38,-14),(-10,16),(-16,62)),((40,-14),(88,16),(84,58))),ft=(0.,0.),bis=None,thumb=1,rim=11.,sw=0.,vb=(0,0))
WET=('#5E554F','#494240','#383233')
def hx(a,b,u): return a if u<=0 else '#%02X%02X%02X'%tuple(int(x+(y-x)*u) for x,y in zip(rgb(a),rgb(b)))
def back(a,b,d): l=math.hypot(b[0]-a[0],b[1]-a[1])+1e-6;return (b[0]-(b[0]-a[0])/l*d,b[1]-(b[1]-a[1])/l*d)
def small(c,q):
    q={**S0,**q};D_,DS_,DT_=[hx(a,b,float(q.get('wet') or 0)) for a,b in zip(('#85746A','#6A5B55','#4E423F'),WET)];I=Pen(c,3.9,q.get('seed') or sd({k:v for k,v in q.items()}));h=q['h']
    def M(p,k=1.):
        x,y=p[:2];t=max(-.15,min(1.25,-y/200));w=np.interp(t,[0,.5,1],[q['wb'],q['wm'],q['wt']]);return (x*w*k+q['bend']*t*t,y*h-q['up'])+tuple(p[2:])
    ORD=(2,1,5,0,9,11,13,12,10,8,7,6,4,3,14)
    def spike(p,j):
        if len(p)>2:
            sp=q['sp']
            if q.get('pk') is not None: v=max(0.,min(1.4,(q['pk']*18-ORD[j%15])*1.4));sp=.2+1.2*v if v<1 else 2.4-v     # one after the other they come back
            if q.get('one') and int(q['one'][0])==j: sp+=q['one'][1]
            a,b=p[0],p[1]+100;r=math.hypot(a,b);k=1+(sp-1)*(.30 if r>95 else 0);return (a*k,b*k-100,0)
        return p
    P=[M(spike(p,sum(len(z)>2 for z in BR0[:i]))) for i,p in enumerate(BR0)];P=smear(P,*M((0,-100))[:2],q['vb'],90.,.9)
    AR=not q['bis'] and not q.get('old')
    fl=1-min(1.,.2+.8*max(0.,min(1.,q['pk']*18/15.)) if q.get('pk') is not None else q['sp'])
    for (a,b,e),f in zip([((a[0]*(1-.3*fl),a[1]-30-22*fl),b,e) for a,b,e in q['legs']],q['ft']): F=place([(-12,-4),(8,-8),(34,4),(38,14),(4,18),(-14,12)],*e,math.radians(f));I.fill(F,D_);I.line(F,3.8,closed=True);limb(I,[(M(a)[0],M(a)[1]),b,back(b,e,5.)],(17,15,13),D_)
    u=q['ear'];E0=[(-14,-140,0),(-10,-190),(-4,-238),(30,-274),(76,-278),(96,-258,0),(66,-256),(38,-234),(30,-184),(28,-140,0)];E1=[(-14,-140,0),(-12,-190),(-18,-248),(-12,-298),(6,-338),(20,-358,0),(28,-308),(30,-248),(30,-184),(28,-140,0)];E2=[(-14,-140,0),(-8,-182),(10,-218),(54,-228),(102,-198),(116,-142,0),(90,-174),(60,-190),(32,-168),(28,-140,0)];e=lp(E0,E1,u) if u>=0 else lp(E0,E2,-u);tx,ty=M((0,-190));e=swing(e,(8,-190),q['sw'],150.) if q['sw'] else e;e=[(a[0]+tx,a[1]+190+ty+24*fl)+tuple(a[2:]) for a in e];I.fill(e,D_);I.line(e)
    BC=M((0,-100));gx,gy,tl=q['btn'];BX,BY=M((gx,-106+gy))[:2]
    def lay_(A):
        w=A[2]
        if not AR: return 2
        if q.get('nobtn') is None and math.hypot((w[0]-BX)/44.,(w[1]-BY)/50.)<1.12: return 2          # it's at her face
        return 1 if math.hypot((w[0]-BC[0])/(q['wm']*(96-18*fl)),(w[1]-BC[1])/(q['h']*(98-18*fl)))<1. else 0
    def arm(A,lv=2):
        s,el,w,a=A;sg=-1 if A is q['la'] else 1;s=((sg if w[0]*sg>0 else -sg)*(52-8*fl),s[1]) if lv==0 else (sg*(88-16*fl),s[1]) if AR else s;s=M(s)[:2];Z=DS_ if lv==0 and (gx>8)==(sg>0) and abs(gx)>8 else D_
        m=[(-10,-9),(2,-15),(8,-28),(17,-27),(18,-14),(30,-8),(32,3),(20,12),(2,12),(-10,7)] if q['thumb'] else [(-10,-10),(4,-18),(24,-14),(30,-2),(18,10),(2,12),(-10,6)]
        if q.get('fing') and A is q['ra']: m=[(-10,-9),(2,-15),(16,-14),(24,-9),(50,-8),(56,-1),(49,5),(26,5),(24,12),(6,14),(-10,7)]
        m=place(m,*w,math.radians(a));I.fill(m,Z);I.line(m,3.8,closed=True);limb(I,[s,el,back(el,w,3.)],(17,16,14),Z)
    LV={k:(0 if q.get('behind') and k=='ra' else lay_(q[k])) for k in('ra','la')};[arm(q[k],0) for k in LV if LV[k]==0]
    if q.get('wet'):                                             # what hangs down hangs on something
        for x,y,l in((-46,-16,30),(4,-4,40),(50,-18,26)):
            a,b=M((x,y))[:2];z=[(a-9,b-34,0),(a-7,b+l*.4),(a,b+l,0),(a+7,b+l*.4),(a+9,b-34,0)];I.fill(z,D_);I.line(z)
    I.fill(P,D_);I.clip(P,lambda:I.fill([M(a) for a in[(120,-230,0),(66,-150),(60,-90),(22,-36),(-70,-24),(-96,30,0),(150,30,0)]],DS_));I.line(P,closed=True);I.ticks([(*M(a)[:2],g) for a,g in(((50,-128),.5),((62,-94),.9),((20,-50),1.),((-26,-36),1.4),((10,-166),.2))],13,3.,DT_)
    if q['bis']:
        x,y,r,kind=q['bis']
        if kind=='whole': c.save();c.translate(x,y);whole(c,Pen(c,3.9,2),0,0,r);c.restore()
        else:
            p,R=bisc(I,x,y,206,148,r);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col('#DDAE6C')));c.save();c.clipPath(p,doAntiAlias=True);I.fill([(*R(-120,34),0),R(0,44),(*R(130,30),0),(*R(130,120),0),(*R(-120,120),0)],'#C48F50');c.restore();Q=opath(p);I.line(np.vstack([Q,Q[:1]]),4.,(1,1),raw=True);[c.drawOval(skia.Rect.MakeXYWH(R(a,b)[0]-4,R(a,b)[1]-3.2,8.,6.6),skia.Paint(AntiAlias=True,Color=col('#8E5F2F'))) for a,b in((-30,36),(8,36),(46,36),(80,36),(-6,6),(30,4),(66,4),(46,-28),(80,-28),(60,-52))]
    if q.get('wet'):
        for z in([(-52,-142),(-36,-158),(-14,-165)],[(46,-140),(56,-124)]): I.line([M(p) for p in z],4.6,(.2,.2),'#B9B2AB')
    [arm(q[k],1) for k in LV if LV[k]==1]
    if q.get('nobtn'): [arm(q[k],2) for k in LV if LV[k]==2];return
    gx,gy,tl=q['btn'];bx,by=M((gx,-106+gy))[:2];rr=math.radians(tl);O=lambda a,b,dx=0,dy=0:place([(dx+a*cos(t),dy+b*sin(t)) for t in np.linspace(0,2*pi,18,endpoint=False)],bx,by,rr);E=O(44,50);k=O(44,50,q['rim'],2);I.fill(k,'#9A6A2B');I.line(k,3.8,closed=True);I.fill(E,'#D8A446');I.clip(E,lambda:I.fill(place([(52,-52),(30,8),(-8,42),(-48,44),(2,68,0),(72,38,0)],bx,by,rr),'#BB8334'));I.line(E,4.,closed=True);I.line(place([(31*cos(t),36*sin(t)) for t in np.linspace(.6,5.4,16)],bx,by,rr),2.6,(.3,.3),'#9A6A2B')
    for x,o,sg in((-17,q['l'],-1),(15,q['r'],1)):
        z=lambda L:place(L,bx,by,rr)
        if o<.12: I.line(z([(x-9,-4),(x,-9),(x+10,-4)]),6.,(.5,.5));continue
        hh=[(x-8,-4),(x-2,-4-17*o),(x+7,-6),(x+6,4+10*o),(x,6+12*o),(x-7,2+6*o)];I.fill(z(hh),INK)
        if q['sl']: v=q['sl'];I.line(z([(x-13,-15+7*v*(1 if sg<0 else -1)*-1),(x+13,-15+7*v*(1 if sg<0 else -1))]),6.5,(.6,.6))   # a brow it doesn't have
    [arm(q[k],2) for k in LV if LV[k]==2]
MP=dict(
 sitzt=dict(),
 kaut=dict(h=.92,wb=1.10,wm=1.08,wt=.92,bend=-6,r=0.,bis=(96,-102,-.30,'bitten'),la=((-70,-52),(-60,-26),(16,-38),0.)),
 schreck=dict(h=1.24,wb=.80,wm=.86,wt=.80,sp=2.4,bend=0,up=10,ear=1.,l=1.4,r=1.4,la=((-70,-90),(-128,-110),(-150,-170),-110.),ra=((74,-130),(128,-120),(150,-176),-60.)),
 wut=dict(h=.96,wb=.92,wm=1.10,wt=1.12,bend=-46,sp=1.9,ear=.5,l=.62,r=.62,sl=1.4,btn=(-44,2,-10.),la=((-74,-80),(-118,-50),(-150,-84),180.),ra=((74,-120),(120,-90),(92,-50),110.),legs=(((-38,-14),(-52,20),(-62,62)),((40,-14),(74,14),(86,60)))),
 schleicht=dict(h=.70,wb=1.22,wm=1.24,wt=1.02,bend=-40,ear=-.7,l=.8,r=.8,btn=(-50,6,-6.),la=((-80,-50),(-130,-30),(-164,8),160.),ra=((70,-70),(110,-50),(80,-8),140.),legs=(((-50,-14),(-86,16),(-78,62)),((40,-14),(60,20),(96,54))),ft=(0.,30.)),
 sprung=dict(h=1.02,wb=.70,wm=.86,wt=1.02,bend=-120,sp=1.5,up=64,ear=.2,l=1.2,r=1.2,btn=(-52,-20,-24.),la=((-90,-130),(-190,-190),(-250,-230),200.),ra=((40,-160),(-120,-250),(-220,-290),200.),legs=(((-30,-14),(40,-40),(96,-20)),((30,-14),(90,-60),(150,-54))),ft=(60.,66.)),
 stolz=dict(h=1.12,wb=1.05,wm=1.12,wt=.84,bend=22,ear=.1,l=0.,r=0.,btn=(-30,-16,8.),la=((-74,-70),(-122,-60),(-84,-30),20.),ra=((74,-120),(120,-110),(96,-60),130.)),
 schmollt=dict(h=.86,wb=1.24,wm=1.02,wt=.80,bend=30,ear=-1.,l=.7,r=.7,sl=-1.3,btn=(-20,14,8.),la=((-70,-60),(-50,-34),(-4,-44),10.),ra=((70,-90),(60,-44),(14,-32),170.)))
if __name__=='__main__':
    L=list(MP.items());cw,ch=520,480;S=skia.Surface(cw*4,ch*2);c=S.getCanvas();c.clear(0)
    for i,(n,p) in enumerate(L): c.save();c.translate(cw*(i%4)+cw*.52,ch*(i//4)+ch*.80);small(c,p);c.restore()
    a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType);al=a[...,3:].astype(np.float32)/255;x=a[...,:3]*al+np.array([214,226,230])*(1-al);y=255*(1-al)*np.ones(3);cv2.imwrite('/tmp/small.jpg',np.vstack([x,y])[:,:].astype(np.uint8),[1,90])
