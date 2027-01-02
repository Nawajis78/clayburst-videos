import torch,soundfile as sf,time,json,sys,os,numpy as np
torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
L=json.load(open('lines.json')); only=sys.argv[1:]
m=ChatterboxTTS.from_pretrained('cpu'); print('loaded',flush=True)
for n,(v,t,ex,cfg,te,seed) in L.items():
    if only and n not in only: continue
    if not only and os.path.exists(f'vo/{n}.wav'): continue
    t0=time.time(); torch.manual_seed(seed); w=m.generate(t,audio_prompt_path=f'vo/ref_{v}.wav',exaggeration=ex,cfg_weight=cfg,temperature=te)
    a=w.squeeze().numpy(); sf.write(f'vo/{n}.wav',a,m.sr); print(n,round(len(a)/m.sr,2),'s in',round(time.time()-t0),flush=True)
