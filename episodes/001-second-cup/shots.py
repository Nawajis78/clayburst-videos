from world import *
import sys,time
A=(-.95,-.45,TZ); B=(.05,-.45,TZ); FAR=(1.35,-.3,TZ)
ML=(-2.6,.45,1.5); WL=(2.6,.45,1.5); MY=.8
def rain(t,on):
    r=random.Random(int(t*12)+5)
    for o in RI:
        show(o,on); 
        if on: o.location=(r.uniform(-3.5,4.5),r.uniform(5.9,9.5),r.uniform(2.2,7.6)); o.scale=(1.2,1.2,r.uniform(1.4,3)); o.rotation_euler=(0,.12,0)
def blink(t,at,base): 
    for a in at:
        d=abs(t-a)
        if d<.17: return max(base,1-d/.17*.6)
    return base
def reset(t):
    MAN.show(True); WOM.show(False); rain(t,False); clock(7.1); show(STREAM.o,False)
    KET.location=(.35,.72,TZ); KET.rotation_euler=(0,0,.25); C1.location=A; C2.location=B; C1.rotation_euler=(0,0,-2.4); C2.rotation_euler=(0,0,-.6)
    tea(T1,.95); tea(T2,.95); steam(0,(0,0,0),t,0); steam(1,(0,0,0),t,0)
def top(p,l=.95): return (p[0],p[1],p[2]+.15+.42*l)
def man(t,**k):
    d=dict(loc=ML,yaw=MY,hands=[(-2.35,-.75,TZ+.2),(-1.35,-.05,TZ+.2)],hrot=[(0,0,.9),(0,0,1.1)],lid=.32,brow=(0,.4)); d.update(k); MAN.pose(**d)
def wom(t,**k):
    d=dict(loc=WL,yaw=-MY,lid=.08,brow=(.2,.5)); d.update(k); WOM.pose(**d)
def kettle(tip,phi):
    c,s=math.cos(phi),math.sin(phi); x,z=.80,.636; KET.rotation_euler=(0,phi,0); KET.location=(tip[0]-(x*c+z*s),tip[1],tip[2]-(-x*s+z*c)); bpy.context.view_layer.update()
    return KET.matrix_world@Vector((0,0,1.35))
def pour(t):          # 1: two cups
    mood('dawn'); camera(kf(t,(0,(1.0,-6.2,4.15)),(7,(.75,-5.7,3.95))),(-.45,-.35,2.85),62,.3,focus=(-.45,-.6,2.75))
    tipx=kf(t,(0,A[0]-.35),(.7,A[0]-.06),(2.9,A[0]-.06),(3.7,B[0]-.06),(6,B[0]-.06)); ph=kf(t,(.3,.05),(.9,.5),(2.6,.52),(3.0,.18),(3.6,.18),(4.1,.5),(5.8,.52),(6.3,.1))
    tz=kf(t,(0,TZ+1.35),(.8,TZ+1.22),(5.9,TZ+1.22),(6.6,TZ+1.5)); h=kettle((tipx,-.45,tz),ph)
    l1=kf(t,(.95,0),(2.75,.95)); l2=kf(t,(4.15,0),(5.95,.95)); tea(T1,l1); tea(T2,l2)
    for a,b,l,C in((.95,2.75,l1,A),(4.15,5.95,l2,B)):
        if a<=t<b: show(STREAM.o,True); STREAM.set([(tipx+.02,-.45,tz-.02),(C[0]+.05,-.45,tz-.2),(C[0]+.05,-.45,TZ+.14+.42*l)],[.05,.04,.045])
    steam(0,top(A),t,kf(t,(1.5,0),(3,1))); steam(1,top(B),t,kf(t,(4.8,0),(6.3,1)))
    man(t,hands=[(-2.5,-.3,TZ+.2),tuple(h)],hrot=[(0,0,.9),(.3,0,1.4)],head=(-.1,-.25,0),look=(0,-.3))
def place(t,m='dawn',hr=7.2):          # 2: wide, slides the cup across
    mood(m); clock(hr+t*.004); camera(kf(t,(0,(.1,-12.2,5.0)),(6.5,(.1,-11.4,4.8))),(0,.9,3.75),42,.5,focus=(-1.2,0,3.4))
    x=kf(t,(1.2,B),(3.0,FAR)); C2.location=x; steam(0,top(A),t,1); steam(1,top(x),t,1)
    reach=kf(t,(.2,(-1.35,-.05,TZ+.2)),(1.1,(B[0]-.5,B[1]+.12,TZ+.32)),(3.0,(FAR[0]-.5,FAR[1]+.12,TZ+.32)),(3.6,(FAR[0]-.6,FAR[1]+.1,TZ+.4)),(4.8,(-1.35,-.05,TZ+.2)))
    man(t,lean=kf(t,(.3,0),(2.8,.26),(3.6,.26),(5,0)),hands=[(-2.35,-.75,TZ+.2),reach],hrot=[(0,0,.9),(0,0,1.5)],head=(kf(t,(0,.0),(1.5,.15),(5.2,.35)),kf(t,(0,-.2),(4.2,-.15),(5.4,.12)),0),look=(.2,kf(t,(0,-.25),(4,-.15),(5.4,.15))),lid=blink(t,(4.3,),.3))
def photo(t,m='dawn',d=4.2):
    mood(m); camera(kf(t,(0,(2.4,-2.2,4.9)),(d,(2.75,-1.2,5.0))),(3.65,3.4,5.22),62,.4); C2.location=FAR
    man(t)
def face(t):           # 4
    mood('dawn'); C2.location=FAR; camera(kf(t,(0,(1.6,-5.0,4.2)),(5,(1.35,-4.45,4.2))),(-2.42,.3,4.05),72,.3,focus=(-2.2,-.1,4.2))
    steam(0,top(A),t,.9)
    man(t,head=(kf(t,(1.6,.42),(2.6,.12)),kf(t,(1.5,.16),(2.8,-.24)),kf(t,(1.5,0),(3,.05))),look=(kf(t,(1.4,.3),(2.2,.1)),kf(t,(1.4,.22),(2.3,-.38))),lid=blink(t,(.9,3.6),kf(t,(1.5,.24),(2.6,.5))),brow=(kf(t,(0,.35),(2.6,-.05)),kf(t,(0,.5),(2.5,.95))),low=.1,breath=kf(t,(1.5,0),(2.4,.02),(3.6,-.015)))
def cold(t):           # 5: a day passes over the second cup
    u=max(0,int((t-1.5)/4.0*13)/13) if t>=1.5 else 0
    if u<.5: mood('dawn','noon',ease(u*2))
    else: mood('noon','dusk',ease(u*2-1))
    SUN.rotation_euler=(Vector((0,0,2))-Vector((9-18*u,14,11.5-abs(u-.5)*5))).to_track_quat('-Z','Y').to_euler()
    C2.location=FAR; camera((2.9,-4.9,3.75),(1.15,-.1,2.8),66,.28,focus=(1.35,-.6,2.75)); steam(1,top(FAR),t,kf(t,(.4,1),(2.6,0))); tea(T1,.05); man(t,head=(.1,-.1,0)); MAN.show(False)
def again(t,m):        # 6: the same gesture, another day
    mood(m); camera((2.9,-4.9,3.75),(1.15,-.1,2.8),66,.28,focus=(1.35,-.6,2.75)); x=kf(t,(0,(.45,-.4,TZ)),(.85,FAR)); C2.location=x; C1.location=(-1.3,-.3,TZ); steam(1,top(x),t,.9)
    man(t,lean=.26,hands=[None,kf(t,(0,(x[0]-.5,x[1]+.12,TZ+.32)),(.85,(FAR[0]-.5,FAR[1]+.12,TZ+.32)),(1.6,(FAR[0]-1.6,FAR[1]+.2,TZ+.5)))],hrot=[None,(0,0,1.5)],head=(.1,-.2,0))
def flash(t,ts):
    f=0
    for a in ts:
        for d,g in((0,1),(.09,.25),(.17,.8),(.25,.35),(.33,.12)):
            if abs(t-a-d)<.042: f=max(f,g)
    return f
OUTP=(.35,5.15,2.35)
def shiver(t): return .024*(1 if int(t*12)%2 else -1) if (t%1.5)<.62 else 0
def arrive(t):         # 7
    mood('storm'); clock(7.6); rain(t,True); C2.location=FAR; steam(1,top(FAR),t,.5); steam(0,top(A),t,.8)
    camera(kf(t,(0,(-.3,-10.6,4.7)),(7,(0,-9.4,4.6))),(.05,.9,3.9),42,.5,focus=(-1.2,.6,3.6))
    WOM.show(True); WOM.wet(True); x=kf(t,(2.0,3.6),(3.3,OUTP[0])); bob=.09*abs(math.sin(t*9)) if 2<t<3.3 else 0
    wom(t,loc=(x+shiver(t)*(t>3.3),OUTP[1],OUTP[2]+bob),yaw=kf(t,(2.8,-1.2),(3.8,-.15)),head=(0,kf(t,(3.3,0),(4.2,-.25)),0),look=(0,-.2),hands=[(x+.3,OUTP[1]-.62,3.75),(x-.2,OUTP[1]-.66,3.65)])
    man(t,head=(kf(t,(3.6,.15),(4.8,1.25)),kf(t,(3.6,-.22),(4.8,.1)),0),look=(kf(t,(3.4,0),(3.9,.55)),kf(t,(3.4,-.25),(3.9,.1))),lid=blink(t,(1.5,5.8),kf(t,(3.4,.42),(4.2,.12))),brow=(kf(t,(3.6,0),(4.6,.6)),.4))
def window(t):         # 8
    mood('storm'); rain(t,True); WOM.show(True); WOM.wet(True)
    camera(kf(t,(0,(.05,-1.9,4.55)),(4.5,(.1,-1.3,4.55))),(.32,5.1,4.62),50,.3,focus=(.35,4.6,4.8)); s=shiver(t)
    man(t); MAN.show(False)
    wom(t,loc=(OUTP[0]+s,OUTP[1],OUTP[2]),yaw=-.15,head=(kf(t,(0,.0),(1.6,-.4),(2.7,-.4),(3.4,.05)),kf(t,(0,-.3),(1.4,.05),(2.8,.0),(3.6,-.32)),s*2),look=(kf(t,(.8,0),(1.3,-.4),(2.7,-.4),(3.2,.0)),kf(t,(0,-.3),(1.3,.15),(2.8,.0),(3.4,-.35))),lid=blink(t,(1.1,3.2),.06),brow=(.2,.9),hands=[(OUTP[0]+.26+s,OUTP[1]-.78,3.95+s),(OUTP[0]-.2+s,OUTP[1]-.82,3.85-s)],hrot=[(.8,0,.9),(.8,0,-.9)])
def decide(t):         # 9: window -> cup -> photograph
    mood('storm'); rain(t,True); C2.location=FAR; steam(0,top(A),t,.6)
    camera(kf(t,(0,(1.6,-5.0,4.2)),(5.5,(1.2,-4.2,4.2))),(-2.42,.3,4.05),72,.3,focus=(-2.2,-.1,4.2))
    man(t,head=(kf(t,(1.1,.95),(1.9,.3),(2.9,.3),(3.7,.5)),kf(t,(1.1,.08),(1.9,-.22),(2.9,-.22),(3.7,.17)),kf(t,(3.5,0),(4.6,.07))),look=(kf(t,(1.0,.4),(1.5,.25),(2.8,.25),(3.2,.3)),kf(t,(1.0,.05),(1.5,-.35),(2.8,-.35),(3.2,.22))),lid=blink(t,(1.3,2.9,4.6),kf(t,(0,.15),(1.8,.42),(3.4,.1))),brow=(kf(t,(0,.4),(1.8,0),(3.6,.6),(5,.35)),kf(t,(0,.6),(3.6,1.0),(5,.35))),low=kf(t,(3.8,0),(4.8,.12)),breath=kf(t,(3.4,0),(4.2,.03),(5.2,0)))
def take(t):           # 10: the cup leaves its place
    mood('storm'); rain(t,True); camera((2.9,-4.9,3.75),(1.15,-.1,kf(t,(1.4,2.8),(3.2,3.0))),66,.28,focus=(1.35,-.6,2.75))
    p=kf(t,(1.5,FAR),(3.1,(FAR[0]-.35,.6,TZ+2.6))); C2.location=p; steam(1,top(p),t,.7)
    h=kf(t,(.1,(-.8,.3,TZ+.7)),(1.1,(FAR[0]-.44,FAR[1]-.08,TZ+.36))) if t<1.5 else (p[0]-.44,p[1]-.08,p[2]+.36)
    man(t,lean=.3,hands=[None,h],hrot=[None,(0,0,1.35)])
def offer(t):          # 11
    mood('storm','warm',.4); rain(t,True); WOM.show(True); WOM.wet(True); s=shiver(t)*(t<1.6)
    camera(kf(t,(0,(.05,-1.5,4.55)),(4.6,(.12,-1.0,4.55))),(.32,5.1,4.55),50,.3,focus=(.35,4.6,4.8))
    c=kf(t,(.4,(-.9,2.7,2.3)),(1.7,(-.28,3.35,3.42))); C2.location=c; C2.rotation_euler=(0,0,2.9); steam(1,top(c),t,.9)
    MAN.show(True); MAN.pose(loc=(-6,-30,0),hands=[None,(c[0]-.42,c[1]-.1,c[2]+.32)],hrot=[None,(0,0,-1.2)],sh=[None,(-1.9,1.3,2.0)])
    k=kf(t,(2.9,0),(4.0,1)); g=(c[0]+.42,c[1]+.35,c[2]+.35)
    hb=(OUTP[0]-.35,OUTP[1]-.7,3.8); hd=tuple(a+(b-a)*k for a,b in zip(hb,g))
    wom(t,loc=(OUTP[0]+s,OUTP[1],OUTP[2]),yaw=-.12,head=(kf(t,(1.2,.05),(1.9,-.15)),kf(t,(1.2,-.32),(1.9,-.12),(2.5,-.1),(3.2,.06)),0),look=(kf(t,(1.0,0),(1.4,-.3),(2.4,-.3),(2.8,-.05)),kf(t,(1.0,-.35),(1.4,-.45),(2.4,-.4),(2.8,.05))),lid=blink(t,(2.45,),kf(t,(1,.22),(1.6,.0),(3.6,.1))),brow=(kf(t,(1,.1),(1.7,.9)),kf(t,(1,.9),(3.6,.55))),low=kf(t,(2.9,0),(3.8,.45)),hands=[hd,(OUTP[0]+.32+s,OUTP[1]-.66,3.75)],hrot=[(.4,0,.3),(.8,0,.9)])
def together(t):       # 12
    mood('warm'); clock(8.3); rain(t,True); WOM.show(True); WOM.wet(False)
    camera(kf(t,(0,(.05,-9.6,4.5)),(8.5,(.1,-11.6,4.9))),(.05,.9,kf(t,(0,3.75),(8.5,3.85))),42,.5,focus=(0,-.1,3.6))
    q=kf(t,(2.6,0),(3.6,1),(4.9,1),(5.9,0)); w=kf(t,(2.9,0),(3.9,1),(5.2,1),(6.2,0))
    c1=(-1.45-.33*q,-.35-.05*q,TZ+1.02*q); C1.location=c1; C1.rotation_euler=(Matrix.Rotation(-.5*q,3,'Y')@Matrix.Rotation(-2.4,3,'Z')).to_euler(); c2=(1.45+.33*w,-.35-.05*w,TZ+.92*w); C2.location=c2; C2.rotation_euler=(Matrix.Rotation(.5*w,3,'Y')@Matrix.Rotation(-.7,3,'Z')).to_euler()
    steam(0,top(c1),t,.8*(1-q)); steam(1,top(c2),t,.8*(1-w)); KET.location=(.1,.75,TZ); KET.rotation_euler=(0,0,.3)
    nod=.1*math.sin((t-6.6)*6.283)*(6.6<t<7.6)
    man(t,lean=.05*q,hands=[(c1[0]-.36,c1[1]-.12,c1[2]+.3),(c1[0]+.1,c1[1]+.38,c1[2]+.3)],hrot=[(0,0,.2),(0,0,1.9)],head=(kf(t,(0,.3),(2.5,.3),(3.4,.05),(5.6,.05),(6.4,.32)),kf(t,(0,0),(2.6,0),(3.5,-.2),(5,-.2),(6,.02))+nod,.03),look=(kf(t,(2.4,.3),(3.2,0),(5.4,0),(6,.3)),kf(t,(2.4,0),(3.2,-.3),(5.4,-.2),(6,0))),lid=blink(t,(1.4,7.2),kf(t,(2.8,.22),(3.6,.6),(5,.6),(5.8,.25))),low=.15,brow=(.35,.2))
    wom(t,hands=[(c2[0]-.1,c2[1]+.38,c2[2]+.3),(c2[0]+.36,c2[1]-.12,c2[2]+.3)],hrot=[(0,0,-1.9),(0,0,-.2)],head=(kf(t,(0,-.05),(1.5,-.3),(3,-.05),(5.8,-.05),(6.7,-.32)),kf(t,(0,-.22),(1.5,0),(3,-.05),(3.9,-.22),(5.2,-.2),(6.4,.02)),0),look=(kf(t,(1,0),(1.6,-.12),(2.8,0),(5.8,0),(6.3,-.12)),kf(t,(1,-.35),(1.6,0),(2.8,-.3),(5.8,-.2),(6.3,0))),lid=blink(t,(1.2,6.4),kf(t,(3,.15),(3.8,.55),(5.3,.55),(6,.18))),low=.15,brow=(.3,.35))
def last(t):           # 13: both cups, finally empty
    mood('dawn'); C1.location=(.05,-.35,TZ); C2.location=(1.05,-.4,TZ); C1.rotation_euler=(0,0,-2.6); C2.rotation_euler=(0,0,-.5); tea(T1,.05); tea(T2,.05); KET.location=(-1.3,.7,TZ)
    man(t); MAN.show(False); camera(kf(t,(0,(1.2,-4.2,4.75)),(5.5,(1.1,-4.9,5.0))),(.55,-.15,2.75),58,.3,focus=(.6,-.6,2.75))
SHOTS=[('s01',pour,6.8),('s02',place,6.4),('s03',photo,3.8),('s04',face,4.8),('s05',cold,5.5),
 ('s06a',lambda t:again(t,'grey'),1.5),('s06b',lambda t:again(t,'noon'),1.4),('s06c',lambda t:again(t,'dusk'),1.6),
 ('s07',arrive,6.6),('s08',window,4.5),('s09',decide,5.4),('s10',take,3.3),('s11',offer,4.6),('s12',together,8.4),('s13',last,5.2)]
def frame(i,t,out):
    name,f,d=SHOTS[i]; SUN.rotation_euler=(Vector((0,0,2))-Vector((5,14,11.5))).to_track_quat('-Z','Y').to_euler()
    reset(t); f(t); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='test':
        w=int(sys.argv[2]); setup(w,w*9//16,int(sys.argv[3]))
        for a in sys.argv[4:]:
            i,t=a.split(':'); t0=time.time(); frame(int(i),float(t),f'/home/claude/film/t_{int(i):02d}_{t}.jpg'); print('FR',a,round(time.time()-t0,1),flush=True)
