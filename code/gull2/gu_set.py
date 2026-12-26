"""gu_set.py: the rock. Sky, sea, tower, a table for one. Five printings of it: noon, rain, evening, night, morning. python3 gu_set.py -> /tmp/gu_set.jpg"""
from gu_cast import *
GR=850.
PAL=dict(noon=dict(sky=('#8FD0BC','#BFE6D2'),cl='#FBF3DF',sea='#2E8C7E',se2='#1F6E68',foam='#FBF3DF',rk='#D9C9A6',rk2='#A9946E',sun='#FBF3DF',mul=(1.,1.,1.)),
 rain=dict(sky=('#6E9A9A','#8FB4B0'),cl='#5E8488',sea='#2A6E70',se2='#1A5058',foam='#D6E4E0',rk='#A9A08A',rk2='#7A6E5E',sun=None,mul=(.92,.86,.80)),
 eve=dict(sky=('#E2412C','#F4B52E'),cl='#F6D9A0',sea='#8A3A4A',se2='#5E2440',foam='#FBE3B0',rk='#D98A5E',rk2='#8E4A48',sun='#FBF3DF',mul=(.80,.86,1.)),
 night=dict(sky=('#14213A','#24487A'),cl='#2E5A8E',sea='#1B3A66',se2='#122848',foam='#A9C8E0',rk='#4E6488',rk2='#2C3E62',sun='#FBF3DF',mul=(.98,.72,.56)),
 morn=dict(sky=('#F7C6A2','#FBE9C8'),cl='#FFFFFF',sea='#4AA89A',se2='#2E8C7E',foam='#FFFFFF',rk='#E8D3AE',rk2='#B89A78',sun='#F4B52E',mul=(.97,1.,1.)))
_G={}
def grain(o,k=.042,seed=3):
    """paper, and ink that didn't take everywhere"""
    if 'g' not in _G:
        r=np.random.RandomState(seed);n=r.randn(H//2,W//2).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),.8);n/=n.std();m=cv2.GaussianBlur(r.randn(H//8,W//8).astype(np.float32),(0,0),3.);m/=m.std();n=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)*.8+cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC)*.5;_G['g']=cv2.merge([np.clip((1+k*n)*128,0,255).astype(np.uint8)]*3)
    return cv2.multiply(o,_G['g'],scale=1/128.)
def dry(c,x,y,w,h,cl,a,n=26,seed=1,ang=0.):
    """a dry brush: many thin streaks"""
    R=random.Random(seed);c.save();c.translate(x,y);c.rotate(ang);[F(c,poly([(R.uniform(0,w*.5),yy),(R.uniform(w*.5,w),yy+R.uniform(-2,2)),(R.uniform(w*.4,w*.9),yy+R.uniform(1,h/n*1.1))]),cl,a) for yy in[i*h/n for i in range(n)]];c.restore()
def sky(c,P,t=0):
    F(c,rrect(-1200,-900,4400,1900,0),P['sky'][0])
    for i in range(5): F(c,blob([(-1200,330+i*82,0),(-500,300+i*82+20*sin(i)),(300,350+i*82),(1100,310+i*82),(1900,345+i*82),(3200,320+i*82,0),(3200,1000,0),(-1200,1000,0)]),mixc(P['sky'][0],P['sky'][1],(i+1)/5.))
def disc(c,x,y,r,cl): [F(c,ell(x,y,r*k,r*k),cl,.16) for k in(1.3,1.7,2.2)];F(c,ell(x-5,y+4,r,r),cl)
def cloud(c,x,y,s,cl): c.save();c.translate(x,y);c.scale(s,s);p=un([ell(-90,0,70,44),ell(-10,-24,90,60),ell(90,0,76,46),rrect(-150,4,310,40,20)]);F(c,p,cl);dry(c,-120,10,240,30,'#14213A',.05,8,3);c.restore()
def sea(c,P,t,y0=640.,k=1.):
    """rows of cut paper, each a little behind the other"""
    for i in range(6):
        y=y0+i*44+i*i*5;ph=t*(.05+.012*i)+i*1.7;A=(7+i*3.)*k;cl=mixc(P['sea'],P['se2'],i/6.);X=np.arange(-1200,3300,150.);L=[(float(x)+26*sin(ph+i),y+A*sin(x*.011+ph)) for x in X];F(c,blob([(-1200,1700,0)]+L+[(3300,1700,0)]),cl);p=blob([(x,yy+7) for x,yy in L],False);c.drawPath(p,rough(3.4 if i<3 else 4.6,P['foam'],.75 if i%2 else .4))
def tower(c,P,lamp=0.):
    """what he is there for"""
    x=330.;b=blob([(x-150,GR+30,0),(x-96,-520,0),(x+96,-520,0),(x+150,GR+30,0)]);pr(c,[(b,CRM)],[(blob([(x-160,150,0),(x+180,150,0),(x+180,-110,0),(x-160,-110,0)]),RED),(blob([(x-180,640,0),(x+180,640,0),(x+180,390,0),(x-180,390,0)]),RED),(blob([(x+40,-560,0),(x+62,GR+40,0),(x+260,GR+40,0),(x+260,-560,0)]),'#14213A',.18)],6.5);d=blob([(x-46,GR+20,0),(x-46,GR-120),(x,GR-168),(x+46,GR-120),(x+46,GR+20,0)]);pr(c,[(d,'#24385E')],[(blob([(x+10,GR-190,0),(x+12,GR+30,0),(x+80,GR+30,0),(x+80,GR-190,0)]),'#182848')],6);F(c,ell(x+26,GR-70,6,6),YEL);w=blob([(x-22,330,0),(x-22,280),(x,258),(x+22,280),(x+22,330,0)]);pr(c,[(w,'#24385E' if lamp<.5 else YEL)],(),5.5)
def lamproom(c,lamp=0.): x=330.;pr(c,[(rrect(x-128,-548,256,34,4),'#24385E')],(),6);pr(c,[(rrect(x-70,-690,140,146,4),'#BFE6D2' if lamp<.5 else '#FFF3B8')],[(rrect(x+20,-700,70,170,0),'#14213A',.12)],6);[ln(c,[(x+u,-690),(x+u,-548)],4.5) for u in(-24,24)];pr(c,[(blob([(x-90,-688,0),(x-60,-740),(x,-776),(x+60,-740),(x+90,-688,0)]),RED)],(),6)
def rock(c,P):
    top=[(-420,GR+140),(-300,GR+34),(60,GR+8),(500,GR+16),(900,GR+2),(1330,GR+14),(1620,GR+30),(1740,GR+90),(1830,GR+190)];b=blob([(-500,1700,0)]+top+[(1960,1700,0)]);pr(c,[(b,P['rk'])],[(blob([(-520,1700,0),(-420,GR+190),(-100,GR+120),(400,GR+150),(800,GR+110),(1200,GR+156),(1560,GR+130),(1760,GR+220),(1960,1700,0)]),P['rk2'])],6.5);dry(c,-200,GR+40,900,60,P['rk2'],.35,14,2);dry(c,760,GR+34,700,54,P['rk2'],.35,12,5);[crv(c,p,4.5) for p in([(620,GR+70),(660,GR+110),(640,GR+160)],[(1240,GR+70),(1210,GR+100),(1250,GR+140)],[(120,GR+110),(170,GR+130),(230,GR+120)])]
def foamy(c,P,t,k=1.):
    """the sea at the foot of the rock"""
    y=GR+210+12*sin(t*.09);L=[(x,y+16*k*sin(x*.02+t*.12)+(14 if i%2 else -6)) for i,x in enumerate(range(-900,2700,130))];F(c,blob([(-900,1700,0)]+L+[(2700,1700,0)]),P['se2']);p=blob(L,False);c.drawPath(p,rough(13,P['foam']));c.drawPath(blob([(x+30,q+34) for x,q in L],False),rough(5,P['foam'],.6))
TX,TY,TW=1010.,GR+30.,190.                 # the table: middle, floor, half its width. The top is at TY-150
TT=TY-152.
def table(c,cloth=True):
    for sg in(-1,1): pr(c,[(poly([(TX+sg*(TW-60),TT),(TX+sg*(TW-30),TT),(TX+sg*(TW-6),TY),(TX+sg*(TW-30),TY)]),'#A86A4A')],(),5.5)
    p=blob([(TX-TW,TT-8,0),(TX+TW,TT-8,0),(TX+TW+10,TT+56,0),(TX+TW-50,TT+44),(TX+TW-110,TT+62,0),(TX+40,TT+46),(TX-30,TT+64,0),(TX-110,TT+46),(TX-TW-10,TT+58,0)]) if cloth else rrect(TX-TW,TT-8,2*TW,20,3)
    pr(c,[(p,CRM if cloth else '#A86A4A')],([(rrect(TX-TW-20+i*52,TT-20,26,110,0),RED,.8) for i in range(9)]+[(rrect(TX-TW-20,TT+16,2*TW+40,17,0),REDD,.45)]) if cloth else (),5.5)
def stool(c,x): [pr(c,[(poly([(x+sg*22,TY-92),(x+sg*36,TY-92),(x+sg*46,TY),(x+sg*32,TY)]),'#A86A4A')],(),5) for sg in(-1,1)];pr(c,[(rrect(x-54,TY-104,108,18,6),'#C98A5E')],(),5.5)
def salt(c,x,y,a=0.): c.save();c.translate(x,y);c.rotate(a);pr(c,[(blob([(-15,0,0),(-11,-34),(0,-48),(11,-34),(15,0,0)]),'#D6E4E0')],[(rrect(-20,-60,40,26,0),GRY)],5);[F(c,ell(u,-42,2,2),INKG) for u in(-5,0,5)];c.restore()
def tint(a,m): return cv2.merge([cv2.multiply(a[...,i],m[i]) for i in range(3)]+([a[...,3]] if a.shape[2]==4 else []))
if __name__=='__main__':
    O=[]
    for n in('noon','rain','eve','night','morn'):
        P=PAL[n];S=skia.Surface(W,H);c=S.getCanvas();c.save();c.translate(960,540);c.scale(.92,.92);c.translate(-1010,-560);sky(c,P);P['sun'] and disc(c,1560,200 if n!='eve' else 560,86,P['sun']);[cloud(c,x,y,s,P['cl']) for x,y,s in((760,160,1.),(1840,330,1.3),(1250,60,.7))];sea(c,P,10);tower(c,P,1. if n=='night' else 0.);rock(c,P);c.restore()
        a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy();S2=skia.Surface(W,H);c=S2.getCanvas();c.clear(0);c.translate(960,540);c.scale(.92,.92);c.translate(-1010,-560);stool(c,TX-90);keeper(c,dict(at=(TX-290,TY)));table(c);cup(c,TX-60,TT-8);egg(c,TX-60,TT-32);salt(c,TX+30,TT-8);gull(c,dict(at=(TX+130,TT-8),face=-1));foamy(c,P,10)
        b=tint(S2.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType),P['mul']);ia=255-b[...,3];O.append(cv2.resize(grain(cv2.add(cv2.multiply(a,cv2.merge([ia]*3),scale=1/255.),b[...,:3])),(960,540),interpolation=cv2.INTER_AREA))
    O.append(O[0]*0);cv2.imwrite('/tmp/gu_set.jpg',np.vstack([np.hstack(O[i:i+2]) for i in(0,2,4)]),[1,91])
