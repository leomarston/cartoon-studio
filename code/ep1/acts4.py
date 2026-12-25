"""After the third reader: whoever stands, stands on a foot. And nobody gets smaller, he walks away. python3 acts4.py name:from-to[:step]"""
from acts3 import *
import acts as _A,escape as ES,light as LI_,fishing as FI
from fishing import SD_,GY,sleeper,special,hook,plank,flakes,PLK,fbun,wx,_LT_ as LT4,NIGHT
from morning import dk
# ---------------------------------------------------------------- moving a finished drawing by hand
PT=('S','belly','eN','eF','aF','aN','hair')
def mv(D,dx=0.,dy=0.,k=(1.,1.),**new):
    """the same drawing somewhere else: body, face, arms; the legs are new every time, because they stand on the floor"""
    D=dict(D);m=lambda q:(q[0]*k[0]+dx,q[1]*k[1]+dy,*q[2:])
    for a in PT:
        if D.get(a): D[a]=[m(q) for q in D[a]]
    if D.get('fuzz'): D['fuzz']=[[m(q) for q in L] for L in D['fuzz']]
    for a in('ey','br'):
        if D.get(a): D[a]=[q and m(q) for q in D[a]]
    for a in('mz','spot','clip','cap'):
        if D.get(a): D[a]=m(D[a])
    D.update(new);return D
def eyes(D,look,o=1.,lid=0.): D=dict(D);D['ey']=[q and (*q[:5],q[5]*o,*look,lid,0,0) for q in D['ey']];return D
# ears of the tiptoe: laid back / straight up with fright / slapped over
UPE=dict(eN=[(-10,-160),(-34,-214),(-40,-272),(-22,-330)],eF=[(38,-166),(52,-222),(78,-274),(118,-318)])
OVR=dict(eN=[(-6,-162),(-40,-190),(-92,-178),(-128,-132)],eF=[(38,-166),(84,-196),(132,-178),(158,-132)])
SN=SD_['sneakB'];_S0={**SN,'S':[(q[0],q[1]+10) for q in SN['S']]}
def f1_plank(v):
    """v 0..58. The board that talks. He tries it with one toe. So he takes the other way: over it. And stands on one foot"""
    G=GY
    if 14<=v<28: import fishing;return fishing.f1_old(30+v)      # the jump, far away
    if v<14:
        cam=(1350,790,1.45);X=1590.;tch=4<=v<10
        if v<2: D=mv(_S0,-4,-20,lN=((-34,-92),(-22,-48),(-34,2,0.,1,1.)),lF=((44,-94),(92,-92),(112,-52,.35,1,.95)));lk=(.45,.95);mo='flat'
        elif v<4: D=mv(_S0,8,-18,lN=((-28,-90),(-2,-46),(-34,2,0.,1,1.)),lF=((56,-90),(106,-74),(134,-26,.42,1,.95)));lk=(.55,.95);mo='flat'
        elif v<6: D=mv(_S0,18,-8,lN=((-22,-82),(10,-44),(-34,2,0.,1,1.)),lF=((64,-80),(112,-58),(140,-6,.36,1,.95)));lk=(.6,.95);mo='flat'
        elif v<10: D=mv(_S0,12,-14,**UPE,lN=((-26,-86),(4,-46),(-34,2,0.,1,1.)),lF=((60,-84),(110,-60),(140,-4,.30,1,.95)));lk=(.6,.95) if v<8 else (.95,-.25);mo='grit'
        else: D=mv(_S0,-22,-30,**UPE,lN=((-50,-100),(-40,-52),(-34,2,0.,1,1.)),lF=((28,-104),(92,-122),(104,-78,-.35,1,.95)),rot=-.10);lk=(.95,-.25);mo='grit'
        D=eyes(D,lk,1.12 if mo=='grit' else 1.);D['mouth']=mo
        if v>=6: D['aN']=[(q[0],q[1]-(0 if v<10 else 20)) for q in D['aN']];D['hN']=('open',.3,-1,1.)
    else:
        z=v-28;cam=(1150,822,2.3);X=1250.;tch=False;st=lambda kx,ky:dict(lN=((-6,-66),(kx,ky),(-20,2,0.,1,1.)))
        if z<2: D=mv(_S0,10,24,(1.10,.84),**OVR,lN=((0,-44),(52,-38),(-20,2,0.,1,1.)),lF=((-56,-70),(-116,-74),(-150,-108,1.35,1,.95)));lk=(.8,.5);mo='grit';o=.05
        elif z<4: D=mv(_S0,6,4,(1.03,.96),**OVR,lN=((-4,-64),(40,-46),(-20,2,0.,1,1.)),lF=((-60,-86),(-122,-92),(-160,-130,1.3,1,.95)));lk=(.9,-.2);mo='grit';o=1.25
        elif z<6: D=mv(_S0,-2,-36,(.96,1.04),**UPE,lN=((-14,-106),(-2,-54),(-20,2,0.,1,1.)),lF=((-62,-108),(-118,-84),(-166,-60,.95,1,.95)),rot=-.15);lk=(.9,-.2);mo='grit';o=1.25
        elif z<8: D=mv(_S0,2,-34,**UPE,lN=((-12,-104),(2,-54),(-20,2,0.,1,1.)),lF=((-60,-108),(-112,-120),(-156,-150,1.35,1,.95)),rot=.17);lk=(.9,-.2);mo='grit';o=1.25
        elif z<10: D=mv(_S0,0,-34,lN=((-12,-104),(0,-54),(-20,2,0.,1,1.)),lF=((-60,-108),(-114,-104),(-164,-112,1.15,1,.95)),rot=-.06);lk=(.9,-.2);mo='flat';o=1.12
        elif z<22: D=mv(_S0,0,-34,lN=((-12,-104),(0,-54),(-20,2,0.,1,1.)),lF=((-60,-108),(-114,-106),(-164,-116,1.15,1,.95)));lk=(.9,-.2) if z<14 else (.2,.9) if z<20 else (.9,-.2);mo='flat';o=1.05 if z not in(14,15) else .05
        elif z<24: D=mv(_S0,0,-26,lN=((-12,-96),(4,-52),(-20,2,0.,1,1.)),lF=((-60,-98),(-102,-72),(-128,-30,.80,1,.95)));lk=(-.7,.9);mo='flat';o=1.
        else: D=mv(_S0,-6,-14,lN=((-18,-84),(4,-46),(-20,2,0.,1,1.)),lF=((-62,-84),(-88,-52),(-116,-6,.52,1,.95)));lk=(.9,-.2);mo='flat';o=1.
        D=eyes(D,lk,o);D['mouth']=mo;sw=step(z,[(0,0),(4,-46),(6,40),(8,-14),(10,0)])
        if z<10: A=D['aN'];D['aN']=[A[0],(A[1][0]-20,A[1][1]+sw*.6),(A[2][0]-30,A[2][1]+sw)];D['hN']=('open',.2,-1,1.)
    w=LW*min(1.,1.95/cam[2]);fr,c=nbegin(cam);plank(c,cam)
    if tch:                                                      # it gives a little, and says so
        f=lambda x,y:cam[0]+(x-cam[0])*dk(y);X0=PLK-60;c.drawPath(topath(np.array([(f(X0,770),770),(f(X0+170,770),770),(f(X0+170,1090),1090),(f(X0,1090),1090)])),fillp('#151225',.40));v>=6 and [dash(c,f(X0+q,y),y-6,f(X0+q,y)+dx,y-34,7,'#CFE3EC',.9) for q,y,dx in((-14,900,-22),(-14,985,-26),(186,900,22),(186,985,26))]
    t=30+v;ot=int(round(float(np.interp(t,[28,42,54,88],[36,56,72,112]))))
    with nlayer(c):
        sleeper(c,ot);D['order']=SN['order'];sx=-20 if v>=28 else -34
        shadow(c,X-(sx+22)*1.15,GY+4,(74 if v<52 else 118)*1.15,12,'#0C0B14',.5)
        special(c,X,GY,D,1.15,w*1.05,-1);r=D.get('rot',0.);q=D['aF'][-1];qx,qy=q[0]+58,q[1]+4
        hook(c,X-(qx*cos(r)+qy*sin(r))*1.15,GY+(-qx*sin(r)+qy*cos(r))*1.15+20,.2 if v%8<6 else .1,1.1,w)
        if 28<=v<34: [puff(c,X+q_*(70+16*(v-28)),GY-4,24,(v-28)/6.,i,4.,col='#8F8CA8',sh='#6F6C8C') for i,q_ in enumerate((-1,1))]
    flakes(c,[(80,1300,820,.7,9)],ot);return nend(fr,cam,t)
def a3_thimble(v):
    """v 0..44. The thimble. On: off, and he hasn't noticed. On: off. Then he holds it, with both hands, for good. And lets go"""
    import apart as AP;from apart import cork_,thing
    cam=(1104,784,1.95);fr,c,PL=AP.home(0,cam,sl=-140.,lc='#CC7644',fc=('#D88F50','#B46C40'));w=AP.lwz(cam)*1.04;X,F_,s=AP.SH_X,AP.FY,1.15;AP.trail(c,13,X-190,X+200,9);AP.homecookie(c)
    ck=(-34,-104);W=lambda q:(X-q[0]*s,F_+q[1]*s);A=W(ck);A=(A[0]+4,A[1]);base=dict(AP.LOOSE,sx=.92,sy=.90,stance=1.,hN=(-80,-30,'rest',.2),hF=(104,-34,'rest',-.1),eN=.8,eF=-.8,turn=1.,nod=0.,mouth='flat',look=(-.1,.8),eye=(.95,.95),pup=1.,earN=(-.80,.9,1.),earF=(.66,.9,.98),bend=0.,lean=0.)
    IN=dict(hN=(-26,-46,'fist',.3),look=(-.2,.9),mouth='flat',sy=.86)
    HIT=dict(hN=(-66,-108,'fist',.3),look=(-.75,.4),mouth='grit',eye=(.05,.05),sx=.84,bend=-.10,lean=.08)
    HAP=dict(hN=(-128,-150,'open',.1),eN=.2,look=(.1,0.),mouth='smile',eye=(1.12,1.12),sy=1.02,earN=(-.30,.1,1.08),earF=(.2,.1,1.08))
    SEE=dict(hN=(-120,-90,'open',.1),look=(-.6,.9),mouth='flat',eye=(1.1,1.1),sy=.90,earN=(-.6,.6,1.),earF=(.5,.6,1.))
    BOTH=dict(hN=(-76,-108,'fist',.3),hF=(-20,-110,'fist',2.7),eF=-.7,over='F',look=(-.7,.4),mouth='grit',sx=.86,bend=-.08,eye=(1.1,.85))
    OPEN=dict(hN=(-122,-128,'open',.1),hF=(140,-140,'open',.2),eN=.3,eF=.3,look=(-.7,.35),mouth='smile',eye=(1.15,1.15),sy=1.0,earN=(-.35,.1,1.08),earF=(.25,.1,1.08))
    SAD=dict(hN=(-88,-34,'rest',.2),look=(-.55,.85),mouth='flat',sy=.84,nod=-.30,earN=(-1.05,1.1,1.),earF=(.90,1.05,.98),eye=(.72,.7))
    b=dict(base,**step(v,[(0,IN),(4,dict(IN,hN=(-104,-120,'fist',.3),look=(-.7,.2),sy=.92)),(6,HIT),(8,HAP),(14,SEE),(18,dict(HIT,eye=(.8,.6))),(20,HIT),(22,SEE),(24,dict(BOTH,sx=.80,eye=(.05,.05))),(26,BOTH),(34,OPEN),(40,SAD)]))
    if v in(1,2,3): b['hN']=(-26,-46-7*(v//2%2),'fist',.3)
    if 28<=v<32: b.update(look=(.6,0.));b['nod']=.04              # has anybody seen that it doesn't hold?
    h=W(b['hN'])
    # the thimble itself: what a thing does that one lets go of
    def fall(u,x1,y0=A[1],x0=A[0]): k=min(1.,u/8.);y=y0+2.6*u*u;fl_=F_-24;return ((x0+(x1-x0)*k,y if y<fl_ else fl_-(14 if 7<=u<9 else 0)),1.55+2.9*k)
    if v<4: P=((h[0]+4,h[1]+2),.5) if v>=2 else None
    elif v<6: P=((h[0]+6,h[1]-2),1.1)
    elif v<8: P=(A,1.55)
    elif v<16: P=fall(v-8+1,A[0]+78)
    elif v<18: P=((h[0]+6,h[1]-2),1.1)
    elif v<22: P=(A,1.55)
    elif v<24: P=((A[0]+16,A[1]+22),2.1)
    elif v<38: P=((A[0]+(1.6 if v%4<2 else -1.6)*(v>=34),A[1]),1.55+.05*(v>=36))
    else: P=((A[0]+14,A[1]+16),2.0) if v<40 else fall(v-40+3,A[0]+140,A[1]) if v<43 else ((A[0]+140,F_-24),4.45)
    AP.him(c,X,F_,s,w,-1,0,**{k:q for k,q in b.items() if k!='pup' or q!=1.})
    cork_(c,W(ck)[0]+244,F_-20,1.55,1.05,w)
    if P: thing(c,'thimble',*P[0],P[1],1.0,w)
    if v in(6,7,20,21,24,25): [dash(c,A[0]+cos(a)*30,A[1]+sin(a)*30,A[0]+cos(a)*62,A[1]+sin(a)*62,5,'#F6E3B0') for a in(-1.3,-.5,.3,1.1)]
    if (v<8 or 16<=v<22) and P: AP.fingers(c,P[0][0]-(17 if v<6 else 24),P[0][1]+(12 if v<6 else 2),w,1.0,.35 if v<6 else .1,3)
    if 24<=v<34: AP.fingers(c,A[0]-24,A[1]+2,w,1.,.1,3);AP.fingers(c,A[0]+26,A[1]-6,w,1.,2.9,3)
    if v in(14,15,42,43): [dash(c,P[0][0]+q*30,F_-10,P[0][0]+q*52,F_-24,4,'#F6E3B0') for q in(-1,1)]
    return AP.homeend(fr,cam,0,10)
if __name__=='__main__': _A.show(globals(),sys.argv[1:])
