"""kleb.py: "Peel". Everything in this town is a sticker: a white edge round it, a shadow under it, and it comes off if one gets hold of a corner
kleb(c,f): f drawn as a sticker. abzug(c,f,a,d): half torn off. kahl(c,f): what's under it"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(H_,'../samt'),os.path.join(H_,'../xl')]
from wer import *
from wer import _n
TK='#120A2E';WR='#FFFFFF';KAR,KARD,KARL='#CDB48E','#A88A64','#E2CFAF'
M=[None,0.]                                                     # None: as it is. else: (only this colour, how much wider)
class Kl(Pic):
    """a pen that can also draw nothing but the outline of everything, a bit wider"""
    def __init__(s,c,lw=4.4,ink=TK): super().__init__(c,lw,(.9,1.2),ink)
    def _w(s,p,w): s.c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(M[0]),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=max(.1,w),StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap))
    def group(s,parts,shade=(),lw=None,root=None,ink=None,rand=True):
        if M[0]: [s._w(p,2*(s.lw if lw is None else lw)+2*M[1]) for p,_ in parts];return
        super().group(parts,shade,lw,root,ink)
    def fill(s,p,c_,a=1.):
        if M[0]: a>.6 and s._w(p,2*M[1]);return
        super().fill(p,c_,a)
    def line(s,P,w=None,c_=None,taper=(.35,.35),a=1.,sm=True):
        if M[0]:
            if a>.6: Q=spline(P,4.) if sm else np.array([q[:2] for q in P],float);s._w(tube(Q,[(w or s.lw)/2]*len(Q),False),2*M[1])
            return
        super().line(P,w,c_,taper,a,sm)
    def clip(s,p,f):
        if M[0]: return
        super().clip(p,f)
def nur(f,cl,w=0.):
    """f in one colour, w wider"""
    a=M[:];M[:]=[cl,w];f();M[:]=a
def kleb(c,f,rand=9.,sch=(9.,11.),al=.34):
    if M[0]: f();return
    if al>0: k=skia.Paint();k.setAlphaf(al);c.save();c.translate(*sch);c.saveLayer(None,k);nur(f,TK,rand);c.restore();c.restore()
    nur(f,WR,rand);f()
def kahl(c,f,rand=0.,cl=KAR,cd=KARD):
    """somebody's taken it. there's cardboard under it"""
    nur(f,cd,rand+5.);c.saveLayer(None,None);nur(f,cl,rand);k=skia.Paint(AntiAlias=True,Color=col(KARL),BlendMode=skia.BlendMode.kSrcATop,Style=skia.Paint.kStroke_Style,StrokeWidth=5.);m=c.getTotalMatrix();i=skia.Matrix();ok=m.invert(i);r=i.mapRect(skia.Rect.MakeWH(1920,1080));x=math.floor(r.left()/26)*26
    while x<r.right(): c.drawLine(x,r.top(),x,r.bottom(),k);x+=26
    c.restore()
def _halb(p0,n,d,sg,L=6000.):
    t=(-n[1],n[0]);a=(p0[0]+n[0]*d,p0[1]+n[1]*d);return poly([(a[0]+t[0]*L,a[1]+t[1]*L),(a[0]-t[0]*L,a[1]-t[1]*L),(a[0]-t[0]*L+sg*n[0]*L,a[1]-t[1]*L+sg*n[1]*L),(a[0]+t[0]*L+sg*n[0]*L,a[1]+t[1]*L+sg*n[1]*L)])
def abzug(c,f,p0,a,d,rand=9.,grund=True,unten='#F1ECF8',unt_d='#B8AECF'):
    """the fold. it runs across at a right angle to a, d away from p0. what's beyond it has come off and lies turned over"""
    n=(cos(a),sin(a));grund and kahl(c,f);c.save();c.clipPath(_halb(p0,n,d,-1),True);kleb(c,f,rand,al=0.);c.restore();c.save();q=p0[0]*n[0]+p0[1]*n[1]+d;R=skia.Matrix();R.setAll(1-2*n[0]*n[0],-2*n[0]*n[1],2*q*n[0],-2*n[0]*n[1],1-2*n[1]*n[1],2*q*n[1],0,0,1)
    k=skia.Paint();k.setAlphaf(.30);c.saveLayer(None,k);c.save();c.translate(n[0]*-12+4,n[1]*-12+10);c.concat(R);c.clipPath(_halb(p0,n,d,1),True);nur(f,TK,rand);c.restore();c.restore()
    c.concat(R);c.clipPath(_halb(p0,n,d,1),True);nur(f,TK,rand+4.);c.saveLayer(None,None);nur(f,unten,rand);t=(-n[1],n[0])
    for u,w,al in((0,34,.9),(34,40,.45)): b=(p0[0]+n[0]*(d+u),p0[1]+n[1]*(d+u));L=6000.;c.drawPath(poly([(b[0]+t[0]*L,b[1]+t[1]*L),(b[0]-t[0]*L,b[1]-t[1]*L),(b[0]-t[0]*L+n[0]*w,b[1]-t[1]*L+n[1]*w),(b[0]+t[0]*L+n[0]*w,b[1]+t[1]*L+n[1]*w)]),skia.Paint(AntiAlias=True,Color=col(unt_d,al),BlendMode=skia.BlendMode.kSrcATop))
    c.restore();c.restore()
def ecke(G,x,y,a,s):
    """a corner that's coming up. a: where to, s: how far"""
    if s<=2 or M[0]: return
    n=(cos(a),sin(a));t=(-n[1],n[0]);P=lambda u,v:(x+n[0]*u+t[0]*v,y+n[1]*u+t[1]*v);G.group([(blob([(*P(0,-s*.9),0),(*P(0,s*.9),0),(*P(-s*1.05,s*.1),0)]),'#F1ECF8')],[(poly([P(0,-s),P(0,s),P(-s*.28,s),P(-s*.28,-s)]),'#B8AECF')],lw=3.4)
def punkte(c,x0,y0,x1,y1,cl,al=.5,st=26,r0=2.,r1=11.,a=0.):
    """dots, small at the top, big at the bottom"""
    k=skia.Paint(AntiAlias=True,Color=col(cl,al));p=skia.Path();j=0;y=y0
    while y<y1:
        r=lerp(r0,r1,(y-y0)/(y1-y0));x=x0+(j%2)*st*.5
        while x<x1: p.addCircle(x,y,r);x+=st
        y+=st*.5;j+=1
    c.drawPath(p,k)
# ------------------------------------------------------------------ what's in the album. (0,0) is where it's stuck on, u: how far it has come off again
PI,PID,GE_,GED_,CY,CYD,LI_,LID_='#FF4F8B','#B02468','#FFD93B','#E0962A','#35C9E8','#1A7FA8','#8EE04E','#4A9A34'
def rakete(G,t=0,u=0.,feuer=1.):
    if feuer and not M[0]: h=70+26*sin(t*2.3);G.group([(blob([(-26,56,0),(-34,56+h*.5),(0,56+h*1.35,0),(34,56+h*.5),(26,56,0)]),'#FF7A2E')],[(blob([(-13,56),(-14,56+h*.4),(0,56+h*.85,0),(14,56+h*.4),(13,56)]),'#FFF07A')],lw=3.6)
    G.group([(blob([(-28,30,0),(-66,70,0),(-28,62,0)]),PI),(blob([(28,30,0),(66,70,0),(28,62,0)]),PI)],[(R4(-80,54,160,30),PID)]);G.group([(blob([(0,-104,0),(30,-60),(34,0),(26,58,0),(-26,58,0),(-34,0),(-30,-60)]),'#F4F6FF')],[(blob([(-60,-120,0),(-8,-120,0),(-14,0),(-10,70,0),(-60,70,0)]),'#AEB6E0'),(blob([(0,-110,0),(34,-58,0),(-34,-58,0)]),PI)]);G.group([(ell(0,-20,15,15),CY)],[(ell(-3,-14,12,12),CYD)],lw=3.6);ecke(G,28,46,.7,40*u)
def faust(G,t=0,u=0.):
    """as big as he is. (0,0) is the wrist, it points to the right"""
    G.group([(rrect(-26,-46,52,92,14),GE_)],[(R4(-30,8,60,50),GED_)]);G.group([(blob([(14,-62),(80,-96),(160,-90),(196,-40),(196,40),(160,86),(70,92),(14,60)]),PI)],[(blob([(0,20),(110,40),(210,20),(210,120,0),(0,120,0)]),PID),(tube([(70,-72),(130,-74),(170,-50)],[8,10,5]),'#FFA3C2')]);[G.line([(192,-38+i*28),(146,-34+i*28),(126,-28+i*28)],5.) for i in(0,1,2)];G.group([(blob([(40,-10),(100,-26),(136,0),(116,32),(50,30)]),PI)],[(blob([(30,14),(140,16),(140,60,0),(30,60,0)]),PID)]);ecke(G,176,60,.8,52*u)
def feder(G,t=0,u=0.,h=1.):
    """under a shoe. h: how far it's pushed together"""
    H=62*h;P=[((-1)**i*24,8+H*i/6.) for i in range(7)];G.line(P,12.,TK,(1,1),sm=False);G.line(P,6.4,'#D7DEF2',(1,1),sm=False);G.group([(rrect(-38,-6,76,16,7),LI_)],[(R4(-40,4,80,10),LID_)],lw=3.8);G.group([(rrect(-34,6+H,68,14,6),LI_)],[(R4(-40,14+H,80,10),LID_)],lw=3.8);ecke(G,34,12+H,.6,24*u)
def fluegel(G,t=0,u=0.,sg=1,fl=0.):
    """fl: up 1, down -1"""
    a=-.55*fl;R_=lambda P:[(*rot((p[0]*sg,p[1]),a*sg),*p[2:]) for p in P];G.group([(blob(R_([(0,-14),(60,-86),(150,-110),(226,-84,0),(196,-56),(210,-30,0),(168,-16),(170,14,0),(120,14),(110,40,0),(60,26),(0,18)])),'#F4F6FF')],[(blob(R_([(0,6),(80,-14),(200,-40),(240,40,0),(0,60,0)])),'#9AA6E6'),(tube([rot((p[0]*sg,p[1]),a*sg) for p in((30,-50),(90,-88),(160,-96))],[5,7,4]),CY)]);[G.line([rot((p[0]*sg,p[1]),a*sg) for p in L],4.) for L in(((196,-56),(140,-46),(110,-50)),((168,-16),(120,-16),(94,-24)),((120,14),(80,4),(60,-4)))];ecke(G,*rot((206*sg,-60),a*sg),-.3 if sg>0 else pi+.3,44*u)
def schild(G,t=0,u=0.):
    """a dustbin's got one too"""
    G.group([(ell(0,0,92,96),CY)],[(ell(-26,20,92,96),CYD),(ell(26,-34,40,34),'#8FE8F8')]);G.group([(ell(0,0,62,65),GE_)],[(ell(-16,14,62,65),GED_)],lw=3.8);G.group([(blob([(*polar((0,0),i*2*pi/10-pi/2,(44 if i%2==0 else 20)),0) for i in range(10)]),PI)],lw=3.6);ecke(G,60,66,.8,44*u)
DINGE=[rakete,faust,feder,schild,fluegel]
def mini(c,i,x,y,s=1.,t=0):
    """as it is in the album"""
    c.save();c.translate(x,y);c.scale(s,s);G=Kl(c)
    if i==0: f=lambda:(c.save(),c.translate(0,16),c.scale(1.1,1.1),rakete(G,t,0,0),c.restore())
    elif i==1: f=lambda:(c.save(),c.translate(-86,0),faust(G),c.restore())
    elif i==2: f=lambda:[(c.save(),c.translate(u,-46),c.scale(1.2,1.2),feder(G),c.restore()) for u in(-52,52)]
    elif i==3: f=lambda:schild(G)
    elif i==4: f=lambda:[(c.save(),c.translate(sg*6,34),c.scale(.56,.72),fluegel(G,sg=sg,fl=.4),c.restore()) for sg in(-1,1)]
    kleb(c,f,8.,(5,7),.28);c.restore()
def album(c,x,y,s=1.,weg=(),t=0,letzter=None,a=0.,griff=None):
    """six places. weg: which are gone. the last one's been empty from the beginning. letzter: draws what comes there"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Kl(c,5.4)
    def f(): G.group([(rrect(-560,-380,1120,760,34),'#2F7BD8')],[(R4(-560,300,1120,90),'#1D4F9A')]);G.group([(rrect(-530,-352,1060,704,20),'#FFF7E6')],[(R4(-40,-360,80,720),'#E6D8C2'),(R4(-530,300,1060,60),'#F0E3CC')]);[G.group([(ell(0,-290+i*116,17,17),'#C9D2EA')],lw=4.) for i in range(6)]
    kleb(c,f,12.,(16,20),.4)
    for i in range(6):
        px,py=(-385,-168) if i==0 else (-165,-168) if i==1 else (165,-168) if i==2 else (-275,140) if i==3 else (165,140) if i==4 else (400,30);px,py=[(-385,-165),(-165,-165),(-275,165),(165,-165),(385,-165),(275,165)][i]
        P=ell(px,py,98,112) if i not in(2,5) else ell(px,py,150,112);c.drawPath(P,skia.Paint(AntiAlias=True,Color=col('#CDBBA0'),Style=skia.Paint.kStroke_Style,StrokeWidth=5.,PathEffect=skia.DashPathEffect.Make([18,14],0)));G.fill(P,'#F3E7D2',.6)
        if i<5 and i not in weg: mini(c,i,px,py,.84,t)
        if i==5 and letzter: letzter(px,py)
    griff and griff();c.restore()
if __name__=='__main__':
    def go(c):
        c.clear(col('#5A2A8E'));album(c,620,420,.9,(1,));f=lambda:(lambda G:(c.save(),c.translate(1500,300),faust(G),c.restore()))(Kl(c));abzug(c,f,(1600,300),.8,20.);g=lambda:(lambda G:(c.save(),c.translate(1500,700),c.scale(1.6,1.6),rakete(G,3),c.restore()))(Kl(c));kleb(c,g)
        for i,u in enumerate((60,0,-60)): c.save();c.translate(300+i*420,900);h=lambda:schild(Kl(c));abzug(c,h,(0,0),.9,u);c.restore()
    cv2.imwrite('/tmp/fa.jpg',board(go))
