"""Renders every shot, then joins them: python3 render.py -> chase2.mp4 (no sound)"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ink'))
from shots3 import *
import shots3 as shots
def job(name,n,out):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    fn=getattr(shots,name)
    for t in range(n): p.stdin.write(np.ascontiguousarray(fn(t)).tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(out+'.tmp.mp4',out)
if __name__=='__main__':
    os.makedirs('cut',exist_ok=True);want=sys.argv[1:] or [n for n,_ in SHOTS];D=dict(SHOTS)
    for k in want: job(k,D[k],f'cut/{k}.mp4');print(k,D[k])
    open('cut/list.txt','w').write(''.join(f"file '{n}.mp4'\n" for n,_ in SHOTS))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','cut/list.txt','-c','copy','chase2.mp4'],check=True)
