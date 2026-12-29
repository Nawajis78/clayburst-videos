import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000; r=np.random.default_rng(1)
dry=wet=None; N=0
def start(total):
    """call first, with the film length in seconds"""
    global dry,wet,N; N=int((total+2.5)*SR); dry=np.zeros((N,2)); wet=np.zeros((N,2))
def bp(x,lo,hi,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'high',fs=SR,output='sos')
    else: s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
def nz(d): return r.standard_normal(int(d*SR))
def tt(d): return np.arange(int(d*SR))/SR
def add(x,at,g=1,pan=0,rv=.25):
    i=int(at*SR); x=x[:max(0,N-i)]; L=np.cos((pan+1)*np.pi/4)*1.2; Rr=np.sin((pan+1)*np.pi/4)*1.2
    y=np.stack([x*L,x*Rr],1)*g; dry[i:i+len(x)]+=y; wet[i:i+len(x)]+=y*rv
def env(n,a,b):
    e=np.ones(n); k=int(a*SR); j=int(b*SR); e[:k]=np.linspace(0,1,k)**1.5; e[-j:]*=np.linspace(1,0,j)**1.5; return e
def modal(fs,ds,gs,d=1.2,hit=.004):
    q=tt(d); x=sum(g*np.sin(2*np.pi*f*q+r.uniform(0,6))*np.exp(-q/dd) for f,dd,g in zip(fs,ds,gs)); c=bp(nz(d),900,7000)*np.exp(-q/hit)*.5
    a=int(.0007*SR); x[:a]*=np.linspace(0,1,a); return x+c
def ceramic(p=1): return modal([1180*p,2730*p,4390*p,6100*p],[.09,.06,.035,.02],[.6,.4,.22,.1],.6)+.5*thud(170,.05)
def thud(f=95,d=.09): q=tt(.6); return np.sin(2*np.pi*f*q*(1+.4*np.exp(-q*40)))*np.exp(-q/d)+.0
def wood(d=.05,f=210): return modal([f,f*2.3,f*3.9],[d,d*.6,d*.3],[.8,.35,.15],.5,.003)
def tick(k): q=tt(.12); f=(2350,1900)[k%2]; return (np.sin(2*np.pi*f*q)*np.exp(-q/.006)+.5*np.sin(2*np.pi*f*.47*q)*np.exp(-q/.014)+.35*bp(nz(.12),3000,9000)*np.exp(-q/.002))
def pour(d):
    q=tt(d); n=len(q); x=bp(nz(d),700,5200)*.10*(1+.5*bp(nz(d),None,14)*6)
    for _ in range(int(d*85)):       # bubbles: rising-pitch blips, pitch climbs as cup fills
        a=r.uniform(0,d-.09); u=a/d; f=r.uniform(420,900)*(1+1.1*u); L=int(.07*SR); w=np.arange(L)/SR
        b=np.sin(2*np.pi*(f*w+f*3.5*w*w))*np.exp(-w/r.uniform(.008,.02))*r.uniform(.05,.2); i=int(a*SR); x[i:i+L]+=b[:n-i]
    return x*env(n,.12,.12)
def cloth(d,g=1): n=nz(d); m=np.abs(bp(nz(d),None,9))*12; return bp(n,500,3200,1)*np.clip(m,0,1.5)*np.sin(np.pi*np.linspace(0,1,len(n)))*g
def scrape(d): n=nz(d); m=.6+.4*np.abs(bp(nz(d),None,25))*8; return bp(n,350,2600)*m*env(len(n),.12,.15)+.3*bp(nz(d),2500,5200)*env(int(d*SR),.12,.15)
def bird(k):
    x=np.zeros(int(.9*SR)); p=0
    for j in range(r.integers(2,5)):
        L=int(r.uniform(.05,.11)*SR); w=np.arange(L)/L; f0=r.uniform(2900,4200); f=f0+r.uniform(-700,900)*np.sin(np.pi*w*r.uniform(.6,1.4))
        x[p:p+L]+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*w)**1.5; p+=L+int(r.uniform(.02,.07)*SR)
        if p>len(x)-6000: break
    return x
def breath(d,inn=True): n=nz(d); e=np.sin(np.pi*np.linspace(0,1,len(n))**(.7 if inn else .45))**2; return (bp(n,900,3200)*.6+bp(n,300,900)*.4)*e
def drop(): f=r.uniform(900,2600); q=tt(.06); return np.sin(2*np.pi*(f*q+f*2*q*q))*np.exp(-q/.007)
def bed(d,lo,hi,g,a=.8,b=.8): x=np.stack([bp(nz(d),lo,hi,1),bp(nz(d),lo,hi,1)],1); return x*env(len(x),a,b)[:,None]*g
def addst(x,at,rv=.0): i=int(at*SR); x=x[:N-i]; dry[i:i+len(x)]+=x; wet[i:i+len(x)]+=x*rv
def thunder(d=4.5):
    n=nz(d); q=tt(d); e=np.exp(-q/1.3)*(1-np.exp(-q/.06)); m=.5+np.clip(bp(nz(d),None,5)*18,-.4,1.2); return bp(n,28,150)*e*m*6+bp(nz(d),150,700)*np.exp(-q/.35)*(1-np.exp(-q/.02))*.5
def sip(): d=.55; n=bp(nz(d),1500,5200)*(.6+.4*np.sin(2*np.pi*31*tt(d)+3*np.sin(9*tt(d)))); return n*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**1.3
def finish(total,out='sfx.wav'):
    L=int(.9*SR); ir=np.stack([bp(nz(.9),250,5000)*np.exp(-tt(.9)/.16) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
    for c in(0,1): dry[:,c]+=.55*fftconvolve(wet[:,c],ir[:,c])[:N]
    x=dry[:int((total)*SR)]; x=np.tanh(x*1.0/np.percentile(np.abs(x),99.95)*.75); n=int(1.6*SR); x[-n:]*=np.linspace(1,0,n)[:,None]**1.3
    wavfile.write(out,SR,(x*.92*32767).astype('int16')); print('sound',total,'s')
