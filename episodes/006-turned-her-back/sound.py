from sfxlib import *
D=[('s01',2.2),('s02',2.6),('s03',1.8),('s04',3.8),('s05',2.6),('s06',3.0),('s07',2.0),('s08',2.1),('s09',2.6),('s10',3.2),('s11',3.0),('s12',4.0),('s13',3.2),('s14',3.0),('s15',2.6),('s16',2.0),('s17',4.0),('s18',6.0)]
S={};t=0
for n,d in D: S[n]=t; t+=d
S['end']=t; TOT=t; start(TOT+2)
def at(s,x): return S[s]+x
def drum(p=1,soft=False):
    """one single big drum beat, never a rhythm or a tune; soft = how it feels through a balloon"""
    q=tt(1.1); f=78*p; x=np.sin(2*np.pi*np.cumsum(f*(1+.55*np.exp(-q/.028)))/SR)*np.exp(-q/.26)+.35*np.sin(2*np.pi*f*1.62*q)*np.exp(-q/.11)+.16*np.sin(2*np.pi*f*2.35*q)*np.exp(-q/.07)
    if not soft: x+=bp(nz(1.1),300,2400)*np.exp(-q/.012)*.55
    else: x=bp(x,None,170)*1.1
    return x
def step(f=105): d=.26; q=tt(d); return bp(nz(d),300,2200)*np.exp(-q/.022)*.6+.5*thud(f,.04)[:len(q)]
def clack(p=1): return modal([880*p,2050*p,3400*p],[.035,.02,.012],[.7,.4,.2],.25,.003)
def coin(p=1): return modal([3150*p,5230*p,7900*p],[.13,.09,.05],[.5,.35,.2],.5)
def rubber(d=.4):
    q=tt(d); n=len(q); f=r.uniform(330,420)*(1+.35*np.sin(np.pi*q/d)); ph=np.cumsum(f*(1+.04*bp(nz(d),None,30)*6))/SR; return bp(((ph%1)<.3).astype(float)-.3,500,2600)*np.sin(np.pi*q/d)**1.5*.5
def bang(): q=tt(.5); return bp(nz(.5),200,9000)*np.exp(-q/.018)*1.6+np.sin(2*np.pi*150*q*(1+.8*np.exp(-q/.01)))*np.exp(-q/.04)*1.1
# ---- the passage: a low quiet hum, far trains; almost nothing after the bang
b0=S['s09']; b1=S['s16']
addst(bed(b0+.1,60,420,.016,.5,.05),0); addst(bed(b0+.1,500,2400,.0045,.5,.05),0)
addst(bed(b1-b0+.4,60,300,.0045,.5,.6),b0); addst(bed(TOT+2-b1,60,420,.014,.8,2),b1); addst(bed(TOT+2-b1,500,2400,.0040,.8,2),b1)
def steps(s,x0,x1,dt,g,pan,f=105):
    for i,x in enumerate(np.arange(x0,x1,dt)): add(step(f*r.uniform(.94,1.06)),at(s,x),g*r.uniform(.8,1.1),pan+.05*(-1)**i,.8)
# drum beats exactly where the sticks touch the skin
for s,H,g in(('s01',(.02,.62,1.26,1.9),.34),('s02',(.5,1.15,1.8,2.45),.28),('s04',(3.5,),.20),('s05',(.35,1.1,1.85),.28)):
    for x in H: add(drum(r.uniform(.97,1.03)),at(s,x),g,0,.45)
steps('s01',.3,2.1,.43,.035,.6); steps('s02',.1,2.6,.36,.07,.5); steps('s03',.05,1.75,.38,.12,.35); steps('s03',.2,1.75,.42,.10,-.45,120)
add(drum(1.0),at('s03',.45),.14,.0,.6); add(drum(1.0),at('s03',1.2),.14,.0,.6)
add(breath(.8,False),at('s02',1.9),.05)
# s04 she comes, he hopes, she turns round
add(step(130),at('s04',.05),.08,.2); add(breath(.5),at('s04',.5),.035); add(cloth(.7),at('s04',1.4),.10,.2); add(step(130),at('s04',1.6),.06,.2); add(step(130),at('s04',1.9),.06,.2); add(cloth(.7),at('s04',2.1),.12,.1); add(thud(90,.06),at('s04',2.85),.12,.1); add(rubber(.35),at('s04',2.7),.05,-.2)
add(rubber(.45),at('s05',.6),.06,-.2); add(breath(1.0),at('s05',1.1),.03)
# s06 the stick falls
add(cloth(.5),at('s06',.2),.08,.2); add(clack(.9),at('s06',1.33),.22,.5,.6); add(clack(1.1),at('s06',1.62),.10,.5,.6); add(clack(1.2),at('s06',1.78),.05,.5,.6); add(breath(.9,False),at('s06',2.1),.05)
add(cloth(.8),at('s07',.8),.12,0); add(breath(.8),at('s07',1.0),.07)
# s08 harder and harder, then the bang
for i,x in enumerate((.34,.67,1.0,1.28)): add(drum(1.0+.02*i),at('s08',x),.30+.045*i,0,.45)
add(bang(),at('s08',1.5),.62,-.1,.9); add(drum(1.0),at('s08',1.5),.2,0,.4)
# s09 they gasp and land on their feet; small pieces of rubber
for p in(-.6,.6): add(breath(.35),at('s09',.02),.09,p,.5); add(step(90),at('s09',.33),.13,p,.6); add(cloth(.4),at('s09',.05),.08,p)
for x in(.9,1.1,1.25,1.4): add(modal([700*r.uniform(.8,1.3)],[.012],[.5],.1,.004),at('s09',x),.05,-.4,.5)
# s10 to s12 nearly silent
add(cloth(.6),at('s10',1.0),.05,0); add(breath(.9,False),at('s10',2.2),.03)
add(cloth(.5),at('s11',.1),.05); add(clack(1.0),at('s11',.917),.24,.1,.7); add(clack(1.03),at('s11',1.417),.26,.1,.7); add(breath(.7),at('s11',2.1),.04)
add(breath(1.0),at('s12',.2),.05); add(breath(1.3,False),at('s12',1.9),.05)
# s13 her palm
add(cloth(.6),at('s13',.05),.07,.3); add(step(135),at('s13',.25),.05,.3); add(drum(1.1,True),at('s13',.93),.10,.2,.3); add(breath(.7),at('s13',1.9),.03,-.2)
# s14 three soft beats, the scrap dances
for x in(.75,1.65,2.25): add(drum(.95,True),at('s14',x),.40,0,.35); add(modal([900],[.01],[.5],.1,.003),at('s14',x+.42),.05,-.2,.3)
add(drum(.95,True),at('s15',.30),.36,0,.35); add(breath(1.0),at('s15',.35),.05,.1); add(drum(.95,True),at('s15',1.5),.32,0,.35); add(breath(1.0,False),at('s15',1.6),.035,.1)
# s16 his last coins
add(cloth(.5),at('s16',.1),.08,.1)
for x,p in((.72,1.0),(.84,1.12),(.95,.93),(1.08,1.05)): add(coin(p),at('s16',x),.09,.1,.5)
add(cloth(.5),at('s16',1.2),.07,.1)
# s17 a new one
add(rubber(.35),at('s17',.35),.05,-.2); add(cloth(.6),at('s17',.3),.07,-.3); add(breath(.5),at('s17',.8),.06,.3); add(cloth(.5),at('s17',1.5),.07,.3); add(rubber(.45),at('s17',2.05),.07,.2); add(rubber(.35),at('s17',2.9),.04,.2)
# s18 calm single beats, like a heart
for x in(.5,2.0,3.5,5.0): add(drum(1.0),at('s18',x),.18,0,.5); add(drum(1.0,True),at('s18',x),.22,0,.35)
add(rubber(.3),at('s18',.9),.03,-.4); add(breath(1.3),at('s18',1.1),.03,-.4); add(breath(1.3,False),at('s18',2.6),.035,.3); add(breath(1.3),at('s18',3.9),.025,0)
finish(TOT+1.17)
x=wavfile.read('sfx.wav')[1].astype(float)/32768
for n,d in D+[('end',1)]:
    y=x[int(S[n]*SR):int((S[n]+d)*SR)]; print(n,'rms %.1f peak %.2f'%(20*np.log10(np.sqrt((y**2).mean())+1e-9),np.abs(y).max()))
