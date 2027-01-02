import sys,json,numpy as np,soundfile as sf,librosa
sys.path.insert(0,'/home/claude/clayburst-videos/engine')
import sfxlib as F; from sfxlib import *
TL=json.load(open('/home/claude/work/ink/tl.json')); TOT=TL['TOTAL']; F.start(TOT+1); F.r=np.random.default_rng(7); r=F.r
at={q['n']:(q['s']/30,q['e']/30) for q in TL['SH']}; EV=TL['EV']; add=lambda x,a,g=1,p=0,rv=.25:F.add(x,max(0,a),g,p,rv); addst=lambda x,a:F.addst(x,max(0,a)); bed=F.bed; bp=F.bp; nz=F.nz; tt=F.tt
def s(n,x=0): return at[n][0]+x
def d(n): return at[n][1]-at[n][0]
def wind(n,g,lo=250,hi=1800,rum=1):
    D=d(n)+.25; m=1+.5*np.clip(bp(nz(D),None,2.2)*25,-1,1); x=bed(D,lo,hi,g,.08,.2); x*=m[:len(x),None]; addst(x,max(0,s(n)-.05)); 
    if rum: addst(bed(D,35,140,g*2.4*rum,.08,.2),max(0,s(n)-.05))
def jet(n,g):
    D=d(n)+.2; q=tt(D); x=sum(np.sin(2*np.pi*f*q+3*np.sin(.7*q)) for f in(1180,1763))*.06; x+=bp(nz(D),300,900)*.5+bp(nz(D),40,160)*1.5; e=env(len(x),.12,.2); add(x*e,s(n)-.03,g,0,.15)
def hum(n,g=.02): addst(bed(d(n)+.2,60,260,g,.1,.15),max(0,s(n)-.05)); addst(bed(d(n)+.2,900,2600,g*.12,.1,.15),max(0,s(n)-.05))
def step(f=110): D=.24; q=tt(D); return bp(nz(D),400,2600)*np.exp(-q/.014)*.6+.6*thud(f,.035)[:len(q)]
def steps(n,a,b,dt,g,pan=0,f=110):
    for x in np.arange(a,b,dt): add(step(f*r.uniform(.94,1.06)),s(n,x),g*r.uniform(.85,1.1),pan,.35)
def click(f=1900): return modal([f,f*1.9,f*3.1],[.012,.008,.005],[.6,.4,.2],.12,.0015)
def latch(): x=np.zeros(int(.3*SR)); a=click(900); b=click(1500); x[:len(a)]+=a; i=int(.07*SR); x[i:i+len(b)]+=b; return x+.4*thud(140,.03)[:len(x)]
def flap(): D=.16; q=tt(D); return bp(nz(D),700,5200)*np.exp(-((q-.05)/.03)**2)
def pop(f=520): q=tt(.16); return np.sin(2*np.pi*(f*q+f*3*q*q))*np.exp(-q/.035)
def boom(): q=tt(1.6); return np.sin(2*np.pi*np.cumsum(46*(1+1.4*np.exp(-q/.05)))/SR)*np.exp(-q/.42)+bp(nz(1.6),60,400)*np.exp(-q/.10)*.5
def riser(D): q=tt(D); u=q/D; return bp(nz(D),300,3000)*u**3*.5+np.sin(2*np.pi*np.cumsum(90+260*u**2)/SR)*u**2.5*.35
def stamp(): return thud(85,.07)+np.pad(bp(nz(.05),300,3500)*np.exp(-tt(.05)/.01),(0,int(.6*SR)-int(.05*SR)))*.8
def beep(f=1250,D=.09): q=tt(D); return np.sin(2*np.pi*f*q)*np.sin(np.pi*q/D)**.5
def bell(f): return modal([f,f*2.01,f*3.9],[.5,.25,.1],[.5,.2,.08],1.4,.002)
# hook: open stairs in the night, jump, free fall
wind('jump',.050); jet('jump',.10); add(boom(),s('jump',.02),.55,0,.5); add(cloth(.5),s('jump',.40),.25); add(boom(),s('fall',-.02),.30,0,.5)
wind('hook',.085,300,2600,.9); add(boom(),s('hook',.0),.55,0,.5); add(boom(),s('hook',.28),.30,0,.4); [add(flap(),s('hook',x),.10*r.uniform(.5,1),r.uniform(-.8,.8),.2) for x in np.arange(.3,d('hook')-.1,.17)]
add(stamp(),s('file',.0),.35); [add(click(1500),s('file',x),.11,0,.3) for x in np.arange(.05,d('file')*.72,.05)]; [add(stamp(),s('file',.25+i*.1),.12) for i in range(5)]; add(bell(587),s('file',d('file')*.72),.10,0,.8)
wind('fall',.075,300,2600,.8); [add(flap(),s('fall',x),.10*r.uniform(.5,1),r.uniform(-.8,.8),.2) for x in np.arange(.05,d('fall')-.1,.17)]; [add(flap(),s('jump',x),.08*r.uniform(.5,1),r.uniform(-.8,.8),.2) for x in np.arange(1.0,d('jump'),.2)]
wind('gone',.035,200,1100,.7); jet('gone',.03)
# airport
hum('hall',.02); steps('hall',.15,d('hall')-.1,.52,.13,-.1); [add(click(r.uniform(1500,2400)),s('hall',x),.06,.3,.5) for x in np.arange(.02,1.5,.055)]; add(stamp(),s('hall',.15),.10); add(bell(784),s('hall',1.9),.045,.2,.9); add(bell(622),s('hall',2.3),.045,.2,.9)
hum('ticket',.012); add(flap(),s('ticket',.05),.22,.3); add(F.cloth(.5),s('ticket',.38),.14,-.3); add(stamp(),s('ticket',.45),.10); T0=EV['ticket']['name']; [add(click(1300 if i%2 else 1100)+.4*np.pad(thud(160,.02)[:int(.12*SR)],(0,0)),s('ticket',T0+i*.075),.20,.1,.3) for i in range(10)]
# cabin
for n in('cabinA','note','flirt','lean','whisper','moneyIn'): hum(n,.030)
steps('cabinA',.1,d('cabinA')*.42,.44,.08,0,90); add(F.cloth(.6),s('cabinA',d('cabinA')*.5),.14,.3); add(thud(75,.06),s('cabinA',d('cabinA')*.72),.12,.3)
add(F.ceramic(1.5),s('note',.12),.06,.3); add(flap(),s('note',d('note')*.5),.2,0)
[add(pop(480+70*i),s('flirt',.35+i*.17),.09,(i-2)*.2,.3) for i in range(5)]
hum('purse',.02); add(flap(),s('purse',.3),.14); add(F.cloth(.3),s('purse',.55),.2); add(latch(),s('purse',1.05),.22)
add(F.cloth(.6),s('lean',.3),.10,.3); add(riser(d('lean')+.2),s('lean'),.05)
add(boom(),s('whisper',-.05),.14)
add(latch(),s('caseIn',.08),.38,-.2); add(latch(),s('caseIn',.17),.34,.2); add(boom(),s('caseIn',.2),.32); [add(beep(),s('caseIn',x),.055,.25,.3) for x in np.arange(.45,d('caseIn')+d('gasp')-.1,.45)]
add(breath(.35),s('gasp',.02),.30); add(boom(),s('gasp',0),.35)
# seattle
addst(bed(d('ransom')+.2,60,500,.020,.1,.2),s('ransom')); steps('ransom',.1,d('ransom')*.55,.5,.13,0); jet('ransom',.022)
add(pop(300)+.5*stamp()[:int(.16*SR)],s('ransom',EV['ransom']['a']),.22); add(pop(420),s('ransom',EV['ransom']['b']),.20); [add(click(2600+200*i),s('ransom',EV['ransom']['b']+.05+i*.05),.06) for i in range(4)]
add(bell(1046),s('moneyIn',.35),.07,0,.8); add(bell(1318),s('moneyIn',.47),.06,0,.8); add(F.cloth(.4),s('moneyIn',.05),.15)
addst(bed(d('walkoff')+d('watch')+.2,60,500,.016,.1,.2),s('walkoff')); [steps('walkoff',.05+k*.13,d('walkoff')-.1,.40,.06,.3*k-.4,150) for k in range(3)]; add(boom(),s('watch',.0),.10)
# night flight
jet('nightfly',.11); wind('nightfly',.03); hum('tieup',.05); [add(F.cloth(.25),s('tieup',x),.16) for x in(.15,.6,1.05,1.5)]; add(F.scrape(.3),s('tieup',.7),.06)
add(latch(),s('door',.10),.35); wind('door',.085); jet('door',.06); steps('door',.2,d('door'),.42,.10); wind('edge',.085,300,2400); jet('edge',.10); add(riser(d('edge')),s('edge'),.16); add(F.cloth(.5),s('edge',d('edge')-.5),.3)
# he is gone: almost silence
addst(bed(d('tie'),60,240,.012,.02,.2),s('tie')); add(boom(),s('tie',0),.30); add(stamp(),s('tie',.25),.08)
jet('jets',.20); wind('jets',.03); addst(bed(d('cockpit'),70,600,.030,.05,.1),s('cockpit')); [add(beep(900,.16),s('cockpit',x),.06,0,.6) for x in(.15,1.15)]; add(pop(200)+.8*stamp()[:int(.16*SR)],s('cockpit',EV['cockpit']['no']),.30)
# forest
addst(bed(d('forest')+.2,200,900,.012,.2,.3),s('forest'));  [steps('forest',.05+k*.17,d('forest')-.1,.58,.07,.5*(k-1),80) for k in range(3)]
for x in(.5,1.1): q=tt(.5); add(np.sin(2*np.pi*(340+15*np.sin(2*np.pi*5*q))*q)*np.sin(np.pi*q/.5)**1.5,s('forest',x),.035,-.5,.9)
[add(stamp(),s('forest',x),.20) for x in EV['forest']['n']]
# river
for x in np.arange(-.1,d('river'),1.9): D=2.0; q=tt(D); add(bp(nz(D),300,2400)*np.sin(np.pi*q/D)**2,s('river',max(0,x)),.06,r.uniform(-.4,.4),.3)
[add(bp(nz(.16),500,3000)*np.exp(-tt(.16)/.045),s('river',x),.16,0,.1) for x in np.arange(.1,EV['river']['f'],.29)]; [add(F.bird(0),s('river',x),.02,.5,.6) for x in(.6,2.1,3.7)]
add(bell(1174),s('river',EV['river']['f']+.05),.09,0,.8); add(bell(1567),s('river',EV['river']['f']+.17),.07,0,.8)
add(thud(90,.07),s('found',.02),.22); [add(click(2200+25*i),s('found',.25+i*.045),.07) for i in range(18)]; add(stamp(),s('found',EV['found']['m']),.50)
[add(click(1000)+.3*thud(190,.02)[:int(.12*SR)],s('board',x),.20,r.uniform(-.5,.5)) for x in(.05,.3,.5,.65)]; add(stamp(),s('board',EV['board']['s']),.75,0,.6); add(boom(),s('board',EV['board']['s']),.30)
wind('swallow',.06,200,1500); addst(bed(d('woods')+.2,250,1200,.012,.2,.2),s('woods')); steps('woods',.1,d('woods')-.05,.53,.13,0,85); [add(F.bird(0),s('woods',x),.03,r.uniform(-.6,.6),.8) for x in(.3,1.2,2.0)]
addst(bed(d('bus')+.2,50,300,.045,.15,.8),s('bus')); addst(bed(d('bus')+.2,500,1800,.006,.15,.8),s('bus')); add(bell(1760),s('bus',d('bus')*.66),.09,0,.9); add(boom(),s('bus',d('bus')*.64),.22)
fx=F.dry[:int(TOT*SR)].copy(); 
L=int(.9*SR); ir=np.stack([bp(nz(.9),250,5000)*np.exp(-tt(.9)/.16) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
from scipy.signal import fftconvolve
for c in(0,1): fx[:,c]+=.5*fftconvolve(F.wet[:,c],ir[:,c])[:len(fx)]
# ---------- own score: slow spy pulse in D minor, 92 bpm; mood follows the story
N=len(fx); mu=np.zeros((N,2)); bt=60/92
def put(x,t,g,p=0):
    i=int(t*SR); 
    if i>=N or i<0: return
    x=x[:N-i]; mu[i:i+len(x),0]+=x*g*np.cos((p+1)*np.pi/4)*1.3; mu[i:i+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)*1.3
f=lambda m:440*2**((m-69)/12)
def bass(m,D=.5): q=tt(D); y=sum(np.sin(2*np.pi*f(m)*k*q)*np.exp(-q*(3+2.2*k))/k for k in range(1,7)); return y*np.minimum(1,q/.004)*env(len(q),.002,.08)
def vib(m,D=1.6): q=tt(D); return (np.sin(2*np.pi*f(m)*q)+.35*np.sin(2*np.pi*f(m)*4*q)*np.exp(-q/.08))*np.exp(-q/.55)*(1+.25*np.sin(2*np.pi*5*q))*np.minimum(1,q/.003)
def pad(ms,D):
    q=tt(D); y=np.zeros((len(q),2))
    for m in ms:
        for c in(0,1):
            for dt in(-.06,.05): y[:,c]+=bp(((f(m+dt+c*.03)*q+r.uniform())%1)*2-1,None,520+180*c)
    return y*env(len(q),min(.8,D/3),min(1.0,D/3))[:,None]/len(ms)
def hat(): q=tt(.07); return bp(nz(.07),6500,14000)*np.exp(-q/.014)
def kick(): q=tt(.3); return np.sin(2*np.pi*np.cumsum(50+70*np.exp(-q/.025))/SR)*np.exp(-q/.10)
CH=[([50,53,57,62],38),([46,53,58,62],34),([43,50,55,58],31),([45,52,57,61],33)]
cut=[(at['tie'][0]-.02,at['jets'][0]),(at['cockpit'][0]+EV['cockpit']['no'],at['forest'][0]),(at['whisper'][0]-.1,at['caseIn'][0]),(at['board'][0]+EV['board']['s'],at['swallow'][0]+.1)]
quiet=lambda t:any(a<=t<b for a,b in cut); calm=lambda t:at['river'][0]<=t<at['found'][0] or at['woods'][0]<=t<at['bus'][0]; hot=lambda t:at['nightfly'][0]<=t<at['tie'][0] or at['jets'][0]<=t<at['cockpit'][0] or t<at['hall'][0]
bar=0;t=0.
while t<TOT:
    ch,ro=CH[bar%4]; 
    if not quiet(t+.1): 
        D=min(4*bt+.9,TOT-t); y=pad(ch,D); 
        for a,b in cut:
            if t<a<t+D: k=int((a-t)*SR); y[k:]*=np.exp(-np.arange(len(y)-k)/SR/.08)[:,None]
        i=int(t*SR); y=y[:N-i]; mu[i:i+len(y)]+=y*(.10 if calm(t) else .075)
    for e in range(8):
        u=t+e*bt/2
        if u>=TOT-1.2 or quiet(u): continue
        if calm(u):
            if e in(0,3,6): put(vib(ch[(e//3)%4]+12),u,.055,(e-3)*.1)
            continue
        if e in(0,3,4,7) or hot(u): put(bass(ro+(12 if e in(3,7) else 0)+(7 if e==4 and bar%2 else 0)),u,.20)
        put(hat(),u,.05 if e%2 else .025,.2)
        if e in(0,4) or hot(u) and e==6: put(kick(),u,.20)
        if hot(u): put(bass(ro+24,.2),u+bt/4,.05,-.3)
        if (bar%4,e) in((0,2),(0,5),(1,2),(2,3),(3,2),(3,6)): put(vib({0:69,1:65,2:62,3:61}[bar%4]+(12 if e>4 else 0)),u,.05,.3)
    t+=4*bt; bar+=1
n=int(1.4*SR); mu[-n:]*=np.linspace(1,0,n)[:,None]
# ---------- voice
vo=np.zeros(N); L_=TL['LEAD']
for n_,t0 in TL['S'].items():
    a,sr=sf.read(f'/home/claude/work/vo/{n_}.wav'); a=librosa.resample(a,orig_sr=sr,target_sr=SR); a=a[int(L_.get(n_,0)*SR):]; a=bp(a,70,None); a=a/np.sqrt((a[np.abs(a)>.03]**2).mean())*.13; k=int(.004*SR); a[:k]*=np.linspace(0,1,k); a[-k:]*=np.linspace(1,0,k)
    a=a+.35*bp(a,2500,7500); a=np.tanh(a*1.5)/1.5; i=int(t0*SR); m=min(len(a),N-i); vo[i:i+m]+=a[:m]
e=np.abs(vo); w=int(.05*SR); e=np.convolve(e,np.ones(w)/w,'same'); gate=np.clip(e/.03,0,1); w=int(.22*SR); gate=np.convolve(gate,np.hanning(w)/np.hanning(w).sum(),'same'); duckm=(1-.50*gate)[:,None]; duckf=(1-.40*gate)[:,None]
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); print('vo %.1f fx %.1f mu %.1f'%(rms(vo),rms(fx),rms(mu)))
fx*=10**((-27-rms(fx))/20); mu*=10**((-28-rms(mu))/20); fx=np.tanh(fx*1.4)/1.4
x=vo[:,None]*1.0+fx*duckf*1.35+mu*duckm*1.2; x=x/np.abs(x).max()*.9; sf.write('/home/claude/work/mix.wav',x.astype('float32'),SR); print('mix',len(x)/SR)
