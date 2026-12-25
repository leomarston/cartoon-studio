"""share.py: act two. It was his lamp. He comes back chewing, sees who is lying there, and has never in his life given anybody anything. Then half a biscuit falls out of him, and he looks away exactly like somebody else before"""
from film import *
import film as FI
from croc import *
KC=1.28;VC=View(GX,GY,S_*KC,.12);CX=lambda px:(px-GX)/(S_*KC)
def fullc(p): q=copy.deepcopy(C0);q.update(copy.deepcopy(p));return q
def playc(K):
    cur=fullc(K[0][0]);out=[cur]*max(1,K[0][2])
    for p,sp,h in K[1:]:
        nx=fullc(p)
        for u in (SP[sp] if isinstance(sp,str) else sp): out.append(mix_(cur,nx,u))
        out+=[nx]*h;cur=nx
    return [copy.deepcopy(o) for o in out]
Q=lambda b,**k:{**b,**k}
# ---------------------------------------------------------------- the one on the floor
hw_=lambda p,**k:P(p,**k)
squint=P(sigh,lu=(1,1),ll=(.1,.1),br=((-.35,.7),(-.35,.7)),hw=(.30,.0,.20),mouth=('grit',.7,.9),puff=0.)
upL=P(prone,hw=(.98,.26,.05),look=(.35,.45),lu=(.10,.10),pup=.7,br=((.35,-.1),(.35,-.1)),mouth=('line',0.,.7),earL=E_(.35,.2,.2,.2),earR=E_(1.0,.3,.4,.6),st=1.18)
upL2=P(upL,lu=(.5,.5),look=(.35,.35),mouth=('line',-.5,.9),br=((-.05,.2),(-.05,.2)),earL=E_(1.0,.3,.4,.6),earR=E_(1.3,.3,.4,.6),hw=(.95,.18,.12))
start=P(prone,hw=(.75,.16,0),look=(.45,-.5),lu=(0,0),pup=.45,eye=1.2,br=((.9,-.1),(.9,-.1)),mouth=('o',.9,.9),earL=E_(.10,-.1,-.1,0,1.1),earR=E_(.14,-.1,-.1,0,1.1),st=1.10,hip=(0,64,-46))
lookB=P(start,eye=1.05,pup=1.25,mouth=('line',.2,.7),br=((.5,-.3),(.5,-.3)),earL=E_(.2,-.2,-.5,.1),earR=E_(.3,-.1,-.4,.2),hw=(.75,-.04,-.05))
lookC=P(lookB,hw=(1.02,.34,.10),look=(.45,.65),pup=1.0,mouth=('o',.7,.7),earL=E_(.3,.3,.3,.2),earR=E_(.4,.3,.3,.2))
X0=prone['pos'][0]
push=world(hands(dict(yaw=1.05,pos=(X0+50,0,0),hip=(0,72,-20),lf=.75,bf=.30,st=1.12,hwt=.8,hw=(.8,-.05,0),look=(.4,-.4),pup=1.3,br=((.5,-.3),(.5,-.3)),mouth=('smile',.6,.9),earL=E_(.25,.5,.5,.2),earR=E_(.3,.5,.5,.2),handL=((0,0,0),'flat',(0,0,1),0),handR=((0,0,0),'flat',(0,0,1),0),elL=(1,.4,0),elR=(-1,.4,0)),L=((X0+190,16,-20),(.9,-.1,.2)),R=((X0+150,16,86),(.8,-.1,.4))),L=(X0+10,0,-26,1.2),R=(X0-10,0,36,1.1))
SITX=X0+66
def sit_(**k):
    b=dict(yaw=.42,pos=(SITX,0,10),hip=(0,58,0),lf=-.06,bf=.22,st=1.02,look=(.1,-.35),pup=1.1,mouth=('smile',.8,1.),br=((.45,-.25),(.45,-.25)),earL=E_(.30,.35,.6,.3),earR=E_(.34,.45,.7,.3),footL=((44,14,74),.35,-1.05),footR=((-44,14,74),-.35,-1.05),handL=((58,84,92),'grab',(-.75,.35,.2),0),handR=((-50,80,92),'grab',(.75,.35,.2),0),elL=(1,-.7,.1),elR=(-1,-.7,.1));b.update(k);return b
sit=sit_();bite=sit_(bf=.40,hp=-.10,lu=(.55,.55),mouth=('open',.9,.8),handL=((56,104,100),'grab',(-.75,.35,.2),0),handR=((-48,100,100),'grab',(.75,.35,.2),0))
ch1=sit_(puff=.55,muz=(-.2,0),lu=(1,1),mouth=('line',.7,.8),earL=E_(.45,.5,.8,.4),earR=E_(.5,.6,.9,.4),hr=.05);ch2=P(ch1,muz=(.25,-.35),puff=.40,hr=-.04,st=.99)
glad=sit_(hy=.40,hp=.16,look=(.5,.35),pup=1.2,lu=(.06,.06),ll=(.16,.16),mouth=('smile',1.,1.1),ls=.10,earL=E_(.25,.2,.4,.2),earR=E_(.3,.3,.5,.3),puff=.12)
cud=P(ch1,ls=.40,bs=.24,hr=.16,pos=(SITX+70,0,14),hp=.04,hy=.06)                      # and leans on him
SPIT=9+12+8+5+6+5+5+5+4+4+1+2                                              # the drawing in which it flies
LAND=SPIT+4
KA=play([(ALL[-1],'cut',9),(squint,[.5,1.],6),(upL,'snap',10),(P(upL,lu=(1,1)),'cut',1),(upL,'cut',6),(upL2,'soft',8)])[1:]
KA+=[copy.deepcopy(KA[-1])]*(LAND-len(KA))
K6=KA+play([(upL2,'cut',0),(start,[.7,1.12,.97,1.],4),(lookB,'drop',5),(lookC,'snap',6),(lookB,'snap',2),(push,[.3,.85,1.],0),(sit,[.35,.85,1.06,1.],6),(bite,[.4,1.],2)]+[(p,'cut',1) for _ in range(4) for p in(ch1,ch2)]+[(glad,'snap',10)]+[(p,'cut',1) for _ in range(2) for p in(ch1,ch2)]+[(cud,'slow',2)]+[(P(cud,muz=m),'cut',1) for m in((.25,-.3),(-.2,0),(.25,-.3),(-.2,0),(.2,-.3),(0,0))]+[(P(cud,puff=.1,mouth=('smile',.7,.9),earR=E_(1.1,.3,.4,.6)),'soft',30)])[1:]
F2=follow([copy.deepcopy(ALL[-3]),copy.deepcopy(ALL[-2])]+K6)[2:]
# ---------------------------------------------------------------- the one with the lamp
hx=CX(1905);base=dict(pos=(hx,0,-20),yaw=-1.12,head=(0,112,138),lu=(.25,.25),bag=1.05)
cA=Q(base,jaw=.20,hp=.02,sq=.97,look=(0,-.1),bag=1.08);cB=Q(base,jaw=.0,hp=-.03,sq=1.03,head=(0,108,138),look=(0,-.1),bag=1.0)
chew=[cA,cA,cB,cB];arr=[]
for j in range(12): u=1-(1-min(1.,j/10.))**2.2;c_=copy.deepcopy(chew[j%4]);c_['pos']=(CX(2900)+(hx-CX(2900))*u,0,-20);arr.append(fullc(c_))
notice=Q(base,head=(0,122,140),jaw=.10,look=(.1,-.75),lu=(.02,.02),pup=.8,stalk=(.35,.2));side=Q(notice,jaw=.0,hy=.62,look=(.2,.0),lu=(.40,.40),pup=.75,stalk=(0,0));grum=Q(base,head=(0,128,132),look=(.1,-.65),lu=(.48,.48),la=(.5,.5),pup=.9)
antic=Q(base,head=(0,182,72),hp=.40,jaw=.0,sq=.90,bag=1.35,lu=(.85,.85),la=(-.3,-.3));spit=Q(base,head=(0,104,176),hp=.06,jaw=.70,sq=1.12,bag=.72,lu=(.62,.62),pup=.7)
casual=Q(base,head=(0,176,98),hy=1.05,hp=.28,hr=-.12,look=(.55,.62),lu=(.46,.46),jaw=0.,bag=1.0);peek=Q(casual,lk2=(-.95,-.45),lu=(.12,.46));warm=Q(base,head=(0,146,122),hy=.30,hp=-.12,hr=-.16,look=(.0,-.45),pup=1.2,lu=(.26,.26),la=(-.5,-.5),ll=(.20,.20),bag=1.12);shutc=Q(warm,lu=(1,1),ll=(0,0),head=(0,132,126),hr=-.22,bag=1.0)
C2=[fullc(Q(base,pos=(CX(3300),0,-20)))]*9+arr+[fullc(c_) for _ in range(2) for c_ in chew]+playc([(cB,'cut',0),(notice,'snap',6),(side,'snap',5),(grum,'snap',4),(antic,[.2,.55,.85,1.],1),(spit,[.55,1.12,1.],1),(casual,[.12,.4,.75,.95,1.],15),(peek,[.6,1.],9),(casual,[.6,1.],3)])[1:]
near=Q(warm,head=(0,84,232),hy=.12,hp=.02,hr=-.10,look=(.05,-.05),lu=(.34,.34),la=(-.45,-.45),bag=1.);shutc=Q(near,lu=(1,1),ll=(0,0),la=(0,0),head=(0,80,232),hr=-.12,bag=.92)
GLAD=next(j for j,f in enumerate(F2) if abs(f['hy']-.40)<.01 and f['handL'][1]=='grab');CUD=next(j for j,f in enumerate(F2) if abs(f['ls']-.40)<.005 and f['handL'][1]=='grab');SAT=next(j for j,f in enumerate(F2) if j>LAND+6 and f['handL'][1]=='grab' and f['handR'][1]=='grab')
def pad(C,j,p=None): return C+[copy.deepcopy(fullc(p) if p else C[-1])]*max(0,j-len(C))
C2=pad(C2+playc([(casual,'cut',0),(peek,[.5,1.],1)])[1:],SAT+5)
C2=pad(C2+playc([(peek,'cut',0),(warm,'soft',0)])[1:],GLAD+7);C2=pad(C2+playc([(warm,'cut',0),(near,'slow',0)])[1:],CUD+15);C2=C2+playc([(near,'cut',0),(shutc,[.12,.34,.62,.88,1.],18)])[1:]
F2=F2[:len(C2)]
M=max(len(F2),len(C2));F2+=[copy.deepcopy(F2[-1])]*(M-len(F2));C2+=[copy.deepcopy(C2[-1])]*(M-len(C2))
def half(c,x,y,rt):
    """what's left of it. rt = where the bitten side looks"""
    r=BR*S_;I=Ink(c,4.6,None,3);n=22;O=cr([(x+(r+(3.6 if i%2 else -3.6))*cos(i*pi/n)*.95,y+(r+(3.6 if i%2 else -3.6))*sin(i*pi/n)) for i in range(2*n)],True,3);p=topath(O)
    for a_,d_,q_ in((-.62,.92,.44),(0.,.74,.50),(.62,.92,.44),(0.,1.25,.62)): b=skia.Path();b.addCircle(x+cos(rt+a_)*r*d_,y+sin(rt+a_)*r*d_,r*q_);p=skia.Op(p,b,skia.kDifference_PathOp)
    sd=shift(p,20,-2);c.drawPath(sd,fillp('#B06A2E'));ln=skia.Paint(AntiAlias=True,Color=C(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=5.4,StrokeJoin=skia.Paint.kRound_Join);c.drawPath(sd,ln);c.drawPath(p,fillp('#E9A94F'));c.save();c.clipPath(p,doAntiAlias=True);q=skia.Op(p,shift(p,-12,-14),skia.kDifference_PathOp);c.drawPath(q,fillp('#CC8438'))
    for k in range(6):
        a_=k*pi/3+rt+.52;hx,hy=x+r*.52*cos(a_),y+r*.55*sin(a_)
        if cos(a_-rt)<.35: E=ell(hx,hy,7.5,8.5,14);I.flat(E,'#9A5722');I.go(np.array(cr(E,True,2)),2.6)
    c.restore();ln.setStrokeWidth(4.6);c.drawPath(p,ln)
SITJ=next(j for j,f in enumerate(F2) if j>LAND+6 and f['handL'][1]=='grab' and f['handR'][1]=='grab')
def halfpos(j):
    if j<SPIT: return None
    if j<LAND: u=(j-SPIT+1)/4.;return 1500-130*u,770-120*sin(u*pi*.9)+80*u,u*6.0-1.2,1
    if j<SITJ-1: w=j-LAND;return 1366,GY-BR*S_+4+(-20 if w==1 else 0),-2.35+(.40,-.30,.18,-.09,.03,0)[min(5,w)],0
    f=F2[j];G=solve(f)[1];a=VW(G['W'](f['handL'][0]));b=VW(G['W'](f['handR'][0]));return (a[0]+b[0])/2,(a[1]+b[1])/2-14,-1.75,2
def lit_(j):
    """how much light there is, and where: his lids are the switch"""
    c_=C2[j];px=GX+c_['pos'][0]*S_*KC;op=1-max(0,(np.mean(c_['lu'])-.80)/.2);tgt=1290
    return (px-1905)*.95+tgt,op
RO_=FI.RO
def shot2(j):
    f=dict(F2[j]);cp=dict(C2[j]);cx,op=lit_(j);on=cx<W+520 and op>.02;f['shadow']=0;cp['shadow']=0;h=halfpos(j)
    def fig(c):
        if h and h[3]<2 : half(c,*h[:3])
        draw(c,VW,f,4.4)
        if h and h[3]==2: half(c,*h[:3])
    fgc,fga=layer(fig);px=GX+cp['pos'][0]*S_*KC;crc,cra=layer(lambda c:drawc(c,VC,cp,4.4)) if px<2500 else (None,None)
    G=solve(F2[j])[1];bod=VW(G['sp'][4]);HB=VC(np.asarray(cp['pos'],float)+RY(cp['yaw'])@np.asarray(cp['head'],float))
    def sh(c):
        w_=250 if j<SITJ-3 else 165;c.drawOval(skia.Rect.MakeXYWH(bod[0]-w_*.55-20,GY-24,w_*1.25,46),fillp('#000000'))
        if h and h[3]==0: c.drawOval(skia.Rect.MakeXYWH(h[0]-70,GY-12,150,24),fillp('#000000'))
        if px<2500: c.drawOval(skia.Rect.MakeXYWH(HB[0]-190,GY-6,390,48),fillp('#000000'));c.drawOval(skia.Rect.MakeXYWH(px-150,GY-4,330,48),fillp('#000000'))
    sa=cv2.GaussianBlur(layer(sh)[1],(0,0),1.6);wk=op if on else 0.;wk*=min(1.,max(0.,(2350-cx)/900.));base=cv2.addWeighted(NIGHT,1-wk*.8,DARK,wk*.8,0)
    out=cv2.multiply(base,cv2.merge([cv2.bitwise_not(cv2.convertScaleAbs(sa,alpha=.44))]*3),scale=1/255.);nt=mat(.93-.12*wk,.80-.12*wk,.80-.12*wk);A=cv2.transform(fgc,nt);Bc=cv2.transform(crc,nt) if crc is not None else None
    if on:
        lm=cv2.convertScaleAbs(RM.lightmask(cx),alpha=op);lit=cv2.merge([lm]*3);al=fga if cra is None else cv2.max(fga,cra)
        # his light comes from the right, so the shadows go left
        cs=cv2.remap(cv2.flip(fga,1),CMX,CMY,cv2.INTER_LINEAR);cs=cv2.flip(cs,1);cs=cv2.max(cv2.GaussianBlur(cs,(0,0),1.8),sa);L_=mixm(LIT,cv2.transform(LIT,mat(.50,.40,.36)),cv2.merge([cs]*3));out=mixm(out,L_,lit);A=mixm(A,cv2.transform(fgc,mat(.96,1.0,1.07)),lit)
        if Bc is not None: Bc=mixm(Bc,cv2.transform(crc,mat(.95,1.0,1.05)),lit)
    ov=lambda o,a,col:cv2.add(cv2.multiply(o,cv2.bitwise_not(cv2.merge([a]*3)),scale=1/255.),col)
    if j<GLAD+8:
        out=ov(out,fga,A);out=mixm(out,base,FO)
        if Bc is not None: out=ov(out,cra,Bc)
    else: out=mixm(out,base,FO);out=ov(out,cra,Bc);out=ov(out,fga,A)   # now he is the one in front
    if h and h[3]==1:
        hc_,ha=layer(lambda c:half(c,*h[:3]));out=ov(out,ha,hc_)
    def fx(c):
        I=Ink(c,3.2,None,5)
        if 12<=j<30:                                             # crumbs
            for z in range(5): u=((j+z*3)%9)/9.;x=HB[0]-150+z*34;y=HB[1]+40+190*u*u;I.flat(np.array(ell(x,y,6,5,8)),'#E9A94F');I.go(np.array(cr(ell(x,y,6,5,8),True,2)),2.4)
        if SPIT-1<=j<SPIT+3: [Ink(c,9,None,2).stroke(np.array([(1500-30*z,740+34*z-20),(1410-40*z,730+40*z-20)]),9-1.5*(j-SPIT),False,(.3,.5),'#FFF3D6',.8) for z in(0,1,2)]
        if LAND<=j<LAND+7: puffs(c,1366,GY,(j-LAND)/7.,3,.7)
    ec,ea=layer(fx)
    if ea.any(): out=ov(out,ea,ec)
    if on and px<2500:                                           # the lamps shine a little into the air
        g=np.zeros((H//4,W//4,3),np.uint8);[cv2.circle(g,(int((HB[0]+dx)/4),int((HB[1]-150)/4)),20,(70,150,200),-1) for dx in(-60,40)];g=cv2.GaussianBlur(g,(0,0),22);out=cv2.add(out,cv2.convertScaleAbs(cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR),alpha=.75*op))
    return out
if __name__=='__main__':
    print('act 2:',M,'drawings, spit',SPIT,'land',LAND,'sit',SITJ,'F',len(K6),'C',len(C2),'all',(N+M)*2/24,'s')
    if sys.argv[1:]==['all']:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p',T+'act2.mp4'],stdin=subprocess.PIPE)
        for j in range(M): f=shot2(j).tobytes();p.stdin.write(f);p.stdin.write(f)
        p.stdin.close();p.wait()
    else:
        I_=[int(x) for x in sys.argv[1:]];R_=[cv2.resize(shot2(i),(960,540),interpolation=cv2.INTER_AREA) for i in I_]
        for a,b in zip(I_,R_): cv2.putText(b,str(a),(8,24),0,.7,(255,255,255),2,16)
        while len(R_)%2: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fi.jpg',np.vstack([np.hstack(R_[j:j+2]) for j in range(0,len(R_),2)]),[1,90])
