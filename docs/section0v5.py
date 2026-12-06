import subprocess,glob,os,math,json,sys
# Section 0 build (v5): hook v3b + beginner's promise. Per-card narration, real logos, no drawn icons.
src_top=open('/tmp/b/build.py').read().split("# font fix for Latin")[0]
exec(src_top)
B='/tmp/b/';O=B+'s0v5/';os.makedirs(O,exist_ok=True)
L=B+'logos/'
D2='/downloads/'
WAVS=[D2+'speech-20261206-073935-f1f8d503.wav',D2+'speech-20261206-073936-df7787e3.wav',D2+'speech-20261206-073936 (1)-ca4aa05d.wav',
      D2+'speech-20261206-073938-c26de47e.wav',D2+'speech-20261206-073937-c9976cdf.wav',D2+'speech-20261206-073953-620e73d5.wav',
      D2+'speech-20261206-074002-a3668abb.wav',D2+'speech-20261206-074010-dcc562c8.wav',D2+'speech-20261206-074018-a583aa50.wav',
      D2+'speech-20261206-073939-2c06e5e9.wav']
# (cap(l1,l2), broll, bstart)
CARDS=[(('اتفاق صغير','قبل ما نبدأ'),'1808',0),
       (('فيديو للمبتدئ','من الصفر'),'242',0),
       (('الوعد','مفيش كلمة من غير شرح'),'1730',0),
       (('حوالي ساعة','تخلصه فاهم'),'29991',0),
       (('الطريق','الأساسيات الأول'),'1800',0),
       (('تجربة قدامك','نفس الطلب، تلات طرق'),'34838',0),
       (('الأدوات','واحدة واحدة'),'23282',0),
       (('وفي الآخر','الغلطات وإزاي تمسكها'),'10396',0),
       (('جملة تفتكرها','إحنا مش في سباق'),'12748',0),
       (('نبدأ','أبسط سؤال في الدنيا'),'31771',0)]
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def trim(i,w):
    o=O+'w%02d.wav'%i
    if not os.path.exists(o):
        subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-af','silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-35dB:start_silence=0.08,areverse,aformat=sample_rates=44100:channel_layouts=mono',o],check=True)
    return o
fr=O+'vig.png'
if not os.path.exists(fr):
    import numpy as np
    yy,xx=np.mgrid[0:H,0:W];r=np.minimum(1,np.sqrt(((xx-W/2)/(W*0.62))**2+((yy-H/2)/(H*0.7))**2))
    v=Image.new('RGBA',(W,H),(10,12,24,0));v.putalpha(Image.fromarray((150*r*r+40).astype('uint8'),'L'));v.save(fr)
pieces=[];events=[];T=0.0;twavs=[]
for i,(cap,br,bs) in enumerate(CARDS):
    w=trim(i,WAVS[i]);twavs.append(w);wd=dur(w)
    pieces.append(dict(cap=cap,br=br,bs=bs,d=wd,t=T,card7=(i==6)))
    events+=[(T,'cam')];T+=wd  # v5d: hook's text sound = Mixkit 1133 'Camera shutter hard click' at each text appearance, vol 0.5 (matched by correlation on hook audio)
print('body total',round(T,2))
json.dump(dict(events=events,total=T,wavs=twavs),open(B+'ev0v5.json','w'))
def logo(p,h):
    im=Image.open(p).convert('RGBA');r=h/im.size[1];return im.resize((int(im.size[0]*r),h))
for i,p in enumerate(pieces):
    out=O+'p%02d.mp4'%i
    if os.path.exists(out+'.ok'):continue
    d=p['d']
    a=O+'a%02d.png'%i;b=O+'b%02d.png'%i
    if p['card7']:
        txt_layer(p['cap'][0],44,WHT,880,545,maxw=700,glow=False).save(a)
        txt_layer(p['cap'][1],88,ORG,880,635,maxw=700).save(b)
        # phone inset left with Z.ai recording, logos stacked right
        ph=520;pw=int(round(ph*830/1920/2)*2)
        il=O+'lg%02d.png'%i
        lay=Image.new('RGBA',(W,H),(0,0,0,0))
        for path,y,h in ((L+'github-mark-w.png',170,86),(L+'supabase-wordmark.png',300,64),(L+'vercel-wordmark-white.png',430,56)):
            lg=logo(path,h);lay.alpha_composite(lg,(880-lg.size[0]//2,y))
        lay.save(il)
        fg=(f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=brightness=-0.25:saturation=0.9,fps=30[bg];[bg][2:v]overlay=0:0[v1];"
            f"[1:v]scale={pw}:{ph},setsar=1[r];[v1][r]overlay={300-pw//2}:100[v2];"
            f"[3:v]format=rgba,fade=t=in:st=0.2:d=0.2:alpha=1[l1];[4:v]format=rgba,fade=t=in:st=0.2:d=0.2:alpha=1[l2];[5:v]format=rgba,fade=t=in:st=0.3:d=0.2:alpha=1[lg];"
            f"[v2][l1]overlay=0:0[v3];[v3][l2]overlay=0:0[v4];[v4][lg]overlay=0:0,format=yuv420p[out]")
        open(O+'g%02d.txt'%i,'w').write(fg)
        cmd=['ffmpeg','-v','error','-y','-ss',str(p['bs']),'-t',f'{d:.3f}','-i',B+'st/'+p['br']+'.mp4',
             '-ss','0','-t',f'{d:.3f}','-i','/downloads/video-a091212e.mp4',
             '-loop','1','-framerate','30','-t',f'{d:.3f}','-i',fr,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',a,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',b,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',il,
             '-filter_complex_script',O+'g%02d.txt'%i,'-map','[out]','-an','-c:v','libx264','-crf','27','-preset','veryfast','-r','30',out]
    else:
        txt_layer(p['cap'][0],56,WHT,640,300,maxw=1000,glow=False).save(a)
        txt_layer(p['cap'][1],120,ORG,640,420,maxw=1000).save(b)
        fg=(f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},eq=brightness=-0.25:saturation=0.9,fps=30[bg];[bg][1:v]overlay=0:0[v1];"
            f"[2:v]format=rgba,fade=t=in:st=0.12:d=0.15:alpha=1[l1];[3:v]format=rgba,fade=t=in:st=0.22:d=0.15:alpha=1[l2];"
            f"[v1][l1]overlay=0:0[v2];[v2][l2]overlay=0:0,format=yuv420p[out]")
        open(O+'g%02d.txt'%i,'w').write(fg)
        cmd=['ffmpeg','-v','error','-y','-ss',str(p['bs']),'-t',f'{d:.3f}','-i',B+'st/'+p['br']+'.mp4','-loop','1','-framerate','30','-t',f'{d:.3f}','-i',fr,
             '-loop','1','-framerate','30','-t',f'{d:.3f}','-i',a,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',b,
             '-filter_complex_script',O+'g%02d.txt'%i,'-map','[out]','-an','-c:v','libx264','-crf','27','-preset','veryfast','-r','30',out]
    subprocess.run(cmd,check=True);open(out+'.ok','w').write('1');print(i,round(d,2),flush=True)
open(O+'list.txt','w').write(''.join(f"file '{O}p{i:02d}.mp4'\n" for i in range(len(pieces))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'list.txt','-c:v','libx264','-crf','20','-preset','veryfast','-r','30','-pix_fmt','yuv420p',O+'body_fix.mp4'],check=True)  # re-encode: concat -c copy breaks timestamps and truncates the final video track
ev=json.load(open(B+'ev0v5.json'))
fc=[]
for i,w in enumerate(twavs):fc.append(f"[{i}:a]aformat=sample_rates=44100:channel_layouts=mono[n{i}]")
fc.append(''.join(f'[n{i}]' for i in range(len(twavs)))+f"concat=n={len(twavs)}:v=0:a=1,volume=0.9[nar]")
ins=[]
for w in twavs:ins+=['-i',w]
labels=['nar'];k=len(twavs)
SMAP={'cam':('sfx1133.mp3','0.5','')}
for t,kind in ev['events']:
    sfx,vol,tr=SMAP[kind]
    ins+=['-i',B+sfx]
    fc.append(f"[{k}:a]{tr}aformat=sample_rates=44100:channel_layouts=mono,volume={vol},adelay={int(t*1000)}[s{k}]");labels.append(f"s{k}");k+=1
fc.append('['+']['.join(labels)+f"]amix=inputs={len(labels)}:normalize=0:duration=first,alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[a]','-t',f"{T:.3f}",O+'body.wav'],check=True)
out=sys.argv[1] if len(sys.argv)>1 else '/downloads/section0_v5.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i','/downloads/video-2fb4ea6e.mp4','-i',O+'body_fix.mp4','-i',O+'body.wav',
  '-filter_complex','[0:v]fps=30,format=yuv420p[v0];[0:a]aformat=sample_rates=44100:channel_layouts=mono[a0];[1:v]format=yuv420p[v1];[2:a]aformat=sample_rates=44100:channel_layouts=mono[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
  '-map','[v]','-map','[a]','-c:v','libx264','-crf','26','-preset','veryfast','-r','30','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
print('final',out,os.path.getsize(out)//1024,'KB')
