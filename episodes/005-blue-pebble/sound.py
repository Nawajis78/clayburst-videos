from sfxlib import *
D=[('s01',3.6),('s02',3.6),('s03',3.2),('s04',3.3),('s05',3.0),('s06',3.5),('s07',2.6),('s08',3.2),('s09',3.2),('s10',3.4),('s11',4.0),('s12',3.0),('s13',3.4),('s14',3.0),('s15',4.2),('s16',3.4),('s17',6.0)]
S={};t=0
for n,d in D: S[n]=t; t+=d
S['end']=t; TOT=t; start(TOT+2)
def at(s,x): return S[s]+x
def lap(d=1.3):
    """a small wave against wood"""
    n=int(d*SR); q=tt(d); e=np.sin(np.pi*np.clip(q/d,0,1)**.55)**2; x=bp(nz(d),220,1500)[:n]*e*.55
    for _ in range(int(d*9)):
        a=int(r.uniform(.1,d-.15)*SR); L=int(.08*SR); w=np.arange(L)/SR; f=r.uniform(320,800); x[a:a+L]+=np.sin(2*np.pi*(f*w+f*2.6*w*w))*np.exp(-w/r.uniform(.01,.022))*r.uniform(.05,.22)
    return x
def dip(): d=.75; q=tt(d); return bp(nz(d),350,2600)*np.sin(np.pi*np.clip(q/d,0,1)**.4)**2*.8+.25*lap(d)
def creak(d=.5,f=190):
    q=tt(d); n=len(q); p=np.cumsum(f*(1+.25*np.sin(2*np.pi*q/d*.6)+.05*bp(nz(d),None,12)*8))/SR; s=((p%1)<.12).astype(float); return bp(s,300,2200)*np.sin(np.pi*q/d)**1.2*.5
def pebble(p=1): return modal([1650*p,3320*p,5200*p],[.03,.02,.012],[.6,.4,.2],.3)+.25*thud(210,.03)[:int(.3*SR)]
def glass(p=1): return modal([2150*p,4380*p,6900*p,9100*p],[.16,.10,.06,.03],[.5,.35,.2,.1],.7)+.25*np.pad(pebble(p),(0,int(.7*SR)-int(.3*SR)))
def plop(f=420): d=.35; q=tt(d); return np.sin(2*np.pi*(f*q+f*1.6*q*q))*np.exp(-q/.05)*.8+bp(nz(d),700,4200)*np.exp(-q/.045)*.45
def step(): d=.26; q=tt(d); return bp(nz(d),250,1700)*np.exp(-q/.03)*.7+.7*thud(98,.045)[:len(q)]
# ---- the river is always there, quiet; wider and airy in the wide shots
addst(bed(TOT+2,90,700,.011,1.2,2),0); addst(bed(TOT+2,900,3600,.0035,1.2,2),0)
for s in('s03','s09','s17'): addst(bed(dict(D)[s]+.3,300,1800,.008,.3,.3),max(0,S[s]-.1))
# waves against the boat (fewer in the silent moments)
for s,x in(('s01',.3),('s01',2.5),('s02',.6),('s02',2.6),('s04',.2),('s04',2.0),('s05',1.5),('s08',.3),('s08',2.1),('s09',1.3),('s10',.5),('s10',2.3),('s11',.0),('s12',2.1),('s13',2.0),('s14',1.4),('s15',2.9),('s16',1.9)): add(lap(r.uniform(1.1,1.6)),at(s,x),.045,r.uniform(-.4,.4),.3)
# birds: morning, day, evening, never in the rain
for s,x,g in(('s01',.9,.018),('s02',.2,.022),('s02',2.3,.016),('s03',.8,.026),('s03',2.2,.018),('s05',.5,.022),('s08',1.3,.02),('s13',2.6,.014),('s14',.9,.018),('s15',3.1,.022),('s17',.9,.024),('s17',2.6,.02),('s17',4.1,.014)): add(bird(0),at(s,x),g,r.uniform(-.7,.7),.7)
# s01 the stone in the palm
add(cloth(.9),.15,.10,.3); add(pebble(.8),1.88,.15,0,.4); add(cloth(.5),2.1,.06,.3)
# s02
add(cloth(.6),at('s02',1.5),.10,-.2); add(pebble(.8),at('s02',2.1),.06,-.2); add(breath(.7),at('s02',1.9),.035,.3); add(cloth(.6),at('s02',2.4),.09,0); add(creak(.5,150),at('s02',2.9),.05,-.3)
# rowing
def row(s,d,T,g,ph=.25):
    x=ph*T
    while x<d-.3: add(creak(.45,r.uniform(150,190)),at(s,max(0,x-.35)),g*.45,-.15); add(dip(),at(s,x),g,.15,.3); [add(drop(),at(s,min(d,x+.8+.09*k)),g*.18,.2) for k in range(3)]; x+=T
row('s03',3.2,1.9,.11); row('s06',1.7,1.55,.17); row('s17',5.2,2.0,.12)
# s04 stones into the jar
add(glass(.9),at('s04',.55),.14,0,.4)
for k,(x,p) in enumerate(((1.1+.32,1.15),(1.8+.32,1.0),(2.5+.32,1.3))): add(glass(p),at('s04',x),.13,.05,.35); add(pebble(p),at('s04',x+.06),.09,.05)
# s05 three pebbles, then they fall
add(cloth(.6),at('s05',.1),.06,.3); add(pebble(1.0),at('s05',1.05),.10); add(creak(.5,140),at('s05',1.9),.09,-.2); add(lap(.9),at('s05',1.8),.09)
for x,p,g in((2.28,.9,.13),(2.36,1.2,.11),(2.47,1.05,.12),(2.62,1.3,.05)): add(pebble(p),at('s05',x),g,.05); 
add(wood(.05,190),at('s05',2.3),.10)
# s06 s07 rain
RD=3.5+2.6; addst(bed(RD+.3,700,6500,.027,.25,.35),S['s06']-.05); addst(bed(RD+.2,180,800,.022,.25,.3),S['s06'])
for _ in range(150): add(drop(),S['s06']+r.uniform(0,RD-.05),r.uniform(.008,.03),r.uniform(-.8,.8),.2)
add(thunder(3.5),at('s06',.2),.05,-.3,.5); add(wood(.05,170),at('s06',1.62),.14,.2); add(breath(.6,False),at('s06',1.85),.07,0); add(cloth(.5),at('s06',1.9),.07,0); add(cloth(.5),at('s06',2.9),.08,0)
add(breath(.8),at('s07',.9),.035)
# s08 goodbye
add(cloth(.6),at('s08',.2),.08,-.2); add(pebble(.85),at('s08',1.42),.09,.05); add(cloth(.6),at('s08',1.7),.08,.3); add(creak(.5,145),at('s08',2.5),.05,.3)
# s09 s10 feet on the bridge, far above
for s,d,g in(('s09',3.2,.020),('s10',3.4,.026)):
    for x in np.arange(.1,d-.2,.29): add(step(),at(s,x+r.uniform(-.05,.05)),g*r.uniform(.6,1.1),r.uniform(-.7,.7),.8)
add(breath(1.0,False),at('s10',2.6),.05)
# s11 the jar is emptied
add(cloth(.8),at('s11',.4),.10,-.3)
for i in range(18):
    x=1.0+.085*i; add(glass(r.uniform(.9,1.4)),at('s11',x),.055*r.uniform(.6,1),.1,.3); add(pebble(r.uniform(.8,1.3)),at('s11',x+.02),.06,.1); add(plop(r.uniform(300,560)),at('s11',x+.72),.11*r.uniform(.6,1),.25,.35)
# s12 nearly silent, then the same small sound as in the first picture
add(cloth(.7),at('s12',.6),.05,.3); add(pebble(.8),at('s12',1.73),.15,0,.5)
add(breath(.9),at('s13',1.1),.06); add(cloth(.5),at('s13',1.3),.05)
add(breath(.9,False),at('s14',1.0),.035,.1); add(cloth(.4),at('s14',.6),.04,.1)
add(cloth(.6),at('s15',.3),.06,.3); add(pebble(1.0),at('s15',1.25),.13,0,.5)
add(breath(.8),at('s16',.3),.05); add(breath(1.1,False),at('s16',1.6),.05)
finish(TOT+1.17)
x=wavfile.read('sfx.wav')[1].astype(float)/32768
for n,d in D+[('end',2)]:
    y=x[int(S[n]*SR):int((S[n]+d)*SR)]; print(n,'rms %.1f peak %.2f'%(20*np.log10(np.sqrt((y**2).mean())+1e-9),np.abs(y).max()))
