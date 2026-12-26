"""sofa1.py: "Not me". python3 sofa1.py 480 20 60 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/sofa1.mp4
It's ringing. Somebody would have to get up. Drawn on twos, and when nobody does anything, nobody does anything"""
from wer import *
import cv2,subprocess
OUT='/home/claude/test/';BG=np.load(OUT+'halt.npy')
lerp=lambda a,b,u:a+(b-a)*u
def lin(a,b,t): return min(1.,max(0.,(t-a)/(b-a)))
def sm(a,b,t): u=lin(a,b,t);return u*u*(3-2*u)
EA=dict(soft=lambda u:u*u*(3-2*u),lin=lambda u:u,rein=lambda u:u**2.4,raus=lambda u:1-(1-u)**2.6,pop=lambda u:(-.12*sin(pi*u/.3) if u<.3 else (lambda v:(1+.13*sin(pi*min(1.,v*1.3)-.0)*(1-v)*2 if v>.42 else (v/.42)**1.3*1.10))((u-.3)/.7)),hau=lambda u:(lambda v:1-(1-v)**3*cos(v*5))(u))
def mi(a,b,u):
    if isinstance(b,(list,tuple)) and b and isinstance(b[0],(tuple,list)): return [tuple(lerp(p,q,u) for p,q in zip(x,y)) for x,y in zip(a,b)] if a else b
    if isinstance(b,(int,float)) and not isinstance(b,bool) and isinstance(a,(int,float)): return lerp(a,b,u)
    return b if u>.45 else a
FEST=('muetz','vorn','hv','al_vorn')
class Sp:
    """who does what when. (picture, what changes, how long, how)"""
    def __init__(s,base,K,on=2): s.b,s.K,s.on=base,K,on
    def at(s,t):
        t=int(t//s.on)*s.on;z=dict(s.b)
        for k in s.K:
            if t<k[0]: break
            d=k[2] if len(k)>2 else 4;e=EA[k[3] if len(k)>3 else 'soft'];u=e(lin(0,1,(t-k[0]+s.on)/float(d))) if d else 1.;w=k[1](t) if callable(k[1]) else k[1]
            for n,v in w.items(): z[n]=(v if u>.45 else z.get(n)) if n in FEST else mi(z.get(n,v),v,u)
        return z
LX,LY,LS=1420.,935.,.78;KX,KY,KS=1065.,940.,.84;PX,PY=742.,1130.
def lama(c,q,lw,t=0,**o): q={**q,**o};lama_sitz(c,LX+q.get('dx',0),LY+q.get('dy',0),LS,t,k={n[2:]:v for n,v in q.items() if n[:2]=='h_'},lw=lw,**{n:v for n,v in q.items() if n[:2]!='h_' and n not in('dx','dy')})
def kroete(c,q,lw,t=0,**o): q={**q,**o};kroete_sitz(c,KX+q.get('dx',0),KY+q.get('dy',0),KS,t,lw=lw,**{n:v for n,v in q.items() if n not in('dx','dy')})
def kamera(z,cx,cy,f,sh=(0,0)):
    cx=min(2500-960/z-14,max(960/z+14,cx));cy=min(1300-540/z-12,max(540/z+12,cy));cx+=sh[0];cy+=sh[1];bg=cv2.warpAffine(BG,np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]),(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    def g(c): c.translate(960-cx*z,540-cy*z);c.scale(z,z);f(c,4.6/z**.9)
    return bild(g,bg)
# how they sit when nothing's the matter
LB=dict(al=[(-60,-236),(-128,-196),(-152,-120),(-118,-58)],ar=[(84,-262),(150,-206),(160,-118),(114,-58)],hl='haengt',hr='haengt',nx=0.,ny=0.,ro=0.,sq=1.,h_px=-.9,h_py=.25,h_lid=.46,h_mund=0.,h_br=0.,h_an=0.,h_cu=0.,h_kau=0.,h_a=0.,h_zu='',h_muetz=1,hv=0)
KB=dict(al=[(-120,-112),(-182,-118),(-206,-66),(-150,-20)],ar=[(120,-112),(186,-118),(206,-66),(150,-20)],hl='haengt',hr='haengt',ro=0.,sq=1.,px=.3,py=.3,lid=.40,mund=0.,br=0.,an=0.,cu=-.1,zu='',muetz=1,vorn=0)
LNASE=dict(al=[(-60,-236),(-196,-262),(-262,-430),(-222,-560)],hl='zeig',hal=-.35,hv=1);KNASE=dict(ar=[(134,-156),(214,-120),(168,-176),(78,-190)],hr='zeig',har=pi+.12,vorn=2)
LZEIG=dict(al=[(-60,-236),(-130,-206),(-200,-232),(-262,-262)],hl='zeig',hal=pi+.1,hv=0);KZEIG=dict(ar=[(120,-112),(186,-92),(220,-140),(262,-176)],hr='zeig',har=-.45,vorn=0)
A1,A2,A3,A4,A5,A6,A7,A8,A9=84,116,214,300,372,424,484,552,632;N=760
def blattweg(t): u=t/70.;return 1260+150*sin(u*7.)*(1-u*.4)-190*u*u*0-80*u,330+470*u*.62,60*sin(u*7.+1.4)
def frame(t):
    if t<A1:                                                     # a leaf comes down. that's what's on today
        b=blattweg(t);oben=t>=66
        L=Sp(LB,[(0,lambda t:dict(h_kau=(sin(t*.42)>0)*1.,h_a=1.2*sin(t*.42)),0),(14,dict(h_lid=.30),3),(14,lambda t:dict(h_px=max(-1.,min(1.,(blattweg(t)[0]-1330)/200.)),h_py=max(-1.,min(1.,(blattweg(t)[1]-520)/160.))),4),(68,dict(h_px=-.9,h_py=.6),3)]);K=Sp(KB,[(14,lambda t:dict(px=max(-1.,min(1.,(blattweg(t)[0]-1070)/200.)),py=max(-1.,min(1.,(blattweg(t)[1]-720)/170.)),lid=.28),4),(66,dict(px=.1,py=-1.,lid=.05,br=5.),2,'pop'),(76,dict(px=.2,py=.2,lid=.46,br=0.),3)])
        def f(c,lw):
            sofa(c,1250,1120,1.,lw);becher(c,1662,828,.8,lw);kroete(c,K.at(t),lw,t);lama(c,L.at(t),lw,t);pfosten(c,PX,PY,86,1.,lw)
            blatt(c,*(b if not oben else (1016,652,10)),1.3,lw*.8)
        return kamera(1.06+.0006*t,1230,770,f)
    if t<A2:                                                     # it's for them
        T=t-A1
        def f(c,lw): pfosten(c,PX,PY,86,1.,lw,bim=1. if T>=6 else 0.,t=t)
        return kamera(2.5,PX+30,900,f,(0,0))
    if t<A4:                                                     # one could look the other way
        T=t-A2;NA=A3-A2
        L=Sp({**LB,'h_lid':.30},[(8,dict(h_px=-1.,h_py=.5,h_lid=.1,h_a=-3.),3,'pop'),(30,dict(h_px=-.9,h_py=.9,h_lid=.42,h_a=0.),3),(54,dict(h_px=-.6,h_py=-.9,h_lid=.36,h_cu=.6),3),(NA-22,dict(h_px=-.95,h_py=.8,h_lid=.5,h_cu=-.2),3),(NA,dict(LNASE,h_lid=0.,h_br=8.,h_a=-4.,ny=-14.,h_px=-.7,h_py=.8,h_cu=.7),5,'pop'),(NA+26,dict(h_lid=.48,h_br=0.,h_cu=-.1,h_a=0.,ny=0.),3),(NA+62,dict(h_mund=.34,h_lid=.3,h_an=1.),2)])
        K=Sp({**KB,'lid':.3},[(8,dict(px=-1.,py=.3,lid=.05,br=4.),3,'pop'),(38,dict(px=1.,py=-.35,lid=.40,br=0.),3),(58,dict(px=.2,py=-1.,lid=.3,cu=.7),3),(NA-22,dict(px=1.,py=-.35,lid=.46,cu=-.2),3),(NA,dict(KNASE,lid=0.,br=10.,sq=1.05,px=1.,py=-.3,cu=.9),5,'pop'),(NA+30,dict(lid=.48,br=0.,cu=-.2,sq=1.),3),(NA+64,dict(mund=.30,cu=-.6,lid=.3,an=1.),2)])
        def f(c,lw): sofa(c,1250,1120,1.,lw);becher(c,1662,828,.8,lw);kroete(c,K.at(T),lw,t);blatt(c,1016,652 if T<NA else 644,10,1.3,lw*.8);lama(c,L.at(T),lw,t);T<30 and 0
        return kamera(1.52 if T<NA else 1.62,1235,660,f)
    if t<A5:                                                     # no, you
        T=t-A4;schnell=T>=34
        ma=lambda T,f0,seq:seq[int(T//f0)%len(seq)]
        wl=(int(T/9)%2) if not schnell else 0;wk=1-wl if not schnell else 0;j=[sin(T*2.1+i*2.2) for i in range(4)]
        ZL=[(-60,-236),(-130,-206),(-200,-232),(-268,-262)];ZL0=[(-60,-236),(-150,-214),(-130,-150),(-150,-196)];ZK=[(120,-112),(186,-92),(220,-140),(270,-180)];ZK0=[(120,-112),(190,-96),(186,-150),(206,-150)]
        q={**LB,**LZEIG,'h_lid':.18,'h_an':1.,'h_px':-.95,'h_py':.8,'h_mund':ma(T,3,(.5,.1,.42,.2)) if (wl or schnell) else 0.,'h_cu':-.6,'al':ZL if wl or schnell else ZL0,'nx':-16. if wl or schnell else 6.,'h_a':-3. if wl or schnell else 3.};p={**KB,**KZEIG,'lid':.18,'an':1.,'px':1.,'py':-.4,'cu':-.5,'mund':ma(T+1,3,(.42,.12,.34,.2)) if (wk or schnell) else 0.,'ar':ZK if wk or schnell else ZK0,'sq':1.05 if wk or schnell else .97}
        if schnell: q['al']=mi(ZL0,ZL,.5+.5*j[0]);p['ar']=mi(ZK0,ZK,.5+.5*j[1]);q['mehr']=[[(a,b+(60*j[k]-10*k)*(i/3.)) for i,(a,b) in enumerate(mi(ZL0,ZL,.75+.25*j[k]))] for k in(1,2,3)];p['mehr']=[[(a,b+(56*j[k]+16*k-30)*(i/3.)) for i,(a,b) in enumerate(mi(ZK0,ZK,.75+.25*j[k]))] for k in(0,2,3)]
        zi=2.4*sin(T*2.9)*lin(44,60,T)
        def f(c,lw): sofa(c,1250,1120,1.,lw);becher(c,1662+zi,828-abs(zi),.8,lw);kroete(c,p,lw,t);blatt(c,1016,652-6*(p['sq']>1),10,1.3,lw*.8);lama(c,q,lw,t)
        return kamera(1.62+.0012*T,1235,660,f,(zi*.5,0))
    if t<A6:                                                     # there it is
        T=t-A5;u=.030*math.exp(T*.022)
        def f(c,lw): zug(c,u,lw*.55,wackel=16*sin(T*1.1));Tu(c,lw*.7).form([(ell(640+(140-640)*0+30+k*26+T*.8,664-46-k*30-T*.3,9+k*5+T*.05,7+k*4),'#F2EEE6') for k in range(3)])
        return kamera(3.0,690,690,f,(1.2*sin(T*2.7),1.2*cos(T*2.2)))
    if t<A7:                                                     # there's always a way that doesn't involve getting up
        T=t-A6;W=26;wk=1.2*sin(T*2.9)
        L=Sp({**LB,**LZEIG,'h_lid':.18,'h_an':1.,'h_px':-.95,'h_py':.8,'h_mund':.3,'h_cu':-.6},[(4,dict(h_mund=0.,h_an=0.,h_lid=.2,al=LB['al'],hl='haengt',hal=pi*.7),4),(W+2,dict(h_lid=0.,h_br=9.,h_px=-1.,h_py=.9),2,'pop')]);K=Sp({**KB,**KZEIG,'lid':.18,'an':1.,'px':1.,'py':-.4,'mund':.3,'cu':-.5},[(4,dict(mund=0.,an=0.,lid=.52,ar=KB['ar'],hr='haengt',har=pi*.65,px=.9,cu=-.4),4),(12,dict(px=-1.,py=.5,lid=.44),3),(W-6,dict(sq=.94,lid=.2),4),(W-1,dict(sq=1.04,mund=.34,cu=0.,lid=.08,ro=-3.),1),(W+9,dict(mund=0.,cu=.8,sq=.98,ro=0.),2,'pop'),(W+15,dict(lid=.5,px=1.,py=-.3,cu=.9,sq=1.),4),(W+20,dict(ar=[(120,-112),(206,-150),(196,-262),(120,-268)],al=[(-120,-112),(-206,-150),(-196,-262),(-112,-268)],hl='haengt',hr='haengt'),6)])
        heb=EA['pop'](lin(W+3,W+8,T));q=K.at(T)
        def f(c,lw):
            sofa(c,1250,1120,1.,lw);becher(c,1662+wk,828,.8,lw);kroete(c,q,lw,t);blatt(c,1016,652,10,1.3,lw*.8);lama(c,L.at(T),lw,t);pfosten(c,PX,PY,86,1.,lw,hebel=heb,bim=1.,t=t)
            if W<=T<W+9:
                v=(.5,1.,1.,1.,1.,.8,.5,.25,.1)[int(T-W)];m=(KX+20,KY-150*KS);e=(PX+40,PY-108+10*heb);e=(lerp(m[0],e[0],v),lerp(m[1],e[1],v));G=Tu(c,lw);G.form([(schlauch([m,((m[0]+e[0])/2,(m[1]+e[1])/2-26*v),e],[17,12,13]),ZUN)]);v>=1 and G.form([(ell(e[0]-3,e[1],20,17),ZUN)])
        return kamera(1.24,1150,760,f,(wk*.4,0))
    if t<A8:                                                     # it works
        T=t-A7;AUF=10;a=bahn_(T,(0,86.),(AUF,36.,'rein'),(AUF+4,51.,'raus'),(AUF+9,42.,'rein'),(AUF+12,45.),(AUF+15,43.));wk=2.2*sin(T*2.9)
        ohne=dict(h_px=-.3,h_py=-1.);L=Sp({**LB,'h_lid':0.,'h_br':9.,'h_px':-1.,'h_py':.9},[(4,dict(h_px=-.9,h_py=-1.),2),(AUF,dict(sq=.90,h_lid=0.,h_zu='',h_cu=-1.,ny=40.,h_a=5.),2,'hau'),(AUF+5,dict(sq=1.,ny=4.,h_a=2.),4,'soft'),(AUF+22,dict(h_px=-.95,h_py=.8,h_lid=.52,h_br=0.),3)]);K=Sp({**KB,'lid':.5,'px':1.,'py':-.3,'cu':.9,'ar':[(120,-112),(206,-150),(196,-262),(120,-268)],'al':[(-120,-112),(-206,-150),(-196,-262),(-112,-268)]},[(AUF,dict(sq=.80,lid=0.,cu=-.7,px=.2,py=-1.,ar=KB['ar'],al=KB['al'],br=0.),2,'hau'),(AUF+5,dict(sq=.95),4),(AUF+26,dict(px=1.,py=-.35,lid=.46),3)])
        def f(c,lw):
            sofa(c,1250,1120+(8 if AUF<=T<AUF+3 else 0),1.,lw);becher(c,1662+wk,828-abs(wk),.8,lw);kroete(c,K.at(T),lw,t);lama(c,L.at(T),lw,t);pfosten(c,PX,PY,a,1.,lw,hebel=1.,bim=1.,t=t)
            if AUF<=T<AUF+5: G=Tu(c,lw);[G.strich([pol(p,g,34+7*(T-AUF)),pol(p,g,62+11*(T-AUF))],lw*1.1) for p in((KX+20,KY-300),(LX-10,LY-560)) for g in(-2.6,-2.0,-1.3,-.7,-.2)]
            T<AUF and blatt(c,1016,652,10,1.3,lw*.8);T>=AUF and blatt(c,1016-60*lin(AUF,AUF+30,T)+30*sin(T*.3),652+430*lin(AUF,AUF+34,T),60*sin(T*.3),1.3,lw*.8)
        s=10*math.exp(-(T-AUF)*.35) if T>=AUF else 0
        return kamera(1.12,1180,760,f,(wk*.6+s*sin(T*2.7),s*cos(T*2.3)))
    if t<A9:                                                     # four o'clock
        T=t-A8;u=.09*math.exp(T*.125);da=12<=T<54;w=lin(12,18,T)*(1-lin(48,58,T));R=random.Random(3);fl=6*sin(T*2.6)*w
        weg=T-20
        q={**LB,'h_lid':0.,'h_br':0.,'ny':4.+10*w,'nx':34*w+fl,'h_a':10*w+fl*.5,'h_zu':'' if T<14 or T>56 else 'x','h_mund':.55*w,'h_cu':-1.,'h_muetz':1 if weg<0 else 0,'ro':3.*w,'h_px':-1.,'h_py':.2};p={**KB,'sq':.95,'lid':0.,'cu':-.7,'mund':.42*w,'ro':5.*w+fl*.3,'px':-1.,'py':0.,'muetz':1 if weg<2 else 0,'dx':14*w}
        if q['h_zu']=='x': q['h_zu']='';q['h_lid']=1.
        if 16<=T<54: p['lid']=1.
        def f(c,lw):
            if u<9: zug(c,min(u,9.),lw*min(1.4,.6+u*.4),wackel=8*sin(T*1.7))
            sofa(c,1250+16*w,1120,1.,lw);becher(c,1662+16*w,828,.8,lw) if T<22 else None;kroete(c,p,lw,t);lama(c,q,lw,t,dx=18*w);pfosten(c,PX,PY,43+fl*.3+4*w,1.,lw,hebel=1.,bim=1. if T<40 else 0.,t=t);G=Tu(c,lw)
            if T>=22: v=T-22;c.save();c.translate(1662+v*46,828-v*22+v*v*1.6);c.rotate(v*24);becher(c,0,30,.8,lw);c.restore()
            if weg>=0: c.save();c.translate(1400+weg*58,460-weg*20+weg*weg*1.2);c.rotate(weg*19);muetze(G,0,0,.78);c.restore()
            if weg>=2: v=weg-2;c.save();c.translate(1090+v*62,690-v*30+v*v*1.5);c.rotate(v*23);muetze(G,0,0,.5);c.restore()
            for i in range(34):
                x0,y0,v=R.uniform(-2100,-200),R.uniform(180,1180),R.uniform(52,78);x=x0+(T-10)*v
                if da and 200<x<2300: blatt(c,x,y0+40*sin(T*.4+i),T*31+i*40,R.uniform(1.,1.7),lw*.8,('#8FB34C','#A9C763','#7C9F45')[i%3])
            if w>.3: [G.strich([(400+((i*331+T*170)%1700),300+i*92),(400+((i*331+T*170)%1700)+R.uniform(160,300),292+i*92)],lw*.8,'#FFFFFF',(.1,.1)) for i in range(9)]
        s=9*w
        return kamera(1.06,1070,770,f,(s*sin(T*2.8),s*cos(T*2.4)*.7))
    T=t-A9;KL,NA,ENDE=62,78,112                                  # well then
    ho=bahn_(T,(16,43.),(34,86.,'soft'));L=Sp({**LB,'h_lid':0.,'h_cu':-1.,'h_px':-.4,'h_py':-.2,'h_muetz':2,'ny':8.},[(12,dict(h_lid=.95),2),(15,dict(h_lid=.1),2),(26,dict(h_px=-.95,h_py=.8,h_lid=.44,h_cu=-.2,ny=0.),4),(46,dict(h_px=-.8,h_py=.1,h_lid=.5,h_cu=.2),4),(KL+4,dict(h_px=-1.,h_py=.5,h_lid=.05,h_br=6.),2,'pop'),(NA,dict(LNASE,h_lid=0.,h_br=8.,h_a=-4.,ny=-14.,h_px=-.7,h_py=.8,h_cu=.7),5,'pop'),(NA+20,dict(h_lid=.46,h_br=0.,h_cu=0.,ny=0.),3)]);K=Sp({**KB,'lid':0.,'cu':-.7,'px':-.2,'py':-.2,'muetz':2,'sq':.96},[(14,dict(lid=.95),2),(17,dict(lid=.1),2),(30,dict(px=1.,py=-.4,lid=.44,cu=0.,sq=1.),4),(46,dict(px=.2,py=.2,lid=.5,cu=.2),4),(KL+4,dict(px=-1.,py=.3,lid=.05,br=5.),2,'pop'),(NA,dict(KNASE,lid=0.,br=10.,sq=1.05,px=1.,py=-.3,cu=.9),5,'pop'),(NA+22,dict(lid=.46,br=0.,cu=0.,sq=1.),3)])
    def f(c,lw):
        sofa(c,1250,1120,1.,lw);kroete(c,K.at(T),lw,t);lama(c,L.at(T),lw,t);pfosten(c,PX,PY,ho,1.,lw,hebel=1.-lin(16,24,T),bim=1. if T>=KL else 0.,t=t)
        for x,y,a in((930,890,20),(1190,914,-30),(1262,700,60),(1570,900,10),(1660,822,-20),(1120,1100,40),(1500,1140,15),(860,1160,-10),(1310,1172,70)): blatt(c,x,y,a,1.35,lw*.8,'#8FB34C' if int(x)%3 else '#A9C763')
        for i in range(5): v=T*2.2-i*24;0<v<230 and blatt(c,900+i*190+40*sin(v*.05+i),360+v*3.2,60*sin(v*.07+i),1.3,lw*.8)
    if T>=ENDE+6: return np.zeros((1080,1920,3),np.uint8)
    return kamera(1.2+.0010*T,1235,750,f)
def bahn_(T,*K):
    v=K[0][1]
    for a,b in zip(K,K[1:]):
        if T>=a[0]: v=lerp(a[1],b[1],EA[b[2] if len(b)>2 else 'soft'](lin(a[0],b[0],T)))
    return v
if __name__=='__main__':
    if sys.argv[1]=='all': n=2;ps=[subprocess.Popen([sys.executable,__file__,'part',str(i*N//n),str((i+1)*N//n),f'{OUT}sofa1_{i}.mp4']) for i in range(n)];[p.wait() for p in ps];open(OUT+'sofa1.txt','w').write(''.join(f"file 'sofa1_{i}.mp4'\n" for i in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',OUT+'sofa1.txt','-c','copy',OUT+'sofa1.mp4'])
    elif sys.argv[1]=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);R_=[]
        for d in sys.argv[2:]: a=cv2.resize(np.ascontiguousarray(frame(int(d)))[...,::-1].copy(),(w,w*9//16),interpolation=3);cv2.putText(a,d,(8,22),0,.6,(60,60,255),2,16);R_.append(a)
        q=1920//w
        while len(R_)%q: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(R_[i:i+q]) for i in range(0,len(R_),q)]),[1,90])
