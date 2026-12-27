"""BOTH SIDES. a card has two halves"""
from pg4 import *
import pa_cast as _pc
from pl_bg import by,BKY
def e1():
    """home! and then rather more of it"""
    UPS,LD,TO,TH,PU=22,46,72,104,214; d=250; K=.50; MX,SX=1060,760
    def f(i):
        sk=gl(i,(0,760),(24,740),(88,20),(108,0),(130,-40),(200,-250),(PU,-262),(d,-250)); c=C(gl(i,(0,1060),(LD,1020),(d,1000)),gl(i,(0,540),(130,560),(176,450),(d,430)),gl(i,(0,1.0),(LD,1.08),(150,1.10),(184,1.02),(d,1.10)),0,tuple(a+b for a,b in zip(shake(i,LD,10),shake(i,UPS,8)))); G=coast(c,None,i,sk,rows=(0,1,2)) if sk>0 else coast(c,None,i,sk*.45,dry=False,rows=(0,1,2)); G=np.ascontiguousarray(G)
        fl=S((i-UPS)/float(LD-UPS)); wl=930+sk if sk<0 else 2000                    # how high the water stands at the pier
        ma=flyto(max(0,(i-UPS)/float(LD-UPS)),(1700,1500),(MX,DECK),760); sa=flyto(max(0,(i-UPS-4)/float(LD-UPS)),(1740,1500),(SX,DECK),820); bo=6*math.sin(i*.1); flo=min(0,sk+150) if sk<-150 else 0; x,y=ma if i<LD else (MX,DECK+flo+bo*(flo<0)); climb=S((i-168)/12.)
        r=-300*(1-fl) if i<LD else 0
        M_=Mo(x,y,K,r,1); thr=S((i-TO+10)/6.)*(1-S((i-TO-8)/8.)); pul=S((i-PU+6)/5.)*(1-S((i-PU-16)/8.))
        m=P(MH,eyes=T(i,(0,ey(.4,-.6,.0)),(LD,ey(.8,.2,.1)),(LD+14,ey(.8,-.1,.3)),(TO,ey(.9,.5,.3)),(112,ey(.8,.1,.35)),(136,ey(.4,1.,.2)),(150,ey(.9,-.1,.05)),(184,ey(.2,-.9,.1)),(PU-14,ey(.8,.6,.3)),(PU+6,ey(.9,-.2,.2))),x=T(i,(0,dict(m='o',br=(14,0))),(LD+10,dict(m='smile',cheek=.7)),(138,dict(m='tight')),(152,dict(m='wob',br=(12,8))),(186,dict(m='tight',cheek=1.)),(PU,dict(m='grin',br=(2,-14)))))
        hx,hy=(x+150,y-250) if i<TO-8 else (x+150+60*thr,y-250-120*thr) if i<TO+14 else (x+150,y-250-70*pul)
        m=pose(m,M_.h(x-190,y-360,-110,'open',-1,1,60) if i<LD+6 else M_.h(x-40,y-520,-90,'open',-1,1,60) if climb>.4 else None,M_.h(x+190,y-360,-70,'open',1,1,60) if i<LD+2 else M_.h(hx,hy,-70 if thr>.3 else 60,'fist',1,1,60))
        sx,sy=sa if i<LD+4 else lp2((SX,DECK+min(0,sk+60)+bo),(x-14,y-560*1.0),climb); sr=260*(1-S((i-UPS-4)/float(LD-UPS))) if i<LD+4 else 0
        n=nn(eyes=T(i,(0,dict(px=-.4,py=-.4,up=.1)),(LD+12,dict(px=-.8,py=-.1,up=.35)),(112,dict(px=-.7,py=.0,up=.45)),(140,dict(px=-.6,py=.8,up=.15)),(160,dict(px=-.8,py=-.2,up=.1)),(188,dict(px=-.8,py=.6,up=.4)),(PU+4,dict(px=-.8,py=.4,up=.55))),mouth='shut')
        ttp=(i-TO)/20.; e_=S((i-TO)/20.)
        def Bk(s):
            pierd(s); 
            for q in range(5):
                w=(150,120,86,54,24)[q]; col=('#3f8a9c','#5fa4b4','#7fbcc4','#a4d0d4','#eaf6f8')[q]
                if UPS<=i<96: h=760*S((i-UPS)/9.)*(1-S((i-66)/26.)); s.shape([(1700-w*1.2,1300,1),(1700-w,1000-h*.4),(1700-w*.8,940-h),(1700,900-h-20*math.sin(i*.9+q)),(1700+w*.8,940-h),(1700+w,1000-h*.4),(1700+w*1.2,1300,1)],col,7 if q==0 else 0)
                if q==4 and h>60: [s.ell(1700+math.cos(j*1.05+i*.4)*(120+20*(j%2)),900-h+30*math.sin(j*1.7+i*.7)-(j%3)*18,34+8*math.sin(i*.8+j*2),30+8*math.sin(i*.8+j*2),'#f4fafb',6) for j in range(9)]
        def A_(s):
            i<LD+90 and i>=LD and (shd(s,x,DECK+4,110,c='#7a5a48'),climb<.1 and shd(s,sx,DECK+4,90,c='#7a5a48'))
            if i>=UPS:
                if climb<=0: sn(s,blink(i,n,70,126),sx,sy,.42,-1,sr,cosy_=False,sh=False)
                M_.d(s,blink(i,m,64,120,176,PU-4),FT if i>=LD else ((780,1040),(1040,1060)))
                if climb>0: sn(s,blink(i,n,PU-10),sx,sy,.42,-1,sr,cosy_=False,sh=False)
                if i<TO: X,Y=(hx+4,hy+70) if i>=LD else (x+230,y-300); plug(s,X,Y,.74,(8*math.sin(i*.2)) if i>=LD else 300*fl)
                elif ttp<1: X,Y=flyto(ttp,(hx,hy+60),(1480,980),260); plug(s,X,Y,.74,220*ttp)
                if i>=LD+2:
                    P_=[(hx,hy+6),(hx+60,hy+90+30*math.sin(i*.15)*(1-pul)),(1400,DECK-20+40*(1-pul)),(1480,970)] if i>=TO+6 else [(hx,hy+6),(hx+3,hy+36)]; chainl(s,P_,.7); m.get('ar') and M_.sl(s,m['ar'])
        def Fsh(s):                                             # everybody out
            for q,(x0,col,v) in enumerate(((SX+60,'#e8925a',9),(MX-60,'#8fc0d8',-12),(MX+20,'#e8c25a',13),(SX-20,'#d98aa6',-10),(MX+80,'#8fc08a',16))): t=i-92-q*4; 0<=t<30 and td_cast.fishy(s,x0+v*t,DECK-180-19*t+1.15*t*t,.42,-1 if v>0 else 1,t*12,i,dict(px=-.2,py=0,up=.1),c=col)
        G=pic(G,c.L(Bk),c.L(A_),c.L(Fsh)).a[:,:,:3]; G=np.ascontiguousarray(G); G=seaat(c,G,i,sk,'d',(3,))
        def Fr(s):
            spray(s,1700,930,i-UPS,1.8,22,3); spray(s,1480,940,i-TO-19,1.1,11,8); spray(s,1480,900,i-PU,1.2,14,9)
            if TH<=i<TH+10: [s.line([(1480+q*30,900-abs(q)*4),(1480+q*52,870-abs(q)*8)],6,0,0,c='#fefdf8') for q in(-2,-1,0,1,2)]
            if PU<=i<PU+9: burst(s,1480,880,90+(i-PU)*12,150+(i-PU)*20,11,.1,8)
            if i>184: 
                for q,(x0,k,col) in enumerate(((420,.5,'#e8925a'),(1360,.42,'#8fc08a'))): commuter(s,x0+30*math.sin(i*.04+q*2),wl+90+10*math.sin(i*.1+q),k,1 if q else -1,i,col,hat_=q==0,case_=q==0)
        return pic(G,c.L(Fr),vign(.2))
    return d,f
# ------------------------------------------------------------------ the card
FUL,NOR,EMP=122,262,440
def halfw(up,lev,i,flow=0.,who=None,tint=None,inpipe=0.,ex=None,pl=0.,plugx=None,wh=None,ch=1,chend=None,hatl=0.):
    """one half, in its own right way up: 1920 x 540. lev: where the water stands. flow>0: it's running out. pl: how far the plug is lifted. who(s): the ones on the pier"""
    G=memo(('hf',up),lambda:np.vstack([im3('card' if up else 'cardo')[:540],np.zeros((540,1920,3),np.uint8)])).copy(); wc=(('#4f9ab0','#9ad0d8') if up else ('#5148a8','#a090e8')); xs=[x for x in range(-20,1961,20)]
    dip=lambda x:(26*flow*math.exp(-((x-960)/90.)**2)) if flow>0 else 0
    surf=[(x,lev+3.2*math.sin(x*.035+i*.16)+dip(x)) for x in xs]
    def Pp(s):                                                  # what is in the pipe
        if inpipe>.02: s.flat([(925,434),(995,434),(995,560),(925,560)],wc[0],int(235*inpipe)); [s.line([(936+q*16,(i*17*(1 if flow>0 else -1)+q*47)%130+420),(936+q*16,(i*17*(1 if flow>0 else -1)+q*47)%130+452)],5,1,1,c=wc[1]) for q in range(4)]
    def Wt(s):
        if lev<EMP-4:
            if lev<BKY+2: P_=surf+[(1960,540),(-20,540)]; B_=[(x,max(by(x),240 if (x<=470 or x>=1470) else 0)) for x in xs]; P_=surf+[(x,(212 if x<=440 or x>=1500 else by(x))+ (30 if x<=440 or x>=1500 else 2)) for x in xs[::-1]]
            else:
                L=[p for p in surf if by(p[0])>p[1]]
                if len(L)<2: return
                P_=L+[(x,by(x)+2) for x,_ in L[::-1]]
            s.flat(P_,wc[0],205); L2=P_[:len(surf)] if lev<BKY+2 else L; s.line(L2,9,0,0); s.line([(a,b+5) for a,b in L2],4.5,0,0,c=wc[1])
            for q in range(16): x=(q*127+i*(.5 if q%2 else -.4))%1000+470; y=lev+24+(q*53)%150; y<by(x)-16 and s.line([(x,y),(x+34,y-2)],4,1,1,c=wc[1])
    def Fg(s):
        s.shape([(396,226,1),(680,222,1),(680,236,1),(396,240,1)],'#c99a68' if up else '#7a7ad8',4.5); [s.shape([(x-5,238,1),(x+5,238,1),(x+6,by(x)+6,1),(x-6,by(x)+6,1)],'#8a6a58' if up else '#5a5ab0',4) for x in(520,652)]
        if wh is not None: X=1200 if up else 1200; y9=min(max(lev+22,60),by(X)-26); td_cast.whale(s,X,y9,.19,i,1,(3*math.sin(i*.12)) if lev<by(X)-60 else -5,wh,mouth='shut',tail=-10*math.sin(i*.3)); w_=3*math.sin(i*.12) if lev<by(X)-60 else -5; hx,hy=X-26,y9-37-hatl; s.shape([(hx-26,hy),(hx+26,hy),(hx+25,hy+6),(hx-25,hy+6)],'#3f3a52',4); s.shape([(hx-16,hy),(hx-15,hy-26),(hx+15,hy-26),(hx+16,hy)],'#3f3a52',4); s.line([(hx-15,hy-6),(hx+15,hy-6)],5,0,0,c='#c9584a')
    def Fr(s):
        if plugx is not None:
            y9=by(960)-4-plugx*1.; plug(s,960,y9,.44,3*math.sin(i*.5)*(plugx>4),20,c=RUB if up else '#5a4a78'); 
        who and who(s)
    tk=td_cast.tin_(tint) if tint else (None if up else td_cast.tin_((.90,.88,1.02)))
    return pic(G,Pp,(Fg,tk) if tk else Fg,(Fr,tk) if tk else Fr,Wt,ex).a[:540,:,:3]
def cardG(A,B): return np.vstack([A,B[::-1,::-1]])
def ours(i,lev,st,px=0,mug=0,ring=0.,sit=0,look=None):
    """the two of us, small. st: 'idle' 'pull' 'fist' 'swim' 'wave' 'still'"""
    K=.150; X,Y=600,224
    def w(s):
        y=min(Y,lev+52) if st=='swim' else Y; bo=4*math.sin(i*.22) if y<Y else 0; pu=abs(math.sin(i*.5)) if st=='pull' else 0; M_=Mo(X,y+bo,K,(-14*pu) if st=='pull' else 0,1); wv=5*math.sin(i*.9)
        e=dict(idle=ey(.9,.2,.3),pull=ey(.9,.3,.2),fist=ey(.9,.7,.15),swim=ey(.8,-.3,.0),wave=ey(.9,.2,.3),still=ey(.9,.1,.1))[st] if look is None else look; x_=dict(idle=dict(m='tight'),pull=dict(m='grin',br=(0,-20)),fist=dict(m='grin',br=(0,-24)),swim=dict(m='o',br=(14,0)),wave=dict(m='smile',cheek=.4),still=dict(m='tight'))[st]
        m=P(MH,eyes=e,x=x_); hx,hy=X+44,y+bo-70-22*pu; m=pose(m,M_.h(X-44,y+bo-110-wv*2,-110,'open',-1,1,26) if st=='swim' else M_.h(X-34,y-112-wv,-90,'fist',-1,1,26) if st in('fist','wave') else None,M_.h(hx,hy,20,'fist',1,1,26)); feet=FT if not sit else _pc.SITF
        chainl(s,[(hx,hy),(hx+90,hy+60),(880,by(880)-60 if px>4 else by(880)-30),(960,by(960)-20-px)],.34)
        S_=(X-96,y+bo if st=='swim' else Y); sn(s,nn(eyes=dict(px=-.8,py=.1,up=.3),mouth='shut'),S_[0],S_[1]-(0 if st!='swim' else 14),.135,-1,cosy_=False,sh=False)
        mm(s,X,y+bo+(0 if not sit else 0),K,1,m,feet,M_.r)
    return w
def theirs(i,lev,st,px=0,look=None):
    X,Y=612,224; k1,k2=.070,.300
    def w(s):
        y=min(Y,lev+24) if st=='swim' else Y; bo=4*math.sin(i*.22+1) if y<Y else 0; pu=abs(math.sin(i*.5+.6)) if st=='pull' else 0; j=6*abs(math.sin(i*.6)) if st=='fist' else 0; wv=4*math.sin(i*.9)
        with over_there():
            M_=Mo(X,y+bo-j,k1,-14*pu,1); e=dict(idle=ey(.9,.2,.3),pull=ey(.9,.3,.2),fist=ey(.9,.7,.15),swim=ey(.8,-.3,.0),wave=ey(.9,.2,.3),still=ey(.9,.1,.1))[st] if look is None else look; x_=dict(idle=dict(m='tight'),pull=dict(m='grin',br=(0,-20)),fist=dict(m='grin',br=(0,-24)),swim=dict(m='o',br=(14,0)),wave=dict(m='smile',cheek=.4),still=dict(m='tight'))[st]; hx,hy=X+22,y+bo-j-34-12*pu
            m=pose(P(MH,eyes=e,x=x_),M_.h(X-22,y+bo-j-54-wv,-100,'open' if st=='swim' else 'fist',-1,1,14) if st in('swim','fist','wave') else None,M_.h(hx,hy,20,'fist',1,1,14)); sn(s,nn(eyes=dict(px=-.8,py=.2,up=.35),mouth='shut'),X-150,(min(Y,lev+70) if st=='swim' else Y),k2,-1,cosy_=False,sh=False); mm(s,X,y+bo-j,k1,1,m,FT,M_.r)
        chainl(s,[(hx,hy),(hx+90,hy+60),(880,by(880)-60 if px>4 else by(880)-30),(960,by(960)-20-px)],.34)
    return w
SW=((26,112,0),(124,196,1),(206,264,0),(272,320,1),(326,364,0),(369,400,1),(404,430,0),(433,454,1))            # who pulls, from when to when
def levs(i):
    """a: how full it is up here, 0..1. the rest is over there"""
    a=1.
    for t0,t1,who in SW:
        u=S((i-t0-6)/float(t1-t0-6)); a=(1-u) if who==0 and i>=t0 else u if who==1 and i>=t0 else a
        if i<t1: 
            if i>=t0: return a,(1 if who==0 else -1)*min(1.,(i-t0)/8.)*(1 if i<t1-3 else .3),who
            return a,0,-1
    return a,0,-1
def lv(a): return EMP+(FUL-EMP)*a if a<.0 else (EMP+(NOR-EMP)*min(1,a*2) if a<.5 else NOR+(FUL-NOR)*(a-.5)*2)
def state(i,side):
    a,fl,who=levs(i); full=a if side==0 else 1-a; pre=[t0 for t0,t1,w in SW if w==side and t0-16<=i<t1]
    return 'pull' if pre and full>.45 else 'swim' if full>.62 else 'fist' if full<.25 else 'idle'
def pipefish(s,i,up):
    """the half past eight"""
    for n,(t0,t1,who) in enumerate(SW):
        if not t0<=i<t1+8: continue
        L=t1-t0
        for q in range(5 if L>50 else 3):
            t=(i-t0-6-q*L*.13)/(L*.62); col=('#e8925a','#8fc0d8','#e8c25a','#d98aa6','#8fc08a')[q]
            if not 0<=t<=1: continue
            out=(who==0)==up                                   # leaving this half?
            if out and t<.5: u=t*2; x=700+q*110+(960-700-q*110)*S(u); y=by(x)-70+(560-by(x)+70)*max(0,u*1.6-.6); commuter(s,x,y,.30,-1 if x<960 else 1,i,col,r=70*max(0,u*2-1)*(1 if x>=960 else 1),paper=q==2,case_=q!=2,up=.5)
            if not out and t>=.5: u=(t-.5)*2; x=960+((-1)**q)*(120+q*46)*S(u*1.2-.2); y=560-(560-330+q*8)*S(u*1.5); commuter(s,x,y,.30,1 if q%2 else -1,i,col,r=-70*(1-min(1,u*2)),paper=q==2,case_=q!=2,up=.5)
def e2():
    """there you are. no, please, after you"""
    d=462
    def f(i):
        a,fl,who=levs(i); la,lb=lv(a),lv(1-a); pa=26*abs(fl) if who==0 else 0; pb=26*abs(fl) if who==1 else 0; ip=1. if fl else 0
        gr_=dict(px=.6*math.sin(i*.5),py=.2,up=.35 if i<200 else .5)
        A=halfw(True,la,i,fl if fl>0 else 0,ours(i,la,state(i,0),pa),None,ip if fl>0 else ip,lambda s:pipefish(s,i,True),plugx=pa if who==0 else (18 if who==1 else 0),wh=gr_); B=halfw(False,lb,i,-fl if fl<0 else 0,theirs(i,lb,state(i,1),pb),None,ip,lambda s:pipefish(s,i,False),plugx=pb if who==1 else (18 if who==0 else 0))
        G=cardG(A,B); G=np.ascontiguousarray(G)
        t=[t0 for t0,_,_ in SW if t0<=i<t0+8]; sh=shake(i,t[0],5) if t else (0,0); z=gl(i,(0,1.),(200,1.0),(d,1.07)); M=np.float32([[z,0,960*(1-z)+sh[0]],[0,z,540*(1-z)+sh[1]]]); G=cv2.warpAffine(G,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
        def P_(s):
            for t0,_,w in SW:
                if t0<=i<t0+9: X,Y=(960,418) if w==0 else (960,662); burst(s,X,Y,56+(i-t0)*8,90+(i-t0)*14,9,.2,6)
        return pic(G,P_,vign(.14))
    return d,f
def refw(s,x,y,k=1.):
    """what a referee has"""
    lw=s.lw
    with s.at(x,y,-8,k): s.shape([(-34,-10,1),(-32,8,1),(4,8),(10,22),(30,28),(48,12),(46,-10),(28,-20),(0,-14,1)],'#c9d4de',7); s.ell(28,4,9,9,'#5a6270',5); s.line([(-8,-12),(6,-13)],6,0,0,c='#3a3f4c'); s.line([(-24,-3),(-6,-4)],4,1,1,c='#ffffff')
def e3():
    """stop"""
    WH,LO,CH,HK,TH,NO=20,64,104,150,196,226; d=262; K=.62; MX,SX=1130,760; Y0=DECK+150
    def f(i):
        c=C(gl(i,(0,960),(CH,980),(d,980)),gl(i,(0,600),(d,590)),gl(i,(0,1.12),(WH,1.16),(CH,1.26),(d,1.32)),0,shake(i,WH,7)); G=coast(c,None,i,0,dry=False,rows=(0,1,2)); G=seaat(c,np.ascontiguousarray(G),i,40,'d',())
        fr_=i<WH; M_=Mo(MX,Y0,K,-10+(3*math.sin(i*1.4) if fr_ else 0) if i<LO else 0,1); a9=S((i-CH+6)/8.)
        m=P(MH,eyes=T(i,(0,ey(.9,.3,.15)),(WH,ey(.6,.0,.0)),(WH+14,ey(-.9,.1,.05)),(LO+20,ey(-.8,.5,.3)),(CH+10,ey(-.7,.2,.2)),(HK+10,ey(-.5,.8,.3)),(TH+4,ey(-.8,.1,.1)),(NO,ey(-.8,.0,.3))),x=T(i,(0,dict(m='grin',br=(0,-20))),(WH,dict(m='o',br=(16,0))),(LO,dict(m='tight')),(TH,dict(m='o',br=(12,0))),(NO,dict(m='smile',cheek=.7))))
        hx,hy=MX+170,Y0-300; m=pose(m,None,M_.h(hx,hy,-10,'fist',1,1,60) if i<CH else M_.h(MX+130,Y0-200,60,'rest',1,1,60))
        sx=SX+20*S((i-LO)/10.); S_=Sn(sx,Y0-6,.60,0,-1); wh_=S((i-6)/6.)*(1-S((i-LO+10)/8.)); 
        # her: two fingers, then the end of the chain, then a fishhook, then the idea
        ch0=(MX-150,Y0-170); ex_,ey_=sx+190,Y0-240; ho=S((i-CH)/9.); 
        n=nn(eyes=T(i,(0,dict(px=-.8,py=-.1,up=.45)),(WH-4,dict(px=-.8,py=-.1,up=.98)),(WH+10,dict(px=-.8,py=-.1,up=.45)),(LO,dict(px=-.8,py=.4,up=.3)),(CH+6,dict(px=-.7,py=.2,up=.2)),(HK+8,dict(px=-.6,py=.1,up=.15)),(TH,dict(px=-.8,py=-.4,up=.2)),(NO,dict(px=-.7,py=.2,up=.4))),mouth='shut')
        if wh_>.4: n=P(n,af=S_.h(sx+84,Y0-250,-150,'pinch','af',1,60))
        elif i>=LO: n=P(n,af=S_.h(ex_-10,ey_+6-20*S((i-TH)/8.),-20,'fist','af',1,60),ab=S_.h(ex_+34+40*math.sin((i-HK)*.8)*(HK<=i<TH-6)*.4,ey_+30-20*S((i-TH)/8.),160,'pinch','ab',1,60) if i>=HK-8 else S_.h(sx+120,Y0-130,40,'rest','ab',1,60))
        up9=20*S((i-TH)/8.); 
        def A_(s):
            pierd(s,2400,Y0,400,-900); shd(s,MX,Y0+4,130,c='#7a5a48'); shd(s,sx,Y0+4,130,c='#7a5a48'); M_.d(s,blink(i,m,WH+30,LO+30,CH+40,NO+16),((820-30,1085),(980+30,1085)) if i<LO else FT)
            if i<LO+14: chainl(s,[(hx,hy),(hx+90,hy+60+8*math.sin(i*.3)),(hx+260,hy+220),(hx+520,hy+330)],1.); chainl(s,[(hx,hy),(hx-60,hy+90),(MX-60,Y0-30),(MX-170,Y0-8)],.95); m.get('ar') and M_.sl(s,m['ar'])
            sn(s,blink(i,n,LO+16,CH+30,NO-12),sx,Y0-6,.60,-1,cosy_=False,sh=False)
            if i>=LO+14:
                P_=[(ex_,ey_-up9),(ex_+60,ey_+120),(MX-60,Y0-10),(MX+240,Y0-6),(MX+520,Y0-40),(MX+820,Y0+90)]; chainl(s,P_,.95)
                if i>=HK: hx9,hy9=ex_-2,ey_-24-up9; s.line([(hx9,hy9+8),(hx9-4,hy9-46),(hx9-34,hy9-64),(hx9-58,hy9-40),(hx9-52,hy9-14)],14,0,0); s.line([(hx9,hy9+8),(hx9-4,hy9-46),(hx9-34,hy9-64),(hx9-58,hy9-40),(hx9-52,hy9-14)],7,0,0,c=MTL); s.line([(hx9-52,hy9-14),(hx9-34,hy9-28)],10,0,0)
            if wh_>.2: refw(s,sx+88,Y0-244+60*(1-wh_),1.)
            if WH-2<=i<WH+18: X,Y=sx+96,Y0-262; [s.line([(X+math.cos(a)*(40+(i-WH)*6),Y+math.sin(a)*(40+(i-WH)*6)),(X+math.cos(a)*(90+(i-WH)*12),Y+math.sin(a)*(90+(i-WH)*12))],9,1,1) for a in(-1.1,-.6,-.1,.4)]
            if TH<=i<TH+22: X,Y=sx+10,Y0-560-6*math.sin(i*.3); [s.line([(X+math.cos(a)*44,Y+math.sin(a)*44),(X+math.cos(a)*70,Y+math.sin(a)*70)],7,1,1) for a in np.linspace(-2.6,-.5,5)]; s.ell(X,Y,27,29,'#ffe27a',7); s.shape([(X-13,Y+24),(X+13,Y+24),(X+11,Y+44),(X-11,Y+44)],'#c9c2cc',6)
        G=pic(G,c.L(A_)).a[:,:,:3]
        def Fz(s):                                             # everything has stopped where it was
            for q,(x,y,col,v) in enumerate(((1560,520,'#e8925a',.6),(1700,640,'#8fc0d8',.5))): commuter(s,x,y+(5*math.sin(i*.2+q) if i>WH+40 else 0),v,1,0 if i<WH+40 else i,col,r=-14 if q else 10,hat_=1,case_=q==0,paper=q==1,up=.1 if i>WH else .4,look=(-.8,.2))
        return pic(G,vign(.18))
    return d,f
def hookd(s,x,y,k=1.): L=[(x,y-8*k),(x+2*k,y+34*k),(x-16*k,y+48*k),(x-32*k,y+34*k),(x-28*k,y+18*k)]; s.line(L,8*k,0,0); s.line(L,4*k,0,0,c=MTL)
def e4():
    """one chain, two plugs"""
    DN,TK,LV,W2,PL=0,92,136,206,232; d=352
    def f(i):
        a=.5+.36*(1-S((i-LV)/float(W2-LV-6))); fl=1. if LV<=i<W2-6 else 0.; la,lb=lv(a),lv(1-a); pul=S((i-PL)/12.); done=i>=PL+16; pa=26*(1-S((i-PL-4)/9.))**2; ip=1. if i<PL+10 else 1-S((i-PL-10)/8.)
        hk=1080*S(i/86.) if i<TK else 1080                                     # the end of it, on its way through
        st='still' if i<LV else 'still' if i<W2 else 'pull' if i<PL+18 else 'wave' if i>PL+40 else 'still'; stb=('swim' if lb<150 else 'still') if i<TK-8 else 'still' if i<PL-4 else 'pull' if i<PL+18 else 'wave' if i>PL+40 else 'still'
        def pipe_c(up):
            def e(s):                                          # the chain, inside
                y1=(hk-by(960)) if up else (hk-540-0); 
                if up: hk>by(960) and chainl(s,[(960,by(960)-20-pa),(958+2*math.sin(i*.3),500),(960,min(560,max(by(960)+20,hk)))],.34)
                else:
                    top=1080-hk                               # in their half the chain comes up out of the hole
                    if hk>540: chainl(s,[(960,560),(960+3*math.sin(i*.3),500),(960,max(by(960)-20-pa,top))],.34); i<TK and hookd(s,960,max(by(960)-60,top)-10,.6)
                if 6<i<TK:                                     # somebody is seeing to it
                    Y=(hk if up else 1080-hk)-8; (30<Y<560) and commuter(s,960-26,Y,.28,1 if up else 1,i,'#e8c25a',r=70 if up else -70,case_=0,up=.5)
            return e
        A=halfw(True,la,i,fl,ours(i,la,st,pa),None,ip,pipe_c(True),plugx=pa,wh=dict(px=.0 if i<PL+30 else -.3,py=-.2,up=.35 if i<PL+30 else .5),hatl=44*S((i-PL-46)/10.)*(1-S((i-PL-92)/12.))); B=halfw(False,lb,i,0,theirs(i,lb,stb,pa),None,ip,pipe_c(False),plugx=pa)
        G=np.ascontiguousarray(cardG(A,B)); z=gl(i,(0,1.05),(LV,1.05),(PL-10,1.16),(PL+20,1.10),(d,1.0)); sh=shake(i,PL+13,8); M=np.float32([[z,0,960*(1-z)+sh[0]],[0,z,540*(1-z)+sh[1]]]); G=cv2.warpAffine(G,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
        def P_(s):
            if PL+13<=i<PL+24: [burst(s,960,Y,60+(i-PL-13)*9,100+(i-PL-13)*15,10,.2,7) for Y in(540-(540-410)*z,540+(540-410)*z)]
            if W2<=i<W2+14: X,Y=960+(520-960)*z,540+(190-540)*z; [s.line([(X+math.cos(a)*(20+(i-W2)*4),Y+math.sin(a)*(20+(i-W2)*4)),(X+math.cos(a)*(46+(i-W2)*8),Y+math.sin(a)*(46+(i-W2)*8))],6,1,1) for a in(-1.3,-.8,-.3)]
        return pic(G,P_,vign(.14))
    return d,f
def f1():
    """ding"""
    D1,PU,D2=58,118,166; d=232; K=.56; MX,SX=900,560; YP=DECK+60
    def f(i):
        c=C(gl(i,(0,960),(d,990)),gl(i,(0,600),(d,590)),gl(i,(0,1.0),(d,1.12))); G=c.bg('skye',.06,-160,-120,1.18); glow(G,*c.p(1500,560,.06),420,(255,210,140),.5); c.cut(G,'hille',.16,-60,-60,1.12); G=seaat(c,G,i,40,'e',(0,1,2))
        rg=sum(26*math.exp(-(i-t)/14.)*math.sin((i-t)*.9)*(i>=t) for t in(D1,D2)); BX=1240; pl=S((i-PU+8)/7.)*(1-S((i-PU-10)/9.)); sp=S((i-24)/8.)*(1-S((i-44)/7.))
        M_=Mo(MX,YP+K*(1085-640)*.0,K,0,1); m=P(MH,eyes=T(i,(0,ey(.9,-.1,.45)),(D1+4,ey(.95,-.1,.05)),(D1+30,ey(.9,.0,.3)),(PU-10,ey(.9,.1,.3)),(D2+4,ey(.9,-.1,.2)),(D2+24,ey(-.8,.2,.4))),x=T(i,(0,dict(m='tight')),(D1+4,dict(m='o',br=(12,0))),(D1+26,dict(m='smile',cheek=.5)))); hx,hy=lp2((MX+128,YP-250),(BX+4,YP-196+26*pl),S((i-PU+16)/9.)*(1-S((i-PU-26)/10.)))
        m=pose(m,M_.h(MX+40,YP-262-34*sp,-10,'fist',-1,1,60),M_.h(hx,hy,10,'fist' if i>PU-18 and i<PU+30 else 'rest',1,1,60))
        n=nn(eyes=T(i,(0,dict(px=-.7,py=-.1,up=.45)),(D1+8,dict(px=-.9,py=-.1,up=.3)),(D2+10,dict(px=-.9,py=-.1,up=.5))),mouth='shut' if i<D2+8 else 'smile'); S_=Sn(SX,YP+2,.50,0,-1); n=P(n,af=S_.h(SX+84,YP-190-26*S((i-80)/7.)*(1-S((i-100)/7.)),-20,'fist','af',1,40))
        def A_(s):
            pierd(s,1420,YP,500,-900); s.shape([(BX+60,YP,1),(BX+86,YP,1),(BX+84,YP-330,1),(BX+62,YP-330,1)],'#a87a54',7.5); s.shape([(BX-30,YP-318,1),(BX+70,YP-318,1),(BX+70,YP-300,1),(BX-30,YP-300,1)],'#a87a54',7)
            q=14*pl+abs(rg)*.4; chainl(s,[(BX,YP-196+26*pl),(BX+2,YP-90),(BX+4+rg*.2,YP+60),(BX+2,YP+330)],.8); dingb(s,BX,YP-300,1.5,rg+pl*8); s.line([(BX,YP-206),(BX,YP-196+26*pl)],7,0,0)
            sn(s,blink(i,n,40,140),SX,YP+2,.50,-1,cosy_=False,sh=False); cup(s,SX+96,YP-162-26*S((i-80)/7.)*(1-S((i-100)/7.)),.60,'#e8b04a',steam=i)
            M_.d(s,blink(i,m,30,96,190),_pc.SITF if 0 else FT); cup(s,MX+52,YP-232-34*sp,.60,steam=i); m.get('al') and M_.sl(s,m['al'])
            for t in(D1,D2): 0<=i-t<16 and [s.line([(BX+sg*(70+(i-t)*4),YP-270+dy),(BX+sg*(96+(i-t)*6),YP-270+dy*1.6)],7,1,1) for sg in(-1,1) for dy in(-22,0,22)]
        G=pic(G,(c.L(A_)[0],td_cast.ET)).a[:,:,:3]; G=np.ascontiguousarray(G); G=seaat(c,G,i,60,'e',(3,)); 
        return pic(G,vign(.24))
    return d,f
EVE=(1.05,.86,.76)
def f2():
    """and then turn it round"""
    d=300; RO=70
    def f(i):
        A=halfw(True,NOR,i,0,None,None,0,None,plugx=0,wh=dict(px=-.2,py=0,up=.6)); B=halfw(False,NOR,i,0,None,None,0,None,plugx=0)
        def two_(up):
            def w(s):
                b=2*math.sin(i*.1); 
                if up: ours(i,NOR,'wave' if 24<=i<54 else 'idle',0,look=ey(.8,.2,.45))(s); cup(s,560,176,.20,steam=i)
                else: theirs(i,NOR,'wave' if 40<=i<70 or i>220 else 'idle',0,look=ey(.8,.2,.45))(s)
                dingb(s,700,160,.42,(14*math.exp(-(i-(24 if up else 40))/12.)*math.sin((i-(24 if up else 40))*.9)) if i>=(24 if up else 40) else 0); s.line([(700,160),(724,158)],4,0,0); s.line([(724,156),(724,226)],8,0,0); s.line([(724,156),(724,226)],4,0,0,c='#a87a54')
            return w
        A2=pic(np.vstack([A,np.zeros_like(A)]),two_(True)).a[:540,:,:3]; B2=pic(np.vstack([B,np.zeros_like(B)]),(two_(False),td_cast.tin_((.98,.94,1.0)))).a[:540,:,:3]
        A2=np.clip(A2.astype(np.float32)*np.array(EVE,np.float32)+np.array((14,2,0),np.float32),0,255).astype(np.uint8); v=S((i-60)/160.); B2=np.clip(B2.astype(np.float32)*np.array((1+.16*v,1+.12*v,1+.02*v),np.float32)+np.array((26,16,6),np.float32)*v,0,255).astype(np.uint8)
        G=np.ascontiguousarray(cardG(A2,B2)); a=180*S((i-RO)/160.); z=1+.80*math.sin(math.radians(a))**1.2; z=z if a<180 else 1.; M=cv2.getRotationMatrix2D((960,540),a,z); G=cv2.warpAffine(G,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
        return pic(G,vign(.2))
    return d,f
def tub(s,x,y,k=1.,part='all',lev=0.,i=0):
    """a bath on feet"""
    lw=s.lw; s.lw=lw/k**.62
    with s.at(x,y,0,k):
        if part in('all','back'): s.ell(0,-150,186,34,'#c9c4e4',8); s.shape([(-176,-150+lev),(-90,-172+lev*1.0),(90,-172+lev),(176,-150+lev),(90,-128+lev),(-90,-128+lev)],'#8f86dc',0) if lev<60 else None
        if part in('all','front'):
            [(s.shape([(sg*110-18,-20),(sg*110-26,4),(sg*110+24,4),(sg*110+16,-20)],'#e8b04a',7)) for sg in(-1,1)]; s.shape([(-190,-150),(-172,-60),(-110,-14),(0,-6),(110,-14),(172,-60),(190,-150),(150,-128),(0,-114),(-150,-128)],'#e4e0f6',8.5); s.line([(-150,-100),(-120,-50)],7,1,1,c='#ffffff')
    s.lw=lw
def f3():
    """one last thing"""
    PU,CUT,LK,DG,EN=52,96,150,206,250; d=300; YP=DECK+150; K=.62; MX,SX=1060,700
    def f(i):
        if i<CUT:                                              # their bathroom
            c=C(gl(i,(0,840),(CUT,800)),gl(i,(0,650),(CUT,690)),gl(i,(0,1.16),(CUT,1.36))); G=c.bg('skyo',.06,-160,-120,1.18); G=np.clip(G.astype(np.float32)*np.array((1.22,1.14,1.02),np.float32),0,255).astype(np.uint8); G=np.ascontiguousarray(G); c.cut(G,'hillo~m',.16,-60,-60,1.12); G=seaat(c,G,i,10,'n',(0,1),0,1.,tint=(1.2,.84,1.2)); c.cut(G,'houseo',1.,620,-60,1.); pl=S((i-PU)/6.); lev=70*S((i-PU-6)/40.); TX,TY=640,1000; sp=1-S((i-PU-4)/10.)
            with over_there():
                M_=Mo(TX+20,TY+70,.30,0,1); ms=P(MH,eyes=T(i,(0,ey(.6,.3,.98)),(30,ey(.8,.6,.3)),(PU+8,ey(.9,.2,.3))),x=T(i,(0,dict(m='smile',cheek=.7)),(PU,dict(m='tight')),(PU+12,dict(m='smile',cheek=.4)))); ms=pose(ms,M_.h(TX-130,TY-176,170,'rest',-1,1,30),M_.h(TX+110,TY-160-110*pl,-70,'fist' if i>30 else 'rest',1,1,30))
            def A_(s):
                shd(s,TX,TY+6,230,c='#3a3470'); tub(s,TX,TY,1.0,'back',lev)
                with over_there(): mm(s,TX+20,TY+70,.30,1,blink(i,ms,40),FT,0,legs=False)
                tub(s,TX,TY,1.0,'front')
                with s.at(TX-104,TY-170+min(lev,40)+4*math.sin(i*.2),5*math.sin(i*.17),.42): s.shape([(-84,-20),(-100,-58),(-70,-50),(-20,-56),(-6,-70),(-22,-108),(0,-144),(44,-146),(66,-112),(54,-76),(64,-40),(40,0),(-30,10),(-70,6)],'#f5cf4a',8.5); s.shape([(62,-120),(98,-112),(64,-98)],'#e8803a',6.5)
                X,Y=TX+116,TY-160-110*pl; pl>.05 and (chainl(s,[(X,Y),(X+4,Y+30)],.5),plug(s,X+4,Y+58,.36,8*math.sin(i*.5),0,c='#5a4a78')); m9=ms.get('ar')
                for q in range(3): v=(i*.9+q*40)%120; sp>.2 and s.ell(TX-60+q*60+6*math.sin(i*.1+q),TY-190-v,9-q,9-q,None,4.5,c='#fdf4ff')
                with over_there(): sn(s,blink(i,nn(eyes=dict(px=.6 if i<PU+10 else .8,py=-.1 if i<PU+10 else .3,up=.4),mouth='shut'),24,80),1290,TY+10,.92,1,cosy_=False,sh=False)
            return pic(G,(c.L(A_)[0],td_cast.tin_((1.0,.97,1.0))),vign(.2))
        t=i-CUT; c=C(gl(t,(0,960),(d-CUT,970)),gl(t,(0,620),(60,640),(d-CUT,600)),gl(t,(0,1.10),(60,1.24),(DG-CUT,1.16))); G=c.bg('skye',.06,-160,-120,1.18); glow(G,*c.p(1500,560,.06),420,(255,210,140),.5); c.cut(G,'hille',.16,-60,-60,1.12); G=seaat(c,G,i,40,'e',(0,1,2))
        gu=6<=t<52; le=S((t-6)/44.); lk=S((i-LK+6)/7.)*(1-S((i-LK-34)/8.)); shk=3*math.sin(t*2.4)*gu; tl=S((i-LK-6)/8.)*(1-S((i-LK-30)/7.))
        M_=Mo(MX,YP,K,0,1); m=P(MH if i<LK+36 else MFH,eyes=T(t,(0,ey(.9,-.1,.45)),(12,ey(.2,.9,.1)),(LK-CUT,ey(.3,.9,.0)),(LK+38-CUT,ey(.0,.1,.45)),(DG-CUT+6,ey(.0,.1,.3))),x=T(t,(0,dict(m='smile',cheek=.4)),(14,dict(m='o',br=(12,0))),(LK+38-CUT,dict(m='tight')),(DG-CUT+8,dict(m='smile',cheek=.6)))); hx,hy=MX+120+shk,YP-270-60*lk
        m=pose(m,None,M_.h(hx,hy,-10-80*tl,'fist',1,1,60)); S_=Sn(SX,YP,.56,0,-1); n=nn(eyes=T(t,(0,dict(px=-.7,py=-.1,up=.45)),(26,dict(px=-.8,py=.5,up=.2)),(LK-CUT+20,dict(px=-.7,py=.6,up=.2)),(LK+42-CUT,dict(px=.0,py=.0,up=.5))),mouth='shut'); kx,ky=SX+100+shk*.8,YP-190; n=P(n,af=S_.h(kx-10,ky,-20,'fist','af',1,40))
        rg=26*math.exp(-(i-DG)/14.)*math.sin((i-DG)*.9) if i>=DG else 0
        def mugx(s,x,y,k,c_,r=0):                              # one can see how much there is
            with s.at(x,y,r,k):
                cup(s,0,0,1.,c_); s.ell(0,-84,38,10,'#3a2a34',6); le<.96 and s.ell(0,-84+14*le,34*(1-.4*le),8*(1-.5*le),'#8a5a3a',0); 0<le<1 and s.line([(math.cos(a+t*.5)*(26-14*le),-84+12*le+math.sin(a+t*.5)*6) for a in np.linspace(0,4.4,9)],3.5,0,1,c='#d9a870')
        def A_(s):
            pierd(s,2300,YP,400,-900); BX=1500; s.shape([(BX+60,YP,1),(BX+90,YP,1),(BX+88,YP-360,1),(BX+62,YP-360,1)],'#a87a54',8); s.shape([(BX-30,YP-346,1),(BX+72,YP-346,1),(BX+72,YP-326,1),(BX-30,YP-326,1)],'#a87a54',7); chainl(s,[(BX,YP-216),(BX+2,YP-60),(BX+2,YP+400)],.9); dingb(s,BX,YP-326,1.6,rg)
            shd(s,MX,YP+4,130,c='#8a5a48'); shd(s,SX,YP+4,130,c='#8a5a48'); sn(s,blink(i,n,CUT+60,LK+60),SX,YP,.56,-1,cosy_=False,sh=False); mugx(s,kx+10,ky+34,.80,'#e8b04a')
            M_.d(s,blink(i,m,CUT+40,LK+50)); 
            if tl>.3: 
                with s.at(hx+16,hy-10,170*tl): cup(s,0,50,.80); (i//4)%3==0 and None
                i>LK+14 and i<LK+34 and drip(s,hx+16,hy+60+(i-LK-14)*9,1.2,'#8a5a3a')
            else: mugx(s,hx+12,hy+30,.80,'#7fb0b8')
            m.get('ar') and M_.sl(s,m['ar'])
            0<=i-DG<16 and [s.line([(BX+sg*(74+(i-DG)*4),YP-290+dy),(BX+sg*(104+(i-DG)*6),YP-290+dy*1.6)],8,1,1) for sg in(-1,1) for dy in(-24,0,24)]
        G=pic(G,(c.L(A_)[0],td_cast.ET)).a[:,:,:3]; G=np.ascontiguousarray(G)
        if i>=EN: q=gl(i,(EN,1400),(EN+26,230),(EN+34,230),(EN+44,0)); X,Y=c.p(MX+20,YP-520); m8=np.zeros((H,W),np.uint8); q>1 and cv2.circle(m8,(int(X*16),int(Y*16)),int(q*16),255,-1,cv2.LINE_AA,4); G=(G*(m8[...,None]/255.)).astype(np.uint8)
        return pic(G,vign(.24))
    return d,f
SHOTS=[e1,e2,e3,e4,f1,f2,f3]
