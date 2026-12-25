"""biscuit.py: the drawing test. One camera, no cut. He smells it, sees it, wants it, looks left and right, sneaks, is caught, leans on it as if nothing were the matter, and it rolls away"""
from move import *
from poses import POS,E_
P=lambda base,**k:{**(POS[base] if isinstance(base,str) else base),**k}
S_,GX,GY=1.32,960,905
BX0=430.;BR=66.
# ---------------------------------------------------------------- the acting
idle=dict(yaw=-.75,pos=(-350,0,0),ls=.12,bs=-.22,lf=-.04,bf=.10,hp=-.02,hr=-.06,look=(-.35,-.25),lu=(.46,.46),br=((.05,.0),(.05,.0)),mouth=('line',-.25,.8),earL=E_(.32,.35,.7,.4),earR=E_(.42,.5,.9,.5),handL=((62,104,8),'fist',(-.8,-.4,.1),0),handR=((-88,66,-4),'relax',(0,-1,.1),0),elL=(1,.1,-.4),footL=((40,0,14),.55,0),footR=((-30,0,-4),-.25,0))
sniff1=P(idle,hp=.22,bf=-.02,st=1.05,look=(.2,.45),lu=(.20,.20),muz=(.2,.6),mouth=('line',0.,.6),earL=E_(.24,.05,.2,.2),earR=E_(.3,.2,.4,.3),puff=.10)
sniff2=P(sniff1,muz=(-.1,1.5),puff=.28,st=1.07,hp=.27)
turn1=P(idle,yaw=-.10,hy=.25,hp=-.18,ls=0,bs=0,bf=.28,st=.92,hip=(0,84,0),look=(.7,-.1),lu=(.9,.9),earL=E_(.35,.5,.6,.3),earR=E_(.35,.5,.6,.3),mouth=('line',.1,.6))
take=P('want',pos=(-350,0,0),yaw=.95,st=1.30,hip=(0,112,0),bf=-.10,lf=-.14,look=(.45,-.05),pup=.55,eye=1.2,br=((1.0,-.1),(1.0,-.1)),mouth=('o',1.1,1.),earL=E_(.10,-.10,-.1,.0,1.12),earR=E_(.10,-.10,-.1,.0,1.12),handL=((96,136,20),'open',(.6,.75,.1),0),handR=((-96,136,20),'open',(-.6,.75,.1),0),elL=(.5,-1,0),elR=(-.5,-1,0),footL=((26,14,8),.2,.35),footR=((-26,14,4),-.2,.35),shadow=.85)
want=P('want',pos=(-350,0,0),yaw=.95,look=(.45,-.15))
want2=P(want,ls=.10,bs=.10,hr=.14,st=1.08,look=(.45,-.15),pup=1.6)
want3=P(want,ls=-.10,bs=-.10,hr=-.12,st=1.02,look=(.45,-.15),pup=1.6)
lookL=P(idle,yaw=-1.0,hy=-.35,ls=0.,bs=0.,lf=.30,bf=.34,hip=(0,84,0),hp=.35,look=(-.75,0),lu=(.26,.26),la=(.35,.35),br=((-.2,.3),(-.2,.3)),mouth=('line',-.1,.6),earL=E_(.2,.9,.4,.2),earR=E_(.2,.9,.4,.2),handL=((66,66,46),'relax',(.2,-.7,.6),0),handR=((-66,66,46),'relax',(-.2,-.7,.6),0),elL=(1,.2,-.4),elR=(-1,.2,-.4))
def sneakstep(x,lead,ph):
    """one drawing of the walk. lead 'L': the left foot is on its way. ph 0..1"""
    up=sin(ph*pi);reach=dict(L=1,R=-1)[lead];wob=.10*reach
    base=P('sneak',yaw=1.02,ls=wob*(.5-ph)*1.4,st=1.12+.14*up,hip=(0,78+24*up,-38+36*ph),lf=.72-.22*up,bf=.42+.16*up,hp=.98-.12*up,pos=(x,0,0),look=(.6,.05-.2*up),earL=E_(.10,1.05+.25*(1-up),.5,.1),earR=E_(.12,.95+.25*(1-up),.6,.1))
    a=(74,140-22*(1-up),128-22*ph);b=(-84,104+18*up,70+20*ph);a,b=(a,b) if lead=='L' else ((74,120+18*up,86+20*ph),(-84,112-16*(1-up),108-20*ph))
    base['handL']=(a,'relax',(.1,-.85,.45),0);base['handR']=(b,'relax',(-.1,-.85,.45),0);return base
def sneak(x0,n,step=158.,per=(0,.07,.20,.42,.68,.90,1.,1.)):
    """tiptoe. The standing foot doesn't move by a hair"""
    out=[];zL,zR=16.,-16.;fL=x0+30;fR=x0-20
    for i in range(n):
        ld='R' if i%2==0 else 'L';a=fR if ld=='R' else fL;b=(fL if ld=='R' else fR)+step*.62
        for j,u in enumerate(per):
            mid=(a*(1-u)+b*u);other=fL if ld=='R' else fR;x=.5*(mid+other)-4;h=80*sin(pi*u)**.8 if 0<u<1 else 0;p=sneakstep(x,ld,u);sw=(mid,h,zR if ld=='R' else zL,1.35,-.75*sin(pi*u*.9)+.35*(u<.3)*sin(pi*u*3));st=(other,0.,zL if ld=='R' else zR,1.35,0.)
            out.append(world(p,L=sw if ld=='L' else st,R=sw if ld=='R' else st))
        if ld=='R': fR=b
        else: fL=b
    return out,fL,fR
W,fL,fR=sneak(-350.,4);xe=.5*(fL+fR)-4
reach0=world(P('sneak',yaw=1.05,pos=(xe,0,0),hip=(0,92,-6),lf=.46,bf=.30,st=1.20,hp=.62,look=(.65,.2),lu=(.1,.1),la=(.2,.2),br=((.35,-.1),(.35,-.1)),mouth=('smile',.9,1.),handL=((70,128,136),'open',(-.1,.15,1),1.2),handR=((-70,122,140),'open',(.1,.15,1),-1.2),elL=(.8,-.6,0),elR=(-.8,-.6,0)),L=(fL,0,16,1.35),R=(fR,0,-16,1.35))
reach1=P(reach0,st=1.30,hp=.70,mouth=('open',1.1,1.),handL=((62,124,166),'grab',(-.2,.0,1),1.2),handR=((-60,118,170),'grab',(.2,.0,1),-1.2))
frz=P('freeze',pos=(xe,0,0),yaw=-.15,hp=.02)
frz=world(frz,L=(xe+24,0,10,.15),R=(xe-34,0,4,-.25));BX0=xe+196.
sq=P(frz,hip=(0,70,0),st=.80,lu=(1,1),earL=E_(.6,.9,.6,.4,.95),earR=E_(.6,.9,.6,.4,.95),mouth=('line',-.4,.7),br=((.1,-.2),(.1,-.2)),handL=((80,64,30),'fist',(0,-1,.2),0),handR=((-80,64,30),'fist',(0,-1,.2),0))
dart=P(frz,look=(-.9,0));dart2=P(frz,look=(.95,.0))
BXs=BX0
lean=world(P('whistle',pos=(BXs-150,0,6),yaw=-.42,ls=.34,bs=.10,bf=-.10,hy=-.12,hp=.10,hr=-.10,look=(-.62,.55),mouth=('smile',.7,.9),handL=((136,126,4),'relax',(.9,-.25,.1),0),elL=(.3,.8,-.3),handR=((-58,96,34),'fist',(.75,-.55,.2),0),elR=(-1,.25,-.25)),L=(BXs-176,0,10,.1),R=(BXs-120,16,34,-.9,.9))
HL=((BXs-6,2*BR+13,12),(.72,-.66,.2));lean=hands(lean,L=HL)
lean2=P(lean,mouth=('whistle',1,1),puff=.35,hp=.20,hr=-.18)
lean3=P(lean,mouth=('whistle',1,1),puff=.15,hp=.12,hr=-.02,look=(-.85,.15))
gone=P(lean,look=(.85,-.05),mouth=('line',-.2,.6),lu=(0,0),eye=1.1,br=((.6,-.2),(.6,-.2)),hy=.35,hp=-.05,pup=.6)
gone2=P(gone,look=(-.1,0),pup=.42,mouth=('line',-.6,.6),hy=0.,eye=1.18)
fall=P(gone2,hwt=.6,hw=(.4,.1,.1),yaw=.75,pos=(BXs-150,0,6),ls=.10,bs=.10,lf=.95,bf=.15,hip=(0,84,6),st=1.22,hy=0.,hp=.35,hr=0,look=(.3,-.3),pup=.4,eye=1.2,mouth=('scream',.9,.9),handL=((96,170,120),'open',(.4,.6,.6),0),handR=((-90,160,120),'open',(-.4,.6,.6),0),elL=(1,.5,0),elR=(-1,.5,0),footL=((30,26,-60),0,.9),footR=((-34,60,-84),0,1.2),earL=E_(.2,1.3,.3,.1),earR=E_(.3,1.1,.4,.2))
prone=dict(yaw=1.30,pos=(BXs-150,0,10),hip=(0,56,-50),lf=1.52,bf=.10,st=1.22,hwt=1.,hw=(.30,.02,.16),look=(-.12,-.12),pup=.8,lu=(.42,.42),br=((.1,-.1),(.1,-.1)),mouth=('line',-.35,1.),earL=E_(1.35,.1,.2,.75),earR=E_(1.55,.1,.2,.7),elL=(1,.5,-.3),elR=(-1,.6,-.3),footL=((36,20,-172),.35,1.25),footR=((-40,20,-166),-.35,1.25),shadow=1.)
prone=hands({**prone,'ordL':'back','handL':((0,0,0),'flat',(0,0,1),0),'handR':((0,0,0),'flat',(0,0,1),0)},L=((BXs+150,15,30),(.95,-.05,.3)),R=((BXs-120,15,136),(-.15,-.05,1)))
flat0=P(prone,hip=(0,50,-30),st=1.18,lu=(1,1),mouth=('grit',.8,1.),earL=E_(1.5,.1,.1,.4,.95),earR=E_(1.6,.1,.1,.4,.95),hw=(.30,-.22,.05))
flat=prone
perk=P(prone,look=(.75,.1),lu=(.12,.12),earL=E_(.20,.0,.0,.05),hw=(.62,.05,.10),mouth=('line',-.1,.8),br=((.5,-.1),(.5,-.1)))
sigh=P(prone,lu=(.72,.72),look=(-.15,-.4),mouth=('line',-.6,.9),hw=(.30,-.12,.20),puff=.2)
blink=lambda p:P(p,lu=(1,1))
K1=play([(idle,'cut',5),(blink(idle),'cut',1),(idle,'cut',3),(sniff1,'soft',1),(sniff2,'cut',2),(sniff1,'cut',1),(sniff2,'cut',2),(turn1,'drop',1),(take,'pop',3),(want,'drop',1),(want2,[.3,.8,1.],0),(want3,[.3,.8,1.],0),(want2,[.3,.8,1.],1),(blink(want2),'cut',1),(want2,'cut',1),(lookL,'whip',3),(blink(lookL),'cut',1),(world(P('sneak',pos=(-345,0,0),yaw=1.28,lu=(.1,.1)),L=(-320,0,16,1.35),R=(-370,0,-16,1.35)),'whip',1)])
a0=len(K1);K2=W;a1=a0+len(K2)
K3=play([(K2[-1],'cut',1),(reach0,[.2,.6,.95,1.],1),(reach1,[.3,.8,1.],1)])[1:];a2=a1+len(K3)
K4=play([(reach1,'cut',0),(sq,[.7,1.],1),(frz,[.75,1.12,.96,1.],5),(dart,'cut',3),(dart2,'cut',3),(frz,'cut',2),(lean,[.04,.12,.28,.5,.72,.88,.97,1.],2),(lean2,[.3,.8,1.],3),(lean3,[.3,.8,1.],2),(lean2,[.3,.8,1.],3)])[1:];a3=a2+len(K4)
K5=play([(lean2,'cut',0),(gone,'snap',2),(gone2,[.4,1.],4),(fall,[.06,.34,.82,1.],0),(flat0,[.7,1.],1),(flat,[.6,1.1,1.],6),(blink(flat),'cut',1),(flat,'cut',9),(perk,[.5,1.1,1.],5),(sigh,'soft',9)])[1:]
ALL=K1+K2+K3+K4+K5;ALL=follow(ALL);N=len(ALL)
LON=a2;ROLL=a3-4;FALL=a3+5+2+2+4+3
if __name__=='__main__':
    print(N,'drawings',N*2/24,'s','light',LON,'roll',ROLL)
    import time;t=time.time();S=skia.Surface(480,270);draw(S.getCanvas(),View(240,220,.33),ALL[30]);print('one drawing',round(time.time()-t,2))
    idx=[int(x) for x in sys.argv[1:]] or list(range(0,N,3));C_=8;W_,H_=300,230;R_=(len(idx)+C_-1)//C_;S=skia.Surface(W_*C_,H_*R_);c=S.getCanvas();c.clear(C('#DED6C8'));f=skia.Font(None,13)
    for n,i in enumerate(idx):
        c.save();x,y=W_*(n%C_),H_*(n//C_);c.clipRect(skia.Rect.MakeXYWH(x,y,W_-3,H_-3));px=ALL[i]['pos'][0];draw(c,View(x+W_/2-px*.40,y+H_-28,.40,.12),ALL[i]);c.restore();c.drawString(str(i),x+4,y+14,f,fillp('#333333'))
    cv2.imwrite('/tmp/bi.jpg',S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],[1,90])
