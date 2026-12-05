import subprocess,glob,os,math,json,sys
# Section 0 build (v4): hook v3b + 3-prompt experiment intro. Concept cards only, no recordings.
# usage: python3 section0.py SEGA.wav SEGB.wav OUT.mp4
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
exec(src_top)
B='/tmp/b/';O=B+'s0/';os.makedirs(O,exist_ok=True)
wavA,wavB,out=sys.argv[1],sys.argv[2],sys.argv[3]
CD=1.7
# seg A: 4 cards; seg B: 6 cards. (icon, caption(l1,l2), broll, bstart)
SA=[('chat',('التجربة','3 برومبتات'),'1808',0),
    ('spark',('بسيط','جملة واحدة'),'242',0),
    ('code',('مفصّل','فقرة خصائص'),'22760',0),
    ('check',('بتاعنا','بنى الموقع ده'),'1730',0)]
SB=[('user',('الذكاء الاصطناعي','صنايعي شاطر'),'29991',0),
    ('chat',('لو قلتله: اعملي موقع','هيعمل أي موقع'),'242',2),
    ('user',('ودّيني','من غير عنوان'),'4547',0),
    ('spark',('كشري وسط','بدون شطة، زيادة دقة'),'4547',3),
    ('check',('Prompt Engineering','مش سحر، تنظيم'),'1800',0),
    ('spark',('يلا نشوف','النتيجة الأولى'),'1730',2)]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def center_layers(i,cap):
    a=O+'ca%02d.png'%i;b=O+'cb%02d.png'%i
    txt_layer(cap[0],56,WHT,640,310,maxw=1000,glow=False).save(a)
    txt_layer(cap[1],128,ORG,640,420,maxw=1000).save(b)
    return a,b
pieces=[];events=[];T=0.0
for wav,cards in ((wavA,SA),(wavB,SB)):
    wd=dur(wav);first=CD
    rest=(wd-first)/(len(cards)-1)
    for ci,(ik,cap,br,bs) in enumerate(cards):
        d=first if ci==0 else rest
        pieces.append(dict(kind='concept',br=br,bs=bs,cap=cap,d=d,t=T,icon=ik))
        events+=[(T,'cam'),(T+0.05,'whoosh')];T+=d
print('body total',round(T,2))
json.dump(dict(events=events,total=T),open(B+'ev0.json','w'))
fr=O+'vig.png'
if not os.path.exists(fr):
    import numpy as np
    yy,xx=np.mgrid[0:H,0:W];r=np.minimum(1,np.sqrt(((xx-W/2)/(W*0.62))**2+((yy-H/2)/(H*0.7))**2))
    v=Image.new('RGBA',(W,H),(10,12,24,0));v.putalpha(Image.fromarray((150*r*r+40).astype('uint8'),'L'));v.save(fr)
for i,p in enumerate(pieces):
    o=O+'p%02d.mp4'%i
    if os.path.exists(o+'.ok'):continue
    d=p['d'];a,b=center_layers(i,p['cap']);il=O+'ci%02d.png'%i
    icon_layer(p['icon'],640,215).save(il)
    fg=(f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=brightness=-0.25:saturation=0.9,fps=30[bg];[bg][1:v]overlay=0:0[v1];"
        f"[2:v]format=rgba,fade=t=in:st=0.05:d=0.15:alpha=1[ic];[3:v]format=rgba,fade=t=in:st=0.12:d=0.15:alpha=1[l1];[4:v]format=rgba,fade=t=in:st=0.25:d=0.15:alpha=1[l2];"
        f"[v1][ic]overlay=0:0[v2];[v2][l1]overlay=0:0[v3];[v3][l2]overlay=0:0,format=yuv420p[out]")
    open(O+'g%02d.txt'%i,'w').write(fg)
    cmd=['ffmpeg','-v','error','-y','-ss',str(p['bs']),'-t',f'{d:.3f}','-i',B+'st/'+p['br']+'.mp4','-loop','1','-framerate','30','-t',f'{d:.3f}','-i',fr,
         '-loop','1','-framerate','30','-t',f'{d:.3f}','-i',il,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',a,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',b,
         '-filter_complex_script',O+'g%02d.txt'%i,'-map','[out]','-an','-c:v','libx264','-crf','27','-preset','veryfast','-r','30',o]
    subprocess.run(cmd,check=True);open(o+'.ok','w').write('1');print(i,round(d,2),flush=True)
# body video concat
open(O+'list.txt','w').write(''.join(f"file '{O}p{i:02d}.mp4'\n" for i in range(len(pieces))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'list.txt','-c','copy',O+'body.mp4'],check=True)
# body audio: narration A+B concat + SFX events (whoosh sfx1061, cam sfx1490)
ev=json.load(open(B+'ev0.json'))
fc=["[0:a]aformat=sample_rates=44100:channel_layouts=mono[n0]","[1:a]aformat=sample_rates=44100:channel_layouts=mono[n1]","[n0][n1]concat=n=2:v=0:a=1,volume=0.9[nar]"]
ins=['-i',wavA,'-i',wavB];labels=['nar'];k=2
for t,kind in ev['events']:
    sfx='sfx1061.mp3' if kind=='whoosh' else 'sfx1490.mp3'
    vol='0.28' if kind=='whoosh' else '0.5'
    ins+=['-i',B+sfx]
    fc.append(f"[{k}:a]aformat=sample_rates=44100:channel_layouts=mono,volume={vol},adelay={int(t*1000)}[s{k}]");labels.append(f"s{k}");k+=1
fc.append('['+']['.join(labels)+f"]amix=inputs={len(labels)}:normalize=0:duration=first,alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[a]','-t',f"{T:.3f}",O+'body.wav'],check=True)
# final: hook (has own audio) + body
subprocess.run(['ffmpeg','-v','error','-y','-i','/downloads/video-2fb4ea6e.mp4','-i',O+'body.mp4','-i',O+'body.wav',
  '-filter_complex','[0:v]fps=30,format=yuv420p[v0];[0:a]aformat=sample_rates=44100:channel_layouts=mono[a0];[1:v]format=yuv420p[v1];[2:a]aformat=sample_rates=44100:channel_layouts=mono[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
  '-map','[v]','-map','[a]','-c:v','libx264','-crf','26','-preset','veryfast','-r','30','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
print('final',out,os.path.getsize(out)//1024,'KB')
