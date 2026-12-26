"""hill_talk.py: the hill that is a cat, once with voices. The film has none; this is the other version he asked for.
python3 hill_talk.py 0 40 .. -> /tmp/ht.jpg; render a b. Lips: voice/lines.json (the time of every sound)."""
from hill import *
import hill as HI,json,soundfile as sf
VO='/home/claude/show/voice/';J=json.load(open(VO+'lines.json'));L_=lambda k:J[k]['d']*24.
# ------------------------------------------------------------------ when: film picture n, and which picture of the silent scene that is
A={};A['one']=8;n150=max(122,A['one']+L_('one')+6);A['hill']=n150+9;n180=A['hill']+L_('hill')+3;n187=n180+7;A['not']=n187+7;n216=max(n187+40,A['not']+L_('not')+4)
A['okay']=n216+3;n303=A['okay']+L_('okay')-7;n318=n303+14;n327=n318+12;A['who']=n327+12;n424=A['who']+L_('who')-6;A['dream']=n424+10;n441=A['dream']+L_('dream')*.55;A['kitty']=A['dream']+L_('dream')+5;n470=A['kitty']+L_('kitty')-10;n476=n470+16;A['shake']=n476+3;n500=A['shake']+L_('shake')-2
A['nono']=n500-1;n522=n500+24;n536=n522+13;n550=n536+13;A['teddy']=n536+7;A['great']=A['teddy']+L_('teddy')-9;n566=A['great']+L_('great')+6;n612=n566+42;A['legs']=n612+3;nEYE=A['legs']+L_('legs')+5;A['shh']=nEYE+9;nEND=int(A['shh']+L_('shh')+30)
MP_=[(0,28),(n150,150),(n180,180),(n187,187),(n216,216),(n216+.01,222),(n303,303),(n318,318),(n327,327),(n327+.01,404),(n424,424),(n441,441),(n470,470),(n476,476),(n500,500),(n522,522),(n536,536),(n550,550),(n566,566),(n612,612),(nEND,618)]
_X=np.array([m[0] for m in MP_]);_Y=np.array([m[1] for m in MP_],float);tn=lambda n:float(np.interp(n,_X,_Y))
def nt(t):
    """the other way round, for the keys"""
    for (a,ta),(b,tb) in zip(MP_,MP_[1:]):
        if ta<=t<=tb and b-a>.5: return a+(b-a)*(t-ta)/(tb-ta)
# ------------------------------------------------------------------ lips
VIS={}
for ks,v in(('ɑ',(.95,0,0,0)),('æ',(.78,.7,.2,0)),('ʌ',(.55,.1,.1,0)),('ə',(.38,0,.1,0)),('ᵊ',(.25,0,.2,.5)),('ɛ',(.55,.4,.2,0)),('ɪ',(.34,.5,.35,0)),('i',(.30,1.,.85,0)),('u',(.28,-1.,0,0)),('ʊ',(.34,-.8,0,0)),('ɔ',(.72,-.8,0,0)),('ɜ',(.32,-.55,.1,0)),('ɹ',(.24,-.6,0,0)),('w',(.20,-1.,0,0)),('mbp',(0,0,0,0)),('fv',(.13,.2,.85,0)),('θð',(.26,.2,.2,1.)),('sz',(.17,.6,1.,0)),('ʃʒʧʤ',(.26,-.7,.6,0)),('td',(.20,.3,.6,.4)),('n',(.18,.2,.3,.8)),('lɾ',(.32,.2,.2,1.)),('kɡŋ',(.30,.2,.1,0)),('h',(.42,.1,.1,0)),('j',(.26,.8,.7,0))):
    for ch in ks: VIS[ch]=v
DI=dict(A=((.62,.5,.2,0),(.30,.9,.7,0)),I=((.95,.1,0,0),(.34,.8,.5,0)),O=((.66,-.85,0,0),(.26,-1.,0,0)),W=((.95,.1,0,0),(.28,-1.,0,0)),Y=((.7,-.8,0,0),(.32,.8,.5,0)))
def lips(k):
    """a mouth for every picture of a line, two pictures at least for each"""
    N=int(L_(k))+3;P=[];w,sr=sf.read(VO+'lines/'+k+'.wav');T=[t for t in J[k]['T']]
    for p,a,b in T:
        if p in DI: m=(a+b)/2;P+=[(a,m,DI[p][0]),(m,b,DI[p][1])]
        elif p in VIS: P.append((a,b,VIS[p]))
        elif p in 'ˈˌː' and P: P[-1]=(P[-1][0],b,P[-1][2]) if 0 else P[-1]
        elif p in '.,!?… ' and b-a>.09: P.append((a+.03,b,(0,0,0,0)))
    o=[]
    for i in range(N):
        t=(i+1.0)/24.;c=[q for q in P if q[0]<=t<q[1]]
        if not c: c=[max((q for q in P if q[1]<=t),key=lambda q:q[1],default=(0,0,(0,0,0,0)))];c=[(0,0,(0,0,0,0))] if t-c[0][1]>.10 else c
        a,b=int(max(0,(t-.05)*sr)),int((t+.03)*sr);e=np.sqrt((w[a:b]**2).mean()) if b<len(w) else 0.;o.append((c[0][2],min(1.,e/.13)))
    for i in range(1,N-1):                                        # a closed mouth must be seen closed, an open one not flicker
        if o[i][0]!=o[i-1][0] and o[i][0]!=o[i+1][0] and o[i][0][0]>.05: o[i]=((tuple(np.mean([o[i][0],o[i+1][0]],0))),o[i][1])
    return o
LI={k:lips(k) for k in J};WHO={k:('cat' if k in('who','teddy','shh') else 'he') for k in J}
def talk(who,n):
    for k,a in A.items():
        if WHO[k]==who and a<=n<a+len(LI[k])-1: i=n-a;v,e=LI[k][int(i)];return tuple(map(float,v)),e,k
    return None
def stress(k,n):
    i=n-A[k];return float(np.mean([LI[k][max(0,min(len(LI[k])-1,int(i)-q))][1] for q in range(4)]))
# ------------------------------------------------------------------ he
MUT=lambda t:march(t/21.)
STILL=dict(HALT,h=dict(HALT['h'],px=22.,py=4.))
LOOKU=P_(S=[(20,-478),(-24,-322),(0,-146)],hd=(-6,1.,1.),h=dict(lid=(-.15,-.2),px=8.,py=-6.,mouth='flat',brow=(-10.,-4.),ear='arch'),la=([(-6,-438),(-96,-380),(-130,-300)],'splay',130),ra=([(10,-430),(80,-350),(150,-400)],'tray',-10),lf=([(24,-146),(40,-96),(44,-48)],0),rf=([(-20,-146),(-30,-96),(-36,-48)],0))
SMALL=P_(S=[(-6,-440),(-30,-306),(0,-130)],w=.94,hd=(-8,1.,1.),h=dict(W_O,px=20.,py=6.,pr=4.8,mouth='flat',ear='low'),la=([(-20,-400),(-60,-300),(10,-330)],'fist',-40),ra=([(6,-394),(60,-300),(40,-350)],'fist',-60),lf=([(20,-130),(26,-90),(22,-48)],0),rf=([(-24,-130),(-32,-90),(-34,-48)],0))
SITZL=dict(SITZH,h={**SITZH['h'],'px':0.,'py':28.})
LOOKT=dict(LOOKD,h={**LOOKD['h'],'lid':(-.7,-.7),'mouth':'flat'})
def STR(n): a=26*sin(n*.27);return P_(S=[(104,-326),(-4,-296),(-60,-130)],hd=(34,1.,1.),h=dict(lid=(-.35,-.35),px=22.,py=26.,mouth='smug',brow=(-14.,-12.),ear='low'),la=([(84,-306),(20,-240),(-10,-150)],'grab',80),ra=([(104,-286),(190+.4*a,-240),(216+a,-120-.12*abs(a))],'splay',64+.5*a),lf=([(-30,-140),(50,-130),(30,-48)],0),rf=([(-70,-130),(0,-90),(-60,-48)],0))
def low(p,a=130,b=120):
    """the hands away from the mouth: he's talking"""
    p=dict(p)
    for k,d in(('la',a),('ra',b)): A_=p[k];p[k]=(A_[0],(A_[1][0]+(14 if k=='ra' else -14),A_[1][1]+d*.35),(A_[2][0]+(30 if k=='ra' else -24),A_[2][1]+d))+tuple(A_[3:])
    return p
RUT2=low(RUTSCH,120,150)
RUT2['ra']=(RUT2['ra'][0],RUT2['ra'][1],(RUT2['ra'][2][0]+60,RUT2['ra'][2][1]))+tuple(RUT2['ra'][3:])
ZIT=lambda n:dict(SCHNURR,rot=SCHNURR['rot']+6*sin(n*2.7),neck=(SCHNURR['neck'][0]+9*sin(n*3.1),SCHNURR['neck'][1]+8*sin(n*2.3)))
SEITW=dict(HUG,h={**HUG['h'],'lid':(-1.2,-1.2),'px':-14.,'py':0.,'brow':(-22.,-20.),'ear':'up'})
RES=dict(HUG,rot=6.,h={**HUG['h'],'lid':(.45,.40),'px':10.,'py':14.,'brow':(4.,4.),'ear':'low'})
FA=Fluff([(-9,lambda n:MUT(tn(max(0,n))+min(0,n))),(n150,STILL,8,'pop'),(n150+20,LOOKU,12,'pop'),(n180-20,DOWN,12,'soft'),(n180+2,OHH,8,'snap'),(A['not']-6,SMALL,14,'soft'),(n216,lambda n:low(tipto(tn(n))),4,'soft'),(n303,RUTSCH,7,'snap'),(n318,SITZH,8,'pop'),(n327+8,SITZL,8,'pop'),(n424,LOOKT,14,'soft'),(n441,STR,12,'soft'),(n476,ZIT,8,'soft'),(n500+3,RUT2,7,'snap')],x=lambda n:HI.fpos(min(tn(n),499))[0]/SF,y=lambda n:HI.fpos(min(tn(n),499))[1]/SF)
FB=Fluff([(n500,RUT2),(n522,LAND_,3,'fall'),(n522+6,dict(LAND_,h={**LAND_['h'],'lid':(-.6,-.6),'px':-20.,'py':-20.}),9,'pop'),(n536+8,HUG0,8,'snap'),(A['great']-9,dict(HUG,rot=-7.),9,'pop'),(A['legs']-4,dict(HUG,rot=-5.,h={**HUG['h'],'lid':(.12,.06),'px':-2.,'py':2.}),10,'soft'),(nEYE+5,SEITW,7,'pop'),(A['shh']+L_('shh')-8,RES,14,'soft')],x=lambda n:fxb(min(667,tn(n)))/SF,y=lambda n:fyb(min(667,tn(n)))/SF)
def ready_t(): FA.run(0,int(n500)+4);FB.run(int(n500)-1,nEND+2)
def say_he(p,n):
    q=talk('he',n)
    if not q: return p
    v,e,k=q;s_=stress(k,n);w=k=='okay';p=dict(p);h=dict(p['h']);big=.62 if w or k in('kitty','dream','not') else 1.;v=(v[0]*(big*(.72+.38*s_)) if v[0]>.05 else 0.,)+v[1:];h.update(mouth='talk',vis=v,jaw=v[0]*42)
    if k not in('shake','nono'): h['brow']=(h['brow'][0]-7*s_,h['brow'][1]-6*s_);p['rot']=p['rot']-3.2*s_+1.4;p['neck']=(p['neck'][0]+2*s_,p['neck'][1]-5*s_+2)
    p['h']=h;return p
def camt(n):
    t=tn(n)
    if n<n216: 
        if t<187: return camh(t)
        k,x,y=camh(t);u=sm(A['not']-4,A['not']+20,n);return (k+.55*u,x-40*u,y-40*u)       # and slowly nearer to a very small somebody
    if t<304 and n<n303+1: k,x,y=camh(t);return (k+.10*sm(n216,n303,n),x,y)
    if n<n424: u=sm(n303,n318+4,n);v=sm(n327+4,n327+18,n);return (1.95-.10*u+.25*v,2260-20*u+14*v,540+40*v)
    if n<n470: return (2.10+.30*sm(n424,n441,n),2274+8*sm(n424,n441,n),580-6*sm(n424,n441,n))
    if n<n500: return (2.40,2282,574)
    if n<n522: return (2.1,2300+90*sm(n500,n522,n),590+140*sm(n500,n522,n))
    k,x,y=2.05+.30*sm(n522+2,n550+8,n),2390,730
    if n>=n612-1: k,x,y=2.62+.05*sm(n612,nEYE,n),2392,716
    if n>=nEYE: u=sm(nEYE,nEYE+12,n);k,x,y=2.67-.42*u+.0006*(n-nEYE),2392-40*u,716+6*u
    return k,x,y
def lin2(a,b,n): return min(1.,max(0.,(n-a)/(b-a)))
def s_t(n):
    BN[0]=n;t=tn(n);cam=camt(n);sk=(0,0);pur=0.
    if n470<=n<n500+6: pur=sm(n470,n476,n)*(1-sm(n500,n500+6,n));sk=(2.6*pur*(1 if n%2 else -1),1.8*pur*(1 if (n//2)%2 else -1))
    j=int(n-n522)
    if 0<=j<3: sk=(0,(10,-6,3)[j])
    e=.95;pw=.2;py=px=0.;ear=0.
    if n327<=n<n470: a=n327+5;o=EASE['pop'](lin2(a,a+8,n));cl=sm(A['kitty']-4,A['kitty']+26,n);e=.95-(.60*o-.10*sm(a+14,a+34,n)*o)*(1-cl);pw=.12+.75*sm(n441,n441+18,n);py=-30*(1-cl)*sm(a+18,a+30,n);px=14*sin((n-a)*.09)*(1-sm(a+18,a+34,n));ear=.5*o*(1-sm(a+30,a+44,n))
    if n>=nEYE: o=EASE['pop'](lin2(nEYE,nEYE+8,n));c_=sm(nEND-20,nEND-12,n);e=.95-.42*o*(1-c_);pw=.55;px=-34.*o;py=8.*o
    if n187<=n<n216: ear=.4*(1 if (n//4)%6==1 else 0)
    q=dict(lid=e,pw=pw,py=py,px=px,ear=ear,mouth='shut',wh=.5*sin(n*.1) if not pur else sin(n*2.6));m=talk('cat',n)
    if m: v=m[0];q.update(mouth='talk',vis=(v[0]*(.55+.35*stress(m[2],n)),)+v[1:])
    dx=2.5*sin(n*2.9)*pur
    def f(c):
        catshadow(c)
        if n<n500:
            x,y,a=HI.fpos(t);cat(c,t,q,dx=dx);jx=6*pur*sin(n*3.3);jy=-abs(7*sin(n*1.9))*pur
            if t<150:
                for k in range(3,int(t//10.5)+1):
                    q_=k*10.5+3;X_,Y_,_=onhill(way(q_)+34,q_);way(q_)<1540 and dust(c,X_-20,Y_+2,t-q_,15,-1.2,k,8.)
            HI.dr(c,Say(FA),n,x+jx,y+jy,a*.72 if t<170 else a*(.7 if t<216 else .5) if t<318 else 0.)
        else:
            cat(c,t,{**q,'noarm':n>=n536},dx=dx);x,y=fxb(t),fyb(t);n>=n522 and sh(c,2400,CY+4,90,.35);n>=n522 and wool(c,2808,CY-34,0.,38.);HI.dr(c,Say(FB),n,x,y-(UP(n) if n>n550 else 0),.5*sin(pi*lin(500,522,t)) if n<n522 else 0.)
            if n>=n536: hug(c,min(550.,536+(n-n536)),PD(n) if n>n550 else 0.)
    o=look2(cam,f,sk)
    if n566<=n<n612:
        u=lin2(n566+2,n612-3,n);o=o.astype(np.float32);x0=-900+3300*u;M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,[np.int32([(x0,0),(x0+420,0),(x0+60,1080),(x0-360,1080)])],255);M=cv2.blur(M,(75,3))[...,None].astype(np.float32)/255.;o=np.clip(o*(1-.10*sin(pi*u))*(1+M*np.array([.02,.16,.24],np.float32)),0,255).astype(np.uint8)
    if n>=n566: w_=sm(n566,n612,n);o=np.clip(o.astype(np.float32)*(1-np.array([.24,.13,.04],np.float32)*w_),0,255).astype(np.uint8)
    if n>=nEND-10:                                                # a round black end, on the one who has to stay
        r=max(0.,1300*(1-EASE['soft'](lin2(nEND-10,nEND-1,n)))**1.6);X=(2400-cam[1])*cam[0]+960;Y=(740-cam[2])*cam[0]+540;M=np.zeros((H,W),np.uint8);cv2.circle(M,(int(X*8),int(Y*8)),int(r*8),255,-1,cv2.LINE_AA,3);o=cv2.multiply(o,cv2.merge([M]*3),scale=1/255.)
    return o
def UP(n): return 26*EASE['pop'](lin2(A['great']-9,A['great'],n))*(1-EASE['pop'](lin2(A['shh']-3,A['shh']+4,n)))   # he worms himself up, she puts him back
def PD(n): return 20*sm(A['great']-9,A['great'],n)-(20+5)*EASE['pop'](lin2(A['shh']-3,A['shh']+4,n))
class Say:
    def __init__(s,F): s.F=F
    def pose(s,n): return say_he(s.F.pose(n),n)
if __name__=='__main__':
    ready_t()
    if sys.argv[1]=='when': print('pictures',nEND,'%.1f s'%(nEND/24));print({k:round(v) for k,v in A.items()});print({k:round(v) for k,v in dict(n150=n150,n180=n180,n216=n216,n303=n303,n327=n327,n424=n424,n441=n441,n470=n470,n500=n500,n522=n522,n550=n550,n566=n566,n612=n612,nEYE=nEYE).items()})
    elif sys.argv[1]=='render':
        a,b=int(sys.argv[2]),min(nEND,int(sys.argv[3]));o=f'{T_}ht_{a}.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for t in range(a,b): p.stdin.write(np.ascontiguousarray(s_t(t)).tobytes())
        p.stdin.close();p.wait();print(o)
    else:
        R_=[];w=800
        for d in [int(x) for x in sys.argv[1:]]: a=cv2.resize(s_t(d),(w,w*9//16),interpolation=3);cv2.putText(a,str(d),(8,24),0,.7,(0,0,0),3);cv2.putText(a,str(d),(8,24),0,.7,(255,255,255),1);R_.append(a)
        while len(R_)%3: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/ht.jpg',np.vstack([np.hstack(R_[i:i+3]) for i in range(0,len(R_),3)]),[1,88])
