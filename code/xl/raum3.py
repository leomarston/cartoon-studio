"""raum3.py: a camera that can stand anywhere. Points in the world (x right, y up, z away) go to the picture, faces are flat and get a line round them. So one can look down a stairwell, or up a tower"""
from mika import *
class Kam:
    def __init__(s,auge,blick,f=1100.,rolle=0.,mitte=(960.,540.),up=(0.,1.,0.)):
        s.o=np.array(auge,float);v=np.array(blick,float)-s.o;s.v=v/np.linalg.norm(v);u=np.array(up,float)
        if abs(np.dot(u,s.v))>.9995: u=np.array((0.,0.,1.))
        s.r=np.cross(u,s.v);s.r/=np.linalg.norm(s.r);s.u=np.cross(s.v,s.r);s.f=f;s.m=mitte;s.k,s.s=cos(rolle),sin(rolle)
    def roh(s,P): d=np.asarray(P,float)-s.o;return np.array([d@s.r,d@s.u,d@s.v])
    def bild(s,q): x,y=s.f*q[0]/q[2],-s.f*q[1]/q[2];return (s.m[0]+x*s.k-y*s.s,s.m[1]+x*s.s+y*s.k)
    def p(s,P): return s.bild(s.roh(P))
    def tief(s,P): return float(s.roh(P)[2])
    def mass(s,P): return s.f/max(.05,s.tief(P))               # how many picture points one unit is, over there
    def weg(s,P,nah=.35):
        """a face, cut off where it comes behind the camera"""
        Q=[s.roh(p) for p in P];o=[]
        for i in range(len(Q)):
            a,b=Q[i],Q[(i+1)%len(Q)];ia,ib=a[2]>nah,b[2]>nah
            if ia: o.append(s.bild(a))
            if ia!=ib: u=(nah-a[2])/(b[2]-a[2]);o.append(s.bild(a+(b-a)*u))
        return o
def flaeche(c,K,P,cl,lw=3.,ink=TK,a=1.):
    Q=K.weg(P)
    if len(Q)<3: return
    if max(q[0] for q in Q)<-50 or min(q[0] for q in Q)>1970 or max(q[1] for q in Q)<-50 or min(q[1] for q in Q)>1130: return
    p=poly(Q);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(cl,a)))
    if lw: c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(ink),Style=skia.Paint.kStroke_Style,StrokeWidth=lw,StrokeJoin=skia.Paint.kRound_Join))
def strich(c,K,a,b,w,cl=TK,al=1.):
    """w: in units of the world"""
    A,B=K.roh(a),K.roh(b);n=.35
    if A[2]<n and B[2]<n: return
    if A[2]<n: A=A+(B-A)*(n-A[2])/(B[2]-A[2])
    if B[2]<n: B=B+(A-B)*(n-B[2])/(A[2]-B[2])
    p,q=K.bild(A),K.bild(B)
    if max(p[0],q[0])<-200 or min(p[0],q[0])>2120 or max(p[1],q[1])<-200 or min(p[1],q[1])>1280: return
    wa,wb=w*K.f/A[2],w*K.f/B[2];Pic(c).fill(tube([p,q],[max(.6,wa/2),max(.6,wb/2)],False),cl,al)
def quader(c,K,x0,x1,y0,y1,z0,z1,cl,lw=3.,dach=None,licht=(.0,.32,.50),ink=TK):
    """a box: only the sides one sees, the far ones first. licht: how dark the front, the sides, the underside"""
    o=K.o;F=[]
    if o[0]<x0: F.append(((x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1),licht[1]))
    if o[0]>x1: F.append(((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1),licht[1]))
    if o[2]<z0: F.append(((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),licht[0]))
    if o[2]>z1: F.append(((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),licht[0]))
    if o[1]>y1: F.append(((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1),-1))
    if o[1]<y0: F.append(((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1),licht[2]))
    F.sort(key=lambda f:-np.linalg.norm(np.mean(np.array(f[:4]),0)-o))
    for *P,d in F: flaeche(c,K,P,(dach or mixc(cl,'#FFFFFF',.22)) if d==-1 else mixc(cl,'#141A48',d),lw,ink)
# ------------------------------------------------------------------ people
LEUTE=[('#E8453C','#4A2A2E','#F0B98E'),('#4F9A8A','#2A2440','#C07A4C'),('#8E5BA8','#D98F3E','#F0C9A0'),('#3F78B8','#1F1830','#8A5638'),('#E9B45E','#7A4A36','#F0B98E'),('#D8E0F2','#3A3350','#C98A60')]
def rennt(c,x,y,s,t,i=0,fl=1,ph=None,rand=MO,fall=0.):
    """somebody who wants to be somewhere else. arms up"""
    ja,ha,sk=LEUTE[i%6];d=(i*.37)%1.;u=(t/11.+d if ph is None else ph)*2*pi;G=Pn(c,4.2,rand,(4.*fl,3.));c.save();c.translate(x,y);c.scale(s*fl,s);b=abs(sin(u));h=(0.,-150.-14*b);ho=('#2F3A6A','#6A4A5E','#3A5A5E')[i%3]
    for k,sg in((0,1.),(1,-1.)):
        w=sin(u+(0 if k else pi));f=(62*w,-14-46*max(0,cos(u+(0 if k else pi))));kn=lin2(h,f,.5);kn=(kn[0]+26,kn[1]-8);cl=ho if k else mixc(ho,DUNK,.35);G.group([(tube([h,kn,f],[19,16,13]),cl)],lw=4.);G.group([(move(blob([(-16,-10),(-18,8,0),(34,8,0),(28,-6),(8,-14)]),f[0],f[1]+6,.5*max(0,-w)),'#F4F1EA')],lw=3.8)
    C=(12.,-226.-14*b);G.group([(tube([h,C],[26,32]),ja)],[(tube([add(h,(-14,6)),add(C,(-16,6))],[18,24]),mixc(ja,DUNK,.38))])
    for sg in(-1,1): e=add(C,(sg*46,-34+8*sin(u*2+sg)));w=add(e,(sg*8+10*sin(u*2+sg*2),-52));G.group([(tube([add(C,(sg*22,-12)),e,w],[13,12,9]),ja)]+[(z,sk) for z in handp(w,-pi/2+.2*sg,'offen',.9,1)],lw=4.)
    hd=add(C,(12,-66));G.group([(ell(*hd,38,42),sk)],[(ell(hd[0]-20,hd[1]+8,32,42),mixc(sk,'#6A2A3E',.36))]);ha_=i%4
    G.group([(blob([(hd[0]-40,hd[1]+6),(hd[0]-44,hd[1]-28),(hd[0]-14,hd[1]-52),(hd[0]+26,hd[1]-46),(hd[0]+40,hd[1]-16,0),(hd[0]+8,hd[1]-24),(hd[0]-16,hd[1]-8)]+([(hd[0]-30,hd[1]+48)] if ha_==1 else [])),ha)] if ha_!=2 else [(tube([add(hd,(-36,-12)),add(hd,(-34,14))],[7,6]),ha)],lw=4.)
    for sg in(0,1): G.group([(ell(hd[0]+2+sg*24,hd[1]-6,10,12),'#FFFFFF')],lw=2.6,rand=False);G.fill(ell(hd[0]+5+sg*24,hd[1]-5,3.6,3.6),TK)
    G.group([(ell(hd[0]+16,hd[1]+21,9,11+3*b),'#5A1A2E')],lw=2.8,rand=False);c.restore()
DUNK='#1A1838'
def von_oben(c,x,y,s,a,t,i=0,wer='leute',hoch=0.,k=1.):
    """seen from straight above. a: where they're going"""
    c.save();c.translate(x,y);c.rotate(math.degrees(a));c.scale(s,s);G=Pn(c,4.,None);u=t*.9+i
    if wer=='leute':
        ja,ha,sk=LEUTE[i%6];[G.group([(ell(30*sin(u+(0 if sg>0 else pi)),sg*15,17,10),'#F4F1EA')],lw=3.4) for sg in(-1,1)];[G.group([(tube([(0,sg*30),(26+8*sin(u*1.3+sg),sg*44),(54+8*sin(u*1.3),sg*36)],[11,10,8]),ja)]+[(ell(60+8*sin(u*1.3),sg*36,9,9),sk)],lw=3.6) for sg in(-1,1)];G.group([(ell(0,0,26,40),ja)],lw=3.8);G.group([(ell(6,0,27,25),ha if i%4!=2 else sk)],[(ell(-2,8,22,18),mixc(ha if i%4!=2 else sk,DUNK,.3))],lw=3.8)
    else:
        [G.group([(ell(34*sin(u+(0 if sg>0 else pi)),sg*16,20,11),JA)],lw=3.6) for sg in(-1,1)];G.group([(tube([(0,-30),(-16,-46),(-34-10*sin(u),-40)],[11,10,9]),JA)]+[(ell(-38-10*sin(u),-40,9,9),SK)],lw=3.8);G.group([(tube([(0,30),(22,44),(40,30)],[11,10,9]),JA)],lw=3.8);G.group([(ell(0,0,27,40),JA)],lw=4.);G.group([(blob([(-40,0),(-32,-30),(0,-40),(26,-26),(30,0),(26,26),(0,40),(-32,30)]),HR)],[(blob([(-60,0),(-40,50),(20,50),(0,20)]),HRD)],lw=4.);G.group([(ell(4,0,28,28),CAP),(blob([(18,-24),(48,-16),(52,0),(48,16),(18,24)]),CAP)],[(blob([(20,-30,0),(24,0),(20,30,0),(30,30,0),(32,0),(30,-30,0)]),CAPD)],lw=4.);G.group([(tube([(2,-32),(2,32)],[5,5],False),IN),(rrect(-10,-42,24,13,5),KO),(rrect(-10,29,24,13,5),KO)],lw=3.4)
        c.save();c.rotate(-math.degrees(a)*0);c.translate(62,30);G.group([(R4(-46,-46,92,92),PK_)],[(ell(0,0,33,33),PKR),(ell(0,0,26,26),PK_),(poly([(-13,-11),(13,-11),(0,15)]),'#F2A63A')],lw=4.);c.restore()
    c.restore()
