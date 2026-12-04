import sys, json
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8')
for k, f in [('30','/downloads/speech-20261204-104647-489e0185.wav'),('60','/downloads/speech-20261204-104704-467d2bd4.wav')]:
    segs, _ = m.transcribe(f, language='ar', word_timestamps=True)
    ws = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    json.dump(ws, open(f'asr{k}.json','w'), ensure_ascii=False)
    print(k, len(ws), ' '.join(f'{w}@{a:.1f}' for w,a,b in ws))
