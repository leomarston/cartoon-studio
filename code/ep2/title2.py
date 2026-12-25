"""The name of the show, as always. But this time a cord comes along. python3 title2.py tt:96-158:4 -> /tmp/acts_tt.jpg"""
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[_d,os.path.join(_d,'..','ep1'),os.path.join(_d,'..','chase2'),os.path.join(_d,'..','ink')]
import title as TI
from title import *
from cord import cable
from nail import step
def tt(v):
    """v 0..160. Letters of lint, one has ears, one gets a button. A cord feels its way in, finds the ears, and tak. One letter less. The others fall into the hole"""
    if v<100: return TI.title(v)
    cam=(815,430,1.86);fr=Frame('#000000');fr.world(cam);c=fr.c;under(c,v,things=(),lit=1.,sl=-60.);fr.end();c.drawColor(C('#1A0F1A',.34))
    d=step(v,[(100,0.),(118,-60.),(120,-170.),(122,-760.),(124,-1700.)]);sq=step(v,[(100,0.),(112,1.)]);H=step(v,[(100,(-60.,470.)),(102,(250.,440.)),(104,(520.,430.)),(106,(640.,470.)),(108,None)]) if v<108 else None
    see=108<=v;R={3:step(v,[(100,0.),(122,.05)]),4:step(v,[(100,0.),(122,-.55),(124,.30),(126,-.10),(128,0.)]),6:step(v,[(100,0.),(128,-.12),(130,-.34),(132,-.28),(134,-.31)]),7:step(v,[(100,0.),(132,-.10),(134,-.27),(136,-.21),(138,-.24)]),8:step(v,[(100,0.),(136,-.10),(138,-.20),(140,-.15),(142,-.17)])}
    wob=(2.5*(-1)**(v//2)) if 112<=v<122 else 0.
    def U_letter():
        i=5;x,y=ROW[5][1:];st=step(v,[(100,1.),(112,1.08),(114,1.),(116,1.12),(118,1.3),(120,1.45),(122,1.6)]);rot=step(v,[(100,0.),(112,.06),(114,-.05),(118,-.16),(120,-.30),(122,-1.2)]);dy=step(v,[(100,0.),(112,-14.),(114,0.),(120,-60.),(122,-150.),(124,-300.)])
        eN=step(v,[(100,(-.18,.45)),(104,(-.60,.2)),(106,(-.25,.1)),(108,(.10,.0)),(112,(.34,.0)),(122,(-.9,-.3))]);eF=step(v,[(100,(.16,.45)),(104,(-.35,.2)),(106,(.05,.1)),(108,(-.08,.0)),(112,(-.34,.0)),(122,(-1.1,-.3))])
        c.save();c.translate(x+80+d,y+dy);c.rotate(math.degrees(rot));c.scale(1.12*st,1.12*(2-st) if st<1.2 else 1.12*.9);c.translate(-80,0);P=Pen(c,6.2,None,3);ear(P,0+30*sq,-232,eN[0],eN[1],1.02);ear(P,160-30*sq,-232,eF[0],eF[1],.98);c.restore();drawl(c,i,x+d,y+dy,st,(2-st) if st<1.2 else .9,rot);return x+80+d,y+dy
    for i in(0,1,2,3,7,8,6,4):
        ch,x,y=ROW[i];r=R.get(i,0.);dx=wob*(i in(4,6))+step(v,[(100,0.),(130,-86.*(i==6)),(134,-86.*(i==6)-52.*(i==7)),(138,-86.*(i==6)-52.*(i==7)-30.*(i==8))]);dy=step(v,[(100,0.),(122,-30.*(i==4)),(124,0.)]);drawl(c,i,x+dx,y+dy,1.,1.,r)
    brass(c,ROW[0][1]+70*1.12-4,470-115*1.12,54,-26.9,7.)
    if v<126:
        ux,uy=U_letter();ly=uy-300
        if v>=108:                                               # round both ears, and tight
            rx=step(v,[(108,118.),(110,104.),(112,58.)]);L0=[(ux-rx,ly+4),(ux-rx*.5,ly-20),(ux+rx*.5,ly-20),(ux+rx,ly+4),(ux+rx*.5,ly+26),(ux-rx*.5,ly+26),(ux-rx,ly+4)]
            line=[(-80,ly+(150 if v<112 else -6)),(ux*.45,ly+(110 if v<110 else 60 if v<112 else -2+wob)),(ux-rx,ly+4)];cable(c,line,17.);cable(c,L0[3:],17.)
            if v>=112: Pen(c,9.).stroke(cr(L0[:4],False),9.,False,(.1,.1),col='#4B4757')
            if v in(112,113): [dash(c,ux+cos(a)*130,ly+sin(a)*96,ux+cos(a)*220,ly+sin(a)*170,13,'#FFF1D0',.95) for a in(-2.6,-1.9,-1.2,-.5,2.6,.5)]
        elif H: cable(c,[(-80,620),(H[0]*.4,H[1]+100),(H[0]-120,H[1]+40),H],17.);P=Pen(c,8.);P.shape([(H[0]-26,H[1]-24,0),(H[0]+44,H[1]-30,0),(H[0]+44,H[1]+26,0),(H[0]-26,H[1]+22,0)],'#3B3746');[P.shape([(H[0]+44,H[1]-20+i*28,0),(H[0]+82,H[1]-20+i*28,0),(H[0]+82,H[1]-8+i*28,0),(H[0]+44,H[1]-8+i*28,0)],'#C9C3B4') for i in(0,1)]
    if 120<=v<132: [puff(c,730+g*(50+20*(v-120)),880-20-14*(v-120)*(i%2),70,(v-120)/12.,i,5.,col='#D9CBDD',sh='#B3A0BC') for i,g in enumerate((-1,1,-.4,.5))]
    vignette(c,U_,.75);f=fr.arr();k=step(v,[(100,1.),(152,.7),(154,.4),(156,.15),(158,0.)]);return cv2.convertScaleAbs(f,alpha=k) if k<1 else f
SHOTS=[('tt',160)]
if __name__=='__main__': import acts as AC;AC.show(globals(),sys.argv[1:])
