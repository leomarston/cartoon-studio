"""The monster from the front, about to sneeze. By B for A's scene 4:40 to 5:10.
sneeze(c,x,y,s,u,t): u 0 calm, 1 it tickles, 2 "ha", 3 "haa", 4 the hold, 5 the sneeze. Everything between is an in-between.
python3 sneeze.py -> sneeze.png"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,'..',q)) for q in('ink','chase2')]
from ink import *
from vrumm2 import EN,END,GU,GUL,RU,RUL,LA,BR,CR,CRD,MO,ell,rot
#        width top   lift tip(x) jaw  cheek purse  eyes in,up,r   crossed lids(l,r) their slope squint tilt  wrinkles
KEY=[dict(w=1.00,top=-228,lift=0,  tip=0,  h=-62,ck=0.,pu=1.0,ein=0, eup=0,  r=84,x=0.,y=.10,lid=.30,sl=.0, low=0.,a=0.,  wr=0.,back=0.),
     dict(w=.98, top=-222,lift=26, tip=30, h=-58,ck=0.,pu=.94,ein=8, eup=6,  r=86,x=.42,y=.34,lid=.10,sl=-.25,low=0.,a=.06,wr=.4,back=0.),
     dict(w=.92, top=-266,lift=70, tip=10, h=40, ck=-.25,pu=.70,ein=18,eup=14,r=88,x=.66,y=.52,lid=.24,sl=-.42,low=.06,a=-.05,wr=.7,back=.15),
     dict(w=.84, top=-322,lift=132,tip=-6, h=168,ck=-.55,pu=.60,ein=28,eup=10,r=92,x=.86,y=.66,lid=.40,sl=-.55,low=.12,a=.04,wr=1.,back=.35),
     dict(w=1.10,top=-250,lift=-6, tip=0,  h=-84,ck=1.,  pu=.90,ein=12,eup=-14,r=94,x=1.0,y=.30,lid=.03,sl=-.30,low=.10,a=0., wr=1.,back=0.),
     dict(w=1.16,top=-188,lift=60, tip=0,  h=250,ck=.35, pu=1.06,ein=-30,eup=-44,r=70,x=0.,y=0.,lid=.52,sl=.35,low=.50,a=0., wr=1.,back=1.)]
def sneeze(c,x,y,s,u,t=0,lw=5.4):
    u=min(max(u,0.),len(KEY)-1.0001);i=int(u);p=mixv(KEY[i],KEY[i+1],u-i) if u>i else KEY[i]
    hold=max(0.,1-abs(u-4)*1.6);tr=(3.+7*hold)*(1 if t%2 else -1)*(1 if u>.5 else 0)
    w,top,li,h,ck,pu=p['w'],p['top'],p['lift'],p['h'],p['ck'],p['pu'];c.save();c.translate(x+tr*.35,y);c.rotate(math.degrees(p['a']));c.scale(s,s);P=Pen(c,lw/s,None,t//2)
    B=lambda q:q*w
    # the dark behind everything, from hinge to hinge
    P.shape([(-B(300)-50*ck,-4),(-B(262),-60-li*.2),(-B(150),-60-li*.7),(p['tip'],-70-li),(B(150),-60-li*.7),(B(262),-60-li*.2),(B(300)+50*ck,-4),(B(258),10),(-B(258),10)],MO,line=False)
    # lower jaw: the bumper. In the hold it is pushed out and wobbles
    wb=lambda k:hold*9*sin(t*1.45+k*1.7);jb=h+146+26*hold
    P.shape([(-B(292)-54*ck,6),(-B(288)-70*ck,max(h*.7,34)),(-B(236)-34*ck,h+98+wb(0)),(-B(120),jb+wb(1)),(0,jb+8+wb(2)),(B(120),jb+wb(3)),(B(236)+34*ck,h+98+wb(4)),(B(288)+70*ck,max(h*.7,34)),(B(292)+54*ck,6),(B(300)+50*ck,-10,0),(B(262),4),(-B(262),4),(-B(300)-50*ck,-10,0)],RU)
    P.line([(-B(250)-40*ck,h*.66+34),(-B(206),h+80+wb(0)),(-B(110),jb-28+wb(1)),(B(110),jb-28+wb(3)),(B(206),h+80+wb(4)),(B(250)+40*ck,h*.66+34)],4./s*s,(.1,.1),RUL)
    # mouth: gets smaller and rounder while he breathes in, a tight row of teeth in the hold
    mt=-62-li;mb=h+100;mw=262*w*pu;M=P.shape([(-mw,mt+li*.55,0),(-mw*.5,mt+li*.15),(p['tip'],mt),(mw*.5,mt+li*.15),(mw,mt+li*.55,0),(mw*.99,mb*.55+mt*.2),(mw*.78,mb-26),(mw*.36,mb),(-mw*.36,mb),(-mw*.78,mb-26),(-mw*.99,mb*.55+mt*.2)],MO)
    gap=mb-mt
    def ins():
        if gap>150:
            cy=(mt+mb)/2+gap*.04;P.fill(ell(p['tip']*.4,cy,mw*.44,gap*.27),'#14060F');X=P.shape([(-mw*.70,mb-gap*.10),(-mw*.5,mb-gap*.30),(0,mb-gap*.38),(mw*.5,mb-gap*.30),(mw*.70,mb-gap*.10),(mw*.5,mb+30),(-mw*.5,mb+30)],'#A5323F')
            P.clip(X,lambda:[P.stroke(cr([(-mw+q*mw*.27,mb+20),(-mw+q*mw*.27+16,mb-gap*.16),(-mw+q*mw*.27+34,mb-gap*.36)],False),6.,False,(.1,.1),BR) for q in range(1,8)])
    P.clip(M,ins)
    n=9;hh0=min(78.,gap*.56);sp=mw*1.72/(n-1)
    for q in range(n): X=-mw*.86+q*sp;d=1-abs(q-4)*.05;y0=mt+li*.55*min(1,abs(X)/mw)**1.4*1.0+6;hh=hh0*d*(1 if q%2 else .84);P.shape([(X-sp*.46,y0-18,0),(X+sp*.46,y0-18,0),(X+sp*.28,y0+hh*.72),(X+2,y0+hh,0),(X-sp*.26,y0+hh*.72)],CR)
    for q in range(n-1): X=-mw*.74+q*sp*.98;y0=mb-10-22*(abs(X)/mw)**2;hh=hh0*.86*(1 if q%2 else .84);P.shape([(X-sp*.44,y0+16,0),(X+sp*.44,y0+16,0),(X+sp*.27,y0-hh*.7),(X,y0-hh,0),(X-sp*.25,y0-hh*.7)],CR)
    # hood
    bk=p['back']*46;tp=p['tip'];ho=[(-B(304)-58*ck,-6+14*ck),(-B(320)-92*ck,-72+18*ck),(-B(264)-40*ck,-160-bk*.4),(-B(150),top+14),(0,top),(B(150),top+14),(B(264)+40*ck,-160-bk*.4),(B(320)+92*ck,-72+18*ck),(B(304)+58*ck,-6+14*ck),(B(230),-34-li*.34),(B(118),-54-li*.78),(tp,-60-li),(-B(118),-54-li*.78),(-B(230),-34-li*.34)]
    band=[(-B(330)-90*ck,-46+16*ck),(-B(232),-76-li*.32),(-B(118),-96-li*.70),(tp,-104-li*.92),(B(118),-96-li*.70),(B(232),-76-li*.32),(B(330)+90*ck,-46+16*ck)]
    H=P.shape(ho,EN,line=False)
    def sh():
        P.fill(band+[(B(340)+90*ck,60,0),(-B(340)-90*ck,60,0)],END)
        if ck>.2: [P.fill(ell(sd*(B(286)+40*ck),-58,70*ck,40*ck),'#6FB0A6') for sd in(-1,1)]                       # cheeks full of air
        P.stroke(cr(band,False),4.6,False,(0,0))
    P.clip(H,sh);P.stroke(cr(ho,True),P.w,True)
    # the tip of the nose: everything starts here
    wr=p['wr'];ty=-60-li
    for k in range(3):
        o=26+k*22
        if wr>k*.3: hk=max(.16,min(1.,(ty-top-26)/136.));P.clip(H,lambda k=k,o=o:P.line([(tp-o-34,ty-6-(56+k*20)*hk),(tp-o*.45,ty-6-(72+k*24)*hk),(tp,ty-6-(56+k*24)*hk),(tp+o*.45,ty-6-(72+k*24)*hk),(tp+o+34,ty-6-(56+k*20)*hk)],5.*min(1,(wr-k*.3)*3)*(.55+.45*hk),(.35,.35)))   # they lie on the hood, however thin it gets
    if .4<u<2.6: [P.line([(tp+sd*(16+j*13),ty+10+j*4),(tp+sd*(28+j*15),ty+26+j*7)],3.6,(.3,.4)) for sd in(-1,1) for j in range(2)]      # it trembles
    for sd in(-1,1):
        for k in range(2): P.line([(sd*(B(250)+30*ck),-140+k*30),(sd*(B(274)+44*ck),-122+k*30),(sd*(B(282)+52*ck),-96+k*30)],4.6,(.4,.4))
        P.shape(ell(sd*(B(302)+58*ck),-8+16*ck,25),GUL);P.line([(sd*(B(302)+58*ck)-10,-18+16*ck),(sd*(B(302)+58*ck)+10,2+16*ck)],4.6,(0,0))
    # lamps: lean towards each other until they touch
    for sd in(-1,1):
        r=p['r']*(1.12 if sd<0 else .90);X=sd*(106-p['ein']+(r-84)*.6);Y=top-68-p['eup'];X+=sd*bk*1.5;bx=sd*B(98);P.shape([(X-26,Y+r-14),(X+26,Y+r-14),(bx+42,top+34),(bx-42,top+34)],GU);P.shape(ell(X,Y,r+14),GUL);shut=p['low']+p['lid']>.97;e=P.shape(ell(X,Y,r),LA,4.6)
        def eye_():
            pr=24-3*hold;px=X-sd*p['x']*(r-pr-4);py=Y+p['y']*(r-pr*1.3-4);P.fill(ell(px+tr*.2,py,pr*.86,pr*1.22),INK)
            yy=Y-r+2*r*p['lid'];sl=p['sl']*60;P.fill([(X-150,Y-170,0),(X+150,Y-170,0),(X+150,yy-sd*sl,0),(X,yy-6),(X-150,yy+sd*sl,0)],END);p['lid']>.02 and P.line([(X-150,yy+sd*sl),(X,yy-6),(X+150,yy-sd*sl)],6.2,(0,0))
            if p['low']: yl=Y+r-2*r*p['low'];P.fill([(X-150,Y+170,0),(X+150,Y+170,0),(X+150,yl+10,0),(X,yl-10),(X-150,yl+10,0)],END);P.line([(X-150,yl+10),(X,yl-10),(X+150,yl+10)],5.6,(0,0))
        P.clip(e,eye_)
        if hold>.5: P.shape([(X+sd*r*.86,Y+r*.40,0),(X+sd*r*.86+15,Y+r*.40+34),(X+sd*r*.86,Y+r*.40+50),(X+sd*r*.86-15,Y+r*.40+34)],'#CFE3E6',3.4)     # one tear each
    if hold>.6:                                                                                                    # nothing moves but this
        for k in range(10): a=-pi*(k+.5)/10;R0=(B(400)+90*ck+8*tr*.3);P.line([(cos(a)*R0,-120+sin(a)*330),(cos(a)*(R0+44),-120+sin(a)*374)],4.6,(.35,.45))
    c.restore()
if __name__=='__main__':
    F=[]
    for k in range(6): fr=Frame('#4E6F6A');sneeze(fr.c,960,640,1.22,float(k),t=k);F.append(fr.arr())
    sheet(F,sys.argv[1] if len(sys.argv)>1 else 'sneeze.png',3,640)
