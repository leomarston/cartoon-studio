"""Episode 2, "The Cord". Scene G, room by room (beat 11). By B. Acted, not cycled. python3 rooms.py g1:0-60 ... -> /tmp/acts_g1.jpg
One idea for each room, each shorter than the one before. In the end everything is clean, and that looks sad"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
from blink import *
from closeups import heel_
from looks import headbehind
from slipfront import toe
GR_='#A39C96'
def flower(c,x,y,s,a=0.,sq=.42,col='#C9574E'):
    """a flower out of a carpet. Somebody wove that, by hand"""
    c.save();c.translate(x,y);c.scale(1.,sq);c.rotate(math.degrees(a));P=Pen(c,max(2.,3.6*s/.6));[P.shape(ell(34*s*cos(q),34*s*sin(q),22*s,22*s,n=10),col) for q in np.linspace(0,2*pi,6)[:-1]];P.shape(ell(0,0,18*s,18*s,n=10),'#E3B65A');c.restore()
def g1(v):
    """v 0..60. The corridor. We lie on the carpet, and it has flowers. He comes. They get up, one row after the other, from far to near. The last one stands there by itself for a moment, in the middle of a grey carpet"""
    fr=Frame('#3A3440');c=fr.c;VX,VY=960.,330.;Y=lambda z:VY+760./z;XX=lambda x,z:VX+x*1500./z
    c.drawRect(skia.Rect(-10,-10,1930,400),fillp('#5F7180'))
    for sg in(-1,1):
        c.drawPath(topath(np.array([(VX+sg*250,-10),(VX+sg*1400,-600),(VX+sg*1400,1500),(VX+sg*250,VY+130)],float)),fillp('#55656F' if sg<0 else '#66798A'));c.drawPath(topath(np.array([(VX+sg*250,VY+92),(VX+sg*1400,1180),(VX+sg*1400,1500),(VX+sg*250,VY+130)],float)),fillp('#4F6070'))
        [Pen(c,5.).stroke(np.array([(VX+sg*250*k,VY-330*k),(VX+sg*250*k,VY+92*k+30*(k-1))]),4.,False,col='#4A5862') for k in(1.35,1.9,2.8)]
        X_=VX+sg*560;P=Pen(c,6.);P.shape([(X_-60,60,0),(X_+60,60-40*sg*0,0),(X_+60,250,0),(X_-60,230,0)],'#8A5B41');P.fill([(X_-44,78,0),(X_+44,78,0),(X_+44,232,0),(X_-44,216,0)],'#C9B48E')
    c.drawRect(skia.Rect(VX-250,-10,VX+250,VY+130),fillp('#6E8291'));P=Pen(c,6.);P.shape([(VX-130,-20,0),(VX+130,-20,0),(VX+130,VY+128,0),(VX-130,VY+128,0)],'#120D16')
    c.drawPath(topath(np.array([(VX-250,VY+130),(VX+250,VY+130),(2600,1500),(-680,1500)],float)),fillp('#8A5638'))
    ZH=step(v,[(0,4.3),(10,4.0),(12,3.75),(22,3.6),(24,3.35),(34,3.2),(36,2.95),(46,2.8)]);W0=step(v,[(0,4.2)])
    front=lambda:4.35-3.45*max(0.,min(1.,(v-4)/38.))           # how near the bald place has come. It's quicker than he is
    zb=4.35-3.45*max(0.,min(1.,((v//2*2)-4)/38.))
    q=lambda z0,z1,w,col:c.drawPath(topath(np.array([(XX(-w,z0),Y(z0)),(XX(w,z0),Y(z0)),(XX(w,z1),Y(z1)),(XX(-w,z1),Y(z1))],float)),fillp(col))
    q(5.6,.60,.56,'#3E2A32');q(5.6,zb,.53,GR_);q(5.6,zb,.43,'#968F8A');q(zb,.60,.53,'#8E3D46');q(zb,.60,.43,'#7A3040')
    # he and who pushes him
    s=2.35/ZH;y=Y(ZH)-66*s;st=(v//12)%2
    for sg in(-1,1): toe(c,VX+sg*250*s*1.2,Y(ZH+.25)+6,.82*s,34.*((v%12)//2 in(3,4))*((sg>0)==bool(st)),.25)
    c.drawPath(topath(ellp(VX,y+66*s,330*s,34*s,26)),fillp('#1A1017',.5));faceM(c,VX,y+30*s,s,v,op=.42,wob=2.5);M=(VX,y-60*s)
    for sg in(-1,1):                                             # the fringe: stands up when it's its turn, and lies down combed
        for i in range(30):
            z=5.4-i*.165
            if z<.62: continue
            up=max(0.,1-abs(z-zb+.12)/.32);x0,y0=XX(sg*.53,z),Y(z);Pen(c,4.).stroke(cr([(x0,y0),(x0+sg*36/z,y0+5-90*up/z),(x0+sg*(74-100*up)/z,y0+12-150*up/z)],False),max(3.,11./z),False,(.0,.4),col='#D9B56A' if z<zb else '#C9C3BC')
    FL=[]
    for i in range(15):
        z=4.2/(1.115**i)
        for k in(-1,0,1):
            x=k*.29+(.145 if i%2 else 0.)
            if abs(x)<.44 and not (abs(z-1.24)<.14 and abs(x)<.2): FL.append((z,x,(i+k)%3,i,k))
    FL.append((1.24,.0,0,14,0))
    for z,x,cl,i,k in FL:
        col=('#D9695C','#E3A05C','#C97A92')[cl]
        last=i==14 and k==0 and z==1.24;T=4+38*(4.35-z)/3.45+((i*3+k)%3) if not last else 52
        u=v-T
        if i>=13 and not last: continue
        if u<0: j=(0. if not last or v<44 else (0,-14,0,-22,0,-30)[min(5,(v-44)//2)]);flower(c,XX(x,z),Y(z)+j,2.7/z,i+k,.40+(.25 if j else 0.),col)
        elif u<8:                                                # hop, and it turns, and it's gone
            q_=(.10,.34,.70,.95)[int(u//2)];X0,Y0=XX(x,z),Y(z);flower(c,X0+(M[0]-X0)*q_**1.3,Y0+(M[1]-Y0)*q_-260/z*sin(q_*pi)*.6,2.7/z*(1-.72*q_),i+u,(.75,1.,.7,.9)[int(u//2)],col)
        if u>=0: c.drawPath(topath(ellp(XX(x,z),Y(z),78/z,30/z,14)),fillp('#8A837E',.8))
    pull_(c,M,v,10,83,.9,(-60,1980,300,1100),8.);vignette(c,WARM,.65);return fr.arr()
BK=((150,560,'#7E5A6B'),(120,470,'#4F7F7A'),(170,640,'#A8713E'),(110,520,'#5E6E8E'),(150,600,'#8F3B3F'),(130,430,'#6F7F52'),(160,540,'#7A5A8A'))
def g2(v):
    """v 0..44. In the shelf, behind the books. They stay. But each of them had a hat of dust, exactly its size, and those leave now, in order of height"""
    cam3=Cam((900,620,-1500),(-1100,560,-1330),900,0);fr,c=low3(cam3);yy=step(v,[(0,1180.),(4,900.),(6,860.),(8,874.)]);faceM(c,960,yy,1.15,v,op=step(v,[(0,-.2),(8,-.2),(10,.42),(12,.36)]),wob=2.)
    M=(960,yy-150);order=sorted(range(7),key=lambda i:-BK[i][1]);T={b:12+4*k for k,b in enumerate(order)};x=250.;P=Pen(c,9.,None,2)
    for i in range(3): c.drawPath(topath(np.array([(0,0),(1920,0),(1920,60-20*i),(0,60-20*i)],float)),fillp('#6B4433'))
    hats=[]
    for i,(w,h,cl) in enumerate(BK):
        w*=1.25;top=1080-h*.86;P.shape([(x,1140,0),(x,top,0),(x+w,top,0),(x+w,1140,0)],cl);P.fill([(x+w*.72,1140,0),(x+w*.72,top+5,0),(x+w-5,top+5,0),(x+w-5,1140,0)],'#241A24',.25);P.fill([(x+8,top+44,0),(x+w-8,top+44,0),(x+w-8,top+62,0),(x+8,top+62,0)],'#E3C27A',.7);u=v-T[i];hats.append((x,w,top,u,i));x+=w+4
    for x,w,top,u,i in hats:                                     # the hats
        L=lambda dx,dy,k,r:[((a-w/2)*k*cos(r)-(b)*k*sin(r)+x+w/2+dx,(a-w/2)*k*sin(r)+b*k*cos(r)+top+dy) for a,b in((-6,4),(-10,-26),(w*.2,-46),(w*.5,-40),(w*.8,-50),(w+10,-28),(w+6,4))]
        if u<0: j=(0,-3)[(v//2)%2]*(v>=10);X=P.shape(L(0,j,1.,0.),'#C9C3CE')
        elif u<14:
            k=u//2;dx,dy,s,r=((0,-34,1.,.05),(0,-90,1.,-.06),((M[0]-x-w/2)*.10,-150,.96,.2),((M[0]-x-w/2)*.34,-150+(M[1]-top+150)*.25,.8,.6),((M[0]-x-w/2)*.66,-150+(M[1]-top+150)*.6,.55,1.3),((M[0]-x-w/2)*.92,(M[1]-top)*.96,.3,2.),(0,0,0,0))[k]
            if s: P.shape(L(dx,dy,s,r),'#C9C3CE');k<2 and [dash(c,x+w*q,top-8,x+w*q,top+dy+20,6,'#FFF1D8',.8) for q in(.2,.5,.8)]
    # the edge of the shelf we sit on
    P.shape([(-40,1040,0),(1960,1040,0),(1960,1140,0),(-40,1140,0)],'#6B4433');[P.shape([(sg_,-40,0),(sg_+150,-40,0),(sg_+150,1140,0),(sg_,1140,0)],'#4E3028') for sg_ in(-20,1790)]
    vignette(c,WARM,.75);return fr.arr()
def crumb_(c,x,y,s,i,o=1.,look=(0,0),st=1.,w=5.,scare=0.):
    """a crumb. It has got two eyes and a morning"""
    P=Pen(c,w);X=[(x+(1+.2*hs(i,j+3))*30*s*cos(j*pi/3+i)*st,y-24*s+(1+.2*hs(i,j))*26*s*sin(j*pi/3+i)/st**.4,0) for j in range(6)];P.shape(X,('#C08B4F','#D9AE6E','#A8713E')[i%3]);r=(7+3*scare)*s
    for sg in(-1,1): P.fill(ell(x+sg*11*s,y-28*s,r,r*max(.12,o),n=10),'#FBF6EA');o>.3 and P.fill(ell(x+sg*11*s+look[0]*3*s,y-28*s+look[1]*3*s,r*.5,r*.6,n=8),INK)
def g3(v):
    """v 0..32. Under the table. Twelve crumbs have breakfast. Eleven. Eight. The last one has a table leg"""
    cam3=Cam((900,70,-2100),(1500,190,-900),1150,-3);fr,c=low3(cam3,things=(('pot',2620,-340,1.),));P=Pen(c,8.)
    c.drawPath(topath(np.array([(-10,-10),(1930,-10),(1930,90),(-10,130)],float)),fillp('#3E2620'));P.stroke(np.array([(-10.,130.),(1930.,90.)]),8.,False)
    P.shape([(1560,60,0),(1700,60,0),(1690,560),(1668,960,0),(1600,960,0),(1574,560)],'#7A4E38');P.fill([(1650,60,0),(1700,60,0),(1690,560),(1668,960,0),(1644,960,0)],'#5E3A2A')
    TX,TY=820.,900.;c.drawPath(topath(ellp(TX+16,TY+26,230,44,24)),fillp('#3A1D14',.45));P.shape(ell(TX,TY+8,206,52,n=26),'#8E6528');P.shape(ell(TX,TY-8,206,52,n=26),'#D0A24A');P.stroke(cr(ell(TX,TY-8,160,38,n=22),True),5.,True,col='#8E6528')      # a coin makes a good table
    P.shape([(TX-26,TY-22,0),(TX+4,TY-52,0),(TX+36,TY-30,0),(TX+20,TY-8,0),(TX-14,TY-6,0)],'#E9DFC8')
    GO=[6,8,10,12,13,14,15,16,17,18,19];pos=[(TX+300*cos(a),TY+14+84*sin(a),.95+.35*sin(a),i) for i,a in enumerate(np.linspace(pi*.62,pi*2.45,11))]
    for x,y,s,i in sorted(pos,key=lambda q:q[1]):
        T=GO[(i*5)%11];u=v-T
        if u<0: crumb_(c,x,y-(6 if (v//4+i)%5==0 else 0),1.45*s,i,1. if (v+i*7)%23>2 else .05,(math.copysign(.8,TX-x),0.) if v<8 else (-1.,0.),scare=.0 if v<8 else 1.)
        elif u<4: k=(.35,1.)[u//2];xx=x-1300*k;crumb_(c,xx,y-120*k,1.3*s,i,1.,(1.,0.),1.6,scare=1.);dash(c,x-60,y-40-60*k,xx+60,y-30-110*k,14,WIND,.8)
    # the twelfth
    if v<22: crumb_(c,1560-14*(v>=8),966,1.6,4,1. if v not in(4,5) else .05,(-.9,0.) if v>=6 else (0.,.2),1.,scare=1.*(v>=6))
    if 8<=v<22: P=Pen(c,7.);P.stroke(cr([(1580,940),(1640,906),(1690,926)],False),9.,False);P.stroke(cr([(1580,950),(1650,950),(1692,944)],False),9.,False)
    if 22<=v<26: st=(2.6,3.6)[(v-22)//2];crumb_(c,1430-60*(st-2.6),920,1.5,4,1.,(1.,0.),st,scare=1.);P=Pen(c,7.);P.stroke(cr([(1470,896),(1580,900),(1690,926)],False),7.,False)
    if 26<=v<28: dash(c,300,700,1500,900,30,'#C08B4F',.8)
    if v>=28: P=Pen(c,5.);[P.stroke(np.array([(1586.,900.+i*18),(1682.,912.+i*18)]),4.,False,col='#C99A70') for i in range(2)]              # where it held on
    v>=6 and pull_(c,(-1500,500),v,12,81,1.,(-60,1980,140,1060),8.);vignette(c,WARM,.65);return fr.arr()
def g4(v):
    """v 0..24. The window sill, from outside, through the glass. Somebody who has been lying there since August gets a ride"""
    fr=Frame('#9DB8C4');c=fr.c;c.drawRect(skia.Rect(150,60,1770,800),fillp('#3E4A56'));[c.drawRect(skia.Rect(250+i*230,60,340+i*230,800),fillp('#475562')) for i in range(7)];P=Pen(c,10.)
    # the hood looks over the sill from inside
    c.save();c.clipRect(skia.Rect(150,60,1770,800));faceM(c,420+hum(v,3.),960,1.25,v,op=.30,wob=0.);c.restore()
    P.shape([(150,790,0),(1770,790,0),(1770,860,0),(150,860,0)],'#E6E1D8');x=step(v,[(0,1330.),(6,1310.),(8,1250.),(10,1130.),(12,980.),(14,820.),(16,650.),(18,500.),(20,None)]);r=step(v,[(0,0.),(8,.06),(10,-.08),(12,.6),(14,1.5),(16,2.6),(18,3.6),(20,0.)])
    if x:
        c.save();c.translate(x,770-step(v,[(0,0.),(12,40.),(14,86.),(16,70.),(18,90.),(20,0.)]));c.rotate(math.degrees(r));Q=Pen(c,6.);[Q.stroke(cr([(-40+i*32,-30),(-56+i*40,-74-8*(i%2)),(-40+i*38+(8 if v>=10 and (v//2+i)%2 else 0),-96)],False),6.,False,(.0,.2)) for i in range(4)]
        Q.shape([(-20,4),(60,16),(150,10),(130,-8),(40,-12)],'#CFE0E6');Q.shape(ell(0,-16,76,34,n=16),'#2F3440');Q.shape(ell(-88,-18,36,32,n=14),'#3C4250');o=v>=12;[Q.shape(ell(-100+g*20,-24,15,17 if o else 4,n=12),'#B4574E') for g in(0,1)];o and Q.line([(-110,-2),(-94,8),(-74,0)],5.,(.2,.2),'#F2E8DA');c.restore()
        if v<8: c.drawPath(topath(np.array([(x-80,788),(x+110,788),(x+90,794),(x-70,794)],float)),fillp('#7E7A78',.6))
    if v>=8: P.shape([(1236,788,0),(1420,788,0),(1410,793,0),(1246,793,0)],'#FBF8F2')                             # so white was the sill once
    pull_(c,(430,620),v,8,91,.9,(300,1760,120,780),7.)
    # the frame, the glass, and us outside
    for L in([(-20,-20,0),(1940,-20,0),(1940,70,0),(-20,70,0)],[(-20,-20,0),(160,-20,0),(160,1100,0),(-20,1100,0)],[(1760,-20,0),(1940,-20,0),(1940,1100,0),(1760,1100,0)],[(-20,850,0),(1940,850,0),(1940,1100,0),(-20,1100,0)],[(925,60,0),(985,60,0),(985,800,0),(925,800,0)]): P.shape(L,'#EFE9DE')
    P.fill([(-20,950,0),(1940,950,0),(1940,1100,0),(-20,1100,0)],'#CFC6B8');c.drawPath(topath(np.array([(300,70),(560,70),(180,800),(160,800),(160,480)],float)),fillp('#DCEBF2',.28));c.drawPath(topath(np.array([(1240,70),(1330,70),(1040,800),(986,800),(986,730)],float)),fillp('#DCEBF2',.22));vignette(c,WARM,.35);return fr.arr()
def g5(v):
    """v 0..16. From the ceiling: the lamp. Its light had been brown for years. Oh"""
    fr=Frame('#6B4A36' if v<8 else '#C99A5E');c=fr.c;on=v>=8
    for i in range(16): c.drawRect(skia.Rect(-60+i*130,-10,-60+i*130+2,1090),fillp('#54382A' if not on else '#A67A48'))
    for r,a in((760,.16),(600,.22),(470,.30)): c.drawPath(topath(ellp(960,540,r,r,40)),fillp('#E0A85C' if not on else '#FFE9A8',a*(1.6 if on else .7)))
    P=Pen(c,10.);P.shape(ell(960,540,330,330,n=40),'#C98A4E' if not on else '#F6D98C');[P.line([(960+120*cos(a),540+120*sin(a)),(960+320*cos(a),540+320*sin(a))],6.,(0,0),'#8A5B34' if not on else '#D9A85C') for a in np.linspace(0,2*pi,17)[:-1]];P.shape(ell(960,540,118,118,n=26),'#8E5E34' if not on else '#FFF8DC');P.shape(ell(960,540,40,40,n=16),'#D9D3C4')
    if v<8: L=[(960+(300+24*hs(i,3))*cos(a),540+(300+24*hs(i,5))*sin(a)) for i,a in enumerate(np.linspace(0,2*pi,30,endpoint=False))];P.shape(L,'#8F877F');P.shape(ell(960,540,126,126,n=22),'#6B4A36')
    if 4<=v<14:                                                  # the ring of dust comes off in one piece, like a hat
        k=(v-4)//2;x,y,s,r=((960,540,1.0,0.),(930,500,1.06,.2),(700,380,.92,.8),(360,200,.66,1.6),(60,40,.4,2.4))[k]
        if v>=6: c.save();c.translate(x,y);c.rotate(math.degrees(r));c.scale(s,s*(1.,.9,.6,.4,.3)[k]);Q=Pen(c,9./s);Q.shape([((300+26*hs(i,3))*cos(a),(300+26*hs(i,5))*sin(a)) for i,a in enumerate(np.linspace(0,2*pi,30,endpoint=False))],'#A39C96');Q.shape(ell(0,0,126,126,n=22),'#C99A5E' if on else '#6B4A36');c.restore()
    if 8<=v<12: hits(c,960,540,360,520,np.linspace(.2,2*pi+.2,13)[:-1],18)
    vignette(c,WARM,.5);return fr.arr()
def g6(v):
    """v 0..18. A corner. Ploing. Somebody sits where he has always sat, only that there is nothing there any more. He looks down"""
    fr=Frame('#6E8291');c=fr.c;c.drawPath(topath(np.array([(-10,-10),(1930,-10),(1930,170),(1100,60),(-10,240)],float)),fillp('#8397A6'));c.drawPath(topath(np.array([(1100,60),(1930,170),(1930,1090),(1100,1090)],float)),fillp('#5F7180'));Pen(c,8.).stroke(np.array([(1100.,60.),(1100.,1090.)]),8.,False);Pen(c,8.).stroke(cr([(-10,240),(1100,60),(1930,170)],False,2),8.,False)
    P=Pen(c,5.);n=v>=4;O=(1100,60);A=[1.75,2.0,2.3,2.6,2.85] ;B=[.35,.62,.95,1.25]
    if not n:
        E=[(O[0]+900*cos(a),O[1]+820*sin(a)) for a in B+[1.55]+A];[P.stroke(np.array([O,e]),4.,False,(0,.1),col='#E9ECEF') for e in E];[P.stroke(cr([(O[0]+(e[0]-O[0])*k,O[1]+(e[1]-O[1])*k+(18*k if i%2 else 0)) for i,e in enumerate(E)],False,5),4.,False,col='#E9ECEF') for k in(.25,.45,.66,.86)]
    elif v<8: [dash(c,O[0]+500*cos(a)-300*(v-3),O[1]+460*sin(a)+100*(v-3),O[0]+300*cos(a)-300*(v-3),O[1]+300*sin(a)+100*(v-3),7,'#E9ECEF',.9) for a in(.4,.9,1.4,1.9,2.4)]
    y=step(v,[(0,560.),(4,548.),(6,566.),(8,560.),(16,None)]);x=1040.
    if y:
        lk=(0.,.0) if v<10 else (0.,.95);[P.stroke(cr([(x+sg*50,y-6+i*14),(x+sg*(130+16*i),y-90+46*i),(x+sg*(176+10*i),y+10+50*i)],False),11.,False,(.0,.2)) for sg in(-1,1) for i in range(4)];Q=Pen(c,8.);Q.shape(ell(x,y,84,76,n=22),'#3A3440');[Q.shape(ell(x+g*34,y-14,29,33,n=16),'#FBF6EA') for g in(-1,1)];[Q.fill(ell(x+g*34+lk[0]*10,y-14+lk[1]*14,11,13,n=10),INK) for g in(-1,1)];Q.line([(x-20,y+38),(x,y+32),(x+20,y+38)],6.,(.2,.2),'#9A90A6')
        [Q.shape(ell(x+g*(178+10*i),y+16+50*i,17,10,n=10),('#B4574E','#5E7A8E')[(i+(g>0))%2]) for g in(-1,1) for i in range(4)]                                # small shoes, all odd
    else: [dash(c,x+g*60,560,x+g*60,1000,12,'#FFF1D8',.8) for g in(-1,0,1)]
    vignette(c,WARM,.5);return fr.arr()
def g7(v):
    """v 0..40. Clean like in a brochure. Nothing in it is wrong. Ting"""
    cam3=Cam((1500,900,-3300),(-300,170,-700),1000,0);fr,c=low3(cam3,rug=True,things=(('lamp',160,-260,1.1),('closet',-1150,-240,1.25)))
    # no scratch, no crumb: stripes of polish, very straight
    with plane(c,floorp(cam3)):
        for i in range(12): c.drawPath(topath(np.array([(-2400+i*420,250),(-2230+i*420,250),(-1900+i*420,3400),(-2070+i*420,3400)],float)),fillp('#FFF1D0',.17))
    p=cam3.p(-900,0,-900);k=cam3.k(-900,0,-900);x=p[0]-14*(v//4)
    c.save();c.translate(x,p[1]);c.scale(k*1.5,k*1.5);mon(c,0,0,1.18,-1,0,w=5./k/1.5*1.2,**{**EMPTY,'hd':'34','hx':200,'hy':-120,'hr':.06,'jaw':.35,'bag':1.35,'pole':-.22,'tail':[(-430,-440),(-900,-485),(-1500,-540)]});c.restore()
    for T,(a,b,s) in((10,(1180,820,1.)),(16,(1560,560,.7)),(22,(760,930,.8))):
        if T<=v<T+10: q=(.5,1.,.8,.5,.25)[(v-T)//2]*s;[dash(c,a,b,a+cos(g)*(120 if i%2==0 else 54)*q,b+sin(g)*(120 if i%2==0 else 54)*q,13*q,'#FFFFFF') for i,g in enumerate(np.linspace(0,2*pi,9)[:-1])]
    vignette(c,WARM,.45);return fr.arr()
SHOTS=[('g1',60),('g2',44),('g3',32),('g4',24),('g5',16),('g6',18),('g7',40)]
if __name__=='__main__': AC.show(globals(),sys.argv[1:])
