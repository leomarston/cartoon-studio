"""ort5.py: the four o'clock, from inside. python3 ort5.py abteil|speise|gang|aqua|schluss -> /home/claude/test/<name>.npy (and <name>_a.npy: where one can see out)
The windows are holes in the paper. What's behind them goes past"""
from ort4 import *
def rund(x0,y0,x1,y1,r=26): return bogen([(x0+r,y0,0),(x1-r,y0,0),(x1,y0+r,0),(x1,y1-r,0),(x1-r,y1,0),(x0+r,y1,0),(x0,y1-r,0),(x0,y0+r,0)],zu=True)
def loecher(b,F,n):
    """cut them out, and draw round them"""
    al=np.ones((b.h,b.w),np.float32)
    for P in F: al=np.minimum(al,1-b.maske([P],.4))
    np.save(OUT+n+'_a.npy',(al*255).astype(np.uint8));b.feder([zu(P) for P in F],3.,'#3B2F2A',.9)
def wagen(b,W,H,wand,unten,boden,tinte,yu=640,yb=930,decke=('#D8D2C4','#C9C1B0'),st=(.92,.95,.95),platten=96,verlauf=None):
    """what all carriages have: a ceiling that's too low, a wall, a floor that hums"""
    P=[A((-20,-20),(W+20,-20),(W+20,yb),(-20,yb))];b.lasur(P,wand,st[0],fleck=.16,wolke=280,rand=0,gr=.11,verlauf=verlauf);D=[bogen([(-20,-20,0),(W+20,-20,0),(W+20,112,0),(W*.5,120),(-20,112,0)],zu=True)];b.frei(D);b.lasur(D,decke,1.,fleck=.18,wolke=220,rand=.3,gr=.1);b.feder([A((-20,112),(W*.5,120),(W+20,112)),A((-20,132),(W*.5,140),(W+20,132))],2.4,tinte,.8)
    U=[A((-20,yu),(W+20,yu-2),(W+20,yb),(-20,yb))];b.frei(U,1);b.lasur(U,unten,st[1],fleck=.2,wolke=200,rand=.25,gr=.13);b.feder([A((-20,yu),(W+20,yu-2)),A((-20,yu+20),(W+20,yu+18)),A((-20,yb-24),(W+20,yb-25))]+[A((x,yu+20),(x+1,yb-24)) for x in range(40,W,platten)],2.2,tinte,.75,luecken=.03)
    F=[A((-20,yb),(W+20,yb-1),(W+20,H+20),(-20,H+20))];b.frei(F,1);b.lasur(F,boden,st[2],fleck=.18,wolke=230,rand=.25,gr=.13);b.feder([A((-20,yb),(W+20,yb-1))],2.8,tinte,.88)
def tuer(b,x,y0,y1,w,F,tinte,fenster=1):
    tafel(b,A((x,y0),(x+w,y0-1),(x+w+1,y1),(x-1,y1)),('#CDBFA8','#BDAC92'),1.,2.7,tinte);d=A((x+22,y0+24),(x+w-22,y0+23),(x+w-21,y1),(x+21,y1));b.frei([d]);b.lasur([d],F,1.,fleck=.2,rand=.35);g=rund(x+54,y0+66,x+w-54,y0+300,20);b.frei([g]);b.lasur([g],('#C9DAD6','#B4CAC8','#DDE9E4'),.9,rand=.3,fleck=.3);b.feder([zu(d),zu(g),zu(ei(x+w-44,y0+400,10,10,2,.0))],2.6,tinte,.88)
def abteil(W=3000,H=1180,seed=91):
    """second class"""
    b=Blatt(W,H,seed);T='#4B3829';wagen(b,W,H,('#F3E3BC','#E9D3A2','#F8EDD2'),('#C98A6E','#B97559','#D59C80'),('#B9BFB2','#A9B0A2','#C9CEC0'),T);r=random.Random(2);b.feder([bogen([(x,y),(x+w*.5,y-3),(x+w,y+2)]) for x,y,w in((r.uniform(0,W),r.uniform(960,1170),r.uniform(40,120)) for _ in range(30))],1.7,'#7F8674',.6)
    F=[rund(380+i*590,232,820+i*590,560) for i in range(4)]
    for i in range(4): x=350+i*590;tafel(b,rund(x,204,x+500,588,34),('#D9B98E','#C9A678'),1.,2.7,T)
    for i in range(3): x=886+i*590;s=rund(x,300,x+58,372,22);b.frei([s]);b.lasur([s],('#F7E6AE','#F1D78C'),.9,rand=.4);b.feder([zu(s),A((x+10,300),(x+48,300))],2.3,T,.85)
    # the rack, with what people take along
    b.feder([A((300,190),(2700,188)),A((300,176),(2700,174))]+[A((x,150),(x,190)) for x in range(330,2700,118)],2.7,'#6B5A44',.88)
    for x,w,h,cl in((420,150,64,'#A9705A'),(600,96,50,'#6F8E94'),(1180,180,58,'#C9A25E'),(1380,90,74,'#8E6F7C'),(2010,140,66,'#7C9A6E'),(2180,110,48,'#C4776A')): P=[rund(x,176-h,x+w,176,10)];b.frei(P);b.lasur(P,(cl,),.95,rand=.35,fleck=.25);b.feder([zu(P[0]),bogen([(x+w*.38,176-h),(x+w*.42,164-h),(x+w*.58,164-h),(x+w*.62,176-h)]),A((x+w*.22,176-h),(x+w*.22,176)),A((x+w*.78,176-h),(x+w*.78,176))],2.4,T,.86)
    tuer(b,30,220,930,270,('#8FA695','#7F9786','#A2B6A6'),T);tuer(b,2700,220,930,270,('#8FA695','#7F9786','#A2B6A6'),T);M=b.maske([ei(1500,975,1080,18,3)],5,6);b.lasur(None,('#8F9686','#7F8676'),.7,M=M,rand=0,fleck=.25);loecher(b,F,'abteil');return b.fertig(.024)
def speise(W=2800,H=1180,seed=92):
    """there's soup"""
    b=Blatt(W,H,seed);T='#3B2F2A';wagen(b,W,H,('#C5D3BC','#B2C4A9','#D6E0CC'),('#9C6E56','#8A5D48','#AC7E66'),('#C46F66','#B45F58','#D08078'),T,yu=610);F=[rund(300+i*620,220,700+i*620,530) for i in range(4)]
    for i in range(4):
        x=270+i*620;tafel(b,rund(x,192,x+460,560,34),('#B58A66','#A2764F'),1.,2.7,T)
        for x0,sg in((x-26,1),(x+486,-1)): V=bogen([(x0,186,0),(x0+sg*120,184,0),(x0+sg*86,330),(x0+sg*36,420,0),(x0+sg*66,500),(x0+sg*70,572,0),(x0,574,0)],zu=True);b.frei([V]);b.lasur([V],('#D9A05A','#C98F48'),.98,rand=.35,fleck=.25);b.feder([zu(V)]+[bogen([(x0+sg*k,188),(x0+sg*k*.75,330),(x0+sg*(k*.3+4),420),(x0+sg*k*.6,570)]) for k in(30,60,90)],2.2,'#6B4A24',.8)
    for x in range(20,W,64): q=ei(x,1050+30*sin(x*.05),18,10,x,.05);b.lasur([q],('#E9C08A',),.7,rand=.2)
    tuer(b,-10,200,930,240,('#7F6A5C','#6E5A4E'),T);tuer(b,2560,200,930,240,('#7F6A5C','#6E5A4E'),T);loecher(b,F,'speise');return b.fertig(.024)
TX=[330+i*440 for i in range(5)]
def gang(W=2600,H=1180,seed=93):
    """the sleeping car. five doors, all the same"""
    b=Blatt(W,H,seed);T='#33283A';wagen(b,W,H,('#D9C0C4','#CBADB3','#E4D0D2'),('#8E7488','#7E6479','#A0869A'),('#7F8FB0','#6F7FA2','#90A0BE'),T,yu=640,yb=950)
    for x in range(40,W,54): b.feder([A((x,142),(x,638))],1.6,'#B593A0',.6)
    for x in TX: tafel(b,A((x-26,232),(x+266,231),(x+267,950),(x-27,950)),('#B58A72','#A2775E'),1.,2.8,T);d=A((x,258),(x+240,257),(x+241,950),(x-1,950));b.frei([d]);b.lasur([d],('#5E5068','#50435A'),1.1,rand=.3);b.feder([zu(d)],2.6,T,.9)
    for i in range(6): x=TX[0]-100+i*440;s=[rund(x-22,330,x+22,396,16)];b.frei(s);b.lasur(s,('#F7E6AE','#F1D78C'),.9,rand=.4);b.feder([zu(s[0]),A((x-14,396),(x+14,396)),A((x,396),(x,420))],2.4,T,.86)
    K=[A((-20,1010),(W+20,1008),(W+20,1120),(-20,1122))];b.lasur(K,('#C98A7C','#B97668'),.75,rand=.3);b.feder([A((-20,1010),(W+20,1008)),A((-20,1024),(W+20,1022)),A((-20,1108),(W+20,1106)),A((-20,1122),(W+20,1120))],2.2,T,.7);return b.fertig(.024)
def aqua(W=2600,H=1180,seed=94):
    """nobody knows who booked this one"""
    b=Blatt(W,H,seed);T='#23424A';wagen(b,W,H,('#A8D3D0','#90C2C4','#BEE0DA'),('#6FA8A6','#5E9698','#82B8B2'),('#D9CFA8','#C9BC92','#E6DEC0'),T,yu=640,yb=950,decke=('#8FC0C2','#7FB0B6'),verlauf=(0,0,0,950,.8,1.25));F=[rund(320+i*560,232,720+i*560,540) for i in range(4)]
    for i in range(4): x=290+i*560;tafel(b,rund(x,204,x+460,568,34),('#C9B98E','#B8A678'),1.,2.7,T)
    b.feder([bogen([(-20,96),(200,84),(420,98),(700,86),(1000,100),(1300,86),(1650,98),(2000,84),(2300,98),(W+20,88)])],3.,'#FFFFFF',.8)
    R=random.Random(5)
    for x in(60,150,860,960,1500,1590,2080,2480,2560):
        for k in range(3): h=R.uniform(240,520);xx=x+k*26;P=[band([(xx,1010),(xx+22*sin(k+x),1010-h*.35),(xx-20*sin(k+x),1010-h*.7),(xx+14*sin(k),1010-h)],[11,13,10,3])];b.frei(P,.5,(),.95);b.lasur(P,(('#5E9C6E','#4F8C62') if k%2 else ('#7FB27A','#6EA26A')),1.,rand=.3);b.feder([zu(P[0]),bogen([(xx,1000),(xx+22*sin(k+x),1010-h*.35),(xx-20*sin(k+x),1010-h*.7)])],2.,'#23424A',.8)
    S=[ei(x,y,w,w*.62,int(x),.12) for x,y,w in((420,1040,60),(1180,1080,80),(1300,1100,40),(1880,1050,66),(2240,1100,54))];b.frei(S);b.lasur(S,('#B7B0B8','#A39CA6'),1.,rand=.4,fleck=.3);b.feder([zu(s) for s in S],2.4,T,.86);[b.feder([zu(ei(R.uniform(0,W),R.uniform(150,900),r_,r_,2,.0))],2.,'#FFFFFF',.75) for r_ in[R.uniform(5,13) for _ in range(46)]]
    loecher(b,F,'aqua');return b.fertig(.024)
def schluss(W=2500,H=1180,seed=95):
    """where the bags go. there's nothing after this"""
    b=Blatt(W,H,seed);T='#3B2F2A';P=[A((-20,-20),(W+20,-20),(W+20,960),(-20,960))];b.lasur(P,('#C9AE90','#B99A7C','#D6BEA2'),1.,fleck=.18,wolke=260,rand=0,gr=.13,verlauf=(0,0,0,960,1.2,.88));b.feder([A((x,-20),(x+2,960)) for x in range(30,W,92)]+[A((-20,150),(W+20,146)),A((-20,172),(W+20,168)),A((-20,700),(W+20,697)),A((-20,722),(W+20,719))],2.4,T,.75,luecken=.03);F_=[A((-20,956),(W+20,954),(W+20,H+20),(-20,H+20))];b.frei(F_,1);b.lasur(F_,('#A98F78','#987D66','#B9A088'),1.05,fleck=.2,wolke=230,rand=.25,gr=.14);b.feder([A((-20,956),(W+20,954))]+[A((-20,956+k),(W+20,954+k)) for k in(50,112,190)],2.6,T,.8)
    F=[rund(1500,250,1760,470,18)];tafel(b,rund(1472,222,1788,498,24),('#8E7A66','#7E6A56'),1.,2.8,T)
    def kiste(x,y,w,h,F1,k=0): Q=A((x,y-h),(x+w,y-h-2),(x+w+2,y),(x-1,y));b.frei([Q]);b.lasur([Q],F1,1.,rand=.35,fleck=.25);b.feder([zu(Q)]+([A((x+8,y-h+8),(x+w-8,y-8)),A((x+14,y-h),(x+14,y)),A((x+w-14,y-h),(x+w-14,y))] if k==0 else [A((x+w*.2,y-h),(x+w*.2,y)),A((x+w*.8,y-h),(x+w*.8,y)),bogen([(x+w*.4,y-h),(x+w*.44,y-h-16),(x+w*.56,y-h-16),(x+w*.6,y-h)])]),2.5,T,.86)
    for a in((980,985,210,170,('#D2B086','#C29E72'),0),(1010,815,150,130,('#B5705A','#A45F4A'),1),(1230,990,150,110,('#7F9AA0','#6F8A92'),1),(1880,985,240,200,('#D2B086','#C29E72'),0),(2140,990,220,150,('#C9A25E','#B8904C'),1),(1910,785,170,120,('#8E6F7C','#7E606C'),1),(2160,840,160,110,('#8AA074','#7A9064'),1),(2100,730,120,90,('#C4776A',),1)): kiste(*a)
    tafel(b,A((230,206),(700,204),(702,956),(228,956)),('#7E6A56','#6E5A48'),1.05,2.9,T);d=A((262,238),(668,236),(670,956),(260,956));b.frei([d]);b.lasur([d],('#4E4450','#423846'),1.1,rand=.3);b.feder([zu(d)],2.8,T,.9);loecher(b,F,'schluss');return b.fertig(.024)
if __name__=='__main__':
    for n in sys.argv[1:]: t=time.time();im=globals()[n]();np.save(OUT+n+'.npy',im);cv2.imwrite(f'/tmp/{n}.jpg',cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)[...,::-1]);print(n,im.shape,round(time.time()-t,1),flush=True)
