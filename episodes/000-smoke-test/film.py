from people import *; from fx import *
# smallest possible film: shows every engine feature. A girl waits at a bus stop in the rain, an old man shares his umbrella.
TITLE='The Umbrella'; SIZE=(810,1440)
G=mat('56626b',.6,.6,.3); box(16,8,.3,G,(0,1,-.15),vox=.1); 
for i in range(7): box(2.2,.3,1.1,mat('7b5a4c',.8,.6),(-6.8+i*2.25,4.2,.55),vox=.08); box(2.2,.3,1.1,mat('6d4e42',.8,.6),(-5.7+i*2.25,4.2,1.7),vox=.08)
POST=box(.22,.22,7.5,mat('3a4a4c',.5,.5),(2.1,1.8,3.7)); BULB=blob([(1.5,1.6,7.2,.34)],mat('ffd08a',.4,0,emit=6),vox=.05,lump=0); ON_MOOD.append(lambda m:show(BULB,m['lamp']>50))
LAMP.location=(1.5,.6,6.9)
GIRL=Person(build='slim',skin='9a5c3a',cloth='4f7fae',trim='2f4f70',hair='231815',style='bun',scale=.8); MAN=Person(build='broad',cloth='5d6b4a',trim='46523a',moustache=True,style='cap',hair='4a4f58',scarf='b8452f')
UMB=empty(); lathe([(0,1.0),(.5,.93),(1.1,.68),(1.55,.28),(1.5,.24),(1.0,.6),(0,.9)],mat('c23b3b',.5,.5),parent=UMB); blob(path([(0,0,-2.0,.05),(0,0,1.0,.05)],70),mat('3a2a20',.5,.3),vox=.03,lump=0,parent=UMB)
def reset(t): MAN.show(False); GIRL.show(True); show(UMB,False); rain(True)
def wait(t):
    mood('storm'); camera((0,-11.5,3.4),(0,.5,3.5),52,.5,focus=(-.4,0,3)); s=shiver(t)
    GIRL.pose(loc=(-.9+s,.3,1.1),feet=[(-1.15,.25,0),(-.62,.25,0)],yaw=.15,head=(.1,-.25,0),look=(0,-.2),lid=blink(t,(.8,),.15),brow=(.1,.8))
    MAN.show(True); x=kf(t,(.2,4.2),(1.6,1.0)); MAN.pose(loc=(x,.5,1.4+.06*abs(math.sin(t*9))*(t<1.6)),feet=[(x-.38,.4-.3*math.sin(t*9)*(t<1.6),0),(x+.38,.4+.3*math.sin(t*9)*(t<1.6),0)],yaw=-.5,head=(-.2,-.1,0),hands=[(x-.95,-.3,2.9),None]); show(UMB,True); UMB.location=(x-.95,-.3,4.75); UMB.rotation_euler=(0,kf(t,(1.4,0),(2,-.25)),0)
def close(t):
    mood('storm'); camera((-.5,-5.2,3.3),(-.9,.2,2.95),62,.35,focus=(-.9,-.4,3)); GIRL.pose(loc=(-.9,.3,1.1),yaw=.15,head=(.1,kf(t,(.3,-.3),(1.1,.25)),0),look=(.1,kf(t,(.2,-.3),(.8,.3))),lid=kf(t,(.3,.3),(1,.0)),brow=(kf(t,(.4,0),(1.2,.7)),.7))
SHOTS=[('s01',wait,2.2),('s02',close,1.6)]
GAIN={'s01':1.25,'s02':1.2}; RATE={'s02':8}; ZOOM={'s01':(1,1.06,.45,.5)}; HIDE={'s01':lambda:(MAN.show(False),GIRL.show(False),show(UMB,False)),'s02':lambda:GIRL.show(False)}
