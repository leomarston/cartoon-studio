"""slip.py: the kitchen. He carries it like in a good restaurant. python3 slip.py 0 24 50 -> /tmp/sl.jpg, 'all' -> /home/claude/test/slip.mp4"""
from body import *
SC=.74;GY_=934;KBG='/home/claude/test/kitchen_full.png'
def whole(c,I,cx,cy,r=0.,w=196,h=142):
    R=lambda x,y:(cx+x*cos(r)-y*sin(r),cy+x*sin(r)+y*cos(r));E=[];nx,ny=9,7
    for i in range(nx): E+=[(*R(-w/2+w*i/nx,-h/2),0),R(-w/2+w*(i+.5)/nx,-h/2-9)]
    for i in range(ny): E+=[(*R(w/2,-h/2+h*i/ny),0),R(w/2+9,-h/2+h*(i+.5)/ny)]
    for i in range(nx): E+=[(*R(w/2-w*i/nx,h/2),0),R(w/2-w*(i+.5)/nx,h/2+9)]
    for i in range(ny): E+=[(*R(-w/2,h/2-h*i/ny),0),R(-w/2-9,h/2-h*(i+.5)/ny)]
    I.fill(E,'#DDAE6C');I.clip(E,lambda:I.fill([(*R(-130,30),0),R(0,40),(*R(130,26),0),(*R(130,120),0),(*R(-130,120),0)],'#C48F50'));I.line(E,4.,closed=True);[c.drawOval(skia.Rect.MakeXYWH(R(x,y)[0]-4,R(x,y)[1]-3.4,8.,6.8),skia.Paint(AntiAlias=True,Color=col('#8E5F2F'))) for x in(-66,-33,0,33,66) for y in(-40,0,40)]
SH_=[[(-52,-34,0),(-30,-44),(6,-46,0),(20,-16),(-4,-6,0),(8,22),(-20,30,0),(-46,20)],[(-40,-22,0),(-8,-34),(30,-26,0),(38,4),(18,24,0),(-12,12),(-34,20,0)],[(-26,-18,0),(4,-26),(28,-8,0),(16,18),(-14,20,0)],[(-18,-12,0),(10,-16),(18,6,0),(-6,14,0)]]
def shard(c,I,k,x,y,r,s=1.): P=place(SH_[k],x,y,r,s);I.fill(P,'#DDAE6C');I.clip(P,lambda:I.fill(place([(-70,12),(0,16),(70,10),(70,80,0),(-70,80,0)],x,y,r,s),'#C48F50'));I.line(P,3.8,closed=True);[c.drawOval(skia.Rect.MakeXYWH(p[0]-3.4,p[1]-3.,6.8,6.),skia.Paint(AntiAlias=True,Color=col('#8E5F2F'))) for p in place([(-22,-20),(0,4)] if k<2 else [(2,-4)],x,y,r,s)]
def marble(c,I,x,y,r=0.,R_=30.,sq=1.):
    E=[(x+R_*cos(t)/sq**.5,y+(R_*sin(t)+R_)*sq-R_) for t in np.linspace(0,2*pi,18,endpoint=False)];I.fill(E,'#6FA37C');I.clip(E,lambda:(I.fill(place([(-34,-6),(-10,-14),(12,4),(34,-2),(30,12),(8,18),(-14,2),(-34,10)],x,y,r),'#E8D9A0'),I.fill([(x-40,y+14),(x,y+22),(x+40,y+8),(x+40,y+50,0),(x-40,y+50,0)],'#4C7F60')));I.line(E,3.8,closed=True);I.fill([(x-16,y-16),(x-8,y-21),(x-4,y-17),(x-12,y-11)],'#F4F0E3')
def puff(I,x,y,r,k):
    P=[]
    for i in range(7): a=i*2*pi/7+k;m=1.+.14*((i*3+k)%2);P+=[(x+cos(a)*r*.74,y+sin(a)*r*.54,0)]+[(x+cos(a+z)*r*m,y+sin(a+z)*r*.76*m) for z in(.22,.45,.68)]
    I.fill(P,'#EFEADB');I.line(P,3.2,closed=True)
X0_,VX_=-160.,42.
def st(d):
    """returns: pose of him, his x, extra things"""
    ex=dict(bis=None,mar=(936,GY_-4,0.,1.),pieces=[],m=None,puffs=[],lines=[]);T_=lambda p,x:(lambda u,v:(x+(u+p.get('shift',(0,0))[0])*SC,GY_+(v+p.get('shift',(0,0))[1])*SC))
    hb=lambda p,x,r=0.,dy=0.:(*T_(p,x)(p['ra'][2][0]+38,p['ra'][2][1]-92+dy),r)
    if d<25:
        x=X0_+VX_*d;p=walk(d);ex['bis']=hb(p,x,.05*sin(d*pi/4))
        if d==14 or d==15: p['h']=dict(p['h'],lid=(.1,.05),px=-10,py=2)                      # a look: does everybody see this?
    elif d<36:
        x=920.;p=dict(POS['oh']);p['h']=dict(p['h']);w=(-1)**(d//2)
        if d==25: p['shift']=(0,16);p['h'].update(lid=(.98,.98),mouth='smug',ear='arch',pop=1.);ex['mar']=(936,GY_-4,.1,.86)
        elif d<30: p['h'].update(lid=(.98,.98) if d<28 else (.2,.1),mouth='smug' if d<28 else 'flat',ear='arch',pop=1.,px=-6,py=18);ex['mar']=(936+3*w,GY_-4,.1*w,.94);p['rf']=(p['rf'][0],p['rf'][1],p['rf'][2],5.*w)
        else: p['rot']=-4+1.5*w;p['shift']=(3*w,0)
        ex['bis']=hb(p,x,.04*w if d>=30 else 0.)
    elif d<48:                                                   # nothing under him that stays where it is
        k=d-36;x=920.-4*(k%3);p=dict(POS['oh']);p['b']=['crouch','banana','proud'][k%3] if k%3!=1 else 'stand';a=k*2.1;p['neck']=[(34,-372),(-4,-470),(-26,-480)][k%3];p['rot']=[14,-2,-20][k%3];p['h']=dict(lid=(-1.2,-1.2),pop=1.12,pr=5.,px=6,py=16,mouth='grit',brow=(-18,-18),ear=['low','up','arch'][k%3])
        def fo_(a): return (18+118*cos(a),-86+52*sin(a))
        p['rf']=((-24,-146),(30+40*cos(a),-120),fo_(a),30*sin(a));p['lf']=((30,-146),(20+40*cos(a+pi),-120),fo_(a+pi),30*sin(a+pi));p['ghost']=[fo_(a-.8),fo_(a-1.5),fo_(a+pi-.8),fo_(a+pi-1.5)]
        p['la']=((-30,-430),(-140,-400+60*sin(a)),(-200+30*cos(a),-430+110*sin(a)),'splay',170+50*sin(a));p['ra']=((14,-420+(60 if k%3==0 else 0)),(176,-396+20*sin(a)),(306+20*cos(a),-490+34*sin(a)),'tray',-10.+12*sin(a));ex['bis']=hb(p,x,.34*sin(a),-4);ex['mar']=(934+12*cos(a),GY_-4,a,1.);ex['puffs']=[(930-90-40*(k%3),GY_+4,20+9*(k%3),k),(930+110+36*((k+1)%3),GY_+6,18+8*((k+1)%3),k+2)]
    elif d<50:
        x=920.;p=dict(POS['rutsch']);u=d-48;p['shift']=(0,-30-70*u);p['rot']=-34-16*u;ex['bis']=(1010+16*u,360-170*u,-.5-.6*u);ex['mar']=(560-40*u,800-430*u,2.,1.)
    elif d<59:
        x=900.;p=dict(POS['luft']);u=d-50;p['shift']=(0,[-150,-196,-214,-220,-222,-222,-220,-212,-60][u]);p['h']=dict(p['h']);ex['mar']=None;ex['bis']=(1040,-60,1.) if u==0 else None
        if u in(5,6,7): p['h'].update(px=-14,py=8,lid=(-.35,-.35),mouth='flat',pop=1.05)      # and to us
        if u==8: p['sq']=(1.12,.92);ex['lines']=[(700,300,700,560),(830,240,830,520),(980,260,980,540),(1110,320,1110,600)]
        else: p['la']=(p['la'][0],p['la'][1],(p['la'][2][0]+8*(u%2),p['la'][2][1]),'splay',120.+14*(u%2))
    elif d<68:
        x=900.;ex['mar']=None
        if d<61: p=dict(POS['platsch']);k=d-59;ex['puffs']=[(620-50*k,GY_-10,58+16*k,1),(740,GY_+30,44+18*k,2),(1010,GY_+34,48+16*k,3),(1200+50*k,GY_-8,60+14*k,4)]
        elif d==61: p=dict(POS['liegt'],shift=(0,-46));ex['puffs']=[(540,GY_-24,56,1),(1290,GY_-20,54,4)]
        else: p=dict(POS['liegt']);p['h']=dict(p['h'],lid=(.98,.98) if d<64 else (.3,.2));ex['puffs']=[(500,GY_-34,38,1),(1330,GY_-30,34,4)] if d<63 else []
    else:
        x=900.;ex['mar']=None;p=dict(POS['liegt']);h=dict(p['h']);up=((-116,-104),(-40,-230),(-8,-372),'tray',-6.);lo=p['ra']
        if d<70: h.update(lid=(-1.2,-1.2),px=26,py=-6,pop=1.08,brow=(-20,-18),ear='up',mouth='ajar')
        if 70<=d<76:
            u=[.35,.8,1.05,1.12,.86,1.][d-70];p['ra']=(up[0],tuple(a+(b-a)*min(1,u) for a,b in zip(lo[1],up[1])),tuple(a+(b-a)*u for a,b in zip(lo[2],up[2])),'tray',-6.);h.update(lid=(-1.2,-1.2),px=26,py=-4,pop=1.08,brow=(-20,-18),ear='up',mouth='grit' if d<74 else 'wob')
        if d>=76: p['ra']=up
        bb=hb(dict(p,ra=up),x)
        if d in(71,72): ex['bis']=(bb[0]+16*(73-d),bb[1]-330*(73-d),.5*(73-d))
        if d==73: ex['bis']=(bb[0],bb[1]-14,.06)
        if d==74: ex['bis']=(bb[0],bb[1]+36,-.05)
        if 75<=d<90: ex['bis']=bb
        if 77<=d<88: p['b']='liebreath' if 78<=d<82 else 'lie';h.update(lid=(.98,.98),mouth='smug',brow=(-10,-8),ear='low',pop=1.)
        if d in(88,89): h.update(lid=(-1.2,-1.2),px=26,py=-10,pop=1.12,brow=(-22,-22),ear='up',mouth='wob');ex['mar']=(bb[0]+6,bb[1]-560+300*(d-88),1.,1.)
        if d>=90:
            k=d-90;p['ra']=(up[0],up[1],(up[2][0],up[2][1]+[34,10,0][min(2,k)]),'tray',-6.);h.update(lid=(.98,.98) if k<3 or d in(103,104) else (.0,-.08),mouth='flat',ear='low',px=-16,py=6,brow=(0,0),pop=1.);hx,hy=bb[0],bb[1]+66
            fly=[(0,-30,-70,-.3,-40,150),(1,60,-40,.5,60,170),(2,-70,-110,1.,-150,196),(3,110,-100,2.,190,236)]
            for n,dx,dy,r,ex_,ey_ in fly:
                u=min(1.,k/4.);px_=hx+dx+(ex_-dx)*u;py_=hy-70+dy+(ey_-dy+70)*u*u-130*u*(1-u)
                if n==0 and k>=4: px_,py_,r=956,GY_-194*SC+2,.06
                if n==1 and k>=4: px_,py_,r=1090,GY_+26,.3
                if n==2 and k>=4: px_,py_,r=742,GY_-318*SC,.5
                if n==3 and k>=4: px_,py_,r=1240,GY_+34,1.
                if n==0 and d>=124: continue
                ex['pieces'].append((n,px_,py_,r+(1-u)*2.*(1 if n%2 else -1)))
            ex['mar']=(bb[0]+30+62*k,[bb[1]-80,bb[1]-130,bb[1]-60,bb[1]+110,GY_-40,GY_-90,GY_-70,GY_-24][k] if k<8 else GY_-4,.7*k,1.) if k<16 else None
            if k==0: ex['lines']=[(bb[0]+cos(a)*120,bb[1]-20+sin(a)*100,bb[0]+cos(a)*200,bb[1]-20+sin(a)*170) for a in np.linspace(-2.9,.1,7)]
            if d>=112: h.update(px=20 if d<126 else 26,py=20,lid=(-.05,-.1))                    # who's that now
            if 132<=d: h.update(px=-16,py=6,lid=(.12,.05))
            if d>=136: h.update(lid=(.98,.98));u=min(1.,(d-136)/3.);p['ra']=(up[0],tuple(a+(b-a)*u for a,b in zip(up[1],(-30,-200))),tuple(a+(b-a)*u for a,b in zip(up[2],(60,-176))),'splay',-6+44*u)
            if 108<=d<120: ex['m']=(1500-37*(d-108)-0,d*pi/2.,1,dict(bis=False,arm='air' if 0 else 'hug',l=1.,r=1.))
            if 120<=d<126: ex['m']=(1072,0.,1,dict(bis=False,arm='give' if 121<=d<124 else 'hug',lean=-34 if 121<=d<124 else 0,l=.9,r=.9,sq=1. if d%2 else 1.03))
            if d>=126: ex['m']=(1072+46*(d-126),d*pi/2.,-1,dict(bis=False,l=1.,r=0.,ear=.2))
        p['h']=h
    return p,x,ex
N=148
def cam(d):
    if 24<=d<30: return 2.55,925,842
    if 30<=d<36: return 1.75,935,520
    if 61<=d<92: return 1.36,900,640
    if 92<=d<108: return 1.72,860,735                              # nobody says anything
    if d>=108: return 1.36,960,680
    return 1.22,930,622
def frame(d,bg):
    k_,cx,cy=cam(d);ZOOM[0]=k_*SC**.4;p,x,ex=st(d)
    if k_!=1: bg=cv2.warpAffine(bg,np.float32([[k_,0,960-cx*k_],[0,k_,540-cy*k_]]),(W,H),flags=cv2.INTER_CUBIC)
    def g(c):
        c.translate(960-cx*k_,540-cy*k_);c.scale(k_,k_);I=Pen(c,4.,d+50 if d<60 else 60);sy=p.get('shift',(0,0))[1]
        w=(250 if p['b'] in('lie','liebreath','slam') else 120)*(1 if sy>-60 else .8);sx=x-(20 if w>200 else 0)
        I.fill([(sx-w,GY_+6),(sx-w*.4,GY_-10),(sx+w*.6,GY_-8),(sx+w*1.1,GY_+8),(sx+w*.5,GY_+26),(sx-w*.6,GY_+26)],'#4F5A60',a=.42)
        for q in ex['puffs']: puff(I,*q)
        def biscuit():
            if ex['bis']: b=ex['bis'];c.save();c.translate(b[0],b[1]);c.scale(SC,SC);whole(c,Pen(c,4.,3),0,0,b[2]);c.restore()
        if ex['mar'] and d<48: marble(c,Pen(c,4.,2),*ex['mar'][:3],22.,ex['mar'][3])
        if ex['m'] and ex['m'][2]>0 and d<120: pass
        c.save();c.translate(x,GY_);c.scale(SC,SC)
        if 'ghost' in p: J=Pen(c,3.4,d);[foot(J,*g_,20.,GS) for g_ in p['ghost'][1::2]]
        full(c,{k:v for k,v in p.items() if k!='ghost'});c.restore();biscuit()
        for n,a,b,r in ex['pieces']: shard(c,Pen(c,4.,n),n,a,b,r,SC*1.1)
        if ex['mar'] and d>=48: marble(c,Pen(c,4.,2),*ex['mar'][:3],22.,ex['mar'][3])
        if ex['m']:
            mx,ph,sg,q=ex['m'];c.save();c.translate(mx,GY_+40);c.scale(SC*1.02*sg,SC*1.02);c.translate(-1130,-944);mo(c,{**q,'stand':ph})
            if d>=124: shard(c,Pen(c,4.,1),0,1052,828,.2,1.25);limb(Pen(c,3.9,5),[(1060,800),(1046,826),(1064,846)],(16,15,14),'#85746A')
            c.restore()
        [I.line([(a,b),(e,f)],8.,(.2,.9),'#FBF6E6') for a,b,e,f in ex['lines']]
    o=over(bg,g)
    if d in(59,60,90): dx,dy=((0,20),(0,-10),(8,6))[(59,60,90).index(d)];o=cv2.warpAffine(o,np.float32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return o
if __name__=='__main__':
    bg=cv2.imread(KBG)
    if sys.argv[1]=='all':
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','/home/claude/test/slip.mp4'],stdin=subprocess.PIPE)
        for d in range(N): b=frame(d,bg).tobytes();p.stdin.write(b);p.stdin.write(b)
        p.stdin.close();p.wait()
    else:
        L=[int(x) for x in sys.argv[1:]];R_=[]
        for d in L: a=cv2.resize(frame(d,bg),(800,450),interpolation=3);cv2.putText(a,str(d),(8,26),0,.8,(0,0,0),2,16);R_.append(a)
        while len(R_)%3: R_.append(R_[0]*0)
        cv2.imwrite('/tmp/sl.jpg',np.vstack([np.hstack(R_[i:i+3]) for i in range(0,len(R_),3)]),[1,88])
