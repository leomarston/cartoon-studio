"""kids.py: the other three, and an umbrella that takes its job seriously. Esi (things fall on her), Ketut (one second late), Tove (water finds her).
(0,0) is the ground between the feet, up is minus. python3 kids.py -> /tmp/kids.jpg"""
from club_cast import *
ME=lambda w=16.,o=0.,c=0.,x=0.,tee=0.:dict(w=float(w),o=float(o),c=float(c),x=float(x),tee=float(tee))
K0=dict(at=(0.,0.),face=1,yaw=0.,nod=0.,tilt=0.,pel=None,chest=None,head=None,sq=1.,lid=(.12,.12),low=0.,px=0.,py=0.,pr=1.,eye=1.,brow=0.,ang=0.,m=ME(),happy=0.,cheek=.5,hl=None,hr=None,kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,lb=False,rb=False,fl=None,fr=None,wind=0.,hat=0.,sleeve=0.,arms=None,wet=0.,sweat=0.,fat=0.,red=0.)
# skin, shade, hair; body colours; measures: hip y, chest y, head y, hip half width, shoulder half width, arm bones, leg bones, hand size, sleeve radius
SPEC=dict(
 esi=dict(sk='#9A5F43',skd='#77432F',nose='#A96A4B',nosd='#77432F',hair='#2B1B2E',hip=-92.,ch=-190.,hd=-292.,hw=38.,sw=66.,a=(60.,56.),l=(37.,35.),hs=1.05,ar=(26.,21.,18.),leg='#3E6E8A',legd='#2C5069',shoe='#A8433C',shod='#7C2C34'),
 ketut=dict(sk='#D79A66',skd='#B2724A',nose='#E0A372',nosd='#B2724A',hair='#2A1F2D',hip=-150.,ch=-262.,hd=-368.,hw=26.,sw=48.,a=(74.,70.),l=(68.,65.),hs=.98,ar=(25.,23.,24.),leg='#C9A46A',legd='#9C7A4C',shoe='#8A5A3C',shod='#643E30'),
 tove=dict(sk='#F6D9C6',skd='#D9AE9E',nose='#F4C3AE',nosd='#D9A08E',hair='#EFD58A',hip=-196.,ch=-338.,hd=-452.,hw=28.,sw=50.,a=(84.,80.),l=(89.,84.),hs=1.0,ar=(25.,21.,20.),leg='#5B5470',legd='#433E57',shoe='#3A3550',shod='#29253C'))
CO,COD,COL='#7C9446','#566B33','#99AE5C';RC,RCD,RCL='#8CC3C6','#5F9AA3','#B4DDDA';DG,DGD='#E6A93C','#B97C2A';SHI,SHID='#F1E6D2','#CDBBAE';PAN,PAND,PANL='#B9C3CE','#8894A6','#DDE4EA'
def rest(who):
    s=SPEC[who];return dict(pel=(0.,s['hip']),chest=(0.,s['ch']),head=(0.,s['hd']),fl=(-s['hw']*.72,0.,0.),fr=(s['hw']*.72,0.,0.),hl=(-s['sw']-14,s['ch']+sum(s['a'])*.80),hr=(s['sw']+14,s['ch']+sum(s['a'])*.80))
def kid(c,who,q,lw=4.6,lint=None,t=0,held=None,hand=None):
    s=SPEC[who];R0=rest(who);q={**K0,**q}
    for k in R0:
        if q[k] is None: q[k]=R0[k]
    G=G_(c,lw);x0,y0=q['at'];c.save();c.translate(x0,y0);c.scale(q['face'],1.);px,py=q['pel'];cx,cy=q['chest'];hx,hy=q['head'];ax=atan2(cy-py,cx-px)+pi/2;C=lambda x,y:add((cx,cy),rot((x,y),ax));V=lambda x,y:add((px,py),rot((x,y),ax*.4));out={};wd=q['wind'];hw,sw=s['hw'],s['sw'];B=lambda L:blob(L)
    def leg(sg,F):
        P=V(sg*hw*.6,8);an=add((F[0],F[1]),rot((-3,-20),F[2]));k,e,g=ik(P,an,*s["l"],-sg if q.get("kn") is None else q["kn"],1.5);lint and lint.bone(t,who+' leg',g,1.42);r=(20,17,15) if who=='esi' else (13,12,11);sh=[]
        if who=='tove': G.group([(tube([P,k,e],[12,11,11]),s['leg'])],[(tube([add(P,(6,0)),add(k,(6,0)),add(e,(6,0))],[6,6,6]),s['legd'])]);G.group([(tube([lerpp(k,e,.35),e],[17,17],False),s['shoe']),(move(B([(-17,-20,0),(-19,-6),(-16,0,0),(30,0,0),(33,-9),(24,-19),(14,-22,0)]),F[0],F[1],F[2],sy=1.),s['shoe'])],[(tube([add(lerpp(k,e,.3),(8,0)),add(e,(8,2))],[9,9]),s['shod']),(tube([add(lerpp(k,e,.35),(-20,0)),add(lerpp(k,e,.35),(20,0))],[4,4]),RCL)])
        elif who=='ketut': G.group([(tube([P,k,e],[13,12,10]),s['leg']),(tube([lerpp(k,e,.6),e],[9.5,9]),s['sk']),(move(B([(-13,-12,0),(-15,-4),(-12,0,0),(26,0,0),(30,-6),(20,-12),(8,-16,0)]),F[0],F[1],F[2]),s['sk'])],[(tube([add(P,(6,0)),add(k,(6,0)),add(e,(6,0))],[6,6,5]),s['legd'])]);G.group([(move(rrect(-17,-4,48,7,3),F[0],F[1]+2,F[2]),s['shoe']),(move(tube([(8,-3),(14,-15),(20,-3)],[3.2,3.2,3.2]),F[0],F[1],F[2]),s['shoe'])],lw=lw*.7)
        else: G.group([(tube([P,k,e],r),s['leg']),(move(B([(-20,-26,0),(-24,-8),(-20,0,0),(30,0,0),(36,-10),(26,-22),(12,-28,0)]),F[0],F[1],F[2]),s['shoe'])],[(tube([add(P,(9,0)),add(k,(9,0)),add(e,(9,0))],[9,9,8]),s['legd']),(move(B([(6,-30,0),(12,-12),(10,4,0),(50,4,0),(50,-30,0)]),F[0],F[1],F[2]),s['shod']),(tube([add(e,(-24,-3)),add(e,(24,-3))],[5,5]),SHI)])
    md=q['arms'];md!='only' and (leg(-1,q['fl']),leg(1,q['fr']));S={-1:C(-sw*.80,-22),1:C(sw*.80,-22)}
    def arm(sg):
        h,kind,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);P=S[sg];e,w,g=ik(P,h,*s['a'],bd);lint and lint.bone(t,who+' arm',g,1.13);aa=a if a is not None else atan2(w[1]-e[1],w[0]-e[0]);out[sg]=(w,aa);r=s['ar'];rt=[] if (q['lb'] if sg<0 else q['rb']) else [(P[0]-sg*6,P[1]-6,r[0]+12)];d=atan2(w[1]-e[1],w[0]-e[0])
        if who=='esi':
            u=lambda k:lerpp(e,w,k);G.group([(p,s['sk']) for p in handp(w,aa,kind,s['hs'],-1 if sg>0 else 1)]+[(tube([e,u(.5),w],[17,16,12.5]),s['sk'])],[(tube([add(e,rot((0,11),d)),add(w,rot((0,10),d))],[8,6]),s['skd'])]);G.group([(tube([P,e,u(.14)],[r[0],r[1],r[1]]),SHI)],[(tube([add(lerpp(P,e,v),rot((0,-40),atan2(e[1]-P[1],e[0]-P[0]))),add(lerpp(P,e,v),rot((0,40),atan2(e[1]-P[1],e[0]-P[0])))],[5.5,5.5]),'#C65A48') for v in(.42,.72,1.0)]+[(tube([add(P,(0,18)),add(e,(0,17))],[10,9]),SHID,.6)],root=rt)
        else:
            cl,cd,ch_=(CO,COD,COL) if who=='ketut' else (RC,RCD,RCL);lo=(1.10+.10*q['sleeve']) if who=='ketut' else .96;kk=lerpp(e,w,lo);G.group([(p,s['sk']) for p in handp(w,aa,kind,s['hs'],-1 if sg>0 else 1)]);G.group([(tube([P,e,kk],r),cl)],[(tube([add(P,rot((0,16),0)),add(e,rot((0,15),d)),add(kk,rot((0,15),d))],[9,9,9]),cd),(tube([add(kk,rot((-9,-32),d)),add(kk,rot((-9,32),d))],[4,4]),cd if who=='ketut' else ch_)],root=rt)
    if md=='only': arm(-1);arm(1);hand and hand(G,*out[-1],*out[1]);c.restore();return out
    if md!='no' and q['lb']: arm(-1)
    if md!='no' and q['rb']: arm(1)
    # what she wears, what he wears
    if who=='esi':
        G.group([(B([V(-46,26),V(-50,-22),C(-64,24),C(-66,-18),C(-46,-40),C(46,-40),C(66,-18),C(64,24),V(50,-22),V(46,26),V(0,34)]),SHI)],[(tube([C(-90,y),C(0,y+7),C(90,y)],[6,6,6]),'#C65A48') for y in(-28,-6,16)]+[(B([C(30,-60,)+(0,),C(42,0),V(34,0),V(30,50)+(0,),V(120,50)+(0,),C(120,-60)+(0,)]),SHID,.6)])
        G.group([(B([C(-38,4)+(0,),C(38,4)+(0,),C(42,40),V(56,-10),V(52,34),V(26,44)+(0,),V(0,30)+(0,),V(-26,44)+(0,),V(-52,34),V(-56,-10),C(-42,40)]),DG)],[(B([C(20,-4)+(0,),C(30,40),V(30,10),V(20,60)+(0,),V(110,60)+(0,),C(110,-4)+(0,)]),DGD),(rrect(*C(-20,24),40,30,6),DGD,.55)]);[G.line([C(sg*30,8),C(sg*36,-20),C(sg*30,-42)],12,INKF,(1,1)) or G.line([C(sg*30,8),C(sg*36,-20),C(sg*30,-42)],6,DG,(1,1)) or G.fill(ell(*C(sg*30,12),5,5),'#F7E2A6') for sg in(-1,1)]
    elif who=='ketut':
        hm=lambda x,y:(px+x+wd*(y+150)*.55+ax*0,y+min(0,py-s['hip'])*.6-q.get('hem',0.));G.group([(B([hm(-54,-34),hm(-50,-90),V(-42,-10),C(-52,30),C(-54,-18),C(-34,-40),C(34,-40),C(54,-18),C(52,30),V(42,-10),hm(52,-90),hm(58,-34)+(0,),hm(20,-26),hm(0,-34),hm(-24,-26),hm(-54,-34)+(0,)]),CO)],[(B([C(22,-60)+(0,),C(30,10),V(24,20),hm(26,-20)+(0,),hm(140,-20)+(0,),C(140,-60)+(0,)]),COD),(tube([C(-2,-34),C(0,30),V(0,10),hm(2,-30)],[2.2,2.2,2.2,2.2]),COD)]+[(ell(*lerpp(C(-12,-14),hm(-10,-60),k),5.5,5.5),'#F0D9A0') for k in(.05,.35,.65)]+[(tube([V(-40,-6),V(-18,-4)],[4,4]),COD),(tube([V(18,-4),V(40,-6)],[4,4]),'#4A5C2C')]);G.group([(B([C(-36,-34),C(-20,-46),C(0,-40),C(20,-46),C(36,-34),C(16,-22),C(0,-10)+(0,),C(-16,-22)]),COL)],[(B([C(6,-60)+(0,),C(10,0)+(0,),C(60,0)+(0,),C(60,-60)+(0,)]),CO)],lw=lw*.9)
    else:
        hm=lambda x,y:(px+x+wd*(y+190)*.4,y+min(0,py-s['hip'])*.7)
        if q.get('sit'):
            G.group([(B([C(-52,-16),C(-30,-40),C(30,-40),C(52,-16),C(50,70),(px+58,py-46),(px+112,-66),(px+118,-6,0),(px-30,2,0),(px-62,py-22),C(-54,70)]),RC)],[(B([C(18,-60)+(0,),C(26,40),(px+20,py-34),(px+60,py-10),(px+140,-30,0),(px+140,30,0),(px-80,30,0),(px-40,-12),(px+10,-16),C(80,60),C(120,-60)+(0,)]),RCD,.75),(tube([(px+104,-80),(px+108,0)],[3,3]),RCL)]+[(ell(*lerpp(C(-6,-14),(px+16,py-20),u),6,6),'#F4F0D8') for u in(.05,.45,.85)])
        else: G.group([(B([hm(-62,-100),hm(-54,-170),C(-52,40),C(-52,-16),C(-30,-40),C(30,-40),C(52,-16),C(52,40),hm(56,-170),hm(66,-100)+(0,),hm(34,-90),hm(16,-100),hm(-6,-90),hm(-30,-100),hm(-62,-100)+(0,)]),RC)],[(B([C(20,-60)+(0,),C(28,30),hm(24,-160),hm(30,-80)+(0,),hm(160,-80)+(0,),C(160,-60)+(0,)]),RCD),(tube([C(0,-36),C(0,60),hm(0,-96)],[2.2,2.2,2.2]),RCD),(tube([hm(-70,-112),hm(0,-104),hm(74,-112)],[3,3,3]),RCL)]+[(ell(*lerpp(C(-10,-14),hm(-9,-130),k),6,6),'#F4F0D8') for k in(.02,.3,.58,.86)]);G.group([(B([C(-26,-40),C(0,-46),C(26,-40),C(30,-28),C(0,-20),C(-30,-28)]),RCL)],lw=lw*.8)
    if held:
        for sg in(-1,1):
            h,a,bd=(q['hl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['ar'],q['br']);e,w,g=ik(S[sg],h,*s['a'],bd);out.setdefault(sg,(w,a if a is not None else atan2(w[1]-e[1],w[0]-e[0])))
    # head
    def head():
        c.save();c.translate(hx,hy);c.rotate(math.degrees(q['tilt']));sq=q['sq'];c.scale(1/sq**.5,sq);yw,nd=q['yaw'],q['nod'];X=yw*22;Y=nd*13;sk,skd=s['sk'],s['skd']
        ft=q['fat'];fatp=lambda x_,y_,r_:[(ell(sg*x_*(1+.10*ft),y_-10+Y*.3,r_*(.55+.75*ft),r_*(.5+.68*ft)),sk) for sg in(-1,1)] if ft>.02 else []
        ears=lambda ex,ey,a,b:[(move(ell(0,0,a*(1-.4*max(0,sg*yw)),b,.12*sg),sg*ex-yw*11,ey-Y*.4),sk) for sg in(-1,1)]
        if who=='esi':
            hd=B([(-54,-10),(-50,-44),(0,-54),(50,-44),(54,-10),(58,20),(42,44),(0,51),(-42,44),(-58,20)]);puff=lambda sg:[(ell(sg*(54-yw*sg*6)-yw*8+u,v,r,r),s['hair']) for u,v,r in((0,-6,20),(sg*10,12,17),(-sg*2,28,15))]
            G.group(puff(-1)+puff(1));G.group([(hd,sk)]+fatp(50,50,24),[(B([(34+X*.4,-70,0),(40+X*.4,0),(24,40),(-10,60,0),(90,60,0),(90,-70,0)]),skd)])
        elif who=='ketut':
            hd=B([(-46,-12),(-42,-52),(0,-64),(42,-52),(46,-12),(44,22),(24,54),(0,60),(-24,54),(-44,22)]);G.group(ears(47,4,13,17)+[(hd,sk)]+fatp(39,40,27),[(B([(28+X*.4,-80,0),(33+X*.4,0),(18,50),(-6,70,0),(90,70,0),(90,-80,0)]),skd)])
        else:
            hd=B([(-42,-10),(-38,-54),(0,-66),(38,-54),(42,-10),(38,28),(18,56),(0,60),(-18,56),(-38,28)]);tip=(yw*-10+wd*26,-196+abs(wd)*18);G.group([(B([(-64,40),(-68,-8),(-50,-74),(-18,-140),(tip[0]-6,tip[1],0),(tip[0]+7,tip[1]+2,0),(24,-138),(52,-74),(70,-8),(66,42),(34,66),(0,72),(-34,66)]),RC)],[(B([(tip[0]+4,tip[1]-20,0),(30,-90),(44,0),(30,80,0),(120,80,0),(120,-220,0)]),RCD)]);inn=B([(X*.6-50,20),(X*.6-50,-20),(X*.6-34,-64),(X*.6,-84),(X*.6+34,-64),(X*.6+50,-20),(X*.6+50,20),(X*.6+28,58),(X*.6,66),(X*.6-28,58)]);G.group([(inn,'#3D6F7C')],lw=lw*.8)
            c.save();c.translate(X*.5,0);G.group([(hd,sk)]+fatp(35,37,25),[(B([(24,-80,0),(30,0),(16,50),(-6,70,0),(90,70,0),(90,-80,0)]),skd,.8)],lw=lw*.7);c.restore()
        fx=X*(1.5 if who=='tove' else 1.);k=1. if who!='tove' else .94
        if q['red']>.02:
            hc=hd if who!='tove' else move(hd,X*.5,0);lv_=76-150*q['red'];Lv=B([(-90,lv_,0),(-45,lv_+5*sin(t*.5)),(0,lv_-5*sin(t*.5)),(45,lv_+5*sin(t*.5)),(90,lv_,0),(90,120,0),(-90,120,0)]);u_=hc
            for z_,_ in fatp(*((50,50,24) if who=='esi' else (39,40,27) if who=='ketut' else (35,37,25))): u_=skia.Op(u_,z_ if who!='tove' else move(z_,X*.5,0),skia.PathOp.kUnion_PathOp)
            G.clip(u_,lambda:G.fill(Lv,'#D8412F' if who!='esi' else '#B5302A',.62))
        if q['cheek']: [G.fill(ell(fx+sg*(34 if who!='tove' else 25),22+Y,10,7),'#E07A68' if who!='esi' else '#B5583F',.5*q['cheek']) for sg in(-1,1)]
        for i,sg in enumerate((-1,1)):
            ex=fx+sg*17.5*(1-.10*abs(yw));ey=-2+Y;a,b=15.5*(1-.12*max(0,sg*yw))*q['eye'],19*q['eye'];E=ell(ex,ey,a,b);L=q['lid'][i];g=q['ang']*sg
            if L>=.96: hp=q['happy'];G.line([(ex-a*.85,ey+3+hp*3),(ex,ey+(8 if not hp else -7)),(ex+a*.85,ey+3+hp*3)],4.8,INKF,(.6,.6));continue
            G.fill(E,'#FFFDF6')
            def in_():
                r=6.4*q['pr'];u,v=ex+(q['px']-sg*q.get('cross',0.))*(a-r*.7),ey+q['py']*(b-r*.7);G.fill(ell(u,v,r,r*1.12),INKF);G.fill(ell(u+r*.32,v-r*.42,r*.32,r*.32),'#FFFDF6')
                if L>-.9: yy=ey-b+L*2*b;G.fill(poly([(ex-30,ey-50),(ex+30,ey-50),(ex+30,yy-g*15),(ex-30,yy+g*15)]),skd);G.line([(ex-a-4,yy+g*15*(a+4)/30),(ex+a+4,yy-g*15*(a+4)/30)],3.8,taper=(1,1))
                lo=q['low'];lo>0 and (G.fill(B([(ex-30,ey+b-lo*2*b,0),(ex,ey+b-lo*2*b-5),(ex+30,ey+b-lo*2*b,0),(ex+30,ey+50,0),(ex-30,ey+50,0)]),sk),G.line([(ex-a,ey+b-lo*2*b),(ex,ey+b-lo*2*b-4),(ex+a,ey+b-lo*2*b)],3,taper=(1,1)))
            G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INKF),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.68))
        m=q['m'];mx,my=fx*1.05+m['x']*9,36+Y*.9;w,o,cv=m['w'],m['o'],m['c']
        if m.get('wob'): G.line([(mx-w+2*w*i_/8.,my+(-cv*6*abs(i_/4.-1)**2)+m['wob']*(4.4 if i_%2 else -4.4)*(1 if (t//2)%2 else -1)) for i_ in range(9)],4.4,INKF,(.6,.6))
        elif o<.06: G.line([(mx-w,my-cv*6),(mx-w*.5,my+cv*2),(mx,my+cv*4),(mx+w*.5,my+cv*2),(mx+w,my-cv*6)],4.4,INKF,(.45,.45))
        else:
            h=22*o;mp=B([(mx-w,my-cv*6),(mx,my-3-cv*1.5),(mx+w,my-cv*6),(mx+w*.72,my+h*.7),(mx,my+h),(mx-w*.72,my+h*.7)]);G.group([(mp,'#5B1F35')],[(ell(mx,my+h+3,w*.7,h*.42),'#E4707A')]+([(poly([(mx-40,my-16),(mx+40,my-16),(mx+40,my-1+6*m['tee']),(mx-40,my-1+6*m['tee'])]),'#FFFDF6')] if m['tee'] else []),lw=lw*.62)
            if who=='ketut' and m['tee']: G.line([(mx+2,my-8),(mx+2,my+4*m['tee'])],3.4,'#5B1F35',(1,1))
        nx,ny=fx*1.7,15+Y*1.3
        if who=='esi': G.group([(B([(nx-12,ny+3),(nx-8,ny-6),(nx+1,ny-9),(nx+10,ny-6),(nx+13,ny+3),(nx+7,ny+9),(nx-7,ny+9)]),s['nose'])],[(ell(nx+2,ny+9,15,5),s['nosd'])],lw=lw*.66)
        elif who=='ketut': G.group([(B([(nx-8,ny-10),(nx+4,ny-12),(nx+15,ny+2),(nx+9,ny+10),(nx-7,ny+9),(nx-11,ny+2)]),s['nose'])],[(ell(nx+3,ny+11,14,5),s['nosd'])],lw=lw*.66)
        else: G.group([(B([(nx-6,ny-8),(nx+3,ny-9),(nx+9,ny+3),(nx+3,ny+8),(nx-6,ny+6)]),s['nose'])],[(ell(nx+3,ny+8,9,4),s['nosd'])],lw=lw*.62);[G.fill(ell(fx+u,18+Y+v,2.1,2.1),'#D9967F') for u,v in((-22,-1),(-15,4),(16,3),(23,-2))]
        if who=='ketut':
            hv=q['hat'];G.group([(B([(-48,-14,0),(-52,-44),(-34,-72),(0,-80),(28,-84-hv*8),(62+hv*10,-104-hv*14,0),(56,-70),(48,-40),(46,-14,0),(38,-36),(20,-46),(-10,-42),(-34,-34)]),s['hair'])],[(B([(-20,-66),(6,-74),(34,-84),(20,-72),(0,-64)]),'#5A4562')],lw=lw*.9)
        if who=='tove': [G.group([(tube([(fx*.7+sg*32,-46),(fx*.7+sg*37,-10),(fx*.7+sg*35,34+4*sin(t*.1+sg))],[7,8,4]),s['hair'])],lw=lw*.62) for sg in(-1,1)];G.group([(tube([(fx*.7-26,-52),(fx*.7-6,-46),(fx*.7+12,-56)],[6,8,5]),s['hair'])],lw=lw*.62)
        if who=='esi':
            hv=q['hat'];c.save();c.translate(0,-30-hv);c.rotate(math.degrees(hv*.01));G.group([(tube([(-40,-22),(-92,-34),(-118,-18),(-124,4)],[7,6.5,6.5,6.5]),'#4A4F63')],lw=lw*.9);G.group([(B([(-60,-4,0),(-58,-48),(-50,-60,0),(50,-60,0),(58,-48),(60,-4,0),(0,8)]),PAN),(tube([(-64,-6),(-30,3),(0,5),(30,3),(64,-6)],[7,7.5,7.5,7.5,7]),PAN)],[(B([(28,-70,0),(36,-30),(30,20,0),(90,20,0),(90,-70,0)]),PAND),(B([(-46,-52,0),(-34,-54,0),(-40,-14,0),(-50,-14,0)]),PANL),(ell(12,-30,9,7),PAND),(ell(14,-28,7,5),'#9DA8B8'),(tube([(-64,-1),(0,10),(64,-1)],[2,2,2]),PAND)]);c.restore()
            if True: G.group([(move(rrect(-11,-4,22,9,4),fx*.8-34,20+Y,.5),'#F0C6A0')],lw=lw*.55)
        for i,sg in enumerate((-1,1)): ex=fx+sg*18;g=q['ang']*sg;bw=q['brow'][i] if isinstance(q['brow'],(tuple,list)) else q['brow'];yb=(-27 if who!='esi' else -30)+Y-bw*6;G.line([(ex-13,yb+g*8+2),(ex,yb-2),(ex+13,yb-g*8+2)],7.2 if who!='tove' else 5.4,s['hair'] if who!='tove' else '#C9A45C',(.55,.55))
        if q['sweat']: u=q['sweat'];G.group([(B([(48,-20+u*26,0),(55,-6+u*26),(48,1+u*26),(41,-6+u*26)]),'#BFE6F2')],lw=lw*.6)
        c.restore()
    if who=='tove': head()
    if held: held(G,*out[-1],*out[1])
    if who!='tove': head()
    if md!='no':
        if not q['lb']: arm(-1)
        if not q['rb']: arm(1)
    if hand and len(out)==2: hand(G,*out[-1],*out[1])
    c.restore();return out
def lerpp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
# ------------------------------------------------------------------ the umbrella
BR_='#E2B45A';UM,UMD,UML='#3E4A8C','#2A3368','#5E6CB4';UB='#241F3C'
U0=dict(at=(0.,0.),open=1.,tilt=0.,yaw=0.,lid=(.2,.2),px=0.,py=0.,pr=1.,ang=0.,happy=0.,eye=1.,hl=(-150.,-40.),hr=(150.,-40.),kl='ruhe',kr='ruhe',al=None,ar=None,bl=1,br=-1,sleeve=(1.,1.),arm=1.,sq=1.,wob=0.,awake=1.,brow=0.,m=0.,s=1.,strap=0.,cry=0.,sweat=0.)
def umbrella(c,q,lw=4.6,lint=None,t=0):
    """(at) is the middle of the canopy's rim. open 0..1. Two sleeves, eyes under the ribs' tips. The stick goes down with a hook"""
    q={**U0,**q};G=G_(c,lw);c.save();c.translate(*map(float,q['at']));c.rotate(math.degrees(q['tilt']));op=q['open'];ks=q['s']*lerp(.80,1.,clamp(op*3));c.scale(ks,ks);R=lerp(26.,250.,op);H_=lerp(260.,150.,op)*q['sq'];yw=q['yaw'];w=q['wob']
    # stick and hook
    L=lerp(84.,236.,op);G.group([(tube([(0,-H_-24),(0,0),(0,L)],[4.6,4.6,4.6]),'#C98B4E')],[(tube([(3,-H_),(3,L)],[2,2]),'#96593A')]);G.group([(tube([(0,L-6),(0,L+26),(14,L+44),(32,L+36),(34,L+18)],[8.5,8.5,8.5,8.5,8]),'#A8433C')],[(tube([(4,L),(4,L+26),(17,L+38),(30,L+30)],[3,3,3,3]),'#7C2C34')])
    N=7;rim=[]
    for i in range(N+1): u=-1+2*i/N;rim.append((R*sin(u*pi/2)+w*6*sin(t*.5+i),(10-26*abs(u)**2)*op+w*5*sin(t*.7+i*1.7)))
    top=[(-R*.96,-H_*.34*op-(1-op)*20),(-R*.62,-H_*.76),(0,-H_),(R*.62,-H_*.76),(R*.96,-H_*.34*op-(1-op)*20)];P=[rim[0]+(0,)]+top+[rim[-1]+(0,)]
    for i in range(N,0,-1): a,b=rim[i],rim[i-1];P+=[((a[0]+b[0])/2,(a[1]+b[1])/2-lerp(2,20,op))]+([b+(0,)] if i>1 else [])
    cp=blob(P)
    if op>.3: ins=blob([rim[0]+(0,),(0,-34*op),rim[-1]+(0,),(R*.5,26*op),(0,34*op),(-R*.5,26*op)]);G.group([(ins,UB)],lw=lw*.9);[G.line([(0,-10),p],3.4,'#8894A6',(1,1)) for p in rim[1:-1]]
    sh=[]
    for i in range(1,N): x=rim[i];sh.append((tube([(0,-H_),(x[0]*.72,-H_*.66),x[:2]],[1.5,2.,2.4]),UMD))
    for i in range(0,N,2): a,b=rim[i],rim[i+1];sh.insert(0,(blob([(0,-H_-4,0),(a[0]*.74,-H_*.66),a+(0,),(( a[0]+b[0])/2,(a[1]+b[1])/2+30,0),b+(0,),(b[0]*.74,-H_*.66)]),UML,.35))
    G.group([(cp,UM)],sh+[(blob([(R*.34,-H_*1.2,0),(R*.60,-H_*.55),(R*.55,60,0),(R*1.5,60,0),(R*1.5,-H_*1.2,0)]),UMD,.8)]);G.group([(tube([(0,-H_-22),(0,-H_-4)],[4,8]),'#8894A6')],lw=lw*.8)
    if q['awake']>.02:
        for i,sg in enumerate((-1,1)):
            ex=yw*46+sg*lerp(11,40,op);ey=-H_*.44;a,b=lerp(9,26,op)*q['eye'],lerp(14,32,op)*q['eye']*q['awake'];E=ell(ex,ey,a,b);L_=q['lid'][i];g=q['ang']*sg
            if L_>=.96: hp=q['happy'];G.line([(ex-a*.9,ey+4+hp*5),(ex,ey+(11 if not hp else -10)),(ex+a*.9,ey+4+hp*5)],6.5,'#F6F1DC',(.6,.6));continue
            G.fill(E,'#FFF9E2')
            def in_(): r=10.5*q['pr']*lerp(.5,1,op);G.fill(ell(ex+q['px']*(a-r*.7),ey+q['py']*(b-r*.7),r,r*1.12),INKF);G.fill(ell(ex+q['px']*(a-r*.7)+r*.3,ey+q['py']*(b-r*.7)-r*.4,r*.3,r*.3),'#FFF9E2');yy=ey-b+L_*2*b;G.fill(poly([(ex-50,ey-80),(ex+50,ey-80),(ex+50,yy-g*22),(ex-50,yy+g*22)]),UMD);G.line([(ex-a-5,yy+g*22*(a+5)/50),(ex+a+5,yy-g*22*(a+5)/50)],4.6,INKF,(1,1))
            G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INKF),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.8))
        mo=q['m'];mx,my=yw*56,-H_*.44+lerp(24,58,op)
        if op>.5: G.line([(mx-22,my-mo*7),(mx-10,my+mo*3),(mx,my+mo*5),(mx+10,my+mo*3),(mx+22,my-mo*7)],5.6,'#F6F1DC',(.5,.5))
    if q['strap'] and op<.4:
        y=-H_*.42;w_=R*.92;G.group([(tube([(-w_,y-3),(0,y+7),(w_,y-3)],[7,7.5,7]),'#F6D55C')],lw=lw*.7)
        if q['strap']>.9: G.group([(ell(w_*.25,y+6,6.5,6.5),'#8A2F3A')],lw=lw*.55)
        else: a=1.3+.3*sin(t*.4)*q['strap'];p=(w_,y);G.group([(tube([p,polar(p,a*.6,22),polar(p,a,48)],[7,7,7]),'#F6D55C'),(ell(*polar(p,a,42),5.5,5.5),'#8A2F3A')],lw=lw*.55)
    if q['sweat']: u=q['sweat'];G.group([(blob([(R*.52,-H_*.72+u*60,0),(R*.52+8,-H_*.72+16+u*60),(R*.52,-H_*.72+26+u*60),(R*.52-8,-H_*.72+16+u*60)]),'#BFE6F2')],lw=lw*.6)
    # arms in black sleeves
    if q['arm']>.02:
        for sg in(-1,1):
            h,k,a,bd=(q['hl'],q['kl'],q['al'],q['bl']) if sg<0 else (q['hr'],q['kr'],q['ar'],q['br']);S=(sg*lerp(16,R*.70,op),lerp(-60.,-6.,op));e,w_,g=ik(S,h,126*q['arm']+4,120*q['arm']+4,bd);lint and lint.bone(t,'umbrella arm',g,1.14);aa=a if a is not None else atan2(w_[1]-e[1],w_[0]-e[0]);sl=q['sleeve'][0 if sg<0 else 1];u=lambda k_:lerpp(e,w_,k_);d=atan2(w_[1]-e[1],w_[0]-e[0])
            G.group([(p,'#F1E8D8') for p in handp(w_,aa,k,1.2,-1 if sg>0 else 1)]+[(tube([e,w_],[12,11]),'#8894A6')],[(tube([add(e,(0,7)),add(w_,(0,7))],[5,5]),'#66718A')]);en=u(lerp(.94,.12,sl));G.group([(tube([S,e,en],[17,17,18]),UB)],[(tube([add(S,(-5,-6)),add(e,(-5,-6))],[4,4]),'#4A4270')]);G.group([(tube([add(en,rot((0,-19),d)),add(en,rot((5,0),d)),add(en,rot((0,19),d))],[lerp(4,9,sl)]*3),'#F1E8D8' if sl<.3 else '#4A4270')],lw=lw*.8)
    c.restore()
if __name__=='__main__':
    S=skia.Surface(3200,1900);c=S.getCanvas();c.clear(col('#C98F5C'))
    for i,w in enumerate(('esi','ketut','tove')): kid(c,w,dict(at=(220+i*300,700.)))
    bartek(c,dict(B0,at=(1180.,700.),apron=False));kid(c,'esi',dict(at=(1500,700.),yaw=.7,lid=(-.5,-.5),pr=.6,m=ME(18,.9,-.8,0,1),hl=(-110.,-250.),hr=(110.,-250.),bl=-1,br=1,kl='offen',kr='offen',brow=1.));kid(c,'ketut',dict(at=(1800,700.),yaw=.8,pel=(0.,-140.),chest=(50.,-240.),head=(90.,-330.),tilt=.2,wind=-.4,m=ME(20,.8,1.,0,1),hr=(150.,-330.),kr='offen',br=1,fl=(-90.,-20.,.6),fr=(60.,0.,0.),hat=.6));kid(c,'tove',dict(at=(2100,700.),yaw=-.6,lid=(.5,.5),m=ME(12,0,-.3),hr=(80.,-420.),br=1,kr='eins',ar=-1.5))
    umbrella(c,dict(at=(400,1200.)));umbrella(c,dict(at=(1150,1200.),yaw=.5,ang=.5,lid=(.35,.35),sleeve=(1.,.2),hl=(-60.,60.),hr=(230.,-150.),br=1,kr='flach',m=.8));umbrella(c,dict(at=(1700,1350.),open=0.,sleeve=(0.,0.),awake=1.,arm=.6,hl=(-60.,-10.),hr=(60.,-10.)));umbrella(c,dict(at=(2200,1200.),open=1.,lid=(1.,1.),happy=1,tilt=.2,m=1.))
    c.save();c.translate(2750,900);c.scale(1.9,1.9);kid(c,'esi',dict(at=(-60,380.)));c.restore();c.save();c.translate(2750,1750);c.scale(1.5,1.5);kid(c,'tove',dict(at=(-90.,60.)));kid(c,'ketut',dict(at=(120.,60.),m=ME(18,.6,1.,0,1)));c.restore()
    im=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3];cv2.imwrite('/tmp/kids.jpg',cv2.resize(im,(2400,1425),interpolation=cv2.INTER_AREA),[1,92])
