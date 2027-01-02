from faster_whisper import WhisperModel
import json,soundfile as sf,librosa
L=json.load(open('/home/claude/work/lines.json')); m=WhisperModel('small.en',device='cpu',compute_type='int8'); O={}
import difflib,re
# captions use the words of the script (spelling, punctuation); numbers stay as digits; the times stay from whisper
def fix(t,w):
    T=t.split(); k=lambda x:re.sub(r'[^a-z0-9]','',x.lower()); out=[]
    for op,a,b,c,d in difflib.SequenceMatcher(None,[k(x[0]) for x in w],[k(x) for x in T],autojunk=False).get_opcodes():
        if op=='equal' or (op=='replace' and b-a==d-c and not any(ch.isdigit() for q in w[a:b] for ch in q[0])): out+=[(T[c+i].replace('...',',' if c+i<len(T)-1 else '').rstrip(','  if c+i==len(T)-1 else ''),w[a+i][1],w[a+i][2]) for i in range(b-a)]
        elif op in('replace','delete'): out+=w[a:b]
    return out
for n,v in L.items():
    try: a,sr=sf.read(f'/home/claude/work/vo/{n}.wav')
    except Exception: print(n,'missing'); continue
    s,_=m.transcribe(librosa.resample(a.astype('float32'),orig_sr=sr,target_sr=16000),word_timestamps=True); w=[(x.word.strip(),round(x.start,2),round(x.end,2)) for q in s for x in q.words]; raw=' '.join(x[0] for x in w); w=fix(v[1],w); O[n]=dict(d=len(a)/sr,w=w); print(n,round(len(a)/sr,2),raw)
json.dump(O,open('/home/claude/work/align.json','w'))
