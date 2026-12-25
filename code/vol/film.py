"""film.py: figure, room, one light. python3 film.py [drawings ...] -> stills, or 'all' -> mp4"""
from biscuit import *
import room as RM,subprocess
T='/home/claude/test/';W,H=1920,1080
if not os.path.exists(T+'fore.png'): os.makedirs(T,exist_ok=True);cv2.imwrite(T+'room.png',RM.paint());cv2.imwrite(T+'fore.png',(RM.fore()*255).astype(np.uint8))
RO=cv2.imread(T+'room.png');FO=cv2.merge([cv2.imread(T+'fore.png',0)]*3);HZ=716
mat=lambda b,g,r,o=0:np.array([[b,0,0,o],[0,g,0,o],[0,0,r,o]],np.float32)
DARK=cv2.transform(RO,mat(.52,.50,.50));NIGHT=RO;LIT=cv2.transform(RO,np.array([[.90,0,0,4],[0,1.34,0,24],[0,0,1.95,52]],np.float32));VW=View(GX,GY,S_,.12)
def mixm(a,b,m): return cv2.add(cv2.multiply(a,cv2.bitwise_not(m),scale=1/255.),cv2.multiply(b,m,scale=1/255.))
def layer(f):
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);f(c);a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType);return a[...,:3].copy(),a[...,3].copy()
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def castmap(yf):
    fl=.36;hf=(yf-YY)/fl;h0=(yf-HZ)/fl;hw=h0+(HZ-YY)/.92;h=np.where(YY>=HZ,hf,hw);sh=np.where(YY>=HZ,.60*hf,.60*h0+.10*(hw-h0));ok=(h>=-6);return np.where(ok,XX-sh,-99).astype(np.float32),np.where(ok,yf-h,-99).astype(np.float32)
CMX,CMY=castmap(GY+4)
def cookie(c,x,rt,bite=0):
    """a round one, standing on its edge. It has a front, a side, holes and a rim of little teeth"""
    r=BR*S_;y=GY-r+4;I=Ink(c,4.8,None,3);tk=26;n=22;O=lambda dx,k=1.,m=0:[(x+dx+(r+ (3.6 if i%2 else -3.6))*k*cos(rt+i*pi/n)*.93,y+(r+(3.6 if i%2 else -3.6))*k*sin(rt+i*pi/n)) for i in range(2*n)]
    B=np.array(O(tk));F=np.array(O(0));hull=cv2.convexHull(np.vstack([B,F]).astype(np.float32))[:,0];side=skia.Op(topath(B),topath(hull),skia.kUnion_PathOp);c.drawPath(topath(hull),fillp('#B06A2E'));I.go(hull,5.2);X=cr([(a,b) for a,b in F],True,3);I.flat(X,'#E9A94F');c.save();c.clipPath(topath(X),doAntiAlias=True);I.shade(X,'#CC8438',(-13,-15));I.flat(np.array([(x+r*.93*.80*cos(t),y+r*.80*sin(t)) for t in np.linspace(0,2*pi,50)]),'#F2BC66',.55);c.restore();I.go(X,4.6)
    for a_,q in [(0,0)]+[(k*pi/3,.50) for k in range(6)]: hx,hy=x+r*.93*q*cos(rt+a_+.3),y+r*q*sin(rt+a_+.3);E=ell(hx,hy,7.5,8.5,14);I.flat(E,'#9A5722');I.go(np.array(cr(E,True,2)),2.6)
def wisp(c,i):
    """what a biscuit smells like"""
    if not 5<=i<27: return
    u=(i-5)/21.;P=cr([(GX+BX0*S_-30,GY-150),(GX+BX0*S_*.62,GY-330),(GX+40,GY-250),(GX-250,GY-360),(GX-350*S_-20,GY-262)],False,24);n=len(P);a=int(max(0,(u*1.35-.42))*n);b=int(min(1.,u*1.35)*n)
    if b-a>6:
        for off,w,al in((0,22,.55),(28,10,.40)): Q=P[a:b]+np.c_[np.zeros(b-a),off+9*np.sin(np.arange(b-a)*.16+i*.7)];Ink(c,w,None,2).stroke(Q,w,False,(.5,.5),'#F6D9A0',al)
def puffs(c,x,y,u,n=5,s=1.):
    I=Ink(c,4.,None,5)
    for k in range(n):
        g=(k-(n-1)/2.);X=x+g*70*s*(1+1.5*u);Y=y-(14+34*u)*(1.2-abs(g)*.25);r=(30-5*abs(g))*s*(.7+.9*u)*(1-.75*max(0,u-.45)/.55)
        if r>4: B=[(X+r*.8*cos(t+k),Y+r*.55*sin(t+k),r*.62) for t in np.linspace(0,2*pi,5,endpoint=False)];O=smooth(blob(B,6),1.2);I.flat(O,'#CFC3E2');c.save();c.clipPath(topath(O),doAntiAlias=True);I.shade(O,'#A99CC9',(-r*.2,-r*.25));c.restore();I.go(O,3.6)
def drops(c,x,y,u):
    I=Ink(c,3.4,None,5)
    for g,v in((-1,.0),(1,.12),(-.4,.2)):
        w=u-v
        if 0<=w<.8: X=x+g*(70+170*w);Y=y-150*w+260*w*w;r=11;O=cr([(X,Y-r*2.1,0),(X+r,Y),(X,Y+r),(X-r,Y)],True,6);I.flat(O,'#BFE7F2');I.go(O,3.2)
# what the biscuit and the lamp do
bx=[BX0]*N;br=[0.]*N;v=0.
for i in range(ROLL,N): v=min(34.,v+(.5 if i<ROLL+5 else 2.4));bx[i]=bx[i-1]+v;br[i]=br[i-1]+v/BR
SWAY=FALL+9;lx=[None]*N;xc=GX+(xe+60)*S_
for i in range(LON,N):
    u=i-SWAY;lx[i]=xc if u<0 else xc+[0,-26,30,190,470,840,1300,1900][min(7,u)]
def shot(i):
    p=dict(ALL[i]);on=lx[i] is not None;sh=(0,0)
    if FALL<=i<FALL+3: sh=((0,12),(0,-7),(0,3))[i-FALL]
    lit=cv2.merge([RM.lightmask(lx[i])]*3) if on and lx[i]<W+500 else None
    p['shadow']=0;fgc,fga=layer(lambda c:(cookie(c,GX+bx[i]*S_,br[i]),draw(c,VW,p,4.4)))
    q,G=solve(p);top=VW(G['hc']);bod=VW(G['sp'][4])
    # shadow on the floor under both
    sc,sa=layer(lambda c:(c.drawOval(skia.Rect.MakeXYWH(bod[0]-130,GY-20,275,44),fillp('#000000')),c.drawOval(skia.Rect.MakeXYWH(GX+bx[i]*S_-70,GY-13,176,28),fillp('#000000'))));sa=cv2.GaussianBlur(sa,(0,0),1.6)
    wk=0. if not on else 1.-min(1.,max(0,i-SWAY-7)/5.);base=NIGHT if wk==0 else DARK if wk==1 else cv2.addWeighted(NIGHT,1-wk,DARK,wk,0);out=cv2.multiply(base,cv2.merge([cv2.convertScaleAbs(sa,alpha=-.46,beta=0) if False else cv2.bitwise_not(cv2.convertScaleAbs(sa,alpha=.44))]*3),scale=1/255.)
    nt=mat(.93-.23*wk,.80-.24*wk,.80-.24*wk);A=cv2.transform(fgc,nt)
    if lit is not None:
        L_=LIT;cs=cv2.remap(fga,CMX,CMY,cv2.INTER_LINEAR);cs=cv2.GaussianBlur(cs,(0,0),1.8);cs=cv2.max(cs,sa);L_=mixm(L_,cv2.transform(LIT,mat(.50,.40,.36)),cv2.merge([cs]*3));out=mixm(out,L_,lit);A=mixm(A,cv2.transform(fgc,mat(.96,1.0,1.07)),lit)
    a3_=cv2.merge([fga]*3);out=cv2.add(cv2.multiply(out,cv2.bitwise_not(a3_),scale=1/255.),A)
    def fx(c):
        wisp(c,i)
        if LON+3<=i<LON+15: drops(c,top[0],top[1]-70,(i-LON-3)/12.)
        if FALL<=i<FALL+9: puffs(c,GX+(xe+60)*S_,GY,(i-FALL)/9.,6,1.25)
    ec,ea=layer(fx)
    if ea.any(): out=cv2.add(cv2.multiply(out,cv2.bitwise_not(cv2.merge([ea]*3)),scale=1/255.),ec)
    out=mixm(out,base,FO)
    if sh!=(0,0): out=cv2.warpAffine(out,np.float32([[1,0,sh[0]],[0,1,sh[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return out
if __name__=='__main__':
    print(N,'drawings; light',LON,'roll',ROLL,'fall',FALL,'sway',SWAY)
    if sys.argv[1:]==['all']:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p',T+'biscuit.mp4'],stdin=subprocess.PIPE)
        for i in range(N): f=shot(i).tobytes();p.stdin.write(f);p.stdin.write(f)
        for _ in range(12): p.stdin.write(f)
        p.stdin.close();p.wait()
    else:
        I_=[int(x) for x in sys.argv[1:]];R_=[cv2.resize(shot(i),(960,540),interpolation=cv2.INTER_AREA) for i in I_]
        while len(R_)%2: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fi.jpg',np.vstack([np.hstack(R_[j:j+2]) for j in range(0,len(R_),2)]),[1,91])
