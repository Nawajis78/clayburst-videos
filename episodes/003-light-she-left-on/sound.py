from sfxlib import *
import sfxlib as X
D=[('s01',4.0),('s02',4.8),('s03',3.4),('s04',5.0),('s05a',1.5),('s05b',1.5),('s05c',1.6),('s06',5.4),('s07',4.0),('s08a',1.5),('s08b',1.5),('s08c',2.0),('s09',4.4),('s10',4.8),('s11',5.0),('s12',2.8),('s13',4.4),('s14',5.4),('s15',5.6)]
S={};t=0
for n,d in D: S[n]=t; t+=d
S['end']=t; TOT=t; start(TOT+2)
def wind(d,g,lo=160,hi=750): n=nz(d); m=.55+np.clip(bp(nz(d),None,.5)*60,-.4,.7); return bp(n,lo,hi,1)*m*g*env(len(n),min(.8,d/3),min(.8,d/3))
def crickets(d):
    q=tt(d); x=np.zeros(len(q))
    for f,p,g in((4150,.62,.5),(4480,.81,.35),(3870,1.07,.3)):
        on=np.clip(np.sin(2*np.pi*q/p+f)*4-1.6,0,1); x+=g*np.sin(2*np.pi*f*q)*(np.sin(2*np.pi*27*q)>0)*on
    return bp(x,2500,7000)*env(len(q),.5,.5)
def click(p=1): return modal([1900*p,3300*p,5200*p],[.03,.02,.012],[.5,.35,.2],.25,.003)
def ignite(): d=.7; n=nz(d); q=tt(d); return bp(n,250,2600,1)*(1-np.exp(-q/.03))*np.exp(-q/.16)
def flame(d,g): n=nz(d); m=.6+.4*np.clip(np.abs(bp(nz(d),None,7))*14,0,1.4); return bp(n,120,620,1)*m*g*env(len(n),.25,.25)
def step(kind):
    d=.26; q=tt(d); n=nz(d)
    if kind=='snow': return bp(n,700,3800)*(np.exp(-((q-.05)/.03)**2)+.8*np.exp(-((q-.13)/.04)**2))*(.5+.8*(np.abs(bp(nz(d),None,90))>.05))
    return bp(n,300,2400)*np.exp(-q/.035)+.45*thud(105,.04)[:len(q)]
def lamp(at,v=1): add(click(),at-.16,.10*v,-.3,.4); add(click(1.25),at-.02,.07*v,-.3,.4); add(ignite(),at,.17*v,-.3,.4); add(modal([2100,3480],[.25,.16],[.3,.2],.9),at+.05,.022*v,-.3,.6)
addst(bed(TOT+2,60,340,.009),0)
# clear nights
add(crickets(S['s04']+.4),0,.028,.35,.3); add(crickets(3.4),S['s05b']-1.3,.012,.35,.3); add(crickets(S['s08a']-S['s07']+.4),S['s07']-.2,.026,.35,.3)
# s01, s02, s03
add(cloth(.5),.12,.07,.1); lamp(.55); add(flame(3.4,1),.7,.05,-.3,.1); add(cloth(.5),1.0,.05,.1)
for i in range(5): add(step('path'),S['s02']+.05+i*.837,.10+.012*i,-.2,.3)
add(cloth(.5),S['s02']+3.0,.04,-.2)
add(breath(.9),S['s03']+.9,.05,0); add(breath(1.4,False),S['s03']+1.85,.075,0)
# s04
def tuck(a): add(thud(88,.05),a+.15,.05,.3,.3); add(cloth(1.5),a+.6,.14,0); add(cloth(.6),a+2.2,.09,-.1); add(cloth(.5),a+3.0,.05,-.2)
tuck(S['s04']); add(flame(5,1),S['s04'],.04,-.05,.1)
for a in(1.0,3.4): add(breath(1.1,False),S['s04']+a,.03,-.4)
# years: rain, autumn wind, snow; a small lamp click on every cut
def rainb(a,d): addst(bed(d,900,7500,.012,.12,.2)+bed(d,250,900,.009,.12,.2),a,.1); [add(drop(),a+r.uniform(0,d-.1),r.uniform(.006,.02),r.uniform(-.8,.8),.3) for _ in range(int(d*22))]
for k,g in(('s05',1),('s08',.8)):
    rainb(S[k+'a'],1.5); add(wind(1.7,1,250,1600),S[k+'b']-.05,.10*g,.2); add(wind(1.9,1,200,700),S[k+'c']-.05,.07*g,-.2)
    for q in range(6): add(bp(nz(.05),2500,8000)*np.exp(-tt(.05)/.012),S[k+'b']+.2+q*.2+r.uniform(0,.1),.018,r.uniform(-.6,.6),.3)
    for j,s in enumerate('abc'): add(click(1-.05*j),S[k+s]+.02,.085*g,-.3,.5); add(ignite(),S[k+s]+.05,.06*g,-.3,.4)
# s06 morning
q=S['s06']+.2
while q<S['s07']-.7: add(bird(0),q,.045*r.uniform(.4,1),r.uniform(-.7,.8),.9); q+=r.uniform(.6,1.5)
for i in range(5): add(step('path'),S['s06']+.03+i*.646,.09+.01*i,-.1,.3); add(modal([310,520],[.05,.03],[.3,.2],.2),S['s06']+.2+i*.646,.02,-.2,.2)
add(cloth(.6),S['s06']+2.6,.07,-.1); add(cloth(.6),S['s06']+4.2,.06,-.1); add(breath(1.0,False),S['s06']+3.4,.04,-.1)
# s07
add(cloth(.6),S['s07']+.1,.06,.1); lamp(S['s07']+.55,.95); add(flame(3.4,1),S['s07']+.7,.05,-.3,.1); add(breath(1.2,False),S['s07']+2.7,.05,.1)
add(breath(1.3,False),S['s08c']+.6,.04,.1)
# s09 the flame dies
a=S['s09']; add(flame(1.5,1),a,.06,0,.1)
for q in(1.5,1.74,2.0,2.24): add(bp(nz(.12),400,3500)*np.exp(-tt(.12)/.03),a+q,.09,0,.4)
add(ignite()[::-1][:int(.4*SR)]*env(int(.4*SR),.2,.05),a+2.1,.05,0,.4); add(bp(nz(.9),500,2400,1)*np.exp(-tt(.9)/.25),a+2.46,.05,0,.6)
add(breath(1.3,False),a+.9,.035,-.3); add(wind(S['s12']-a-2.2,1,130,520),a+2.4,.075,.1)
# s10 snow steps stop
for i in range(4): add(step('snow'),S['s10']+.05+i*.79,.17+.015*i,-.15,.2)
add(thud(80,.06),S['s10']+3.75,.05,-.1,.2)
# s11 silence, breath, heart
add(breath(.55),S['s11']+1.25,.07,0)
for q in(1.9,2.75,3.55,4.25): add(thud(52,.08),S["s11"]+q,.055,0,.1); add(thud(46,.08),S['s11']+q+.21,.035,0,.1)
add(breath(.4,False),S['s11']+2.6,.045,0); add(breath(.45),S['s11']+4.1,.07,0)
for i in range(3): add(step('snow'),S['s11']+4.35+i*.2,.13,.1*i,.2)
# s12 door, slow breathing
add(click(.55),S['s12']+.02,.10,.6,.6); f=np.interp(tt(.75),[0,.4,.75],[330,460,390]); add(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*bp(nz(.75),300,1800)*env(int(.75*SR),.2,.3),S['s12']+.12,.055,.6,.6)
add(breath(1.1),S['s12']+.75,.075,0); add(breath(1.4,False),S['s12']+1.75,.085,0)
# s13
tuck(S['s13']); add(breath(1.2,False),S['s13']+3.0,.045,-.3); add(wind(S['end']-S['s13']+1.5,1,130,480),S['s13'],.03,.1)
# s14
a=S['s14']; lamp(a+.55,1.1); add(flame(S['end']-a-.4,1),a+.7,.055,0,.1); add(cloth(.7),a+.9,.08,.3); add(thud(88,.05),a+1.1,.07,.3,.3); add(thud(88,.05),a+1.5,.07,.2,.3)
add(breath(.6),a+1.9,.065,-.3); add(cloth(.8),a+2.6,.09,0); add(breath(.45),a+3.2,.04,.3); add(breath(1.3,False),a+3.7,.065,.2)
# s15
a=S['s15']; add(cloth(.8),a+.5,.06,0); add(breath(1.1),a+2.0,.045,-.1); add(breath(1.7,False),a+3.2,.06,-.1)
finish(TOT+2)
