"""film.py: "One Biscuit", in order. python3 film.py 0..n part -> /home/claude/test/f_<name>.mp4; python3 film.py list"""
from drop2 import *
import sys
def s1_(t): BO.PL[0]=CR.TPE[0]=False;return s1(t)
def late(f): 
    def g(t): BO.PL[0]=CR.TPE[0]=True;return f(t)
    return g
FILM=[('a',s_a,92,RUN['a']),('b',s_b,NB,None),('s1',s1_,150,lambda:(load(),F1.run(0,152),M1.run(0,152))),('d',s_d,46,None),('g',s_g,NG,ready_g),('s3',late(s3),96,lambda:(load(),F3.run(0,100),M3.run(0,100))),('s4',late(s4),46,load),('s5',late(s5),238,lambda:(load(),F5a.run(0,42),M5a.run(0,42),F5b.run(80,216),M5b.run(80,216)))]
def go(n):
    _,f,N_,r=next(x for x in FILM if x[0]==n);r and r();o=f'{T_}f_{n}.mp4';tmp=o[:-4]+'_.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE);l=None;nw=0
    for t in range(N_): b=np.ascontiguousarray(f(t)).tobytes();nw+=b!=l;l=b;p.stdin.write(b)
    p.stdin.close();p.wait();os.replace(tmp,o);print(n,N_,'pictures, new',nw,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='list': o=0;[print(n,o,N_) or exec('o+=N_') for n,_,N_,_2 in FILM]
    else: [go(n) for n in sys.argv[1:]]
