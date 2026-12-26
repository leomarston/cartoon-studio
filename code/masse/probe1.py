"""probe1.py: one shot, to see if it holds up next to theirs. python3 probe1.py 640 0 12 ... -> /tmp/fa.jpg; 'all' -> /home/claude/test/probe1.mp4
Somebody big is walking away. It'd have been better to let it"""
from koerper import *
import sys,subprocess,random,skia
OUT='/home/claude/test/'
def ein(a,b,u):
    if isinstance(a,(int,float)): return a+(b-a)*u
    return tuple(ein(p,q,u) for p,q in zip(a,b))
RUHE=dict(wo=(0,1.16,0),dreh=(0,0,0),taille=(8,0,0),brust=(14,0,0),kopf=(8,0,0),kv=(0,0,0),maul=4,braue=18,auf=1.,ohr=0.,schulter_l=0.,schulter_r=0.,arm_l=((1.05,.95,.30),(.5,0,-1.),(0,0,0),.5),arm_r=((-1.05,.95,.30),(-.5,0,-1.),(0,0,0),.5),bein_l=((.36,.18,0),(0,14)),bein_r=((-.36,.18,0),(0,-14)))
def Q(**k): return {**RUHE,**k}
def hin(D,seite,ziel,pol=(0,-1,0),hd=(0,0,0),f=1.):
    """the hand to a spot in the world"""
    y=rad(D['dreh'][1]);x,z=ziel[0]-D['wo'][0],ziel[2]-D['wo'][2];return {**D,'arm_'+seite:((x*math.cos(y)-z*math.sin(y),ziel[1],x*math.sin(y)+z*math.cos(y)),tuple(map(float,pol)),hd,f)}
soft=lambda u:u*u*(3-2*u);rein=lambda u:u**2.2;raus=lambda u:1-(1-u)**2.4
L0,R0,R1,L1=(-.26,.18,-1.21),(.58,.18,-.62),(.14,.18,-2.16),(-.44,.18,-1.86)
R2,L2=(-.52,.18,-.86),(.50,.18,-1.15)
AL=lambda x=1.05,y=.95,z=.3,f=.6,p=(.5,0,-1.):((x,y,z),p,(0,0,0),f)
AR=lambda x=1.05,y=.95,z=.3,f=.6,p=(-.5,0,-1.):((-x,y,z),p,(0,0,0),f)
KEYS=[
 (0,Q(wo=(.16,1.06,-.92),dreh=(2,196,4),taille=(12,0,0),brust=(20,10,3),kopf=(20,0,0),arm_l=AL(1.05,1.0,-.35),arm_r=AR(.95,1.05,.75),bein_l=(L0,(0,196)),bein_r=(R0,(34,196))),soft),
 (4,Q(wo=(.05,1.17,-1.30),dreh=(0,199,0),taille=(12,0,0),brust=(18,0,0),kopf=(16,0,0),arm_l=AL(1.12,.92,.15),arm_r=AR(1.12,.92,.2),bein_l=(L0,(4,196)),bein_r=((.38,.44,-1.35),(30,196))),soft),
 (8,Q(wo=(-.06,1.04,-1.70),dreh=(2,202,-4),taille=(14,0,0),brust=(22,-10,-3),kopf=(22,0,0),arm_l=AL(.95,1.05,.75),arm_r=AR(1.05,1.0,-.35),bein_l=(L0,(36,196)),bein_r=(R1,(0,196))),rein),
 (12,Q(wo=(-.14,1.10,-1.92),dreh=(0,203,-1),taille=(6,0,0),brust=(8,-4,0),kopf=(-4,0,0),ohr=2.,arm_l=AL(1.1,.92,.2,.5),arm_r=AR(1.12,.92,.0,.5),bein_l=(L1,(0,205)),bein_r=(R1,(0,196))),raus),
 (17,Q(wo=(-.14,1.07,-1.92),dreh=(0,196,-1),taille=(8,-14,0),brust=(2,-34,3),kopf=(2,-112,-4),kv=(-.20,.46,-.40),ohr=-1.,braue=26,auf=.7,schulter_r=.5,arm_l=AL(1.05,.95,.3,.7),arm_r=AR(1.2,1.05,-.2,.8),bein_l=(L1,(0,205)),bein_r=(R1,(0,196))),raus),
 (24,Q(wo=(-.14,1.05,-1.92),dreh=(0,194,-1),taille=(9,-14,0),brust=(4,-36,3),kopf=(7,-118,-9),kv=(-.22,.42,-.38),ohr=-1.,braue=30,auf=.6,maul=12,schulter_r=.7,arm_l=AL(1.05,1.0,.35,.9),arm_r=AR(1.22,1.1,-.25,1.),bein_l=(L1,(0,205)),bein_r=(R1,(0,196))),soft),
 (28,Q(wo=(-.10,.90,-1.94),dreh=(6,216,-5),taille=(20,18,0),brust=(26,24,-4),kopf=(16,-30,0),ohr=-2.,braue=30,maul=6,schulter_l=.5,arm_l=AL(.9,1.3,.8,1.),arm_r=AR(.1,1.15,1.05,.5,(-.6,1,.2)),bein_l=(L1,(0,205)),bein_r=(R1,(0,196))),soft),
 (31,Q(wo=(-.16,1.10,-1.45),dreh=(4,130,8),taille=(10,-16,0),brust=(12,-26,6),kopf=(4,-46,0),ohr=-2.,braue=32,maul=18,schulter_r=1.,arm_l=AL(1.0,1.3,.6,1.),arm_r=AR(1.85,1.9,.35,0.,(0,-1,-.4)),bein_l=(L1,(20,150)),bein_r=((-.30,.40,-1.45),(10,110))),rein),
 (33,Q(wo=(-.10,1.05,-1.15),dreh=(6,66,8),taille=(12,-12,0),brust=(16,-20,6),kopf=(4,-36,0),ohr=-2.,braue=34,maul=28,schulter_r=1.,arm_l=AL(1.1,1.3,.2,1.),arm_r=AR(1.75,1.6,.95,0.,(-.2,-1,-.2)),bein_l=((-.1,.26,-1.6),(24,80)),bein_r=(R2,(0,30))),lambda u:u),
 (35,Q(wo=(-.02,.98,-1.02),dreh=(8,14,2),taille=(16,0,0),brust=(20,0,2),kopf=(4,-8,0),ohr=-2.,braue=34,maul=32,schulter_r=.7,arm_l=AL(1.35,1.25,-.1,.6),arm_r=AR(.55,1.25,1.60,.05,(-1,-.4,.2)),bein_l=((.3,.22,-1.35),(16,30)),bein_r=(R2,(0,-8))),lambda u:u),
 (38,Q(wo=(.02,.88,-.98),dreh=(10,-16,-5),taille=(18,8,0),brust=(24,12,-3),kopf=(8,10,4),ohr=-2.,braue=34,maul=20,schulter_l=.4,arm_l=AL(1.5,1.1,-.1,.4),arm_r=AR(-.75,.85,1.05,.3,(-1,.5,.4)),bein_l=(L2,(0,12)),bein_r=(R2,(0,-14))),raus),
 (42,Q(wo=(0,1.02,-1.05),dreh=(0,-6,0),taille=(0,0,0),brust=(-4,0,0),kopf=(-26,0,0),ohr=-2.,braue=36,maul=8,auf=.5,schulter_l=1.2,schulter_r=1.2,arm_l=AL(1.25,1.45,.55,1.),arm_r=AR(1.25,1.45,.55,1.),bein_l=(L2,(0,12)),bein_r=(R2,(0,-14))),soft),
 (46,Q(wo=(0,.96,-.90),dreh=(12,-4,-3),taille=(18,0,0),brust=(24,0,-2),kopf=(10,0,-6),ohr=-3.,braue=40,maul=44,auf=.68,schulter_l=.3,schulter_r=.3,arm_l=AL(1.75,1.35,.25,.05,(.2,.6,-1)),arm_r=AR(1.75,1.35,.25,.05,(-.2,.6,-1)),bein_l=(L2,(0,12)),bein_r=(R2,(0,-14))),rein),
 (56,Q(wo=(0,.94,-.82),dreh=(13,4,3),taille=(20,0,0),brust=(26,0,2),kopf=(8,0,6),ohr=-3.,braue=40,maul=48,auf=.62,schulter_l=.4,schulter_r=.4,arm_l=AL(1.80,1.45,.20,.0,(.2,.6,-1)),arm_r=AR(1.80,1.45,.20,.0,(-.2,.6,-1)),bein_l=(L2,(0,12)),bein_r=(R2,(0,-14))),soft),
 (60,Q(wo=(.10,.98,-1.05),dreh=(4,-38,-4),taille=(8,-14,0),brust=(12,-26,0),kopf=(10,58,4),ohr=-2.,braue=38,maul=14,auf=.7,schulter_r=1.,schulter_l=.2,arm_l=AL(.9,1.6,1.0,.6,(1,-.4,-.2)),arm_r=AR(1.25,2.0,-.45,1.,(-1,.1,-.6)),bein_l=(L2,(0,2)),bein_r=(R2,(0,-24))),soft)]
_a=Q(wo=(.06,.98,-.72),dreh=(10,18,4),taille=(14,12,0),brust=(20,20,0),kopf=(8,-40,0),ohr=-3.,braue=40,maul=36,auf=.8,schulter_r=.6,schulter_l=.6,arm_l=AL(1.1,1.2,-.2,1.),bein_l=(L2,(0,12)),bein_r=(R2,(20,-4)))
_b={**_a,'wo':(.06,.98,-.38),'dreh':(12,28,4),'kopf':(8,-54,0)}
KEYS+=[(63,hin(_a,'r',(-.20,1.40,.74),(-1,-.5,0),(0,0,0)),rein),(65,hin(_b,'r',(-.02,1.30,1.36),(-1,-.5,0),(0,0,0)),lambda u:u)]
#        drawing, eye, target, lens, roll
KAM=[(0,(.9,1.0,2.4),(0,1.45,-1.2),1.75,3),(24,(.7,1.0,1.9),(-.1,1.55,-1.8),1.95,4),(28,(.6,.95,1.9),(-.05,1.4,-1.8),1.9,2),(33,(.25,1.05,1.85),(-.1,1.45,-1.0),1.5,-6),(38,(.15,1.05,2.2),(0,1.25,-.8),1.55,-3),(42,(.1,1.0,2.2),(0,1.65,-.8),1.55,0),(46,(.05,1.08,2.0),(0,1.36,-.4),1.55,4),(56,(.05,1.18,1.80),(0,1.20,-.3),1.50,7),(60,(.0,1.15,2.1),(0,1.5,-.6),1.6,0),(65,(-.1,1.30,1.9),(-.05,1.42,-.3),1.5,-5)]
def pose(d):
    for (a,A,_),(b,B_,e) in zip(KEYS,KEYS[1:]):
        if a<=d<=b: u=e((d-a)/(b-a));return {k:ein(A[k],B_[k],u) for k in A}
    return KEYS[-1][1]
def kam(d):
    for A,B_ in zip(KAM,KAM[1:]):
        if A[0]<=d<=B_[0]: u=soft((d-A[0])/(B_[0]-A[0]));return [ein(p,q,u) for p,q in zip(A[1:],B_[1:])]
    return list(KAM[-1][1:])
# ------------------------------------------------------------------ what's behind: hardly anything
def col(h,a=1.): return skia.Color(*hx(h),int(255*max(0,min(1,a))))
def glatt(Pk):
    p=skia.Path();n=len(Pk);m=[((Pk[i][0]+Pk[(i+1)%n][0])/2,(Pk[i][1]+Pk[(i+1)%n][1])/2) for i in range(n)];p.moveTo(*m[-1])
    for i in range(n):
        if len(Pk[i])>2: p.lineTo(*Pk[i][:2]);p.lineTo(*m[i])
        else: p.quadTo(*Pk[i][:2],*m[i])
    p.close();return p
def haken(c,x,y,s,a,cl,al=1.):
    """a curl of smoke: fat at one end, a point at the other"""
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.drawPath(glatt([(0,0,0),(40,-60),(110,-96),(190,-84),(240,-30,0),(180,-48),(120,-44),(76,0),(60,60,0),(30,40)]),skia.Paint(AntiAlias=True,Color=col(cl,al)));c.restore()
def ort(d,dx,rol):
    a=np.zeros((1080,1920,4),np.uint8);a[...,3]=255;s=skia.Surface(a);c=s.getCanvas();c.clear(col('#05060E'));R_=random.Random(4);c.save();c.translate(960+dx,540);c.rotate(-rol*1.);c.scale(1.12,1.12);c.translate(-960,-540)
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,2300,700),skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[skia.Point(0,-100),skia.Point(0,760)],colors=[col('#060818'),col('#16224E')])))
    for i in range(16): x=R_.uniform(-200,2100);w=R_.uniform(10,46);c.drawPath(glatt([(x,60,0),(x+w,120),(x+w*.7,520),(x+w*.2,700,0),(x-w*.3,480),(x-w*.2,160)]),skia.Paint(AntiAlias=True,Color=col('#22346E',.55)))
    # black shapes of a yard: stacks, a gantry
    for x0,y0,x1 in((-300,430,240),(240,560,520),(1440,380,1800),(1800,520,2300),(1300,610,1440)): c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,900),skia.Paint(Color=col('#04050B')));[c.drawRect(skia.Rect.MakeLTRB(x0+10,y0+k*92+6,x1-8,y0+k*92+10),skia.Paint(Color=col('#141B38'))) for k in range(5)]
    k=skia.Paint(AntiAlias=True,Color=col('#04050B'),Style=skia.Paint.kStroke_Style,StrokeWidth=20);p=skia.Path();p.moveTo(600,760);p.lineTo(640,120);p.lineTo(1290,96);p.lineTo(1330,760);p.moveTo(640,120);p.lineTo(560,40);c.drawPath(p,k);k.setStrokeWidth(8);[c.drawLine(640+i*82,120-3*i,680+i*82,60,k) or c.drawLine(680+i*82,60,722+i*82,117-3*i,k) for i in range(8)]
    c.drawRect(skia.Rect.MakeLTRB(-300,740,2300,1500),skia.Paint(Color=col('#07091A')))
    for i in range(26): x=R_.uniform(-200,2100);y=770+R_.uniform(0,1)**1.6*420;w=R_.uniform(40,170)*(.4+(y-740)/300.);c.drawPath(glatt([(x-w,y),(x,y-5),(x+w,y,0),(x,y+7)]),skia.Paint(AntiAlias=True,Color=col('#1C2A5C',.8)))
    # steam: one mass, and it curls only where it ends
    for i,(x,y,k,sg) in enumerate(((-40,980,1.15,1),(1960,900,1.35,-1))):
        for j,(u,v,q) in enumerate(((0,0,300),(150,60,230),(-60,-210,230),(60,-380,170),(-20,-520,120),(300,130,170))): c.drawCircle(x+sg*u*k+10*math.sin(d*.2+j),y+v*k+8*math.cos(d*.17+j),q*k,skia.Paint(AntiAlias=True,Color=col('#15171F')))
        for j,(u,v,q,w,st) in enumerate(((255,-180,1.35,12,1.5),(170,-400,.95,-30,1.2),(60,-640,.8,-74,1.7),(420,-20,1.0,34,1.35))): c.save();c.translate(x+sg*u*k+10*math.sin(d*.2+j),y+v*k+8*math.cos(d*.17+j));c.scale(sg*st,1);haken(c,-90*q,20,q*1.25,w+6*math.sin(d*.25+j*1.3),'#15171F');haken(c,-70*q,30,q*.9,w+6*math.sin(d*.25+j*1.3),'#1B1E29');c.restore()
    c.restore();return a[...,:3].copy()
def schutt(im,d):
    """what flies past the lens when the arm comes through"""
    a=np.zeros((1080,1920,4),np.uint8);s=skia.Surface(a);c=s.getCanvas();R_=random.Random(8);v=d-32
    if 0<=v<9:
        for i in range(16): x=1500-R_.uniform(90,240)*v-R_.uniform(0,500);y=R_.uniform(200,1000)+R_.uniform(-30,24)*v+5*v*v;q=R_.uniform(10,44);w=R_.uniform(0,6)+v*.6;p=glatt([(x+q*math.cos(w+k*1.05)*(1.8 if k%3==0 else 1),y+q*math.sin(w+k*1.05),0) for k in range(6)]);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col('#0A0C16')));c.save();c.clipPath(p);c.translate(-q*.3,-q*.35);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col('#3A4160')));c.restore()
    al=a[...,3:]/255.;return (im*(1-al)+a[...,:3]).astype(np.uint8) if a[...,3].any() else im
N_=68
def zeichnung(d):
    if d>=66: return np.zeros((1080,1920,3),np.uint8)
    e,z,f,rol=kam(d);w=0.
    for h,g,k in((4,.030,.5),(12,.020,.5),(36,.07,.35),(47,.035,.10)):
        if d>=h: w+=g*math.exp(-(d-h)*k)
    e=(e[0]+w*math.sin(d*2.6),e[1]+w*math.cos(d*2.1),e[2]);im=zeichne(keiler(pose(d)),kamera(e,z,f,rol),ort(d,-240*math.sin(rad(rol))-(z[0]-e[0])*60,rol),li=(-.62,.66,-.36),grenze=.26);im=schutt(im,d);return cv2.GaussianBlur(im,(0,0),{64:3.,65:9.}[d]) if d in(64,65) else im
if __name__=='__main__':
    if sys.argv[1]=='all': ps=[subprocess.Popen([sys.executable,__file__,'teil','0',str(N_)])];[p.wait() for p in ps]
    elif sys.argv[1]=='teil':
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',OUT+'probe1.mp4'],stdin=subprocess.PIPE)
        for d in range(int(sys.argv[2]),int(sys.argv[3])): b=np.ascontiguousarray(zeichnung(d)).tobytes();p.stdin.write(b);p.stdin.write(b)
        p.stdin.close();p.wait()
    else:
        w=int(sys.argv[1]);L=[cv2.resize(zeichnung(int(d)),(w,w*9//16),interpolation=cv2.INTER_AREA) for d in sys.argv[2:]];[cv2.putText(a,d,(8,22),0,.6,(255,70,70),2,16) for a,d in zip(L,sys.argv[2:])];q=1920//w
        while len(L)%q: L.append(L[0]*0)
        cv2.imwrite('/tmp/fa.jpg',np.vstack([np.hstack(L[i:i+q]) for i in range(0,len(L),q)])[...,::-1],[1,90])
