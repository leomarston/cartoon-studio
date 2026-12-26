import sys;sys.path.insert(0,'/home/claude/cartoon-studio/code/park')
from wer import *
import cv2
BG=np.load('/home/claude/test/halt.npy')
def szene(z,cx,cy,f,name):
    M=np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]);bg=cv2.warpAffine(BG,M,(1920,1080),flags=cv2.INTER_CUBIC)
    def g(c): c.translate(960-cx*z,540-cy*z);c.scale(z,z);f(c)
    a=bild(g,bg);cv2.imwrite(name,a[...,::-1]);return a
def f(c):
    lw=3.7;sofa(c,1250,1120,1.,lw);kroete_sitz(c,1065,940,.84,mund=.0,cu=.9,px=.95,py=-.1,al=[(-120,-112),(-176,-104),(-196,-60),(-140,-28)],ar=[(120,-112),(190,-84),(196,-140),(178,-196)],hr='offen',lw=lw,br=6);becher(c,1662,828,.8,lw)
    lama_sitz(c,1420,935,.78,k=dict(px=-.95,py=.25,mund=.35,lid=.28),lw=lw,ar=[(84,-262),(150,-214),(162,-128),(118,-66)],al=[(-60,-236),(-150,-222),(-206,-262),(-228,-330)],hl='offen')
if __name__=='__main__': szene(1.2,1330,742,f,'/tmp/bild1.png');szene(2.35,1290,560,f,'/tmp/bild2.png')
