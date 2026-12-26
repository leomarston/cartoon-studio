"""nacht.py: "Lights out". python3 nacht.py 480 s1:0 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/nacht.mp4
Somebody's fiddling. One can't sleep like that. One can't sleep without it either"""
import haare as H
from haare import *
from wer4 import *
HOLZ,HOLZD='#A98876','#8A6A5E'
def nk(n,z,cx,cy,f,sh=(0,0),nach=None,vor=None,lz=.9):
    """like kam, with the night on it. vor, nach: what shines by itself"""
    def g(c,lw): vor and vor(c,lw);nacht(c,lambda:f(c,lw));nach and nach(c,lw)
    return kam(n,z,cx,cy,g,sh,lz)
def zirp(c,x,y,lw,k=0,s=1.,cl='#F3EFD8',a=0.):
    """what it sounds like"""
    G=Tu(c,lw);c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    for i in(0,1,2): r=26+i*20;G.strich([(r*cos(w)+(3 if (j+k)%2 else -3)*cos(w),r*sin(w)+(3 if (j+k)%2 else -3)*sin(w)) for j,w in enumerate(np.linspace(-.7,.7,9))],lw/s*1.0,cl,(.3,.3),False)
    c.restore()
BL_,BR_,BO,BU=190.,830.,470.,800.
def lama_kopf_liegt(c,x,y,s,lw,k): c.save();c.translate(x,y);c.rotate(84);c.scale(s,s);lama_kopf(Tu(c,lw/s),0,0,0,1.,muetz=0,**k);c.restore()
def etage(c,lw,t,l={},kr={},leer_o=0,leer_u=0,atem=1):
    """two beds, one on top of the other"""
    G=Tu(c,lw);h=(6 if (t//16)%2 else 0)*atem
    for y,cl,cs in((BU,'#B98A92','#C9A0A4'),(BO,'#7F94B8','#94A8C8')):
        o=y==BO;G.form([(glatt([(BL_+8,y-26,0),(BR_-8,y-26,0),(BR_-8,y+16,0),(BL_+8,y+16,0)]),'#E3E4F0')]);G.form([(glatt([(BR_-190,y-58),(BR_-110,y-74),(BR_-30,y-62),(BR_-16,y-36),(BR_-40,y-22,0),(BR_-190,y-22,0),(BR_-204,y-40)]),'#F2F0F6')])
        if o and not leer_o:
            [lama_bein(G,[(BL_+90,y-46+v),(BL_+20,y-44+v),(BL_-48,y-42+v)],90,0) for v in(-6,12)];x,yy=BR_-96,y-66;G.form([(schlauch([(BR_-330,y-52),(BR_-230,y-54),(BR_-150,y-58)],[30,24,20]),LA)]);lama_kopf_liegt(c,x,yy,.42,lw,{'px':-.8,'py':0.,'lid':1.,**l})
            G.form([(glatt([(BL_+40,y-24,0),(BL_+50,y-70),(BL_+190,y-92-h),(BR_-330,y-104-h),(BR_-262,y-84),(BR_-248,y-24,0)]),cl)],[(pfad([(u,y-200),(u+22,y-200),(u+26,y),(u-4,y)]),cs) for u in range(int(BL_)+30,int(BR_)-240,64)]);G.strich([(BL_+150,y-70),(BL_+220,y-60),(BL_+300,y-72)],lw*.65)
        elif not o and not leer_u:
            x=BR_-110;q={'px':0.,'py':-.6,'lid':1.,**kr};G.form([(glatt([(x-84,y-20,0),(x-86,y-66),(x-60,y-96),(x-30,y-100),(x,y-92),(x+32,y-98),(x+62,y-88),(x+80,y-54),(x+76,y-20,0)]),KRO)]);auge(G,x-32,y-92,25,q['px'],q['py'],q['lid'],0,KRO,pu=.19);auge(G,x+22,y-92,26,q['px'],q['py'],q['lid'],0,KRO,pu=.19);G.strich([(x+58,y-50),(x+30,y-40),(x-10,y-42)],lw*.8)
            G.form([(glatt([(BL_+60,y-24,0),(BL_+80,y-50),(BL_+220,y-70),(BR_-330,y-130-h),(BR_-220,y-120-h),(BR_-186,y-60),(BR_-180,y-24,0)]),cl)],[(pfad([(u,y-200),(u+22,y-200),(u+26,y),(u-4,y)]),cs) for u in range(int(BL_)+30,int(BR_)-160,64)])
        elif (o and leer_o) or (not o and leer_u): G.form([(glatt([(BL_+40,y-24,0),(BL_+60,y-52),(BL_+200,y-60),(BL_+330,y-88),(BL_+380,y-60),(BL_+300,y-22,0)]),cl)],[(pfad([(u,y-200),(u+22,y-200),(u+26,y),(u-4,y)]),cs) for u in range(int(BL_)+30,int(BL_)+380,64)])
        G.form([(glatt([(BL_-6,y+10,0),(BR_+6,y+10,0),(BR_+6,y+44,0),(BL_-6,y+44,0)]),HOLZ)])
    for x in(BL_-14,BR_-14): G.form([(glatt([(x,300,0),(x+14,288),(x+28,300,0),(x+30,1040,0),(x-2,1040,0)]),HOLZ)])
    [G.form([(schlauch([(BR_-250,y),(BR_-140,y-2)],8),HOLZD)]) for y in range(560,1010,86)];[G.form([(schlauch([(x,490),(x-4,1046)],9),HOLZ)]) for x in(BR_-250,BR_-140)]
MX_,MY_=1560.,240.
def leucht(t,i): return int(((t//10)+i*7)%5!=0)
def fenster(c,lw,an): an and Tu(c,lw).form([(pfad([(462,492),(678,489),(680,668),(460,671)]),'#F7DF8E')],lw=lw*.9)
# ------------------------------------------------------------------ 1 ten o'clock
def s1(T):
    t=two(T);AUS=34
    def n(c,lw):
        if T<AUS: fenster(c,lw,1);G=Tu(c,lw);G.strich([(570,490),(571,670)],lw*.9,spitz=(1,1))
        mond(c,MX_,MY_,.50,lid=1.,blase=.9 if (T//22)%2 else .45,lw=lw);[lampe(c,x,y,.8,leucht(t,i),lw,fl=(t//2)%2) for i,(x,y) in enumerate(((1330,700),(1740,640),(2230,560)))]
    return nk('nachtwiese',.86,1190,640,lambda c,lw:None,nach=n)
# ------------------------------------------------------------------ 2 and then this
def haken(c,lw): G=Tu(c,lw);muetze(G,1806,436,.62,14);muetze(G,1872,428,.36,-10)
def zimmer_(T,t,f,z=.95,cx=1090,cy=620,zi=0,sh=(0,0),nach=None):
    def g(c,lw): f(c,lw)
    def n(c,lw): (zi and zirp(c,1000,430,lw,t//2,1.4,a=180)) ;nach and nach(c,lw)
    return nk('kammer',z,cx,cy,g,sh,n)
def s2(T):
    t=two(T);A1=32;A2=66;auf=T>=A1+10;q=Sp(dict(lid=1.,px=-.8,py=0.),[(A1+10,dict(lid=0.),1),(A1+20,dict(lid=.25),2)]).at(t);b=Sp(dict(lid=1.,px=0.,py=-.6),[(A1+13,dict(lid=0.),1),(A1+24,dict(lid=.3),2),(A2+6,dict(px=.9,py=-.3,lid=.1),2)]).at(t)
    return zimmer_(T,t,lambda c,lw:(haken(c,lw),etage(c,lw,t if not auf else 0,q,b)),zi=int(A1<=T<A1+9 or A2<=T<A2+9))
# ------------------------------------------------------------------ 3, 4, 5 what one can do about it
def bild_bett(f,sh=(0,0)): return nk('bett',1.02,1050,560,f,sh,lz=.3)
def s3(T):
    t=two(T);k=Sp(dict(px=0.,py=0.,lid=.3,unten=.10,cu=0.,br=0.,a=0.),[(12,dict(px=-.9,lid=.05,br=5.),2,'pop'),(26,dict(px=0.,lid=.5,br=0.),2),(36,dict(px=-.9,lid=.12,unten=.2,cu=-.8),2)]).at(t);return bild_bett(lambda c,lw:bett_lama(c,k,lw=5.2))
def s4(T):
    t=two(T);k=Sp(dict(px=.9,py=-.1,lid=.25,cu=-.2,br=0.),[(10,dict(lid=0.,br=6.),2,'pop'),(22,dict(px=0.,py=.1,lid=.5,br=0.,cu=-.7),2),(32,dict(lid=.2,px=.9),2)]).at(t);return bild_bett(lambda c,lw:bett_kroete(c,k,lw=5.2))
SM=[0,28,56,78,108,140,166]
def s5(T):
    t=two(T);i=int(np.searchsorted(SM,T,'right')-1);v=T-SM[i]
    if i==0: return bild_bett(lambda c,lw:bett_lama(c,dict(px=(-.9 if v>16 else 0.),py=0.,lid=.55 if v<14 else .1,br=-6.,an=-1.,cu=-1.,unten=.1),'ohr',lw=5.2))
    if i==1: return bild_bett(lambda c,lw:bett_kroete(c,dict(px=0. if v<16 else .9,py=.1,lid=.55 if v<14 else .1,cu=-.9,br=-3.,an=-1.),arme='ohr',lw=5.2))
    if i==2:                                                     # it gets later
        def f(c,lw): G=Tu(c,lw);G.f(ell(1380,300,39),'#D8D4E0');[G.strich([(1380,300),(1380+l*sin(a),300-l*cos(a))],lw*w,spitz=(1,1)) for a,l,w in((v*.9,31,1.),(v*.9/12.+.9,21,1.5))];G.form([(ell(1380,300,4),SW)])
        return nk('kammer',4.2,1330,330,f)
    if i==3:                                                     # the short one's good for something
        def f(c,lw):
            G=Tu(c,lw);kissen(G,1050,330,390,230);k=dict(px=0. if v<18 else .7,py=.1,lid=.5 if v<18 else .2,cu=-1.,unten=.12);c.save();c.translate(1050,560);c.scale(2.,2.);g=Tu(c,lw/2.);lama_kopf_f(g,0,0,0,1.,hals=(glatt([(-46,70,0),(-52,150),(-70,330,0),(70,330,0),(52,150),(46,70,0)]),pfad([(-28,40),(28,40),(38,340),(-38,340)])),muetz=0,pony_=26.,**k);c.restore()
            kroete_sitz(c,1050,376,1.05,0,lw=lw,muetz=0,px=0. if v<18 else -.7,py=.6,lid=.5,cu=-.8,be=[[(-90,-30),(-150,20),(-140,90),(-112,150)],[(90,-30),(150,20),(140,90),(112,150)]],fa=(-60,60),al=[(-110,-60),(-200,-10),(-214,90),(-168,160)],ar=[(110,-60),(200,-10),(214,90),(168,160)],hr='haengt');decke(G,940,'#7F94B8','#94A8C8')
        return bild_bett(f)
    if i==4:
        def f(c,lw):                                               # or one just isn't there
            G=Tu(c,lw);kissen(G,1050,330,390,230);[G.form([(glatt([(x-34,420,0),(x-40,250),(x,150),(x+36,260),(x+34,420,0)]),LA)],[(glatt([(x-14,420),(x-18,260),(x,190),(x+16,270),(x+14,420)]),'#DDAE96')]) for x in(980,1120)];decke(G,390+(10 if (v//8)%2 else 0),'#7F94B8','#94A8C8',hoch=60)
            if v>=12: G.f(glatt([(960,520,0),(1050,500),(1150,522,0),(1050,548)]),'#2A2E48');[auge(G,x,520,15,(-.9 if v<20 else .9),0,.3,0,LA) for x in(1020,1066)]
        return bild_bett(f)
    k=.3+.7*lin(0,16,v)
    def g(c): nah_kroete(c,.10,.6*(1 if v>10 else -1)*0+0.,0.,3*sin(T*2.7)*k,t=t);G=Tu(c,5.4);[G.clip(ell(X,Y,R),lambda:adern(G,X,Y,R,1.5*k,int(X)+4)) for X,Y,R in((560,430,322),(1370,400,346))]
    return kam('glut2',1.,960,540,lambda c,lw:nacht(c,lambda:g(c)),lz=1)
# ------------------------------------------------------------------ 6 enough
def s6(T):
    t=two(T);AU,RU,WEG=12,16,36;zu_=T>=WEG
    def f(c,lw):
        etage(c,lw,0,{'lid':.1},{'lid':.1,'px':.9},leer_o=int(T>=AU),leer_u=int(T>=AU));G=Tu(c,lw);T<RU+16 and haken(c,lw)
        if AU<=T<AU+3: wisch(G,[(700,410),(690,300),(640,190)],[34,60,40],LA);wisch(G,[(720,740),(700,650),(690,600)],[60,74,40],KRO)
        elif T<RU+12 and T>=AU: k=1.05-.05*lin(AU+3,AU+8,T);lama_f(c,560,BO-20,.44*k,dict(px=0,py=0,lid=0.,br=12.,cu=-1.,pony_=14.,muetz=0,mund=.3),lw=lw,al=[(-64,-236),(-130,-200),(-150,-120),(-110,-50)]);kroete_sitz(c,620,BU-30,.52*k,0,lw=lw,px=0,py=0,lid=0.,br=12.,cu=-1.,muetz=0,ar=KB['ar'],hr='haengt')
        elif AU<=T<WEG: v=(T-RU-12)/8.;wisch(G,[(640,1000),(1100,900),(1560,960),(1960,960)][:2+int(v*3)],[30,90,110,60][:2+int(v*3)],LA);wisch(G,[(520,1030),(1000,980),(1500,1010),(1900,1010)][:2+int(v*3)],[20,70,84,40][:2+int(v*3)],KRO)
        if T>=RU+16: G=Tu(c,lw);w=lerp(238,60+22*sin((T-WEG)*.7)*math.exp(-max(0,T-WEG)*.08),lin(RU+16,RU+19,T));G.form([(pfad([(2006,276),(2244,273),(2246,956),(2004,956)]),'#6A7AA8')],[(pfad([(1990,800),(2260,790),(2260,960),(1990,960)]),'#7C9C98')]);G.form([(glatt([(2246,273,0),(2246-w,273+50,0),(2246-w,956+64,0),(2246,956,0)]),'#7F92B0')])
    return zimmer_(T,t,f,zi=int(T<9),sh=ruck(T,AU,9,.35),z=.88,cx=1165,cy=622)
# ------------------------------------------------------------------ 7 nobody hears us
def s7(T):
    t=two(T);ST=[0,9,18,27,36,45,78,87,96];n=sum(T>=s for s in ST);frei=54<=T<78 or T>=104;u=n%2;x=990+n*74;zi=not frei
    w=2.4*sin(T*1.7) if 58<=T<78 else 0;SP=any(s<=T<s+2 for s in ST[1:])
    def f(c,lw):
        G=Tu(c,lw);lq=dict(h_px=-.8,h_py=.6,h_lid=.35) if not frei else dict(h_px=-.9,h_py=-.1,h_lid=0.,h_br=10.);kq=dict(px=.9,py=.3,lid=.3) if not frei else dict(px=.9,py=-.1,lid=0.,br=8.)
        if SP: lq['sq']=1.08;kq['sq']=1.07
        if T>=112: kq.update(ar=[(110,-118),(190,-140),(240,-190),(300,-230)],hr='zeig',har=-.35,lid=.1)
        lama_schleich(c,x-330+w,1090,.60,u,lw,fl=1,**lq);kroete_schleich(c,x+20-w*.7,1112,.66,1-u if T<104 else 0,lw,**kq)
        a=(x+20+.66*(20 if (1-u) else 60),1112-.66*(178+(0 if u else 10)));glas(c,x+20-.66*150,1112-.66*150,.62,-16,lw)
    def nn(c,lw): [lampe(c,x_,y,.8,leucht(t,i),lw,fl=(t//2)%2) for i,(x_,y) in enumerate(((1560,600),(1930,680)))];zi and zirp(c,2010,1010,lw,t//2,1.6,a=180)
    return nk('nachtwiese',1.05,1290,770,f,nach=nn)
# ------------------------------------------------------------------ 8 there he is
def s8(T):
    t=two(T);R1,R2=36,44;u=EA['soft'](lin(R1,R1+14,T));v=EA['soft'](lin(R2,R2+14,T));bo=(-1,0,1,0)[(t//4)%4]
    def f(c,lw):
        if u>0: kroete_sitz(c,600,lerp(1700,1240,u),1.45,0,lw=lw,dr=.6,px=1.,py=-.1,lid=.35 if T<66 else 0.,br=0. if T<66 else 6.,ar=KB['ar'],hr='haengt')
        if v>0: c.save();c.translate(1660,lerp(1900,1330,v));c.scale(1.35,1.35);g=Tu(c,lw/1.35);lama_kopf_f(g,0,-340,4,1.,dr=-.7,px=-1.,py=-.1,lid=.35 if T<70 else .05,hals=(schlauch([(0,-280),(20,-100),(40,200)],[46,54,70]),pfad([(-50,-300),(20,-300),(50,200),(-40,200)])));c.restore()
        grille(c,1110,676,1.12,bo=bo,kopf=(4 if bo>0 else -3),lid=1. if (T//30)%2==0 else .5,px=-.6,lw=lw)
    return nk('halme',.94,1110,600,f,nach=lambda c,lw:zirp(c,1230,420,lw,t//2,1.5,a=-30))
# ------------------------------------------------------------------ 9 got him
def s9(T):
    t=two(T);SL=6;q=Sp(dict(lid=0.,px=0.,py=0.,br=10.,ohne=0,cu=-1.),[(22,dict(lid=.5,br=0.,px=.6,cu=.6),2),],).at(t);sp=T>=28;bo=(-1,0,1,0)[(t//4)%4] if sp else 0
    K=Sp(dict(px=1.,py=-.2,lid=.1,cu=.3),[(40,dict(px=1.,py=-.9,lid=.4,cu=.8),2),(54,dict(px=1.,py=-.2),2)]).at(t);L=Sp(dict(px=-1.,py=.1,lid=.1,cu=.3),[(42,dict(px=-1.,py=.7,lid=.4,cu=1.2),2),(48,dict(a=8.),2),(51,dict(a=0.),2),(56,dict(a=8.),2),(59,dict(a=0.),2)]).at(t);a_=L.pop('a',0.)
    def f(c,lw):
        G=Tu(c,lw)
        if T<SL:
            v=(T+1)/6.;grille(c,1110,676,1.12,bo=0,lid=0.,br=12.,px=-1.,py=-1.,lw=lw);P=[(120,1180),(420,560),(820,300),(1090,420)];k=max(2,int(1+v*4));wisch(G,P[:k],[90,150,120,70][:k],KRO,5);X,Y=P[:k][-1];glas(c,X+40,Y+190-100*(1-v),1.45,-40*(1-v),lw,deckel=0);k>2 and (auge(G,X-120,Y-40,44,1.,.5,0,0,KRO),auge(G,X-36,Y-60,48,1.,.5,0,0,KRO))
        else:
            kroete_sitz(c,640,1250,1.45,0,lw=lw,dr=.8,**K,al=KB['al'],ar=[(134,-122),(220,-170),(270,-330),(196,-446)],hr='flach',har=-.2,sq=1-.2*math.exp(-(T-SL)*.4));c.save();c.translate(1660,1330);c.scale(1.35,1.35);g=Tu(c,lw/1.35);lama_kopf_f(g,0,-340,4+a_,1.,dr=-.7,hals=(schlauch([(0,-280),(20,-100),(40,200)],[46,54,70]),pfad([(-50,-300),(20,-300),(50,200),(-40,200)])),**L);c.restore()
            c.save();c.translate(1110,676);c.rotate(180);c.scale(1.5,1.5);c.restore();glas(c,1110,690,1.62,0,lw,drin=lambda:grille(c,0,-8,.70,bo=bo,lw=lw/1.62,**{**q,'spielt':1}),deckel=0);Tu(c,lw).form([(glatt([(1012,316,0),(1208,316,0),(1210,330,0),(1010,330,0)]),'#DCE8F0')])
            if T<SL+5: [G.strich([pol((1110,560),g_,300+14*(T-SL)),pol((1110,560),g_,380+30*(T-SL))],lw*1.2) for g_ in np.linspace(-2.8,-.3,7)]
    return nk('halme',.94,1110,600,f,ruck(T,SL,16,.3))
# ------------------------------------------------------------------ 10 finally
def s10(T):
    BU_=58;t=two(T) if not BU_-1<=T<BU_+6 else T
    k=Sp(dict(px=0.,py=0.,lid=.4,cu=1.,br=0.,unten=0.,mund=0.,pony_=26.,wind=0.),[(14,dict(lid=.7),4),(26,dict(lid=1.,cu=1.4),4),(BU_,dict(lid=0.,cu=-1.,br=16.,pony_=8.,mund=.7),1,'lin'),(BU_+8,dict(mund=0.,lid=.05),3),(BU_+16,dict(px=-.9),2)]).at(t);h=60*math.exp(-(T-BU_)*.16)*abs(cos((T-BU_)*.55)) if T>=BU_ else 0
    def f(c,lw):
        bett_lama(c,k,lw=5.2,ky=430-h*1.6,hoch=h*2)
        if BU_<=T<BU_+7: G=Tu(c,5.2);[G.strich([pol((1050,480),g,430+16*(T-BU_)),pol((1050,480),g,560+30*(T-BU_))],7.) for g in np.linspace(0,2*pi,13)[:-1]]
    return bild_bett(f,ruck(T,BU_,30,.13) if T>=BU_ else (0,0))
# ------------------------------------------------------------------ 11 what on earth
def s11(T):
    t=two(T);b=T%12<3;q=Sp(dict(px=0.,py=0.,lid=.3,br=0.,mund=0.),[(14,dict(px=.9,lid=0.,br=8.),2,'pop'),(30,dict(mund=.6,br=12.),3,'pop')]).at(t);auf=EA['pop'](lin(0,6,T))
    def f(c,lw):
        G=Tu(c,lw);c.save();c.clipPath(pfad([(462,300),(678,300),(680,669),(460,669)]) if 0 else pfad([(462,492),(678,489),(680,669),(460,671)]),skia.ClipOp.kIntersect,True);G.f(pfad([(440,470),(700,470),(700,690),(440,690)]),'#4A4460');c.save();c.translate(620,lerp(760,612,auf));c.scale(.40,.40);lama_kopf_f(Tu(c,lw/.40),0,0,0,1.,muetz=0,hals=(schlauch([(0,60),(0,200),(0,400)],[46,50,60]),pfad([(-28,40),(28,40),(30,400),(-30,400)])),**q);c.restore();kroete_sitz(c,520,lerp(820,706,auf),.40,0,lw=lw,muetz=0,ar=KB['ar'],hr='haengt',**{**q,'mund':q['mund']*.7});c.restore()
        G.form([(glatt([(452,480,0),(452,680,0),(340,700,0),(342,462,0)]),'#C2B2B8')]);[G.strich([(x,470+(452-x)*-.10),(x,690+(452-x)*.12)],lw*.7,spitz=(1,1)) for x in(378,416)];[G.strich([(x,470-(x-690)*.10),(x,690+(x-690)*.12)],lw*.7,spitz=(1,1)) for x in(728,764)] if 0 else None;G.form([(glatt([(690,478,0),(690,680,0),(800,700,0),(798,460,0)]),'#C2B2B8')]);[G.strich([(x,474-(x-690)*.12),(x,684+(x-690)*.12)],lw*.7,spitz=(1,1)) for x in(728,764)];glas(c,480,694,.26,0,lw,deckel=0);G.form([(glatt([(500,694,0),(536,692,0),(536,686,0),(500,688,0)]),'#C98A6C')],lw=lw*.8)
    return nk('nachtwiese',2.9,580,560,f,(0,3. if b else 0))
# ------------------------------------------------------------------ 12 oh
def ruecken(c,x,y,s,art,lw,hu=0.):
    """who's standing in front of one at a concert"""
    c.save();c.translate(x,y-hu);c.scale(s,s);G=Tu(c,lw/s)
    if art=='i': P=[(sin(a)*(110 if i%2 else 82),-110-cos(a)*(118 if i%2 else 88),0) for i,a in enumerate(np.linspace(-2.6,2.6,27))];G.form([(glatt([(-50,10,0)]+P+[(50,10,0)]),'#7E675B')]);[G.strich([(u,v),(u+3,v-20)],G.lw*.7) for u,v in((-50,-120),(-16,-160),(24,-150),(56,-110),(-34,-70),(10,-90),(44,-54),(-4,-40))]
    elif art=='m': [G.form([(ell(sg*40,-104,26,28),'#B3ACA8')]) for sg in(-1,1)];G.form([(glatt([(0,-116),(-38,-92),(-46,-40),(-34,10),(34,10),(46,-40),(38,-92)]),'#B3ACA8')]);G.form([(glatt([(-34,-92,0),(-40,-130),(-20,-170),(20,-176),(44,-150),(36,-90,0),(0,-104)]),'#E0BD6A')]);G.strich([(10,-6),(60,4),(84,-24),(110,-16)],G.lw*1.1,spitz=(1,.5))
    elif art=='w': G.form([(glatt([(0,-330),(-74,-306),(-100,-240),(-136,-150),(-148,-60),(-120,30),(120,30),(148,-60),(136,-150),(100,-240),(74,-306)]),'#A3908B')]);[G.strich([(u-16,v),(u,v+7),(u+16,v)],G.lw*.6) for u,v in((-60,-160),(50,-190),(-20,-90),(70,-80))]
    elif art=='s': G.form([(schlauch([(0,-128),(10,-230),(-8,-330),(0,-430)],[26,17,16,16]),'#E3AC9D')]);G.form([(glatt([(-34,-440),(-32,-480),(0,-498),(34,-480),(36,-440),(0,-420)]),'#E3AC9D')]);[G.strich([(u*.4,-486),(u,-520),(u*1.7,-528)],G.lw*.9,spitz=(1,.6)) for u in(-12,1,15)];G.form([(glatt([(0,-150),(-66,-140),(-112,-80),(-108,-14),(-50,28),(50,28),(108,-14),(112,-80),(66,-140)]),'#5E5468')])
    elif art=='a': [G.strich([(u,-120),(u*2,-160),(u*3.4,-164)],G.lw,spitz=(1,1)) for u in(-9,9)];G.form([(ell(0,-104,30,26),AM)]);G.form([(ell(0,-62,18,18),AM)]);G.form([(ell(0,-20,34,34),AM)])
    c.restore()
BUE=804.
def band_(c,lw,T,an=1,frz=0):
    """who's on. twelve pictures a beat"""
    b=T/12.;h=0 if frz else (6 if T%12<4 else 0);q=dict(lw=lw);b8=int(T//6)
    eule(c,2330,968,.92,zup=0 if frz else (b8%2),lid=.45 if not frz else 0.,py=0. if not frz else -1.,**q);kaefer(c,2050,792,.72,sl=0. if frz else float(b8%2),sr=1. if frz else float(1-b8%2),lid=.35 if not frz else 0.,py=0. if not frz else -1.,kopf=0 if frz else (6 if int(b)%2 else -6),**q)
    grille(c,1930,826-h,.86,bo=0 if frz else (-1,-.2,1,.2)[int(T//3)%4],kopf=0 if frz else (9 if int(b)%2 else -5),neig=0 if frz else (4 if int(b)%2 else -4),lid=(1. if int(b/2)%2 else .5) if not frz else 0.,px=-.6 if not frz else 0.,py=.1 if not frz else -1.,**q)
    G=Tu(c,lw);G.form([(glatt([(1560,1020,0),(1572,960,0),(1668,960,0),(1680,1020,0)]),'#B87C94')]);motte(c,1620,966,.74,arm_=.9 if frz else (1. if int(b)%2 else -1.),lid=1. if not frz else 0.,py=0. if not frz else -1.,flug=0 if frz else int(b)%2,**q)
def lampen(c,lw,t,aus=0):
    [lampe(c,x,y,1.05,int(i>=aus),lw,fl=(t//2+i)%2,px=.0) for i,(x,y) in enumerate(((1500,470),(1650,520),(1800,470),(1960,430),(2130,470),(2300,430),(2470,500)))]
PUB=((1330,1240,.86,'w'),(1560,1262,1.1,'i'),(1750,1262,1.15,'m'),(1900,1270,.8,'s'),(2070,1262,1.1,'a'),(2200,1262,1.1,'i'),(2380,1262,1.2,'a'),(2540,1262,1.15,'m'))
def pub(c,lw,T,frz=0,ohne=()): [ruecken(c,x,y,s,a,lw,0 if frz else (14 if (T%24<12)==(i%2==0) and T%12<7 else 0)) for i,(x,y,s,a) in enumerate(PUB) if i not in ohne]
def s12(T):
    t=two(T)
    return nk('nachtwiese',1.02,2020,742,lambda c,lw:(band_(c,lw,t),pub(c,lw,t)),(0,2 if T%12<2 else 0),nach=lambda c,lw:(lampen(c,lw,t),mond(c,1420,226,.42,lid=1.,blase=.8,lw=lw) if 0 else None))
# ------------------------------------------------------------------ 13 we live here
def s13(T):
    t=two(T);FU=48;tap=(T%12<5)
    if T<FU:
        x=min(1.,(T+1)/10.);k=Sp(dict(h_mund=0.),[(14,dict(h_mund=.8),2,'pop'),(20,dict(h_mund=.2),2),(24,dict(h_mund=.9),2),(30,dict(h_mund=.1),2),(34,dict(h_mund=0.,h_lid=.0,h_br=4.),2)]).at(t)
        def f(c,lw): lama_f(c,lerp(900,1290,EA['raus'](x)),1130,.60,dict(px=.8,py=-.1,an=-1.4 if T<34 else 0.,br=-4. if T<34 else 4.,lid=.2,dr=.6,muetz=0,cu=-1.2,mund=k['h_mund'],pony_=26.),steh=1,lw=lw,al=[(-64,-236),(-170,-250),(-190,-160),(-104,-110)],ar=[(64,-236),(170,-250),(190,-160),(104,-110)],hl='faust',hr='faust');kroete(c,lerp(1200,1560,EA['raus'](x)),1156,.72,lw=lw,dr=.8,muetz=0,px=1.,py=-.2,lid=.2,an=-1.4 if T<36 else 0.,br=-3.,cu=-1.,al=[(-120,-112),(-210,-150),(-220,-70),(-130,-50)],ar=[(120,-112),(210,-150),(220,-70),(130,-50)],hl='faust',hr='faust');ruecken(c,1750,1262,1.15,'m',lw,14 if T%24<12 else 0)
        return nk('nachtwiese',1.5,1400,902,f)
    def f(c,lw):                                                    # it's only the foot
        tk=dict(be=[[(-62,-20),(-70,20),(-66,46),(-64,66)],[(66,-20),(74,20),(70,46),(68,66)]],fa=(0,-26 if tap else 0));lama_f(c,1290,1130,.60,dict(pony_=26.,muetz=0),steh=1,lw=lw,fa=(0,-24 if T>=FU+14 and not tap else 0));kroete(c,1560,1156,.72,lw=lw,dr=.8,muetz=0,**tk)
    return nk('nachtwiese',4.4,1490,1096,f,lz=.8)
# ------------------------------------------------------------------ 14 well, if that's how it is
def tanz(c,lw,T,i0,x,y,s,wer):
    n=int(T//12);v=T%12;P=(TA if wer=='l' else TK)[(n+i0)%4];q=dict(P);sq=q.pop('sq',1.)*(1+(.10,.05)[int(v)] if v<2 else 1.);au=n%2
    if wer=='l': lama_f(c,x,y-(10 if v<3 else 0),s,dict(px=.4 if au else -.4,py=0.,lid=.45,mund=.6 if v<6 else .15,cu=1.,muetz=0,pony_=26.,wind=1. if au else -1.),steh=1,lw=lw,sq=sq,**q)
    else: kroete(c,x,y-(10 if v<3 else 0),s,lw=lw,sq=sq,px=.4 if au else -.4,py=0.,lid=.4,mund=.6 if v<6 else .15,cu=.8,muetz=0,**q)
def s14(T):
    t=two(T)
    if 60<=T<96:
        return nk('nachtwiese',3.0,1930,700,lambda c,lw:(kaefer(c,2050,792,.72,sl=float(int(T//6)%2),sr=float(1-int(T//6)%2),lw=lw),grille(c,1930,826-(6 if T%12<4 else 0),.86,bo=(-1,-.2,1,.2)[int(T//2)%4],kopf=12 if int(T/12)%2 else -8,neig=6 if int(T/12)%2 else -6,lid=1.,cu=1.2,lw=lw)),nach=lambda c,lw:lampen(c,lw,t))
    if T<60: return nk('nachtwiese',1.36,1460,860,lambda c,lw:(tanz(c,lw,T,0,1290,1130,.62,'l'),tanz(c,lw,T,1,1650,1150,.74,'k')))
    return nk('nachtwiese',1.02,1940,742,lambda c,lw:(band_(c,lw,t),tanz(c,lw,T,2,1160,1120,.62,'l'),pub(c,lw,t,ohne=(0,1)),tanz(c,lw,T,3,1390,1160,.70,'k')),(0,2 if T%12<2 else 0),nach=lambda c,lw:lampen(c,lw,t))
# ------------------------------------------------------------------ 15 there's somebody living upstairs
def s15(T):
    t=two(T);PL=26;b=T%12<3
    k=Sp(dict(lid=1.,px=0.,py=.6,br=0.,an=0.,cu=0.,unten=0.),[(PL,dict(br=10.),1),(PL+6,dict(lid=.55),2),(PL+14,dict(lid=.9),2),(PL+18,dict(lid=.35,br=-10.,an=-1.,cu=-1.2,unten=.1),2,'pop'),(PL+28,dict(py=1.,lid=.2),2)]).at(t);bl=(.9 if b else .6) if T<PL else 0
    def f(c,lw): mond(c,1090,640,1.42,blase=bl,lw=5.4,**k);PL<=T<PL+4 and [Tu(c,5.4).strich([pol((1190,700),g,60+14*(T-PL)),pol((1190,700),g,100+24*(T-PL))],5.4) for g in np.linspace(-2.6,2.6,7)]
    return kam('oben',.92,1100,620,f,(0,4 if b and T<PL else 0),lz=1)
# ------------------------------------------------------------------ 16 do you know what time it is
def s16(T):
    t=two(T);HA_=[14,24,34];frz=T>=HA_[0];last=max([h for h in HA_ if T>=h],default=None);MO_=56;ZU=106
    def besen(T):
        for h in HA_:
            if h-5<=T<h: return lerp(120,870,((T-h+5)/5.)**2)
            if h<=T<h+5: return lerp(870,560 if h!=HA_[-1] else -300,(T-h)/5.)
        return 560 if HA_[0]<T<HA_[-1] else -400
    y=besen(T);hu=26*math.exp(-(T-last)*.4)*abs(cos((T-last)*.7)) if last is not None else 0;m=EA['raus'](lin(MO_,MO_+8,T))*(1-EA['rein'](lin(ZU,ZU+8,T)))
    def f(c,lw):
        c.save();c.translate(0,-hu);band_(c,lw,t if not frz else 0,frz=int(frz));q=dict(TA[3]);qk=dict(TK[0]);[q.pop(n,None) for n in('sq',)];lid=dict(px=0.,py=-1.,lid=0.,br=10.,muetz=0)
        if not frz: tanz(c,lw,T,2,1160,1120,.62,'l');pub(c,lw,t,ohne=(0,1));tanz(c,lw,T,3,1390,1160,.70,'k')
        else: lama_f(c,1160,1120,.62,dict(pony_=26.,cu=-1.,**lid),steh=1,lw=lw,**{**TA[0],'hr':'offen'});pub(c,lw,0,1,ohne=(0,1));kroete(c,1390,1160,.70,lw=lw,cu=-1.,**{**TK[1],**lid})
        c.restore()
    def n(c,lw):
        lampen(c,lw,t if not frz else 0);G=Tu(c,lw)
        if y>-390: G.form([(schlauch([(1800,-200),(1796,y-60)],13),'#B98A5E')]);G.form([(glatt([(1764,y-70,0),(1828,y-70,0),(1866,y+20,0),(1838,y+8),(1812,y+26,0),(1790,y+8),(1764,y+22,0),(1726,y+16,0)]),'#E0BD6A')]);[G.strich([(1796,y-56),(1796+v,y+8)],lw*.6) for v in(-40,-12,18,48)]
        if last is not None and T<last+4: [G.strich([pol((1796,900),g,90+16*(T-last)),pol((1796,900),g,160+30*(T-last))],lw*1.3) for g in np.linspace(-3.0,-.1,7)]
        if m>0: mond(c,1960,lerp(-330,330,m),1.12,lid=.34,px=0.,py=.9,br=-10.,an=-1.,cu=-1.,lw=lw,unten=.08,al=[(-180,110),(-300,170),(-250,250),(-40,190)] if T<MO_+16 else [(-180,110),(-290,200),(-180,270),(-20,196)],hl='zeig',hal=-1.2)
    return nk('nachtwiese',1.02,1940,742,f,ruck(T,last,16,.35) if last is not None else (0,0),nach=n)
# ------------------------------------------------------------------ 17 sorry
def weg_(c,v,f):
    """down behind the stump"""
    if v>14: return
    c.save();c.clipPath(pfad([(1500,0),(2600,0),(2600,774),(1500,774)]),skia.ClipOp.kIntersect,True);c.translate(0,-70*sin(pi*min(1,v/6.))-30+max(0,v-4)**2*4.2);f();c.restore()
def s17(T):
    t=two(T);aus=int(max(0,(T-10)//5));ab=T>=16;u=(T//8)%2
    def f(c,lw):
        d=max(0,T-16)*7.;Tu(c,lw).form([(glatt([(1560,1020,0),(1572,960,0),(1668,960,0),(1680,1020,0)]),'#B87C94')])
        eule(c,2330+d*1.3,968,.92,lid=.5,px=1.,lw=lw) if d<500 else None;T<30 and kaefer(c,2050,792+max(0,T-20)**2*2.,.72,sl=0,sr=0,lid=.4,lw=lw) if 0 else None
        for i,(x,y,s,a) in enumerate(PUB): i>1 and ruecken(c,x+d*(1. if i%2 else 1.4),y,s,a,lw,8*((T//6+i)%2) if ab else 0)
        if T<54: q=dict(px=-.4 if T>36 else 0.,py=-.6 if T<36 else 0.,lid=.1 if T<36 else .45,muetz=0);lama_f(c,1160,1120,.62,dict(pony_=26.,cu=-.6,**q),steh=1,lw=lw,**(TA[0] if T<34 else {}));kroete(c,1390,1160,.70,lw=lw,cu=-.6,**{**(TK[1] if T<38 else {}),**q,'px':.4 if T>38 else 0.})
        grille(c,1930-d*.0,826,.86,ohne=0,lid=.5,px=.8 if T>30 else 0.,py=-.8 if T<30 else 0.,lw=lw) if T<32 else weg_(c,T-32,lambda:grille(c,1930,826,.86,lid=.5,px=.8,lw=lw));motte(c,1620+d*2,966-d*2.2,.74,lid=.4,flug=(T//2)%2,lw=lw) if d<420 else None;kaefer(c,2050,792,.72,sl=0,sr=0,lid=.4,py=-.7,lw=lw) if T<22 else weg_(c,T-22,lambda:kaefer(c,2050,792,.72,sl=0,sr=0,lid=.4,px=.8,lw=lw))
    return nk('nachtwiese',1.02,1940,742,f,nach=lambda c,lw:lampen(c,lw,t,aus))
# ------------------------------------------------------------------ 18 it's very quiet
def s18(T):
    t=two(T)
    if T<44: k=Sp(dict(px=0.,py=0.,lid=1.,cu=.4,unten=0.),[(16,dict(lid=.0),1),(22,dict(lid=.3,cu=0.),2),(32,dict(px=-.9,unten=.12),2)]).at(t);return bild_bett(lambda c,lw:bett_lama(c,k,lw=5.2))
    if T<82: v=T-44;k=Sp(dict(px=0.,py=0.,lid=.3,cu=-.2),[(12,dict(px=.9),2),(24,dict(px=0.,py=-1.,lid=.1),2)]).at(two(v));return bild_bett(lambda c,lw:bett_kroete(c,k,lw=5.2))
    v=T-82;AN=34;SC=52;zi=v>=AN+6 and ((v-AN)//10)%2==0;l=Sp(dict(lid=.1,px=-.8,py=0.),[(16,dict(px=.2,py=1.),2),(SC,dict(lid=1.),1)]).at(two(v));b=Sp(dict(lid=.1,px=0.,py=-.6),[(18,dict(px=.7,py=-1.),2),(SC,dict(lid=1.),1)]).at(two(v));q=Sp(dict(lid=.5,px=0.,py=0.,cu=0.,br=0.),[(20,dict(px=-.9,lid=.4),2),(28,dict(lid=.75,br=6.),2),(AN,dict(lid=1.,br=0.,cu=.8),2)]).at(two(v))
    def f(c,lw): etage(c,lw,two(v) if v>=SC else 0,l,b);grille(c,BR_+190,596,.62,bo=(-1,0,1,0)[(two(v)//4)%4] if v>=AN+6 else 0,lw=lw,**q)
    return zimmer_(T,t,f,z=1.12,cx=900,cy=640,nach=lambda c,lw:zi and zirp(c,BR_+250,470,lw,t//2,.9,a=-30))
# ------------------------------------------------------------------ 19 not for everybody
def s19(T):
    t=two(T);W1=24;WO=62;EN=100
    k=Sp(dict(lid=1.,px=0.,py=.5,br=0.,an=0.,cu=0.,unten=0.),[(W1,dict(lid=.3,py=0.),1),(W1+12,dict(lid=.5,py=0.,cu=-.6,unten=.12),2),(W1+22,dict(py=.9),2),(W1+30,dict(py=0.,lid=.55),2)]).at(t);w=EA['pop'](lin(WO,WO+7,T)) if T>=WO else 0
    if T>=EN: return np.zeros((1080,1920,3),np.uint8)
    def f(c,lw): zi=T<WO and (T//10)%2==0;mond(c,1090,640,1.42,lw=5.4,wolke=min(1.,w)*.999 if w else 0,blase=0. if T>=6 else 0.,**k);zi and zirp(c,250,1080,5.4,t//2,1.6,a=-40)
    return kam('oben',.92,1100,620,f,lz=1)
SZ=[(s1,96),(s2,92),(s3,52),(s4,44),(s5,194),(s6,56),(s7,132),(s8,88),(s9,68),(s10,94),(s11,60),(s12,96),(s13,84),(s14,168),(s15,60),(s16,120),(s17,58),(s18,166),(s19,112)]
def setz():
    H.SZ=SZ;H.AB=np.concatenate([[0],np.cumsum([n for _,n in SZ])]).astype(int);H.N=int(H.AB[-1])
setz()
if __name__=='__main__': H.main('nacht',os.path.abspath(__file__))
