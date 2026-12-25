import sys,os,subprocess;_D=os.path.dirname(os.path.abspath(__file__));[sys.path.insert(0,os.path.join(_D,q)) for q in('../ink','../chase2','../toon2','.')]
import importlib;m=importlib.import_module(sys.argv[1]);from ink import *;import twos
def job(name,n,out):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-color_range','tv',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    last=None;log=[]
    for t in range(n):
        f=twos.frame(m,name,t,log)
        if f is not None: last=np.ascontiguousarray(f).tobytes()
        p.stdin.write(last)
    p.stdin.close();assert p.wait()==0;os.replace(out+'.tmp.mp4',out);return ''.join(log)
if __name__=='__main__':
    d=f'{_D}/cut_{sys.argv[1]}/';os.makedirs(d,exist_ok=True);D=dict(m.SHOTS);want=sys.argv[2:] or list(D)
    for k in want: l=job(k,D[k],d+k+'.mp4');print(k,D[k],l,flush=True)
    open(d+'list.txt','w').write(''.join(f"file '{n}.mp4'\n" for n in D))
