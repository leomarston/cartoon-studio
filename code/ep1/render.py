"""python3 render.py inside [shots]: one mp4 per shot into cut_inside/, list.txt for ffmpeg -f concat"""
import subprocess
import sys,os;_d=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_d,q)) for q in('..'+os.sep+'ink','..'+os.sep+'chase2','.')]
import importlib;m=importlib.import_module(sys.argv[1]);from ink import *
def job(name,n,out):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-color_range','tv',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    fn=getattr(m,name)
    import fluff2 as _f                                          # the head turns after the eyes: it has to know which frame this is
    for t in range(n): _f.CLK[:]=[name,t,0];p.stdin.write(np.ascontiguousarray(fn(t)).tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(out+'.tmp.mp4',out)
if __name__=='__main__':
    d=os.path.join(_d,f'cut_{sys.argv[1]}','');os.makedirs(d,exist_ok=True);D=dict(m.SHOTS);want=sys.argv[2:] or list(D)
    for k in want: job(k,D[k],d+k+'.mp4');print(k,D[k],flush=True)
    open(d+'list.txt','w').write(''.join(f"file '{n}.mp4'\n" for n in D))
