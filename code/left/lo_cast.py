"""lo_cast.py: Leftovers. Four heroes nobody else wanted, and somebody with eight arms.
(0,0) is the ground between the feet. python3 lo_cast.py -> /tmp/lo.jpg"""
import sys;sys.path[:0]=['/home/claude/show/toon']
import toon
from toon import *
toon.HA.update(maul=((.55,.6,.62),.10,(-.9,.5)),stop=((.0,.0,.0),.20,(-1.1,.0)),eins=((0.,1.,1.),.02,(-.5,.9)),platt=((.0,.0,.0),.06,(-1.0,.0)))
INK='#1D1233';WHI='#FFFDF6'
def F(c,p,cl,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
def rd(c,p,w,cl=INK,a=1.): c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
def ln(c,P,w,cl=INK,a=1.): rd(c,poly(P,False),w,cl,a)
def lp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def one(P,R):
    """a tube that never lets us down"""
    for i in range(6):
        try: return tube([(x+.31*i*(j%2),y+.17*i) for j,(x,y) in enumerate(P)],R)
        except RuntimeError: pass
    return tube([P[0],P[-1]],[R[0],R[-1]])
def M(w=20.,o=0.,c=.5,x=0.,t=1.,sh=0.): return dict(w=float(w),o=float(o),c=float(c),x=float(x),t=float(t),sh=float(sh))
# skin, shade, suit, shade, second, hair, shade | head: half width, half height
HE=dict(
 paw=dict(sk='#FFC9A0',skd='#EE9E78',su='#FF4F7B',sud='#C92C62',se='#FFE05C',ha='#FF7A3C',had='#D6521F',hw=66.,hh=60.,bw=26.,lw=9.,ls=.62),
 gus=dict(sk='#B9A7F2',skd='#8F7AD6',su='#1FB5AE',sud='#12857F',se='#F4F1FF',ha='#3B2A78',had='#281A58',hw=50.,hh=78.,bw=22.,lw=8.,ls=.62),
 mag=dict(sk='#8FD36B',skd='#5FA944',su='#3B4C9B',sud='#283574',se='#D9E2F0',ha='#E93B3B',had='#B01F2E',hw=68.,hh=54.,bw=30.,lw=11.,ls=.72),
 blip=dict(sk='#2A1650',skd='#1D0E3A',su='#8A3BE8',sud='#6322B4',se='#4BE3FF',ha='#8A3BE8',had='#6322B4',hw=58.,hh=62.,bw=24.,lw=9.,ls=.62))
K0=dict(at=(0.,0.),face=1,yaw=.4,tilt=0.,sq=1.,h=(0.,0.),b=(0.,0.),lid=(0.,0.),low=0.,px=.4,py=0.,pr=1.,eye=1.,brow=0.,ang=0.,m=M(),ex='',cheek=0.,hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,fl=None,fr=None,s=1.,arms=None,wea='wolke',rain=0.,zap=0.,sweat=0.,cape=0.,big=1.,stuff=0,noh=False,tear=0.)
def E(l=0.,px=.4,py=0.,pr=1.,r=None): return dict(lid=(l,l if r is None else r),px=px,py=py,pr=pr)
def rest(w): h=HE[w];return dict(fl=(-h['bw']*.62,0.,0.),fr=(h['bw']*.62,0.,0.),hl=(-h['bw']-13,-42.),hr=(h['bw']+13,-42.) if w!='paw' else (94.,-60.))
def cloud(c,x,y,s,kind,t,lw=6.,rain=0.,zap=0.):
    """what he feels, over his head"""
    c.save();c.translate(x,y);c.scale(s,s);G=Pic(c,lw/s,(.8,1.2),INK);cl,cd=dict(wolke=('#FFFFFF','#D6DAF2'),regen=('#8D93B8','#6A6F98'),blitz=('#4B4570','#322C52'),sonne=('#FFD23C','#F5A91E'),bogen=('#FFFFFF','#E4DDF8'))[kind]
    if kind=='sonne': G.group([(poly([polar((0,0),i*pi/8+t*.05,(46 if i%2 else 34)) for i in range(16)]),cl)],[(ell(12,12,30,30),cd)]);F(c,ell(-10,-6,4,5),INK);F(c,ell(10,-6,4,5),INK);ln(c,[(-9,8),(0,14),(9,8)],4)
    else:
        if kind=='bogen': [rd(c,(lambda p:(p.addArc(skia.Rect.MakeLTRB(-90+i*9,-74+i*9,90-i*9,106-i*9),185,170),p)[1])(skia.Path()),9.5,q) for i,q in enumerate(('#FF4F5E','#FFB02E','#FFE95C','#4FD18B','#4BB8FF'))]
        if rain:
            R=random.Random(t//2);[ln(c,[(x_,y_),(x_-4,y_+18)],4.5,'#5CC8FF') for x_,y_ in[(R.uniform(-46,46),14+R.uniform(0,92)*rain) for _ in range(int(9*rain)+1)]]
        G.group([(ell(-34,4,24,19),cl),(ell(-8,-10,30,26),cl),(ell(24,-2,28,22),cl),(ell(46,8,17,14),cl),(rrect(-52,2,108,20,10),cl)],[(blob([(-70,14,0),(-30,8),(0,12),(40,6),(80,12,0),(80,40,0),(-70,40,0)]),cd)])
        if zap: F(c,poly([(4,18),(-14,52),(0,50),(-12,92),(24,42),(8,44),(20,18)]),'#FFE95C');rd(c,poly([(4,18),(-14,52),(0,50),(-12,92),(24,42),(8,44),(20,18)]),4)
    c.restore()
def spoonlike(c,kind,s=1.,lw=4.):
    G=Pic(c,lw,(.6,1.),INK);cl,cd='#E3EAF5','#A9B6CF'
    if kind==0: G.group([(rrect(-3.5*s,-4*s,7*s,46*s,3),cl),(ell(0,-16*s,11*s,16*s),cl)],[(ell(3*s,-13*s,7*s,11*s),cd)])
    if kind==1: G.group([(rrect(-3.5*s,-6*s,7*s,48*s,3),cl),(rrect(-11*s,-18*s,22*s,14*s,4),cl)]+[(rrect((-11+i*7.5)*s,-36*s,5.5*s,24*s,2),cl) for i in range(3)],[(rrect(1*s,-6*s,4*s,50*s,1),cd)])
    if kind==2: G.group([(rrect(-3.5*s,0,7*s,42*s,3),'#8A5A3A'),(blob([(-7*s,2*s,0),(-7*s,-34*s),(3*s,-44*s,0),(8*s,-20*s),(7*s,2*s,0)]),cl)])
    if kind==3: G.group([(rrect(-5*s,20*s,10*s,44*s,4),'#33304A'),(ell(0,0,30*s,30*s),'#4A4768')],[(ell(0,0,22*s,22*s),'#35324E'),(ell(-8*s,-8*s,8*s,5*s),'#7A78A0')])
def hero(c,w,q,lw=7.,t=0,hand=None,mouthful=None):
    """one of the four. returns where the hands, the head and the mouth are"""
    s=HE[w];R0=rest(w);q={**K0,**(dict(kr='faust',ar=pi/2,br=-1) if w=='paw' and q.get('hr') is None else {}),**q}
    for k in R0:
        if q[k] is None: q[k]=R0[k]
    c.save();c.translate(*map(float,q['at']));c.scale(q['face']*q['s'],q['s']);G=Pic(c,lw,(.8,1.2),INK);bx,by=q['b'];hy0=-118.-s['hh']*.62;hx,hy=q['h'][0]+bx,hy0+q['h'][1]+by;sk,skd,su,sud=s['sk'],s['skd'],s['su'],s['sud'];out={}
    # the cape is short, they got the ones that were left
    if w in('paw','gus'):
        cp=q['cape'];wv=4*sin(t*.3);P=[(bx-16,by-108,0),(bx+14,by-108,0),(bx+4-30*cp,by-60-10*cp),(bx-22-58*cp,by-30-50*cp+wv,0),(bx-40-64*cp,by-34-66*cp-wv),(bx-52-50*cp,by-44-70*cp,0),(bx-34-20*cp,by-80-14*cp)];G.group([(blob(P),s['se'] if w=='paw' else '#FF8FB1')],[(blob([(bx-20,by-112,0),(bx-10-20*cp,by-60),(bx-40-50*cp,by-20,0),(bx-90,by-20,0),(bx-80,by-120,0)]),'#F0B429' if w=='paw' else '#E0658E',.8)])
    def leg(sg):
        f=q['fl'] if sg<0 else q['fr'];P=(bx+sg*s['bw']*.5,by-44);an=(f[0],f[1]-12);m=lp(P,an,.5);m=(m[0]+(6 if f[1]>-6 else 9),m[1]);r=s['lw'];G.group([(one([P,m,an],[r+2,r,r-1]),su if w!='blip' else sk),(move(blob([(-13,-15,0),(-15,-5),(-12,0,0),(20,0,0),(27,-6),(20,-15),(6,-18,0)]),f[0],f[1],f[2]),s['se'])],[(move(blob([(-18,-4,0),(32,-4,0),(32,6,0),(-18,6,0)]),f[0],f[1],f[2]),mixc(s['se'],INK,.22))])
    if q['arms']!='only': leg(-1);leg(1)
    bw=s['bw'];sq=q['sq']
    B_=[(bx-bw*.86,by-104),(bx-bw,by-60),(bx-bw*1.02,by-38),(bx,by-32),(bx+bw*1.02,by-38),(bx+bw,by-60),(bx+bw*.86,by-104)]
    S={sg:(bx+sg*bw*.84,by-88) for sg in(-1,1)}
    def arm(sg):
        h,kd,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);big=w=='paw' and sg>0;L=(28.,27.) if not big else (45.*q['big'],50.*q['big']);e,wr,g=ik(S[sg],h,L[0],L[1],bd,1.6);aa=a if a is not None else atan2(wr[1]-e[1],wr[0]-e[0]);out[sg]=(wr,aa);r=(9.5,8.5,8.) if not big else (13.,21.,30.);hs=s['ls'] if not big else 1.8*q['big'];cl,cd=(sk,skd) if w!='blip' else (sk,skd)
        G.group([(p,cl) for p in handp(wr,aa,kd,hs,-1 if sg>0 else 1)]+[(one([S[sg],e,wr],r),cl)],[(one([add(e,(4,8 if not big else 16)),add(wr,(4,8 if not big else 18))],[5,4] if not big else [12,16]),cd)] if e!=wr else [],root=[(S[sg][0],S[sg][1],r[0]+3)])
        G.group([(one([S[sg],lp(S[sg],e,.7)],[r[0]+3,r[0]+5]),su)],[],root=[(S[sg][0]-sg*3,S[sg][1],r[0]+4)])
        if not big and w!='gus': k=lp(e,wr,.72);d=atan2(wr[1]-e[1],wr[0]-e[0]);G.group([(tube([add(k,rot((0,-9),d)),add(k,rot((0,9),d))],[4.5,4.5]),s['se'])],lw=lw*.7)
    if q['arms']=='only': arm(-1);arm(1);hand and hand(c,out);c.restore();return out
    if q['arms']!='no': arm(-1)
    G.group([(blob(B_),su)],[(blob([(bx+bw*.25,by-120,0),(bx+bw*.45,by-60),(bx+bw*.2,by-20,0),(bx+80,by-20,0),(bx+80,by-120,0)]),sud)]+([(ell(bx+3,by-72,11,11),s['se'])] if w=='paw' else [(poly([(bx-8,by-84),(bx+10,by-84),(bx+2,by-72),(bx+12,by-72),(bx-6,by-52),(bx,by-66),(bx-10,by-66)]),s['se'])] if w=='gus' else [(rrect(bx-60,by-52,120,9,0),s['se'])] if w=='mag' else [(ell(bx,by-74,8,8),s['se']),(ell(bx,by-74,4,4),su)]))
    # the head: every one another shape
    c.save();c.translate(hx,hy);c.rotate(q['tilt']*57.3);c.scale(1/sq**.5,sq);H=Pic(c,lw,(.8,1.2),INK);hw,hh=s['hw'],s['hh'];X=q['yaw']*hw*.30
    if w=='paw': hp_=blob([(-hw,0),(-hw*.84,-hh*.72),(0,-hh),(hw*.84,-hh*.72),(hw,0),(hw*.80,hh*.72),(0,hh),(-hw*.80,hh*.72)])
    elif w=='gus': hp_=blob([(-hw*.86,-hh*.5),(0,-hh),(hw*.86,-hh*.5),(hw*.98,hh*.2),(hw*.72,hh*.84),(0,hh),(-hw*.72,hh*.84),(-hw*.98,hh*.2)])
    elif w=='mag': hp_=blob([(-hw,-hh*.6),(-hw*.8,-hh),(0,-hh*1.03),(hw*.8,-hh),(hw,-hh*.6),(hw*1.04,hh*.5),(hw*.8,hh*.98),(0,hh*1.02),(-hw*.8,hh*.98),(-hw*1.04,hh*.5)])
    else: hp_=blob([(-hw,hh*.35),(-hw*.72,-hh*.5),(-6-10*q['yaw'],-hh*1.45,0),(hw*.72,-hh*.5),(hw,hh*.35),(hw*.6,hh*.92),(0,hh),(-hw*.6,hh*.92)])
    if w=='paw': [H.group([(blob([(sg*46-X*.4-sg*4,-40),(sg*62-X*.4,-66),(sg*88-X*.4,-62),(sg*92-X*.4,-36),(sg*66-X*.4,-22)]),s['ha'])],[(ell(sg*80-X*.4+8,-34,24,20),s['had'])]) for sg in(-1,1)]
    if w in('gus','mag'): [H.group([(ell(sg*hw*.98-X*.5,6,11*(1-.4*max(0,sg*q['yaw'])),15),sk)]) for sg in(-1,1)]
    H.group([(hp_,sk if w!='blip' else su)],[(blob([(hw*.42+X*.3,-hh*1.6,0),(hw*.60+X*.3,-10),(hw*.2,hh*1.2,0),(hw*2,hh*1.2,0),(hw*2,-hh*1.6,0)]),skd if w!='blip' else sud)])
    if w=='blip': # only his eyes can be seen in there
        fc=blob([(-40+X,-4),(-26+X,-34),(X,-42),(26+X,-34),(40+X,-4),(28+X,34),(X,42),(-28+X,34)]);H.group([(fc,sk)],lw=lw*.7)
    ew,eh,gp=dict(paw=(23.,27.,24.),gus=(21.,20.,21.),mag=(20.,20.,24.),blip=(15.,18.,17.))[w];ey0=dict(paw=-2.,gus=8.,mag=-6.,blip=-4.)[w];ex_=q['ex']
    if q['cheek']: [F(c,ell(X+sg*hw*.62,ey0+eh+6,11,7),'#FF5C7A',.55*q['cheek']) for sg in(-1,1)]
    for i,sg in enumerate((-1,1)):
        a,b=ew*q['eye']*(1-.16*max(0,sg*q['yaw'])),eh*q['eye'];x=X+sg*gp*(1-.10*abs(q['yaw']));y=ey0;L=q['lid'][i];g=q['ang']*sg
        if ex_=='star': H.group([(poly([polar((x,y),-pi/2+j*pi/5,(a*1.15 if j%2==0 else a*.52)) for j in range(10)]),'#FFE03C')],lw=lw*.7);continue
        if ex_=='swirl': ln(c,[polar((x,y),j*.55+t*.4,2+j*1.15) for j in range(18)],4.2,INK if w!='blip' else '#FFFFFF');continue
        if ex_=='zu' or L>=.96: ln(c,[(x-a*.8,y),(x,y+(7 if ex_!='zu' else -8)),(x+a*.8,y)],lw*.85,INK if w!='blip' else '#FFFFFF');continue
        if ex_=='>': ln(c,[(x-sg*a*.6,y-10),(x+sg*a*.5,y),(x-sg*a*.6,y+10)],lw*.9,INK if w!='blip' else '#FFFFFF');continue
        ep=ell(x,y,a,b) if w!='mag' else rrect(x-a,y-b,2*a,2*b,9);F(c,ep,WHI);c.save();c.clipPath(ep,True)
        r=(9.5 if w!='blip' else 0.)*q['pr'];u,v=x+q['px']*(a-r*.9),y+q['py']*(b-r*.9)
        if w!='blip': F(c,ell(u,v,r,r*1.12),INK);F(c,ell(u+r*.32,v-r*.4,r*.32,r*.32),'#FFFFFF')
        if L>.02 or g: yy=y-b+L*2*b;F(c,poly([(x-50,y-90),(x+50,y-90),(x+50,yy-g*20),(x-50,yy+g*20)]),skd if w!='blip' else sk);w!='blip' and ln(c,[(x-a-4,yy+g*20*(a+4)/50),(x+a+4,yy-g*20*(a+4)/50)],lw*.7)
        if q['low']: F(c,poly([(x-50,y+90),(x+50,y+90),(x+50,y+b-q['low']*b),(x-50,y+b-q['low']*b)]),sk if w!='blip' else sk)
        c.restore();w!='blip' and rd(c,ep,lw*.72)
        if w!='blip' or q['brow']: bw_=q['brow'][i] if isinstance(q['brow'],(tuple,list)) else q['brow'];yb=y-b-10-bw_*9;ln(c,[(x-a*.8,yb+g*10+2),(x,yb-2),(x+a*.8,yb-g*10+2)],lw*1.15,s['had'] if w!='blip' else '#FFFFFF')
    # noses are for the others. mouths they have
    m=q['m'];mw,o,cv=m['w'],m['o'],m['c'];mx,my=X*1.1+m['x']*10,ey0+eh+14+(6 if w=='gus' else 0)
    if w=='blip': mx-=X*.1;my=20.
    ic=INK if w!='blip' else '#FFFFFF'
    if w=='gus': H.group([(blob([(X*1.3-9,ey0+4),(X*1.3+4,ey0-6),(X*1.3+17,ey0+14),(X*1.3+6,ey0+26),(X*1.3-9,ey0+20)]),sk)],[(ell(X*1.3+6,ey0+22,12,9),skd)],lw=lw*.7);my+=6
    if m['sh']: ln(c,[(mx-mw+mw*2*j/8.,my+(4 if j%2 else -4)) for j in range(9)],lw*.7,ic)
    elif o<.05: ln(c,[(mx-mw,my-cv*7),(mx-mw*.5,my+cv*2.4),(mx,my+cv*4.6),(mx+mw*.5,my+cv*2.4),(mx+mw,my-cv*7)],lw*.78,ic)
    else:
        h_=30*o;mp=blob([(mx-mw,my-cv*7),(mx-mw*.4,my-4-cv*2),(mx+mw*.4,my-4-cv*2),(mx+mw,my-cv*7),(mx+mw*.76,my+h_*.7),(mx,my+h_),(mx-mw*.76,my+h_*.7)]);H.group([(mp,'#7A1238')],[(ell(mx,my+h_+4,mw*.66,h_*.44),'#FF6C8C')]+([(rrect(mx-60,my-30,120,30+7*m['t'],0),WHI)] if m['t'] else []),lw=lw*.72)
    out['m']=(q['at'][0]+q['face']*q['s']*(hx+mx),q['at'][1]+q['s']*(hy+my));mouthful and mouthful(c,(mx,my))
    # hair
    if w=='paw': H.group([(blob([(-hw*1.03,8,0),(-hw*1.05,-hh*.5),(-hw*.6,-hh*1.10),(0,-hh*1.22),(hw*.6,-hh*1.10),(hw*1.05,-hh*.5),(hw*1.03,8,0),(hw*.72,-hh*.30),(hw*.34+X*.4,-hh*.62,0),(X*.4-6,-hh*.34,0),(-hw*.42+X*.3,-hh*.66,0),(-hw*.78,-hh*.28)]),s['ha'])],[(blob([(hw*.5,-hh*1.4,0),(hw*.62,-hh*.6),(hw*.9,20,0),(hw*1.6,20,0),(hw*1.6,-hh*1.4,0)]),s['had'])])
    if w=='gus': H.group([(blob([(-hw*.95,-hh*.22,0),(-hw*.98,-hh*.72),(-hw*.4,-hh*1.10),(hw*.3,-hh*1.10),(hw*.95,-hh*.72),(hw*.9,-hh*.22,0),(hw*.62,-hh*.46),(hw*.1+X*.3,-hh*.40),(-hw*.3,-hh*.48),(-hw*.7,-hh*.36)]),s['ha'])],[(blob([(hw*.4,-hh*1.4,0),(hw*.5,-hh*.7),(hw*.8,0,0),(hw*2,0,0),(hw*2,-hh*1.4,0)]),s['had'])])
    if w=='mag': # a horseshoe. he was born with it
        U=[(-37,-hh*2.0),(-39,-hh*1.55),(-24,-hh*1.16),(0,-hh*1.04),(24,-hh*1.16),(39,-hh*1.55),(37,-hh*2.0)];H.group([(one(U,[15]*7),s['ha'])],[(one([(x+7,y+3) for x,y in U],[7]*7),s['had'])])
        for sg in(-1,1): H.group([(rrect(sg*37-16,-hh*2.26,32,22,3),'#EEF3FA')],[(rrect(sg*37+3,-hh*2.3,18,30,0),'#B9C5DA')])
        R=random.Random(7)
        for i in range(int(round(q['stuff']))): a=R.uniform(-3.5,.4);r=R.uniform(1.0,1.3);c.save();c.translate(cos(a)*hw*r,sin(a)*hh*r+18);c.rotate(a*57.3+90+R.uniform(-30,30));spoonlike(c,(0,1,0,2,1,3)[i%6],.9);c.restore()
    if w=='blip': H.group([(ell(-4-10*q['yaw'],-hh*1.45,9,9),s['se'])],lw=lw*.7)
    if q['sweat']: u=q['sweat'];H.group([(blob([(hw+8,-40+u*34,0),(hw+20,-18+u*34),(hw+8,-6+u*34),(hw-4,-18+u*34)]),'#6CD4FF')],lw=lw*.6)
    if q['tear']: [H.group([(blob([(X+sg*gp,ey0+eh-4+q['tear']*24,0),(X+sg*gp+9,ey0+eh+14+q['tear']*24),(X+sg*gp,ey0+eh+22+q['tear']*24),(X+sg*gp-9,ey0+eh+14+q['tear']*24)]),'#6CD4FF')],lw=lw*.55) for sg in(-1,1)]
    c.restore()
    out['h']=(hx,hy);q['arms']!='no' and arm(1)
    if w=='gus' and q['wea']: cloud(c,hx+3*sin(t*.12),hy-hh-54+3*sin(t*.17),.92,q['wea'],t,lw*.85,q['rain'],q['zap'])
    hand and hand(c,out);c.restore();return out
# ------------------------------------------------------------------ somebody with eight arms
OC,OCD,OCL='#FF6A3D','#D8432A','#FF9466'
def octo(c,q,lw=9.,t=0,arms=True):
    """arms: [((x,y),(x,y),..)] from his body outwards, his own place. he's as big as we need him"""
    q={**dict(at=(0.,0.),s=1.,px=0.,py=0.,pr=1.,lid=0.,low=0.,ang=0.,brow=0.,m=M(40,0,-.6),ex='',A=(),hat=True,sq=1.,yaw=0.,tilt=0.,cheek=0.,front=None),**q};c.save();c.translate(*map(float,q['at']));c.scale(q['s'],q['s']);c.rotate(q['tilt']*57.3);G=Pic(c,lw,(1.,1.5),INK);X=q['yaw']*40
    def one_(P,front):
        Q=spline(P,6.);n=len(Q);R=[lerp(44,11,(i/float(n-1))**.8) for i in range(n)];k=max(1,n//14);Qs=[tuple(map(float,Q[i])) for i in range(0,n,k)]+[tuple(map(float,Q[-1]))];Rs=[R[i] for i in range(0,n,k)]+[R[-1]]
        d=np.gradient(Q,axis=0);d/=np.hypot(*d.T)[:,None]+1e-9
        und=[(ell(float(Q[i][0]-d[i][1]*R[i]*.42),float(Q[i][1]+d[i][0]*R[i]*.42),R[i]*.34,R[i]*.34),'#FFD3BC') for i in range(int(n*.16),n-2,max(3,int(n*.075)))]
        G.group([(one(Qs,Rs),OC)],[(one([(p[0]-0,p[1]+r*.62) for p,r in zip(Qs,Rs)],[r*.62 for r in Rs]),OCD)]+und)
    nf=q['front'] if q['front'] is not None else len(q['A'])//2
    if arms: [one_(P,False) for P in q['A'][nf:]]
    sq=q['sq'];c.save();c.translate(0,120);c.scale(1/sq**.5,sq);c.translate(0,-120)
    G.group([(blob([(-120,120),(-150,20),(-176,-110),(-120,-250),(0,-300),(120,-250),(176,-110),(150,20),(120,120),(0,140)]),OC)],[(blob([(60,-360,0),(104,-160),(70,40),(30,170,0),(300,170,0),(300,-360,0)]),OCD),(ell(-86,-196,34,52,.5),OCL),(ell(-120,-110,12,16),OCL)])
    for i,sg in enumerate((-1,1)):
        x,y=X+sg*58,-70;ep=ell(x,y,52,58);g=q['ang']*sg
        if q['ex']=='star': G.group([(poly([polar((x,y),-pi/2+j*pi/5+.1*sin(t*.3),(62 if j%2==0 else 28)) for j in range(10)]),'#FFE03C')],lw=lw*.8);continue
        if q['ex']=='zu': ln(c,[(x-38,y+6),(x,y-22),(x+38,y+6)],lw*1.2);continue
        F(c,ep,WHI);c.save();c.clipPath(ep,True);u,v=x+q['px']*28,y+q['py']*32;p_=q['pr'];F(c,rrect(u-26*p_,v-15*p_,52*p_,30*p_,14*p_),INK);F(c,ell(u-10*p_,v-5*p_,6*p_,5*p_),'#FFFFFF')
        L=q['lid'];(L>.02 or g) and (F(c,poly([(x-90,y-120),(x+90,y-120),(x+90,y-58+L*116-g*30),(x-90,y-58+L*116+g*30)]),OCD),ln(c,[(x-60,y-58+L*116+g*20),(x+60,y-58+L*116-g*20)],lw*.8));q['low'] and F(c,poly([(x-90,y+120),(x+90,y+120),(x+90,y+58-q['low']*52),(x-90,y+58-q['low']*52)]),OC)
        c.restore();rd(c,ep,lw*.85);b=q['brow'];ln(c,[(x-44,y-76-b*20+g*18),(x,y-86-b*20),(x+44,y-76-b*20-g*18)],lw*1.9,'#8E2418')
    if q['cheek']: [F(c,ell(X+sg*120,6,22,14),'#FF2F6A',.5*q['cheek']) for sg in(-1,1)]
    m=q['m'];mx,my=X*1.1,34.;w,o,cv=m['w'],m['o'],m['c']
    if m['sh']: ln(c,[(mx-w+w*2*j/10.,my+(7 if j%2 else -7)) for j in range(11)],lw*.85)
    elif o<.05: ln(c,[(mx-w,my-cv*12),(mx-w*.5,my+cv*4),(mx,my+cv*8),(mx+w*.5,my+cv*4),(mx+w,my-cv*12)],lw)
    else: h_=54*o;mp=blob([(mx-w,my-cv*12),(mx,my-8-cv*3),(mx+w,my-cv*12),(mx+w*.76,my+h_*.7),(mx,my+h_),(mx-w*.76,my+h_*.7)]);G.group([(mp,'#7A1238')],[(ell(mx,my+h_+6,w*.66,h_*.44),'#FF6C8C'),(rrect(mx-90,my-40,180,40+9*m['t'],0),WHI)],lw=lw*.85)
    # a moustache of two little arms would be too much. a bow tie isn't
    if q['hat']: G.group([(rrect(-54+X*.3,-398,108,98,14),'#3A3560'),(rrect(-92+X*.3,-316,184,24,11),'#3A3560')],[(rrect(12+X*.3,-400,60,110,0),'#28244A'),(rrect(-60+X*.3,-338,130,22,0),'#FFE05C')])
    c.restore()
    if arms: [one_(P,True) for P in q['A'][:nf]]
    G.group([(blob([(-4,122),(-54,96,0),(-58,152,0),(-4,132)]),'#4BE3FF'),(blob([(4,122),(54,96,0),(58,152,0),(4,132)]),'#4BE3FF'),(ell(0,126,13,13),'#4BE3FF')],[(blob([(4,130),(60,126,0),(60,170,0),(0,170,0)]),'#22A9D6')],lw=lw*.8)
    c.restore()
if __name__=='__main__':
    S=skia.Surface(3000,1900);c=S.getCanvas();F(c,rrect(0,0,3000,1000,0),'#FFD9B0');F(c,rrect(0,1000,3000,900,0),'#7FC7D9')
    for i,w in enumerate(('paw','gus','mag','blip')): c.save();c.translate(260+i*420,480);c.scale(1.5,1.5);hero(c,w,dict(at=(0,0)),6.,0);c.restore()
    P=[dict(ang=.8,m=M(26,.8,-.5),hr=(120,-170),kr='faust',br=1,hl=(-60,-120),kl='faust',bl=-1,cape=1.,yaw=.6),dict(wea='blitz',zap=1,ang=.9,m=M(20,0,-.6),hl=(-60,-150),hr=(60,-150),kl='offen',kr='offen',bl=-1,br=1),dict(stuff=9,m=M(22,0,0,sh=1),ex='swirl'),dict(m=M(18,.8,1.),hr=(60,-150),kr='offen',br=1,yaw=-.3)]
    for i,w in enumerate(('paw','gus','mag','blip')): c.save();c.translate(260+i*420,950);c.scale(1.5,1.5);hero(c,w,P[i],6.,3);c.restore()
    A=[[(-60,110),(-150,250),(-260,220),(-330,100)],[(60,110),(150,250),(280,230),(360,90)],[(-100,90),(-280,100),(-380,-60),(-330,-200)],[(100,90),(280,100),(390,-60),(340,-220)],[(-30,120),(-60,300),(-180,330),(-300,320)],[(30,120),(70,300),(190,340),(320,310)],[(-90,60),(-240,-20),(-260,-200),(-400,-260)],[(90,60),(240,-20),(260,-200),(420,-250)]]
    octo(c,dict(at=(2320,480),A=A,px=.4,py=.3,ang=.5,front=4),9.,0);octo(c,dict(at=(2320,1400),A=A,ex='star',m=M(50,.8,1.),cheek=1.,front=4),9.,4)
    for i,w in enumerate(('paw','gus','mag','blip')): c.save();c.translate(260+i*420,1500);c.scale(1.5,1.5);hero(c,w,(dict(ex='star',m=M(26,.7,1.),cheek=1.),dict(wea='regen',rain=1.,lid=(.45,.45),m=M(14,0,-.8),brow=.6,ang=-.6),dict(lid=(.5,.5),m=M(20,0,-.1),yaw=.0),dict(ex='>',m=M(14,.5,-.8)))[i],6.,7);c.restore()
    im=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite('/tmp/lo.jpg',cv2.resize(im,(2100,1330),interpolation=cv2.INTER_AREA),[1,92])
