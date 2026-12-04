import subprocess,glob,sys,os,json
sys.path.insert(0,'/downloads/v3')
from parts import M
dur={}
for i in range(1,40):
    w=f'/downloads/{M[i]}.wav'
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',w]))
    dur[i]=d
json.dump(dur,open('dur.json','w'))
for i in range(1,40):
    o=f'seg/{i:02d}';
    if os.path.exists(o+'/done'):continue
    os.makedirs(o,exist_ok=True)
    s=glob.glob(f'/downloads/{i:02d}-*.mp4')[0]
    ds=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',s]))
    f=max(.7,min(1.6,ds/dur[i]))
    subprocess.run(['ffmpeg','-y','-v','error','-i',s,'-vf',f'crop=500:970:110:70,setpts=PTS/{f:.4f},fps=30,tpad=stop_mode=clone:stop_duration=3,trim=duration={dur[i]+0.3:.3f}','-q:v','3',f'{o}/%05d.jpg'],check=True)
    open(o+'/done','w').write(str(f))
    print(i,round(f,2),len(os.listdir(o)),flush=True)
