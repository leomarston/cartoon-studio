"""wert(files): NISQA-TTS naturalness 1..5 and NISQA overall quality 1..5"""
import sys,os,subprocess,csv,tempfile,shutil,glob
def wert(files,tar='nisqa_tts.tar'):
    d=tempfile.mkdtemp()
    for i,f in enumerate(files): subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','48000','-af','apad=pad_dur=0.4',f'{d}/{i:03d}.wav'],check=True)
    r=subprocess.run([sys.executable,'run_predict.py','--mode','predict_dir','--pretrained_model','weights/'+tar,'--data_dir',d,'--num_workers','0','--bs','1','--output_dir',d],cwd='/home/claude/ohr/NISQA',capture_output=True,text=True)
    p=d+'/NISQA_results.csv'
    if not os.path.exists(p): print(r.stderr[-1500:]);return []
    R={q['deg']:float(q['mos_pred']) for q in csv.DictReader(open(p))};shutil.rmtree(d);return [round(R[f'{i:03d}.wav'],2) for i in range(len(files))]
if __name__=='__main__':
    for f,a,b in zip(sys.argv[1:],wert(sys.argv[1:]),wert(sys.argv[1:],'nisqa.tar')): print(os.path.basename(f),'natural',a,'clean',b)
