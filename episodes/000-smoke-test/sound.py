from sfxlib import *
T=5.8; start(T); addst(bed(T,900,7500,.034)+bed(T,250,900,.028),0,.1)
for q in np.arange(.1,T-1,.05): add(drop(),q,r.uniform(.004,.02),r.uniform(-.8,.8),.3)
for i in range(6): add(bp(nz(.16),200,1800)*np.exp(-tt(.16)/.03),.3+i*.23,.1,.7-.1*i,.4)
add(cloth(.6),1.5,.1); add(breath(.7),2.9,.06); finish(T)
