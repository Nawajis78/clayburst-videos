from faster_whisper import WhisperModel
import json,soundfile as sf,librosa
L=json.load(open('/home/claude/work/lines.json')); m=WhisperModel('small.en',device='cpu',compute_type='int8'); O={}
for n,v in L.items():
    try: a,sr=sf.read(f'/home/claude/work/vo/{n}.wav')
    except Exception: print(n,'missing'); continue
    s,_=m.transcribe(librosa.resample(a.astype('float32'),orig_sr=sr,target_sr=16000),word_timestamps=True); w=[(x.word.strip(),round(x.start,2),round(x.end,2)) for q in s for x in q.words]; O[n]=dict(d=len(a)/sr,w=w); print(n,round(len(a)/sr,2),' '.join(x[0] for x in w))
json.dump(O,open('/home/claude/work/align.json','w'))
