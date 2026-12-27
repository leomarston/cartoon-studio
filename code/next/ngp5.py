"""NEXT DOOR e: ding. and home. and out"""
from ng0 import *
from ng0 import _pc
from ngp1 import two9,GRR,bird9,winview,capg,TBL
from ngp3 import K4
from nx_bg import SY as SYB
KE=dict(K4,corner=1,wet=1.,new=1.); BX=1000; BY=SYB(1000)
def morn(G,a=.16): return cv2.addWeighted(G,1-a,np.full_like(G,(255,196,140)),a,0)
def bdoor(s,o,fn=None,x=BX,y=BY,c=('#3f78cc','#5a8fd8')):
    I_=[(-80,0,1),(-78,-220),(-46,-258),(0,-268),(46,-258),(78,-220),(80,0,1)]
    if o<.01: return
    with s.at(x,y):
        s.shape(I_,'#e8b070',6)
        with s.inside(I_): s.shape([(-90,-60,1),(90,-60,1),(90,10,1),(-90,10,1)],'#b87a4c',5); s.shape([(-66,-210,1),(-20,-212,1),(-20,-160,1),(-66,-158,1)],'#fbf2dc',5); s.ell(-43,-184,12,12,'#8fb8a8',4); fn and fn()
        s.shape(I_,None,7); q=math.cos(o*1.45); X=lambda a:80-(80-a)*q; oo=16*o; s.shape([(80,0,1),(X(-80),oo,1),(X(-78),-220-oo),(X(-46),-258-oo),(X(0),-268-oo*.6),(X(46),-258),(78,-220)],c[0],7); s.ell(X(-60),-118,8,8,'#f4e2b0',4.5)
def bad(s,x,y,k,i,e,mouth,HR=None,HL=None,down=0.,r=0):
    Q=lambda p:((p[0]-x)/k,(p[1]-y)/k); badger(s,x,y,k,1,i,e,mouth,R=Q(HR) if HR else None,L=Q(HL) if HL else None,gown=1,down=down,r=r)
MX1,SX1=716,500; MY1=1096; SY1=1102; KM=.46
def c1():
    """a blue door. another one"""
    d=236; ARR,KN,OP,EY,SM=88,112,136,166,196; K=KM
    def f(i):
        c=C(gl(i,(0,800),(ARR,830),(d,850)),gl(i,(0,840),(ARR,840),(d,836)),gl(i,(0,1.28),(ARR,1.40),(OP,1.42),(d,1.62))); G=morn(stre(c),.20-.04*i/d); G=np.ascontiguousarray(G)
        mx=gl(i,(0,120),(ARR,MX1),(d,MX1)); wlk=i<ARR; f_,dy=_pc.wk(i,24) if wlk else (FT,0); tn=S((i-KN-18)/8.)*(1-S((i-OP)/6.)); fl_=-1 if .5<tn else 1; M_=Mo(mx,MY1,K,3 if wlk else 0,fl_,dy); PX,PY=mx+96*fl_,MY1-176+dy*K; kn=KN-6<=i<KN+12; o=S((i-OP)/10.)
        e=T(i,(0,ey(.7,.6,.55)),(ARR,ey(.9,-.1,.5)),(KN+18,ey(.9,.2,.5)),(OP+2,ey(.9,-.0,.05)),(EY+4,ey(.7,.8,.2)),(EY+14,ey(.95,-.1,.0)),(EY+22,ey(.7,.8,.2)),(SM,ey(.95,-.1,.0))); m=P(MH,eyes=e,x=T(i,(0,dict(m='wob')),(ARR,dict(m='tight')),(OP+4,dict(m='o',br=(12,0))),(SM,dict(m='grin',br=(10,0))))); m=blink(i,m,30,60,ARR+8,SM+26)
        al=M_.h(PX-52*fl_,PY+4,0 if fl_>0 else 180,'open',-1,1,40); ar=M_.h(BX-92+9*math.sin(i*1.4),BY-150,0,'fist',1,1,60) if kn else M_.h(PX+50*fl_,PY+4,0 if fl_>0 else 180,'open',1,1,40); m=pose(m,al,ar)
        sx=gl(i,(0,-110),(ARR+8,SX1),(d,SX1)); n=nn(eyes=T(i,(0,dict(px=-.6,py=.3,up=.65)),(ARR,dict(px=-.8,py=.0,up=.5)),(OP+6,dict(px=-.8,py=-.1,up=.35)),(SM+16,dict(px=-.8,py=.0,up=.5))),mouth='shut'); n=blink(i,n,24,70,130,190)
        yw=S((i-OP-6)/8.)*(1-S((i-EY+6)/6.)); be=dict(px=-.6,py=.0,up=.98 if i<EY-8 else .55 if i<EY else .1); bm='o' if yw>.3 or EY<=i<SM-6 else 'laugh' if i>=SM-6 else 'flat'
        def D_(s):
            bdoor(s,o); 
            if o>.4: bx=BX-4; by=BY+6; k=.46; bad(s,bx,by,k,i,be,bm,HR=(bx-60,by-70) if yw<.3 else (bx-16,by-150),HL=(bx+64,by-70) if yw<.3 else (bx+86,by-226))
        def A_(s):
            shd(s,mx,MY1+4,96,c='#8a7a4c'); shd(s,sx,SY1+4,100,c='#8a7a4c'); sn(s,n,sx,SY1,.40,-1,cosy_=False,sh=False); ruck(s,mx-74*fl_,MY1-262+dy*K,.53,-4*fl_); mm(s,mx,MY1,K,fl_,m,f_,M_.r,dy=dy); lf=16*S((i-EY)/6.); parcel(s,PX,PY+40-lf,.50,2*math.sin(i*.26)*wlk,KE); m.get('ar') and M_.sl(s,m['ar'])
            if kn and (i//3)%2: [s.line([(BX-112+math.cos(a)*28,BY-150+math.sin(a)*28),(BX-112+math.cos(a)*46,BY-150+math.sin(a)*46)],5,1,1) for a in(2.4,3.2,4.)]
        return pic(G,c.L(D_),c.L(A_),vign(.2))
    return d,f
def c1b():
    """for you, he says"""
    d=284; GV,FC,LG,DW,HB,UPP,OUT,ME,TKK=8,48,84,112,130,150,166,190,236; K=KM; kb_=.56; bx,by=BX+14,BY+34
    def f(i):
        c=C(gl(i,(0,852),(d,846)),gl(i,(0,836),(DW,840),(d,832)),gl(i,(0,1.72),(FC,1.80),(d,1.86))); G=np.ascontiguousarray(morn(stre(c),.15))
        gv=S((i-GV)/14.); dn=S((i-DW)/14.)*(1-S((i-UPP)/10.)); put=S((i-DW)/10.); out=S((i-UPP)/10.); og=S((i-OUT)/12.); tk=S((i-TKK)/12.)
        P0=(MX1+96,MY1-136); P1=(bx-92,by-84); P2=(bx-104,by+34); X,Y=lp2(P0,P1,gv); X,Y=lp2((X,Y),P2,put); rr=7*math.sin((i-26)*.17)*(1 if 28<i<FC else 0); k1=.50-.06*gv
        # the little one that was in it
        Q0=(bx-70,by-70); Q1=(bx-150,by-140); Q2=(MX1+92,MY1-150); qx,qy=lp2(Q0,Q1,og); qx,qy=lp2((qx,qy),Q2,tk)
        e=T(i,(0,ey(.95,.3,.0)),(GV+18,ey(.95,.1,.1)),(LG,ey(.95,.0,.1)),(DW+6,ey(.9,.6,.1)),(UPP,ey(.95,.2,.0)),(OUT+10,ey(.95,.3,.0)),(ME,ey(.3,.7,.1)),(ME+18,ey(.95,.0,.0)),(TKK+8,ey(.7,.7,.05)),(TKK+36,ey(-.6,.5,.0)),(TKK+56,ey(.7,.7,.0))); m=P(MH,eyes=e,x=T(i,(0,dict(m='grin',br=(4,0))),(LG+4,dict(m='smile',cheek=.7)),(DW+8,dict(m='tight')),(OUT+6,dict(m='o',br=(12,0))),(TKK+20,dict(m='o',br=(18,0))),(TKK+50,dict(m='smile',cheek=.8)))); m=blink(i,m,34,100,160,TKK+4,TKK+48)
        M_=Mo(MX1,MY1,K,0,1); me=S((i-ME+4)/7.)*(1-S((i-ME-26)/8.))
        if gv<.95: m=pose(m,M_.h(X-52,Y-36,0,'open',-1,1,40),M_.h(X+40,Y-36,0,'open',1,1,40))
        elif tk>.4: m=pose(m,M_.h(qx-44,qy-24,0,'open',-1,1,40),M_.h(qx+44,qy-24,0,'open',1,1,40))
        else: rl=lp2((MX1+80,MY1-170),(MX1+20,MY1-228),me); m=pose(m,M_.h(MX1-86,MY1-170,60,'rest',-1,1,60),M_.h(rl[0],rl[1],200 if me>.4 else 60,'point' if me>.4 else 'rest',1,1,60)) if me<.4 else pose(m,M_.h(MX1-86,MY1-170,60,'rest',-1,1,60),M_.h(rl[0]+8,rl[1]+3*math.sin(i*.9),150,'open',1,1,60))
        n=nn(eyes=T(i,(0,dict(px=-.8,py=.0,up=.45)),(LG-8,dict(px=.75,py=-.1,up=.45)),(DW+4,dict(px=-.8,py=.1,up=.4)),(TKK+10,dict(px=-.8,py=-.2,up=.15)),(TKK+40,dict(px=-.7,py=-.3,up=.35))),mouth='shut'); n=blink(i,n,20,LG+10,170,TKK+30)
        be=T(i,(0,dict(px=-.6,py=.4,up=.1)),(24,dict(px=-.5,py=.8,up=.2)),(FC,dict(px=-.5,py=.85,up=.0)),(LG-6,dict(px=-.9,py=.1,up=.05)),(DW,dict(px=-.5,py=.9,up=.3)),(OUT,dict(px=-.8,py=.1,up=.1)),(TKK+20,dict(px=-.8,py=.0,up=.35))); bm=T(i,(0,'o'),(24,'flat'),(FC,'o'),(LG-4,'laugh'),(DW,'flat'),(OUT,'smile'),(TKK+34,'laugh'))
        if gv<.5: HR,HL=(bx-86,by-110),(bx+60,by-92)
        elif i<DW: HR,HL=(X-56,Y-40),(X+58,Y-36) if not FC+6<=i<LG+16 else (bx+30,by-196)
        elif i<UPP: HR,HL=(bx-110,by-40+40*dn),(bx-40,by-40+40*dn)
        elif tk<.6: HR,HL=(qx+20,qy-26),(bx+64,by-90)
        else: HR,HL=(bx-52,by-104),(bx+54,by-104)
        def D_(s): bdoor(s,1.)
        def A_(s):
            shd(s,MX1,MY1+4,96,c='#8a7a4c'); shd(s,SX1,SY1+4,100,c='#8a7a4c'); shd(s,bx,by+6,80,c='#8a7a4c'); bad(s,bx,by,kb_,i,be,bm,HR,HL,down=dn,r=-7*dn)
            sn(s,n,SX1,SY1,.40,-1,cosy_=False,sh=False); ruck(s,MX1-74,MY1-262,.53,-4); mm(s,MX1,MY1,K,1,m,FT,0)
            opn=S((i-DW-8)/8.); parcel(s,X,Y+4*gv,k1,rr,KE)
            if opn>.02:                                         # the lid's off
                with s.at(X,Y+4*gv,0,k1): s.shape([(-144,-196,1),(-112,-226,1),(168,-230,1),(142,-200,1)],'#6a4630',8); s.shape([(-144,-196,1),(142,-200,1),(156-10*opn,-200+62*opn,1),(-160+6*opn,-196+62*opn,1)],'#d9ac74',8.5); s.shape([(-112,-226,1),(168,-230,1),(190,-230-60*opn,1),(-130,-226-60*opn,1)],'#c9985f',8.5)
                if HB<=i<UPP: [s.shape([(X-20+q*34+8*math.sin(i*.9+q),Y-110-30*abs(math.sin(i*.45+q)),1),(X+2+q*34,Y-126-30*abs(math.sin(i*.45+q)),1),(X+10+q*34,Y-106-26*abs(math.sin(i*.45+q)),1)],'#fbf2dc',4.5) for q in(-1,0,1)]
            if out>.05 : parcel(s,qx,qy,.27*out,-3+3*math.sin(i*.1),{}, 'ours'); 
            if out>.05 and tk<.6: s.ell(HR[0],HR[1],13,12,'#4a4552',7)
            [M_.sl(s,m[a]) for a in(('ar',) if gv<.95 or tk>.4 else ()) if m.get(a)]
            if ME<=i<ME+24 and (i//4)%2: s.line([(MX1+60,MY1-260),(MX1+84,MY1-282)],5,1,1); s.line([(MX1+70,MY1-236),(MX1+100,MY1-240)],5,1,1)
        return pic(G,c.L(D_),c.L(A_),vign(.2))
    return d,f
def c1c():
    """who's that"""
    d=62; k=4.0
    def f(i):
        G=memo('mclose',lambda:np.ascontiguousarray(cv2.GaussianBlur(morn(stre(C(760,900,2.6)),.15),(0,0),16))).copy(); z=1+.05*i/d
        def A_(s):
            b=5*math.sin(i*.1)
            with s.at(960,560+b,0,z): parcel(s,-38*k,66*k+30,k,0,{},'ours'); [mp_cast.skyhoof(s,x_-960,620-560,'open',a_,3.0,f_9,1200,dx) for x_,a_,f_9,dx in((330,-60,-1,-200),(1560,-120,1,220))]
        return pic(G,A_,vign(.24))
    return d,f
OX=2700
def c2():
    """a compass! now they'll always"""
    d=344; OPN,SP,SHW,TAP,TRN,PAN,END=20,38,92,136,168,176,236; K=KM; kb_=.56; bx,by=BX+14,BY+34
    def f(i):
        c=C(gl(i,(0,846),(PAN,850),(END,1752),(d,1760)),gl(i,(0,832),(PAN,832),(END,800),(d,800)),gl(i,(0,1.90),(PAN,1.84),(END,.74),(d,.735))); G=np.ascontiguousarray(morn(stre(c),.12))
        M_=Mo(MX1,MY1,K,0,1); op=S((i-OPN)/8.); sh_=S((i-SHW)/10.)*(1-S((i-SHW-34)/8.)); jy=14*abs(math.sin((i-SP)*.28)) if SP<i<SHW else 0; X,Y=MX1+104,MY1-250; X,Y=lp2((X,Y),(MX1-96,MY1-236),sh_); X,Y=lp2((X,Y),(MX1+84,MY1-190),S((i-TRN)/10.))
        nd=gl(i,(OPN,-40),(SP,700),(SP+40,-90),(d,-90))+7*math.sin(i*.5)*(i>SP)
        e=T(i,(0,ey(.8,.5,.05)),(SP,ey(.85,.3,.0)),(SHW+4,ey(-.8,.5,.0)),(SHW+36,ey(.85,.4,.05)),(TAP+8,ey(.9,-.2,.15)),(TRN,ey(.95,-.05,.2)),(TRN+8,ey(.95,-.05,.0)),(END+20,ey(.95,-.05,.35)),(END+60,ey(-.7,.5,.4)),(END+80,ey(.0,.0,.45))); m=P(MH if i<END+78 else MFH,eyes=e,x=T(i,(0,dict(m='o',br=(16,0))),(SP,dict(m='grin',br=(14,0))),(TAP+6,dict(m='smile',cheek=.4)),(TRN+6,dict(m='o',br=(14,0))),(END+16,dict(m='tight')))); m=blink(i,m,30,80,TAP,END+10,END+40,END+70)
        m=pose(m,M_.h(MX1-86,MY1-170,60,'rest',-1,1,60) if sh_<.3 else M_.h(X-6,Y+48,-90,'open',-1,1,60),M_.h(X+4,Y+46,-90,'open',1,1,60) if sh_<.3 else M_.h(MX1+84,MY1-170,60,'rest',1,1,60))
        n=nn(eyes=T(i,(0,dict(px=-.8,py=-.2,up=.3)),(SHW+6,dict(px=-.75,py=.0,up=.35)),(SHW+36,dict(px=-.8,py=-.2,up=.4)),(TRN+4,dict(px=-.85,py=-.1,up=.1)),(END+10,dict(px=-.85,py=-.1,up=.4)),(END+46,dict(px=.0,py=.0,up=.5))),mouth='shut'); n=blink(i,n,50,120,END+30,END+64)
        tp=S((i-TAP)/8.)*(1-S((i-TRN+8)/6.)); pt=S((i-TRN+6)/8.); tb_=6*math.sin(i*1.2)*tp; HR=lp2(lp2((bx-52,by-104),(MX1+62+tb_,MY1-236),tp),(bx-46,by-108),pt); HL=lp2((bx+54,by-104),(bx+176,by-190),pt)
        be=T(i,(0,dict(px=-.8,py=.1,up=.3)),(TAP+4,dict(px=-.8,py=.0,up=.2)),(TRN,dict(px=.8,py=-.1,up=.15)),(END,dict(px=.7,py=-.1,up=.2))); bm=T(i,(0,'smile'),(SP+10,'laugh'),(SHW,'smile'))
        def D_(s): bdoor(s,1.)
        def H_(s):                                              # somebody left the kettle on
            x,y=OX-150,SYB(OX)-262
            if i>PAN: [s.ell(x-10*t*3-30*q,y-40*t*4,(12+16*t),(11+14*t),'#fdf8ee',4.5) for q,t in enumerate([((i*.012+q*.33)%1.) for q in range(3)])] if 0 else None
        def A_(s):
            shd(s,MX1,MY1+4,96,c='#8a7a4c'); shd(s,SX1,SY1+4,100,c='#8a7a4c'); shd(s,bx,by+6,80,c='#8a7a4c')
            bad(s,bx,by,kb_,i,be,bm,HR if tp<.3 else (bx-62,by-146),HL)
            parcel(s,bx-104,by+38,.44,0,KE)
            sn(s,n,SX1,SY1,.40,-1,cosy_=False,sh=False); ruck(s,MX1-74,MY1-262,.53,-4); mm(s,MX1,MY1-jy*.5,K,1,m,FT,0)
            if tp>=.3: limb(s,[(bx-46,by-140),((bx-46+HR[0])/2,by-150),HR],'#a8506a',24,7); s.ell(HR[0],HR[1],13,12,'#4a4552',7)
            if i<OPN+4: parcel(s,X,Y+60,.27,0,{},'ours')
            if op>.3: compass(s,X,Y-jy,.66,nd,-4+4*math.sin(i*.12),op); [M_.sl(s,m[a]) for a in(('ar',) if sh_<.3 else ('al',)) if m.get(a)]
            if SP<=i<SHW: [s.line([(X+math.cos(a+i*.03)*66,Y-14-jy+math.sin(a+i*.03)*76),(X+math.cos(a+i*.03)*84,Y-14-jy+math.sin(a+i*.03)*96)],5,1,1,c='#fff6d8') for a in np.linspace(0,6.283,9)[:-1]]
        return pic(G,c.L(D_),c.L(H_),c.L(A_),vign(.2))
    return d,f
def c2b():
    """ten steps"""
    d=196; ST=12; N_=10; K=KM; x0,x1=1500,2440
    def f(i):
        c=C(gl(i,(0,1980),(d,2080)),gl(i,(0,860),(d,850)),gl(i,(0,1.0),(d,1.06))); G=np.ascontiguousarray(morn(stre(c),.09)); go=20; end=go+N_*ST
        w=max(0,min(1,(i-go)/float(end-go))); mx=x0+(x1-x0)*w; wlk=go<=i<end; f_,dy=_pc.wk(i-go,ST*2) if wlk else (FT,0); y=SYB(mx)+44; M_=Mo(mx,y,K,0,1,dy); PX,PY=mx+92,y-196+dy*K; tn=S((i-end-6)/8.)
        e=T(i,(0,ey(.95,-.05,.35)),(go,ey(.95,.1,.4)),(end,ey(.95,-.1,.35)),(end+18,ey(-.95,-.05,.35)),(end+34,ey(0,.0,.45))); m=P(MH if i<end+34 else MFH,eyes=e,x=dict(m='tight')); m=blink(i,m,12,50,96,end+10,end+30); m=pose(m,M_.h(mx-60,y-168,60,'rest',-1,1,60),M_.h(PX+4,PY+46,-90,'open',1,1,60))
        sx=mx-250; n=nn(eyes=T(i,(0,dict(px=-.8,py=.0,up=.5)),(end+20,dict(px=0,py=0,up=.5))),mouth='shut'); n=blink(i,n,30,80,120,end+30)
        def B_(s): bdoor(s,1.); x,y9=1130,SYB(1130)+20; bad(s,x,y9,.52,i,dict(px=.8,py=-.05,up=.2),'smile',HR=(x-54,y9-90),HL=(x+80,y9-190+12*math.sin(i*.6)))
        def A_(s): shd(s,mx,y+4,96,c='#8a7a4c'); shd(s,sx,y+12,100,c='#8a7a4c'); sn(s,n,sx,SYB(sx)+52,.40,-1,cosy_=False,sh=False); ruck(s,mx-74,y-262+dy*K,.53,-4); mm(s,mx,y,K,1,m,f_,0,dy=dy); compass(s,PX,PY,.60,-90+8*math.sin(i*.5),0); m.get('ar') and M_.sl(s,m['ar'])
        return pic(G,c.L(B_),c.L(A_),vign(.2))
    return d,f
def c3():
    """in a minute, he'd said"""
    d=352; SIT,WH,PO,IN,DR,LV,CP,GR=16,46,92,130,166,196,232,276; K=.62; MX,SX=610,1330; PCX=1010
    def f(i):
        sh_=shake(i,DR,12); sq=max(0,1-abs(i-SIT-3)/5.); c=C(gl(i,(0,1080),(DR,1060),(LV,1000),(d,980)),gl(i,(0,530),(LV,545),(d,540)),gl(i,(0,1.0),(DR,1.06),(LV+10,1.22),(d,1.30)),0,sh_); G=c.bg(memo('kitm',lambda:kitchen('d',None,True,winview(0,1.),off=60)))
        q=S((i-2)/14.) if i<SIT else 1; low=-190*(1-q**2)+16*sq; M_=Mo(MX,1130+low,K,0,1); cu=S((i-CP)/16.); X,Y=lp2((MX+230,TBL+60),(MX+170,TBL-116),cu); pr=S((i-WH-14)/10.)*(1-S((i-PO-20)/10.))
        e=T(i,(0,ey(.4,.4,.5)),(SIT,ey(0,0,.98)),(SIT+16,ey(.0,.1,.55)),(WH+3,ey(.95,-.2,.0)),(WH+24,ey(.95,-.2,.35)),(PO,ey(.7,.6,.4)),(IN+4,ey(.9,-.6,.2)),(DR,ey(.8,.5,.0)),(LV,ey(.85,.6,.2)),(CP-10,ey(.9,.0,.3)),(CP+6,ey(.75,.3,.1)),(GR,ey(.75,.35,.1)),(GR+44,ey(.9,-.1,.15)))
        m=P(MH,eyes=e,x=T(i,(0,dict(m='tight')),(SIT,dict(m='wob')),(SIT+18,dict(m='smile',cheek=.3)),(WH+3,dict(m='o',br=(14,0))),(WH+24,dict(m='tight')),(PO,dict(m='smile',cheek=.4)),(IN+6,dict(m='tight')),(DR,dict(m='o',br=(16,0))),(DR+18,dict(m='tight')),(GR,dict(m='grin',br=(10,0))))); m=blink(i,m,SIT+24,WH+30,PO+12,DR+16,LV+16,CP-6,GR+30)
        m=pose(m,M_.h(MX-70,TBL-6+low*.5,10,'rest',-1,1,60),M_.h(MX+180,TBL-8+low*.4,10,'rest',1,1,60) if cu<.05 else M_.h(X+4,Y+58,-90,'open',1,1,60))
        n=nn(eyes=T(i,(0,dict(px=-.3,py=.2,up=.6)),(SIT+4,dict(px=0,py=0,up=.98)),(SIT+18,dict(px=-.2,py=.1,up=.6)),(WH+4,dict(px=.75,py=-.2,up=.3)),(PO,dict(px=-.5,py=.3,up=.55)),(IN+4,dict(px=-.5,py=-.6,up=.4)),(DR,dict(px=-.8,py=.2,up=.05)),(DR+20,dict(px=-.8,py=.4,up=.4)),(CP+8,dict(px=-.8,py=-.2,up=.35)),(GR+10,dict(px=.0,py=.0,up=.4)),(GR+34,dict(px=.0,py=.0,up=.7)),(GR+52,dict(px=0,py=0,up=.98))),mouth='shut'); n=blink(i,n,PO+16,LV); jp=16*math.sin(math.pi*max(0,min(1,(i-DR)/9.))) if DR<=i<DR+9 else 0; low2=-120*(1-(S((i-4)/14.) if i<SIT+2 else 1)**2)
        def B_(s): M_.d(s,m,legs=False); sn(s,n,SX,1000+low2+8*sq,.60,1,cosy_=False,sh=False)
        st=1 if i>=WH and i<PO else 0
        def K_(s):
            kettle(s,1742+(4*math.sin(i*2.2) if st else 0),536,.62,0,st,i)
            if st: [s.ell(1846+70*t+8*math.sin(i*.5+q),440-150*t,10+34*t,9+30*t,'#fdf8ee',5) for q,t in enumerate([((i-WH)*.05+q*.25)%1. for q in range(4)]) if (i-WH)*.05>=q*.25]
        G=lay9(G,c,K_); G=lay9(G,c,B_); G=ctop(c,G); t=(i-IN)/float(DR-IN-6)
        def F_(s):
            cup(s,MX+262-40*cu*0,TBL+26-jp,.62,'#7fb0b8',r=4*(jp>2),steam=i if i>PO+6 else None); cup(s,SX-150,TBL+30-jp*1.2,.62,'#e8b04a',r=-5*(jp>2),steam=i if i>PO+12 else None); m.get('ar') and M_.sl(s,m['ar'])
            if IN<=i<DR-6: gx,gy=1900-(1900-PCX)*S(t),180-40*math.sin(t*3.14)+90*S(t); s.line([(gx-10,gy+4),(gx,gy+60)],7,0,0); s.line([(gx-10,gy+4),(gx,gy+60)],3.4,0,0,c='#f4e4c0'); bird9(s,gx,gy,.66,i,-1); parcel(s,gx,gy+60+200*.78+6,.78,6*math.sin(i*.3),None,'yellow')
            elif i>=DR-6:
                u=min(1,(i-DR+6)/6.); py=492+(TBL+44-492)*u*u; q9=max(0,1-abs(i-DR-1)/4.); parcel(s,PCX,py-(6*abs(math.sin((i-DR)*.9))*math.exp(-(i-DR)/4.) if i>=DR else 0),.78,0,None,'yellow',sq=1-.16*q9)
                v=(i-DR+6)/26.; v<1 and bird9(s,PCX+900*S(v),270-460*S(v),.66,i,1)
            if cu>.02: compass(s,X,Y,.92,-90+(500*(1-S((i-CP-6)/30.)))+7*math.sin(i*.5),-3,S((i-CP-4)/8.)); m.get('ar') and M_.sl(s,m['ar'])
            if GR<=i<GR+30: [s.line([(X+math.cos(a)*92,Y-14+math.sin(a)*104),(X+math.cos(a)*114,Y-14+math.sin(a)*128)],6,1,1,c='#fff6d8') for a in np.linspace(0,6.283,9)[:-1]]
        def R_(s):
            if DR<=i<DR+9: burst(s,PCX,TBL+20,170+(i-DR)*10,220+(i-DR)*16,9,3.3,8)
            if SIT<=i<SIT+8: [s.line([(x+sg*(130+8*(i-SIT)),1000-q*30),(x+sg*(170+8*(i-SIT)),990-q*36)],6,1,1) for x in(MX,) for sg in(-1,1) for q in(0,1)]
        return pic(G,c.L(F_),c.L(R_),vign(.24))
    return d,f
def c4():
    """this time he has the right tool for it"""
    d=206; LK,TN,GO=34,66,92; K=KM; H0=2960
    def f(i):
        gx=9.6*max(0,i-GO); mx=H0-gx; go=i>=GO; c=C(gl(i,(0,3560),(GO,3500),(d,3290)),gl(i,(0,830),(d,840)),gl(i,(0,.80),(d,.82))); G=np.ascontiguousarray(stre(c)); fl_=1 if i<TN else -1; f_,dy=_pc.wk(i,18) if go else (FT,0); y=RD(mx)+6; M_=Mo(mx,y,K,0,fl_,dy); CX9,CY9=mx+104*fl_,y-250+dy*K; PX,PY=mx+96*fl_,y-150+dy*K
        e=T(i,(0,ey(.8,.4,.2)),(LK,ey(.95,-.1,.2)),(LK+20,ey(.8,.4,.15)),(GO,ey(.9,.1,.3)),(GO+40,ey(.8,.4,.2)),(GO+70,ey(.9,.1,.35))); m=P(MH,eyes=e,x=T(i,(0,dict(m='tight')),(TN,dict(m='grin',br=(8,0))),(GO+8,dict(m='smile',cheek=.7)))); m=blink(i,m,20,80,150,210)
        al=M_.h(PX-10*fl_,PY+6,0 if fl_>0 else 180,'open',-1,1,60); ar=M_.h(CX9+4*fl_,CY9+44,-90,'open',1,1,60); m=pose(m,al,ar)
        sx=H0-240 if i<GO+34 else H0-240-9.6*(i-GO-34) if 0 else gl(i,(0,H0-240),(GO+30,H0-240),(d,H0-240-9.6*(d-GO-30))); fs=1; n=nn(eyes=T(i,(0,dict(px=-.8,py=-.1,up=.4)),(LK,dict(px=.0,py=.0,up=.5)),(TN+6,dict(px=-.8,py=-.1,up=.4)),(GO+6,dict(px=-.6,py=.0,up=.5)),(GO+30,dict(px=-.8,py=.0,up=.55))),mouth='shut'); n=blink(i,n,24,60,130,200)
        sy=RD(sx)+10
        def H_(s): wv=S((i-LK+16)/6.)*(1-S((i-GO-50)/14.)); hen9(s,4300,SY(4300)+16,.52,1,i,dict(px=-.8,py=.1,up=.15) if i<GO+60 else dict(px=0,py=0,up=.45),wave=wv)
        def A_(s):
            shd(s,mx,y+4,96,c='#8a7a4c'); shd(s,sx,sy+4,100,c='#8a7a4c'); sn(s,n,sx,sy,.40,1 if i>=GO+30 else -1,cosy_=False,sh=False); ruck(s,mx-74*fl_,y-262+dy*K,.53,-4*fl_); mm(s,mx,y,K,fl_,m,f_,0,dy=dy); parcel(s,PX-20*fl_,PY+40,.42,0,None,'yellow'); compass(s,CX9,CY9,.62,-90+6*math.sin(i*.5),0); [M_.sl(s,m[a]) for a in('al','ar') if m.get(a)]
        return pic(G,c.L(H_),c.L(A_),vign(.2))
    return d,f
def iris(G,x,y,r):
    m=np.zeros((1080,1920),np.uint8); r>0 and cv2.circle(m,(int(x*16),int(y*16)),int(r*16),255,-1,cv2.LINE_AA,4); m=cv2.merge([m]*3); return cv2.add(cv2.multiply(G,m,scale=1/255.),cv2.multiply(np.full_like(G,(34,28,48)),255-m,scale=1/255.))
def c5():
    """they've got all the time in the world. and it isn't very big"""
    d=226; IR=150
    def f(i):
        rot=-4-30*(i/float(d)); z=gl(i,(0,2.7),(16,2.7),(120,1.),(d,.94)); top=360; cy=gl(i,(0,300),(16,300),(120,540),(d,552)); G=im3('skyd').copy(); X,Y=960,540+(top+GRR-cy)*z; G=planet(G,rot,X,Y,z); fx,fy=960,540+(top-cy)*z; f_,dy=_pc.wk(i,18)
        def A_(s):
            K=.17
            with s.at(fx,fy,0,z):
                lw=s.lw; s.lw=lw/z**.38; M_=Mo(0,0,K,0,-1,dy); m=P(MH,eyes=ey(.9,.1,.3),x=dict(m='smile',cheek=.7)); m=pose(m,M_.h(-30,-54+dy*K,180,'open',-1,1,14),M_.h(-42,-78+dy*K,-90,'open',1,1,14)); sn(s,nn(eyes=dict(px=-.8,py=.1,up=.5),mouth='shut'),94,3,.15,1,cosy_=False,sh=False); ruck(s,28,-96+dy*K,.18,4); mm(s,0,0,K,-1,m,f_,0,dy=dy); parcel(s,-28,-46+dy*K,.17,2*math.sin(i*.35),None,'yellow'); compass(s,-43,-95+dy*K,.25,-90+6*math.sin(i*.5),0); [M_.sl(s,m[a]) for a in('al','ar') if m.get(a)]; s.lw=lw
        G=pic(G,A_,vign(.2)).a[:,:,:3]; 
        if i>=IR: r=gl(i,(IR,1240),(IR+34,150),(IR+52,140),(IR+62,0),(d,0)); G=iris(np.ascontiguousarray(G),960,fy-60*z,r)
        return pic(np.ascontiguousarray(G))
    return d,f
import mp_cast
SHOTS=[c1,c1b,c1c,c2,c2b,c3,c4,c5]
