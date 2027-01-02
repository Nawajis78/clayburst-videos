import soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('kk/kokoro-v1.0.onnx','kk/voices-v1.0.bin')
T={'nar':('am_michael',"Listen closely, because this really happened. One man walked into an airport, calm and quiet, and by midnight the whole country was looking for him! Nobody knew his real name. Nobody knew where he came from... and somehow, he was already gone.",.98),
'coop':('am_onyx',"Good evening, miss. I would like a window seat, if you have one. No, I am not in a hurry. I have all the time in the world, and I think you should sit down and listen to me.",.92)}
for n,(v,t,s) in T.items():
    a,sr=k.create(t,voice=v,speed=s,lang='en-us'); sf.write(f'vo/ref_{n}.wav',a,sr); print(n,len(a)/sr)
