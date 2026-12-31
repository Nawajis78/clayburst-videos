from sfxlib import *
import sfxlib as X
D=[('s01',3.8),('s02',4.6),('s03',2.4),('s04',2.8),('s05',4.0),('s06',2.8),('s07',3.0),('s08a',1.8),('s08b',1.8),('s08c',1.8),('s09',3.4),('s10',4.6),('s11',3.8),('s12',4.4),('s13',2.4),('s14',4.6),('s15',4.6),('s16',4.0),('s17',5.4)]
S={};t=0
for n,d in D: S[n]=t; t+=d
S['end']=t; TOT=t; start(TOT+2)
def crackle(d,dens=95,lo=1800,hi=8500):
    """paper being crumpled or opened: many tiny sharp snaps over a soft rustle"""
    n=int(d*SR); x=np.zeros(n); e=np.sin(np.pi*np.linspace(0,1,n))**.7
    for _ in range(int(d*dens)):
        L=int(r.uniform(.004,.028)*SR); i=int(r.uniform(0,max(1,n-L-1))); f=r.uniform(lo,hi*.6); b=bp(nz(.05),f,min(20000,f*2.1))[:L]*np.exp(-np.arange(L)/(L*.28)); x[i:i+L]+=b*r.uniform(.15,1)**2
    return (x+.10*bp(nz(d),900,5200)[:n])*e
def rustle(d): return crackle(d,38,1300,6000)*.8
def dab(): d=.22; q=tt(d); return bp(nz(d),600,3600)*np.sin(np.pi*q/d)**1.5
def tin(v=1): return modal([820,1730,2960,4310],[.10,.08,.05,.03],[.5,.4,.25,.15],.6)*v+.5*thud(150,.05)
def bing(): return modal([310,742,1190,1870],[.16,.11,.07,.04],[.5,.35,.2,.1],.6)+.6*thud(120,.06)      # the metal bin
def step(): d=.26; q=tt(d); return bp(nz(d),250,1700)*np.exp(-q/.03)*.7+.7*thud(98,.045)[:len(q)]
def kids(d): n=bp(nz(d),380,1500,1); m=np.clip(np.abs(bp(nz(d),None,4))*26,0,1.5); return n*m*env(len(n),.4,.4)
def crickets(d):
    q=tt(d); x=np.zeros(len(q))
    for f,p,g in((4150,.62,.5),(4480,.81,.35)): x+=g*np.sin(2*np.pi*f*q)*(np.sin(2*np.pi*27*q)>0)*np.clip(np.sin(2*np.pi*q/p+f)*4-1.6,0,1)
    return bp(x,2500,7000)*env(len(q),.3,.3)
def hum(d): q=tt(d); return (np.sin(2*np.pi*100*q)+.4*np.sin(2*np.pi*200*q)+.15*np.sin(2*np.pi*300*q))*env(len(q),.2,.4)
addst(bed(TOT+2,60,360,.010),0)
# the school clock ticks whenever we are in the classroom, softly; it is silent in the broom room
for k,q in enumerate(np.arange(.2,S['s12']-.2,1.0)): add(tick(k),q,.030,.35,.5)
for k,q in enumerate(np.arange(S['s16']+.3,S['s17']+3,1.0)): add(tick(k),q,.026,.35,.5)
# s01 painting, brush down, crumple
for a in(.0,.32,.62,.88): add(dab(),a,.10,.1,.1)
add(wood(.03,520),1.3,.10,.4); add(cloth(.4),1.1,.05,0); add(breath(.5),1.25,.05,0)
add(crackle(1.5,120),1.6,.42,0,.2); add(crackle(.5,90),2.75,.25,0,.2)
# s02 throw
a=S['s02']; add(cloth(.45),a+.3,.09,-.1); add(rustle(.35),a+1.12,.22,.4); add(bing(),a+1.2,.13,.4,.5); add(breath(1.3,False),a+3.2,.07,-.1); add(cloth(.6),a+3.5,.05,-.1); add(wood(.05,150),a+3.6,.04,-.1)
for q in(.3,1.9,3.3): add(bird(0),a+q,.022,-.7,.9)
add(kids(7),S['s02']+.5,.05,-.6,.9)        # children far away outside
# s04
add(breath(.6),S['s04']+.8,.05,0); add(breath(1.3,False),S['s04']+1.4,.075,0)
# s05 evening
add(crickets(S['s08a']-S['s05']),S['s05'],.018,-.6,.4)
a=S['s05']; add(step(),a+.05,.12,.4,.5); add(cloth(.8),a+.4,.09,.3); add(rustle(.4),a+1.3,.25,.3); add(bing(),a+1.38,.04,.3,.5); add(cloth(.9),a+1.9,.08,.3); add(rustle(.35),a+3.0,.16,.2)
# s06 opening it
add(crackle(1.75,105),S['s06']+.3,.36,0,.2); add(rustle(.5),S['s06']+2.05,.18,0)
# s07
add(breath(.6),S['s07']+.4,.065,0); add(breath(1.2,False),S['s07']+1.3,.06,0); add(rustle(.4),S['s07']+2.2,.10,0)
# s08 day after day
for j,s in enumerate(('s08a','s08b','s08c')):
    a=S[s]; add(rustle(.25),a+.34,.22,.2); add(bing(),a+.38,.12-.01*j,.2,.5); add(cloth(.35),a+.9,.08,.2); add(rustle(.4),a+1.16,.24,.2)
# s09 the paint box
a=S['s09']; add(cloth(1.0),a+.05,.07,0); add(tin(.6),a+1.02,.05,0,.4); add(breath(.9,False),a+1.15,.06,0); add(tin(),a+2.28,.20,0,.6); add(bing(),a+2.31,.18,0,.7); add(cloth(.6),a+2.5,.08,0)
for i in range(3): add(step(),a+2.75+i*.45,.09-.025*i,-.2-.2*i,.7)
# s10
add(crickets(S['s11']-S['s10']),S['s10'],.018,-.6,.4)
a=S['s10']; add(tin(.5),a+.1,.05,0,.4); add(breath(.7),a+.4,.05,0); add(breath(1.3,False),a+1.9,.075,0); add(breath(.5),a+3.35,.07,0); add(cloth(.5),a+3.3,.06,.2)
for i in range(2): add(step(),a+4.15+i*.42,.10,.3+.3*i,.6)
# s11 morning
for q in(.1,1.2,2.6): add(bird(0),S['s11']+q,.04,-.6,.9)
a=S['s11']; add(cloth(.5),a+.7,.06,0); add(rustle(.6),a+1.2,.18,-.1); add(breath(.6),a+1.0,.055,0)
f=np.interp(tt(.9),[0,.5,.9],[300,430,360]); add(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*bp(nz(.9),300,1700)*env(int(.9*SR),.25,.3),a+2.2,.05,.7,.7)   # a door
# s12 - s15 the broom room
add(hum(S['s16']-S['s12']-.1),S['s12'],.0045,0,.0)
a=S['s12']
for i in range(4): add(step(),a+.1+i*.45,.12-.01*i,0,.8)
add(breath(.9),a+2.1,.06,0)
for i in range(3): add(rustle(.35),S['s13']+.3+i*.7,.035,(-.4,.2,.4)[i],.6)      # the papers move a little
a=S['s14']; add(breath(.5),a+.6,.06,0)
for q in(1.3,2.15,3.0,3.85): add(thud(52,.08),a+q,.055,0,.1); add(thud(46,.08),a+q+.21,.035,0,.1)
add(breath(.35),a+2.75,.05,0); add(breath(1.3,False),a+3.2,.075,0)
a=S['s15']; add(step(),a+.02,.11,.4,.7); add(cloth(.7),a+.4,.09,.3); add(tin(.4),a+1.1,.05,.1,.4); add(cloth(.7),a+2.0,.08,-.3); add(tin(.5),a+2.8,.07,0,.4); add(breath(1.1,False),a+3.1,.06,.2); add(breath(.6),a+3.5,.05,-.3)
# s16 the same desk, no crumpling
a=S['s16']
for q in(.0,.32,.62,.9): add(dab(),a+q,.10,.1,.1)
add(wood(.03,520),a+1.38,.10,.4); add(breath(.5),a+1.3,.05,0); add(rustle(.6),a+2.6,.13,0); add(cloth(.8),a+2.7,.07,0)
for q in(.5,2.2): add(bird(0),a+q,.035,-.6,.9)
# s17
a=S['s17']; add(kids(5.5),a,.045,-.6,.9)
for q in(.2,1.5,2.8,4.1): add(bird(0),a+q,.04,-.6,.9)
add(cloth(.7),a+1.0,.05,.2); add(cloth(.8),a+1.9,.08,0); add(thud(85,.05),a+2.75,.05,-.1,.3); add(breath(1.0),a+2.4,.05,.2); add(breath(1.7,False),a+3.4,.065,.1)
finish(TOT+2)
