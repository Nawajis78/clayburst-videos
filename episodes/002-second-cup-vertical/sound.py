import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000; r=np.random.default_rng(1)
D=[('s01',6.8),('s02',6.4),('s03',3.8),('s04',4.8),('s05',5.5),('s06a',1.5),('s06b',1.4),('s06c',1.6),('s07',6.6),('s08',4.5),('s09',5.4),('s10',3.3),('s11',4.6),('s12',8.4),('s13',5.2)]
ST={};t=0
for n,d in D: ST[n]=t; t+=d
TOT=t; N=int((TOT+2.5)*SR); dry=np.zeros((N,2)); wet=np.zeros((N,2))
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
S=ST
# room tone + clock (heartbeat of the film; it stops being heard once he is not alone)
addst(bed(TOT+1,60,380,.010),0)
k=0; q=0.
while q<TOT:
    g=.10
    if S['s03']<=q<S['s05']: g=.16
    if S['s05']+1.4<=q<S['s05']+5.4: step=.25; g=.13
    else: step=1.0
    if S['s07']<=q<S['s10']: g=.055
    if S['s10']<=q<S['s11']: g=.10
    if S['s11']<=q<S['s13']: g=.0
    if q>=S['s13']: g=.05
    if g: add(tick(k),q+.15,g,-.35,.5)
    k+=1; q+=step
# morning birds
for a,b,g in((0,S['s03'],.035),(S['s05'],S['s05']+2.5,.03),(S['s06b'],S['s06c'],.035),(S['s13']+.2,TOT+.8,.06)):
    q=a+.3
    while q<b: add(bird(0),q,g*r.uniform(.4,1),r.uniform(-.2,.8),.9); q+=r.uniform(.7,1.9)
# s01
add(cloth(.7),S['s01']+.05,.10,-.5); add(modal([620,1490,2600],[.12,.07,.05],[.5,.3,.2],.6),S['s01']+.35,.05,-.4)
add(pour(1.85),S['s01']+.95,.34,-.15); add(pour(1.85),S['s01']+4.15,.34,.15); add(cloth(.6),S['s01']+3.0,.07,-.2); add(modal([620,1490,2600],[.12,.07,.05],[.5,.3,.2],.6),S['s01']+6.35,.05,0)
# s02
add(cloth(.8),S['s02']+.25,.10,-.4); add(scrape(1.75),S['s02']+1.2,.085,.1); add(ceramic(),S['s02']+3.0,.10,.3); add(cloth(1.1),S['s02']+3.6,.09,-.3); add(wood(.06,150),S['s02']+4.7,.07,-.5)
# s04 sigh
add(breath(.9),S['s04']+1.5,.05,-.1); add(breath(1.5,False),S['s04']+2.55,.085,-.1)
# s05 wind across the day
add(bp(nz(4.2),180,700,1)*env(int(4.2*SR),1.6,1.4),S['s05']+1.4,.03)
# s06 same gesture
for n,p in(('s06a',1),('s06b',1.02),('s06c',.97)): add(scrape(.8),S[n]+.03,.085,.0); add(ceramic(p),S[n]+.85,.11,.2)
# rain
a=S['s07']-.7; b=S['s13']
R1=bed(b-a+.6,900,7500,.034,1.0,1.2)+bed(b-a+.6,250,900,.028,1.0,1.2)
q=np.arange(len(R1))/SR+a; out=np.interp(q,[S['s08']-.05,S['s08'],S['s09']-.05,S['s09'],S['s11']-.05,S['s11'],S['s12']-.1,S['s12']+.4,b-1.5,b],[.75,1.3,1.3,.7,.7,1.25,1.25,.55,.42,.28]); addst(R1*out[:,None],a,.1)
for q in np.arange(a+.5,b,.045): add(drop(),q+r.uniform(0,.04),r.uniform(.004,.02)*np.interp(q,[S['s08'],S['s08']+.01,S['s09'],S['s09']+.01,S['s11'],S['s11']+.01,S['s12'],S['s12']+.1],[.7,1.5,1.5,.7,.7,1.5,1.5,.5]),r.uniform(-.8,.8),.3)
def thunder(d=4.5):
    n=nz(d); q=tt(d); e=np.exp(-q/1.3)*(1-np.exp(-q/.06)); m=.5+np.clip(bp(nz(d),None,5)*18,-.4,1.2); return bp(n,28,150)*e*m*6+bp(nz(d),150,700)*np.exp(-q/.35)*(1-np.exp(-q/.02))*.5
add(thunder(),S['s07']+1.0,.32,.3,.6); add(thunder(3.5),S['s08']+3.35,.24,-.3,.6)
for i in range(6): add(bp(nz(.16),200,1800)*np.exp(-tt(.16)/.03)+.3*thud(110,.03)[:len(tt(.16))],S['s07']+2.02+i*.22,.10+.012*i,.7-.1*i,.4)
add(cloth(.6),S['s07']+3.3,.10,.2)
for q in(.02,1.5,3.0): add(breath(.32)*(1+.8*np.sin(2*np.pi*12*tt(.32))),S['s08']+q+.05,.075,.1)
add(cloth(.5),S['s08']+.1,.05); add(breath(.8),S['s09']+3.3,.06,-.1); add(breath(1.3,False),S['s09']+4.15,.06,-.1)
# s10 lift, s11
add(wood(.07,140),S['s10']+.0,.10,-.4); add(cloth(.9),S['s10']+.1,.11,-.3); add(ceramic(1.05),S['s10']+1.5,.075,.2); add(scrape(.18),S['s10']+1.46,.07,.2); add(cloth(.9),S['s10']+1.9,.08)
add(cloth(.7),S['s11']+.4,.09,-.3); add(breath(.45),S['s11']+1.75,.065,.1); add(cloth(.6),S['s11']+3.0,.09,.1); add(ceramic(1.1),S['s11']+3.95,.03,-.1); add(breath(.9,False),S['s11']+3.7,.055,.1)
# s12 fire-warm room, two sips, two cups down
for q in np.arange(S['s12'],S['s13']-.4,.13): add(bp(nz(.02),1200,6000)*np.exp(-tt(.02)/.0025),q+r.uniform(0,.12),r.uniform(0,.05)**1.2*1.2,r.uniform(-.3,.3),.4)
def sip(): d=.55; n=bp(nz(d),1500,5200)*(.6+.4*np.sin(2*np.pi*31*tt(d)+3*np.sin(9*tt(d)))); return n*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**1.3
add(cloth(.8),S['s12']+2.6,.07,-.5); add(cloth(.8),S['s12']+2.95,.07,.5); add(sip(),S['s12']+3.7,.055,-.4); add(sip(),S['s12']+4.1,.05,.4)
add(ceramic(),S['s12']+5.88,.10,-.35); add(ceramic(1.06),S['s12']+6.18,.10,.35); add(breath(1.1,False),S['s12']+6.35,.055,-.4)
# reverb + master
L=int(.9*SR); ir=np.stack([bp(nz(.9),250,5000)*np.exp(-tt(.9)/.16) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
for c in(0,1): dry[:,c]+=.55*fftconvolve(wet[:,c],ir[:,c])[:N]
x=dry[:int((TOT+2.0)*SR)]; x=np.tanh(x*1.0/np.percentile(np.abs(x),99.95)*.75); n=int(1.6*SR); x[-n:]*=np.linspace(1,0,n)[:,None]**1.3
wavfile.write('sfx.wav',SR,(x*.92*32767).astype('int16')); print('TOT',TOT,x.shape)
