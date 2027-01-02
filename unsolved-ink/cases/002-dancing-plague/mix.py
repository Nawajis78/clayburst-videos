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
def feet(n,bps,g,pan=0,f=95,a=.0,b=None):
    for x in np.arange(a+.5/bps,(b or d(n)),1/bps): add(step(f*r.uniform(.92,1.08))+.5*F.cloth(.24)[:int(.24*SR)],s(n,x),g*r.uniform(.85,1.1),pan,.35)
def crowd(n,g,k=14,a=0,b=None):
    D=(b or d(n))-a
    for i in range(int(D*k)): add(step(r.uniform(70,170)),s(n,a+r.uniform(0,D-.05)),g*r.uniform(.4,1),r.uniform(-.9,.9),.55)
    addst(bed(D+.2,180,900,g*.16,.1,.2),s(n,a))
def birds(n,g=.02):
    for x in np.arange(.2,d(n),.9): add(F.bird(0),s(n,x+r.uniform(0,.5)),g,r.uniform(-.7,.7),.7)
def air(n,g=.014): addst(bed(d(n)+.2,200,1100,g,.1,.15),s(n,-.05))
def crackle(n,g=.02):
    for x in np.arange(0,d(n),.07):
        if r.random()<.5: add(click(r.uniform(1800,4200)),s(n,x),g*r.uniform(.3,1),r.uniform(-.5,.5),.3)
# 01 no music at all: her feet, her breath, the street
add(boom(),s('hook',.0),.40,0,.5); add(boom(),s('hook',.25),.55,0,.4); feet('hook',2.6,.34); [add(breath(.28),s('hook',x),.13) for x in(.55,1.3)]; air('hook')
feet('silent',2.6,.40,.1); add(pop(260),s('silent',.0),.20); add(stamp(),s('silent',.20),.28); air('silent',.01)
add(boom(),s('four'),.42,0,.5); crowd('four',.10,30); [add(click(1500+12*i),s('four',.12+i*.05),.09) for i in range(16)]; add(stamp(),s('four',1.0),.30)
crackle('cure',.02); add(bell(784),s('cure',.35),.10,.1,.8); add(F.cloth(.4),s('cure',.3),.12)
add(boom(),s('worse'),.45,0,.5); crowd('worse',.12,34); feet('worse',2.7,.25); add(riser(d('worse')),s('worse'),.10)
# 03
birds('town',.025); air('town'); [add(bell(f),s('town',x),g,-.3,1.2) for f,x,g in((196,.1,.16),(196,1.9,.10))]; steps('town',.1,d('town'),.56,.06,.4); birds('door',.02); air('door'); add(latch(),s('door',.12),.25,-.4); add(F.scrape(.4),s('door',.15),.10,-.4); steps('door',.5,d('door'),.33,.14,-.3)
birds('begin',.02); air('begin'); feet('begin',2.0,.28,0,95,d('begin')*.42); add(F.cloth(.6),s('begin',d('begin')*.45),.22); add(boom(),s('begin',d('begin')*.42),.15)
feet('beg',2.4,.20,.3); air('beg'); add(thud(80,.06),s('beg',.02),.18,-.2); [add(F.cloth(.3),s('beg',x),.09,-.2) for x in(.4,1.1)]
feet('cant',2.6,.36); [add(breath(.25),s('cant',x),.16) for x in(.1,.6)]; add(boom(),s('cant'),.30)
feet('nightfall',2.5,.26); wind('nightfall',.012,200,1000,.3); add(bell(196),s('nightfall',d('nightfall')*.55),.16,-.3,1.3)
for x in(.72,.86): q=tt(.5); add(np.sin(2*np.pi*(340+15*np.sin(2*np.pi*5*q))*q)*np.sin(np.pi*q/.5)**1.5,s('nightfall',d('nightfall')*x),.03,.5,.9)
feet('morning',2.5,.30); birds('morning',.04); add(breath(.3),s('morning',.4),.15); add(boom(),s('morning'),.22)
# rooster
q=tt(.9); add(np.tanh(3*np.sin(2*np.pi*np.cumsum(620+260*np.sin(np.pi*q/.9)**.6+30*np.sin(2*np.pi*22*q))/SR))*env(len(q),.04,.2)*.3,s('morning',.15),.07,-.5,.9)
# 06
air('caught'); feet('caught',2.4,.10,-.5); [add(step(150),s('caught',x),.20,.1) for x in np.arange(.6,d('caught'),.24)]; add(pop(330),s('caught',.55),.16); add(breath(.3),s('caught',.75),.2)
crowd('thirty',.10,18); feet('thirty',2.4,.20); add(boom(),s('thirty'),.30); add(pop(420)+.6*stamp()[:int(.16*SR)],s('thirty',.1),.24)
for n in('council','more'): crackle(n,.022); hum(n,.008)
add(F.cloth(.5),s('council',.3),.12); add(thud(70,.08),s('council',.02),.2)
for x in np.arange(0,d('blood'),.07): add(pop(r.uniform(180,420)),s('blood',x),.06,r.uniform(-.3,.3),.3)
add(boom(),s('blood'),.35); add(F.ceramic(1.2),s('blood',.05),.09); add(pop(260),s('more',.3),.16)
# 08
[add(click(900)*.7+.9*thud(170,.03)[:int(.12*SR)],s('build',x),.42,p,.4) for p,ph in((.3,.4),(-.3,0)) for x in np.arange((.86-ph)%1/2.1,d('build'),1/2.1)]; birds('build'); steps('build',.1,d('build'),.45,.08)
crowd('keep',.07,12); feet('keep',2.3,.22); add(pop(380),s('keep',.1),.10)
crowd('watch',.05,9); [add(step(140),s('watch',d('watch')*.62+i*.13),.12+.015*i,r.uniform(-.6,.6)) for i in range(int(d('watch')*.38/.13))]; add(riser(d('watch')),s('watch'),.09)
crowd('join',.11,26,.3); add(boom(),s('join',.28),.45,0,.5); add(breath(.35),s('join',.05),.25)
[add(F.scrape(.32)[:int(.15*SR)],s('chron',EV['chron']['n']+i*.16),.12,.1) for i in range(5)]; crackle('chron',.02); add(stamp(),s('chron',EV['chron']['n']+.65),.25)
crowd('sea',.11,34); wind('sea',.015,200,900,.4)
crowd('fallen',.05,10); feet('fallen',1.8,.16,0,90,0,.5); add(thud(60,.10),s('fallen',.93),.45); add(breath(.6),s('fallen',1.05),.16); add(F.cloth(.5),s('fallen',.6),.2)
# 11
add(boom(),s('panic'),.40,0,.5); crowd('panic',.11,24); add(breath(.3),s('panic',.02),.2)
[add(thud(r.uniform(110,190),.04)+.5*np.pad(click(700),(0,0))[:1]*0,s('tear',.25+i*.2),.34,.2*(i%3-1),.4) for i in range(6)]; add(F.scrape(.6),s('tear',.1),.16); add(thud(52,.16),s('tear',d('tear')*.55),.85,.3,.6); add(boom(),s('tear',d('tear')*.55),.35)
add(stamp(),s('ban',.02),.45); add(thud(150,.04),s('ban',.10),.4); add(stamp(),s('ban',EV['ban']['f']),.85,0,.6); add(boom(),s('ban',EV['ban']['f']),.45)
# 12 silence, only feet
wind('still',.008,200,700,.2); feet('still',1.9,.30,0,80); [add(step(120),s('still',x),.07,r.uniform(-.8,.8),.6) for x in np.arange(.2,d('still'),.17)]
# 13
[add(thud(r.uniform(60,110),.05),s('wagon',x),.20*r.uniform(.5,1),r.uniform(-.4,.4),.3) for x in np.arange(.05,d('wagon'),.16)]; [add(click(520)+.5*thud(240,.02)[:int(.12*SR)],s('wagon',x+o),.16,-.4,.3) for x in np.arange(.1,d('wagon'),.48) for o in(0,.13)]; [add(F.scrape(.35),s('wagon',x),.045,.1) for x in np.arange(.2,d('wagon'),.9)]; wind('wagon',.012,200,900,.3)
[add(bell(f),s('shrine',x),g,0,1.5) for f,x,g in((147,.02,.22),(147,1.6,.12))]; crowd('shrine',.04,7); crackle('shrine',.012)
add(boom(),s('redshoes'),.40,0,.7); [add(bell(f),s('redshoes',.12+i*.07),.08,(i-2)*.2,1.0) for i,f in enumerate((587,784,880,1175,1568))]
# 14
feet('stops',2.0,.16,0,95,0,d('stops')*.5); wind('stops',.014,250,1300,.3); birds('stops',.02); add(breath(.7),s('stops',d('stops')*.62),.18)
wind('empty',.03,250,1500,.4); add(bell(294),s('empty',.2),.10,-.2,1.5)
# 15
crackle('bread',.02); add(thud(90,.06),s('bread'),.2); add(pop(300),s('bread',.25),.18); add(pop(190)+.9*stamp()[:int(.16*SR)],s('nope',EV['nope']['x']),.45); hum('nope',.008)
[add(bell(f),s('minds',x),.06,p,1.0) for f,x,p in((440,.35,-.3),(523,.65,.3),(622,.95,-.4),(740,1.25,.4))]; add(riser(min(3,d('minds'))),s('minds'),.10); wind('minds',.012,200,900,.3); [add(step(130),s('minds',x),.08,r.uniform(-.6,.6)) for x in np.arange(.8,d('minds'),.15)]
add(stamp(),s('proof',EV['proof']['s']),.85,0,.6); add(boom(),s('proof',EV['proof']['s']),.35); crackle('proof',.015)
# 16 today: only sneakers on asphalt
addst(bed(d('tonight')+d('away')+d('tap')+.2,60,420,.012,.1,.9),s('tonight')); feet('tonight',2.4,.20,.35,130); add(pop(260),s('tonight',d('tonight')*.52),.14); feet('away',2.4,.10,.4,130); add(breath(.3),s('away',.35),.12)
T0=EV['tap']['m']; [add(step(150),s('tap',T0+(i+1)/2.4),.42,0,.4) for i in range(int(1.05*2.4))]; feet('tap',2.6,.40,0,120,T0+1.15); add(boom(),s('tap',T0+1.05),.40,0,.5); add(breath(.3),s('tap',T0+1.1),.22)
fx=F.dry[:int(TOT*SR)].copy(); 
L=int(.9*SR); ir=np.stack([bp(nz(.9),250,5000)*np.exp(-tt(.9)/.16) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
from scipy.signal import fftconvolve
for c in(0,1): fx[:,c]+=.5*fftconvolve(F.wet[:,c],ir[:,c])[:len(fx)]
# ---------- own score: D dorian. No music while the story has none: only a dark drone; on the stage a pipe and tabor dance; then it is forbidden
N=len(fx); mu=np.zeros((N,2)); bt=60/138
def put(x,t,g,p=0):
    i=int(t*SR)
    if i>=N or i<0: return
    x=x[:N-i]; mu[i:i+len(x),0]+=x*g*np.cos((p+1)*np.pi/4)*1.3; mu[i:i+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)*1.3
f=lambda m:440*2**((m-69)/12)
def pipe(m,D): q=tt(D); v=1+.006*np.sin(2*np.pi*5.5*q)*np.minimum(1,q/.15); ph=2*np.pi*np.cumsum(f(m)*v)/SR; return (np.sin(ph)+.28*np.sin(3*ph)+.14*np.sin(2*ph)+.05*bp(nz(D),1500,6000)*3)*env(len(q),.012,.05)
def pluck(m,D=.9): q=tt(D); return sum(np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*q)*np.exp(-q*(3+1.6*k))/k**1.1 for k in range(1,8))*np.minimum(1,q/.002)
def tabor(a=1): q=tt(.35); return (np.sin(2*np.pi*np.cumsum(105+60*np.exp(-q/.02))/SR)*np.exp(-q/.09)+.35*bp(nz(.35),900,5000)*np.exp(-q/.03))*a
def pad(ms,D,lo=520):
    q=tt(D); y=np.zeros((len(q),2))
    for m in ms:
        for c in(0,1):
            for dt in(-.06,.05): y[:,c]+=bp(((f(m+dt+c*.03)*q+r.uniform())%1)*2-1,None,lo+160*c)
    return y*env(len(q),min(.5,D/3),min(.6,D/3))[:,None]/len(ms)
def lay(ms,a,b,g,lo=520):
    if b-a<.3: return
    y=pad(ms,min(b,TOT-.05)-a,lo); i=int(a*SR); y=y[:N-i]; mu[i:i+len(y)]+=y*g
S0=lambda n:at[n][0]; S1=lambda n:at[n][1]
# dark drone and slow plucks
lay([38,45],0,S0('cure'),.085,300); lay([38,45,50],S0('cure'),S0('town'),.10); lay([38,45,50,53],S0('town'),S0('beg'),.10); lay([36,43,48,52],S0('beg'),S0('nightfall'),.10); lay([38,45,50,53],S0('nightfall'),S0('caught'),.10); lay([34,41,46,50],S0('caught'),S0('council'),.11); lay([33,40,45,48],S0('council'),S0('build'),.10)
sc=[62,65,69,67,65,64,62,60]; t=S0('town'); i=0
while t<S0('council')-.2: put(pluck(sc[i%8]),t,.10,.3*(-1)**i); put(pluck(sc[i%8]-12),t,.05); t+=bt*2; i+=1
t=S0('council'); i=0
while t<S0('build')-.2: put(pluck([57,60,64,63][i%4]),t,.10,.3*(-1)**i); t+=bt*2; i+=1
# the dance: builds up from the drum, then the pipe, then everybody
TUNE=[74,1,77,1,76,1,74,1,72,1,74,1,76,2, 77,1,79,1,81,2,79,1,77,1,76,2, 74,1,77,1,76,1,74,1,72,1,69,1,72,2, 74,1,76,1,77,1,76,1,74,2,74,2]
def dance(a,b,pi,gp=.075,gd=.26,sp=1):
    bb=bt/sp; k=0; t=a
    while t<b-.05:
        u=k%4; put(tabor(1 if u==0 else .6),t,gd); 
        if u in(1,3): put(tabor(.45),t+bb/2,gd)
        if u==3: put(tabor(.4),t+bb*.75,gd)
        if k%2==0: put(pluck(38 if k%8<6 else 36,.7),t,.16)
        t+=bb; k+=1
    lay([50,57,62],a,b,.07,900)
    if pi:
        t=pi; i=0
        while t<b-.05:
            m,l=TUNE[i%len(TUNE)],TUNE[(i+1)%len(TUNE)]; D=min(l*bb/2,b-t); 
            if D>.05: put(pipe(m,D),t,gp,.15); put(pipe(m-5 if m not in(77,) else 74,D),t,gp*.35,-.3)
            t+=l*bb/2; i+=2
stop=S0('ban')+.02
dance(S0('drummer')-.02,S0('chron'),S0('piper')); dance(S0('chron'),S0('fallen')+.9,S0('chron'),.05,.17); dance(S0('panic'),stop,S0('panic'),.085,.28,1.18)
lay([38,44,50],S0('fallen')+.5,S0('panic'),.10)
# silence after the ban; then a low choir, organ like
lay([38,45,50,53,57],S0('wagon'),S0('shrine'),.11,700); lay([41,48,53,57,60],S0('shrine'),S0('redshoes'),.13,900); lay([46,53,58,62,65],S0('redshoes'),S1('redshoes')+.3,.14,1100)
lay([38,45,50,57],S0('stops')+.3,S1('empty'),.09,500); [put(pluck(m,1.6),S0('stops')+.6+i*.62,.09,.2*(-1)**i) for i,m in enumerate([69,65,62,60,62,57,62][:int((S1('empty')-S0('stops')-.6)/.62)])]
lay([38,45,50,53],S0('bread'),S0('minds'),.10); lay([34,41,46,50,53],S0('minds'),S0('proof')+EV['proof']['s'],.12,700); t=S0('bread'); i=0
while t<S0('proof')+EV['proof']['s']-.1: put(pluck([62,65,69,70,69,65][i%6]),t,.10,.3*(-1)**i); t+=bt*1.5; i+=1
lay([38,45],S0('tonight'),TOT-.1,.09,300); lay([38,45,50,53],S0('away'),TOT-.1,.06,420)
# ---------- voice
vo=np.zeros(N); L_=TL['LEAD']
for n_,t0 in TL['S'].items():
    a,sr=sf.read(f'/home/claude/work/vo/{n_}.wav'); a=librosa.resample(a,orig_sr=sr,target_sr=SR); a=a[int(L_.get(n_,0)*SR):]; a=bp(a,70,None); a=a/np.sqrt((a[np.abs(a)>.03]**2).mean())*.13; k=int(.004*SR); a[:k]*=np.linspace(0,1,k); a[-k:]*=np.linspace(1,0,k)
    a=a+.35*bp(a,2500,7500); a=np.tanh(a*1.5)/1.5; i=int(t0*SR); m=min(len(a),N-i); vo[i:i+m]+=a[:m]
e=np.abs(vo); w=int(.05*SR); e=np.convolve(e,np.ones(w)/w,'same'); gate=np.clip(e/.03,0,1); w=int(.22*SR); gate=np.convolve(gate,np.hanning(w)/np.hanning(w).sum(),'same'); duckm=(1-.50*gate)[:,None]; duckf=(1-.40*gate)[:,None]
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); print('vo %.1f fx %.1f mu %.1f'%(rms(vo),rms(fx),rms(mu)))
fx*=10**((-27-rms(fx))/20); mu*=10**((-28-rms(mu))/20); fx=np.tanh(fx*1.4)/1.4
x=vo[:,None]*1.0+fx*duckf*1.35+mu*duckm*1.2; x=x/np.abs(x).max()*.9; sf.write('/home/claude/work/mix.wav',x.astype('float32'),SR); print('mix',len(x)/SR)
