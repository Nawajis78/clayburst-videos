from people import *; from fx import *
SKIN,SKIN2='b9764c','9a5c3a'
WOOD=mat('7a4a2b',.5,.6); WOOD2=mat('5e3822',.55,.6); WALL=mat('6f8f86',.75,.75,.22); WAIN=mat('3f5f5a',.65,.6,.3); FLOOR=mat('4a3226',.6,.6,.3)
CREAM='f1e4c8'; ROSE='c65f63'; MUST='e8a31c'
# --- room
W=dict(x=.15,z0=3.05,z1=6.0,hw=1.3)
def wall(x0,x1,z0,z1): box(x1-x0,.35,z1-z0,WALL,((x0+x1)/2,3.75,(z0+z1)/2),vox=.11,lump=.05,freq=.8,smooth=2)
wall(-9,W['x']-W['hw'],-.2,13); wall(W['x']+W['hw'],9,-.2,13); wall(W['x']-W['hw']-.1,W['x']+W['hw']+.1,-.2,W['z0']); wall(W['x']-W['hw']-.1,W['x']+W['hw']+.1,W['z1'],13)
for i in range(18): box(.96,.16,2.3,WAIN,(-8.2+i*.98,3.52,1.15),vox=.06,lump=.03)
box(18,.24,.2,WAIN,(0,3.48,2.38),vox=.06,lump=.03)
for i in range(9): box(18,1.06,.3,FLOOR,(R.uniform(-.3,.3),3.2-i*1.09,-.15),vox=.09,lump=.04)
FR=mat('efe0c2',.6,.5)
xc=W['x'];hw=W['hw'];zm=(W['z0']+W['z1'])/2;zh=W['z1']-W['z0']
box(.26,.5,zh+.5,FR,(xc-hw,3.62,zm)); box(.26,.5,zh+.5,FR,(xc+hw,3.62,zm)); box(2*hw+.3,.5,.26,FR,(xc,3.62,W['z1'])); box(2*hw+.7,.85,.24,FR,(xc,3.45,W['z0']))
CUR=mat('b9a48a',.8,.6)
for s in(-1,1): blob([p for k in range(4) for p in path([(s*k*.23,.05*(k%2),1.75,.19),(s*(k*.23+.06),.09*(k%2),0,.17),(s*(k*.2+.16),.05,-1.7,.19)],12)],CUR,loc=(xc+s*(hw+.05),3.28,zm+.05),lump=.03)
rod=Tube(WOOD2); rod.set([(xc-hw-1.05,3.25,zm+1.85),(xc+hw+1.05,3.25,zm+1.85)],[.08,.08])
HL=mat('5b7a4a',.8,.6,.2); HL2=mat('3f6150',.8,.6,.2)
blob([(-5,19,-1.5,8,3,5)],HL2,vox=.25,lump=.3,freq=.5); blob([(7,16,-2.0,8,3,5)],HL,vox=.25,lump=.3,freq=.5)
for x,y,z in((-2.6,15,3.0),(-1.0,15.6,3.1),(3.4,14.0,2.6)):
    box(1.3,1,1.5,mat('c9a27e',.7),(x,y,z),vox=.09); blob(path([(x-.8,y,z+.8,.16),(x,y,z+1.5,.2),(x+.8,y,z+.8,.16)])+[(x,y,z+1,.6,.5,.4)],mat('8c4634',.7),vox=.08)
HWIN=[box(.35,.1,.42,mat('ffc65c',.5,0,emit=3),(x,y-.55,z),vox=.05,lump=.01) for x,y,z in((-2.6,15,3.1),(3.4,14.0,2.7))]
# --- furniture
TZ=2.4
for i in range(4): box(4.1,.72,.2,WOOD,(0,-1.02+i*.735,TZ-.1),vox=.05,lump=.025)
for x in(-1.7,1.7):
    for y in(-.9,1.0): box(.26,.26,2.3,WOOD2,(x,y,1.12),vox=.06)
chair(-2.2,.55,.8); chair(2.2,.55,-.8)
# pendant lamp
lamp=empty((.15,.6,7.0)); lathe([(.05,.75),(.2,.7),(.42,.45),(.8,.0),(.86,-.05),(.78,-.02),(.38,.4)],mat('b5502f',.5),parent=lamp)
BULB=blob([(0,0,.12,.2)],mat('ffd08a',.4,0,emit=6),vox=.04,lump=0,parent=lamp); cord=Tube(WOOD2); cord.set([(.15,.6,7.7),(.15,.6,13)],[.03,.03])
# clock
clk=empty((-1.75,3.4,7.55)); blob([(0,0,0,.72,.14,.72)],WOOD2,parent=clk); blob([(0,-.1,0,.58,.1,.58)],mat(CREAM),parent=clk)
HH=Tube(mat('241c18',.5,.2)); MH=Tube(mat('241c18',.5,.2))
for i in range(12): blob([(.46*math.sin(i*math.pi/6),-.2,.46*math.cos(i*math.pi/6),.035)],mat('241c18',.5,.2),vox=.015,lump=0,parent=clk)
ON_MOOD.append(lambda m:(show(BULB,m['lamp']>50),show(HWIN,m['lamp']>50)))
C1,T1=cup(CREAM); C2,T2=cup(ROSE)
KET=empty(); KET.scale=(.74,)*3; KM=mat('5f7f95',.35,.4,spec=.5)
lathe([(0,0),(.6,0),(.72,.12),(.74,.4),(.6,.75),(.36,.92),(0,.96)],KM,parent=KET); blob([(0,0,1.03,.12)],WOOD2,vox=.03,parent=KET)
blob(path([(.55,0,.3,.17),(.88,0,.5,.11),(1.08,0,.86,.08)],10),KM,vox=.035,lump=.01,parent=KET)
blob(path([(-.5,0,.72,.06),(-.42,0,1.35,.07),(.42,0,1.35,.07),(.45,0,.75,.06)],12),WOOD2,vox=.035,lump=.01,parent=KET)
STREAM=Tube(mat('9a4f1c',.15,0,spec=.6),lump=.006)
MAN=Person('broad',skin=SKIN,nose='b06a44',cloth='8a5a3c',trim='6d4229',shirt='d9ccb0',hair='ece6da',style='balding',moustache=True)
WOM=Person('slim',skin='8d5636',nose='824c2f',cloth=MUST,trim='5a3a12',hair='231815',style='bob',scarf='b8452f',hood=True)
# --- photograph over the empty chair
PH=empty((1.95,3.42,7.6)); PH.scale=(.92,)*3
for a in((1.75,.16,.17,0,.93),(1.75,.16,.17,0,-.93),(.17,.16,2.0,.82,0),(.17,.16,2.0,-.82,0)): box(a[0],a[1],a[2],mat('c08a3e',.4,.5),(a[3],0,a[4]),vox=.04,lump=.015,parent=PH)
box(1.6,.06,1.8,mat('d8c39a',.8),(0,.03,0),vox=.05,lump=.01,parent=PH)
def relief(x,z,s,hair,cloth,sk,man):
    e=empty((x,-.03,z),PH); e.scale=(s,s*.3,s)
    blob([(0,0,-.95,.75,.5,.6)],mat(cloth,.7),parent=e); blob([(0,0,0,.52,.5,.6)],mat(sk,.5),parent=e); blob([(0,-.55,-.05,.11,.15,.12)],mat(sk,.5),parent=e,vox=.03)
    for q in(-1,1):
        blob([(q*.2,-.5,.1,.06,.08,.07)],mat('1c1210',.2,0),vox=.02,lump=0,parent=e); blob(path([(q*.1,-.5,.29,.035),(q*.3,-.48,.27,.03)],6),mat(hair,.8),vox=.018,lump=0,parent=e)
    if man:
        blob(path([(-.3,-.5,-.27,.05),(0,-.58,-.18,.1),(.3,-.5,-.27,.05)]),mat(hair,.8),vox=.025,parent=e); blob([(0,.1,.45,.5,.4,.26),(-.48,.1,.2,.12,.3,.3),(.48,.1,.2,.12,.3,.3)],mat(hair,.8),parent=e)
    else:
        blob([(0,.1,.4,.56,.4,.34),(-.45,.1,.1,.16,.3,.42),(.45,.1,.1,.16,.3,.42),(0,.1,.82,.27,.3,.25)],mat(hair,.8),parent=e)
        blob(path([(-.17,-.52,-.25,.03),(0,-.55,-.31,.035),(.17,-.52,-.25,.03)]),mat('8f3a36',.6),vox=.016,lump=0,parent=e); blob([(0,-.55,.27,.045)],mat('a02a2a',.5,0),vox=.015,lump=0,parent=e)
relief(-.35,.0,.52,'4a4340','8a5a3c',SKIN,True); relief(.35,-.1,.5,'8d8780','c65f63','a9683f',False)
def clock(h):
    a=h/12*2*math.pi; b=h*2*math.pi; x,y,z=clk.location; y-=.24
    HH.set([(x,y,z),(x+.27*math.sin(a),y,z+.27*math.cos(a))],[.035,.025]); MH.set([(x,y-.03,z),(x+.43*math.sin(b),y-.03,z+.43*math.cos(b))],[.03,.018])
A=(-.72,-.45,TZ); B=(.25,-.45,TZ); FAR=(1.05,-.3,TZ)
ML=(-2.05,.45,1.5); WL=(2.05,.45,1.5); MY=.8
def reset(t):
    show([lamp,cord.o,KET,C1,C2],True); MAN.show(True); WOM.show(False); rain(False); clock(7.1); show(STREAM.o,False)
    KET.location=(.12,.78,TZ); KET.rotation_euler=(0,0,.25); C1.location=A; C2.location=B; C1.rotation_euler=(0,0,-2.4); C2.rotation_euler=(0,0,-.6)
    tea(T1,.95); tea(T2,.95); pass
def top(p,l=.95): return (p[0],p[1],p[2]+.15+.42*l)
def man(t,**k):
    d=dict(loc=ML,yaw=MY,hands=[(-1.8,-.75,TZ+.2),(-1.05,.12,TZ+.2)],hrot=[(0,0,.9),(0,0,1.1)],lid=.32,brow=(0,.4)); d.update(k); MAN.pose(**d)
def wom(t,**k):
    d=dict(loc=WL,yaw=-MY,lid=.08,brow=(.2,.5)); d.update(k); WOM.pose(**d)
def kettle(tip,phi):
    c,s=math.cos(phi),math.sin(phi); x,z=.80,.636; KET.rotation_euler=(0,phi,0); KET.location=(tip[0]-(x*c+z*s),tip[1],tip[2]-(-x*s+z*c)); bpy.context.view_layer.update()
    return KET.matrix_world@Vector((0,0,1.35))
def pour(t):          # 1: two cups
    mood('dawn'); camera((1.0,-6.4,4.3),(-.2,-.35,3.2),46,.3,focus=(-.2,-.6,2.75))
    tipx=kf(t,(0,A[0]-.35),(.7,A[0]-.06),(2.9,A[0]-.06),(3.7,B[0]-.06),(6,B[0]-.06)); ph=kf(t,(.3,.05),(.9,.5),(2.6,.52),(3.0,.18),(3.6,.18),(4.1,.5),(5.8,.52),(6.3,.1))
    tz=kf(t,(0,TZ+1.35),(.8,TZ+1.22),(5.9,TZ+1.22),(6.6,TZ+1.5)); h=kettle((tipx,-.45,tz),ph)
    l1=kf(t,(.95,0),(2.75,.95)); l2=kf(t,(4.15,0),(5.95,.95)); tea(T1,l1); tea(T2,l2)
    for a,b,l,C in((.95,2.75,l1,A),(4.15,5.95,l2,B)):
        if a<=t<b: show(STREAM.o,True); STREAM.set([(tipx+.02,-.45,tz-.02),(C[0]+.05,-.45,tz-.2),(C[0]+.05,-.45,TZ+.14+.42*l)],[.05,.04,.045])
    steam(0,top(A),kf(t,(1.5,0),(3,1))); steam(1,top(B),kf(t,(4.8,0),(6.3,1)))
    man(t,hands=[(-1.9,-.3,TZ+.2),tuple(h)],hrot=[(0,0,.9),(.3,0,1.4)],head=(-.1,-.25,0),look=(0,-.3))
def place(t,m='dawn',hr=7.2):          # 2: wide, slides the cup across
    mood(m); clock(hr+t*.004); camera((0,-12.4,5.0),(0,.9,4.35),45,.5,focus=(-1,0,3.4))
    x=kf(t,(1.2,B),(3.0,FAR)); C2.location=x; steam(0,top(A),1); steam(1,top(x),1)
    reach=kf(t,(.2,(-1.05,.12,TZ+.2)),(1.1,(B[0]-.5,B[1]+.12,TZ+.32)),(3.0,(FAR[0]-.5,FAR[1]+.12,TZ+.32)),(3.6,(FAR[0]-.6,FAR[1]+.1,TZ+.4)),(4.8,(-1.05,.12,TZ+.2)))
    man(t,lean=kf(t,(.3,0),(2.8,.26),(3.6,.26),(5,0)),hands=[(-1.8,-.75,TZ+.2),reach],hrot=[(0,0,.9),(0,0,1.5)],head=(kf(t,(0,.0),(1.5,.15),(5.2,.35)),kf(t,(0,-.2),(4.2,-.15),(5.4,.12)),0),look=(.2,kf(t,(0,-.25),(4,-.15),(5.4,.15))),lid=blink(t,(4.3,),.3))
def photo(t,m='dawn',d=4.2):
    mood(m); camera((1.35,-2.0,7.2),(1.95,3.4,7.6),55,.4); show([lamp,cord.o],False); C2.location=FAR
    man(t)
def face(t):           # 4
    mood('dawn'); C2.location=FAR; camera((1.9,-5.0,4.25),(-1.78,.3,4.05),60,.3,focus=(-1.6,-.1,4.2))
    steam(0,top(A),.9)
    man(t,head=(kf(t,(1.6,.42),(2.6,.12)),kf(t,(1.5,.16),(2.8,-.24)),kf(t,(1.5,0),(3,.05))),look=(kf(t,(1.4,.3),(2.2,.1)),kf(t,(1.4,.22),(2.3,-.38))),lid=blink(t,(.9,3.6),kf(t,(1.5,.24),(2.6,.5))),brow=(kf(t,(0,.35),(2.6,-.05)),kf(t,(0,.5),(2.5,.95))),low=.1,breath=kf(t,(1.5,0),(2.4,.02),(3.6,-.015)))
def cold(t):           # 5: a day passes over the second cup
    u=max(0,int((t-1.5)/4.0*13)/13) if t>=1.5 else 0
    if u<.5: mood('dawn','noon',ease(u*2))
    else: mood('noon','dusk',ease(u*2-1))
    SUN.rotation_euler=(Vector((0,0,2))-Vector((9-18*u,14,11.5-abs(u-.5)*5))).to_track_quat('-Z','Y').to_euler()
    C2.location=FAR; camera((2.45,-4.9,3.95),(.92,-.15,3.0),52,.28,focus=(1.05,-.6,2.75)); steam(1,top(FAR),kf(t,(.4,1),(2.6,0))); tea(T1,.05); man(t,head=(.1,-.1,0)); MAN.show(False)
def again(t,m):        # 6: the same gesture, another day
    mood(m); camera((2.45,-4.9,3.95),(.92,-.15,3.0),52,.28,focus=(1.05,-.6,2.75)); x=kf(t,(0,(.2,-.4,TZ)),(.85,FAR)); C2.location=x; C1.location=(-1.0,-.3,TZ); steam(1,top(x),.9)
    man(t,lean=.26,hands=[None,kf(t,(0,(x[0]-.5,x[1]+.12,TZ+.32)),(.85,(FAR[0]-.5,FAR[1]+.12,TZ+.32)),(1.6,(FAR[0]-1.4,FAR[1]+.2,TZ+.5)))],hrot=[None,(0,0,1.5)],head=(.1,-.2,0))
def flash(t,ts):
    f=0
    for a in ts:
        for d,g in((0,1),(.09,.25),(.17,.8),(.25,.35),(.33,.12)):
            if abs(t-a-d)<.042: f=max(f,g)
    return f
OUTP=(.16,5.15,2.35)
def arrive(t):         # 7
    mood('storm'); clock(7.6); rain(); C2.location=FAR; steam(1,top(FAR),.5); steam(0,top(A),.8)
    camera((0,-12.4,5.0),(0,.9,4.35),45,.5,focus=(-1,.6,3.6))
    WOM.show(True); WOM.wet(True); x=kf(t,(2.0,3.6),(3.3,OUTP[0])); bob=.09*abs(math.sin(t*9)) if 2<t<3.3 else 0
    wom(t,loc=(x+shiver(t)*(t>3.3),OUTP[1],OUTP[2]+bob),yaw=kf(t,(2.8,-1.2),(3.8,-.15)),head=(0,kf(t,(3.3,0),(4.2,-.25)),0),look=(0,-.2),hands=[(x+.3,OUTP[1]-.62,3.75),(x-.2,OUTP[1]-.66,3.65)])
    man(t,head=(kf(t,(3.6,.15),(4.8,1.25)),kf(t,(3.6,-.22),(4.8,.1)),0),look=(kf(t,(3.4,0),(3.9,.55)),kf(t,(3.4,-.25),(3.9,.1))),lid=blink(t,(1.5,5.8),kf(t,(3.4,.42),(4.2,.12))),brow=(kf(t,(3.6,0),(4.6,.6)),.4))
def window(t):         # 8
    mood('storm'); rain(); WOM.show(True); WOM.wet(True)
    camera((.1,-1.9,4.6),(.16,5.1,4.62),45,.3,focus=(.16,4.6,4.8)); s=shiver(t)
    man(t); MAN.show(False)
    wom(t,loc=(OUTP[0]+s,OUTP[1],OUTP[2]),yaw=-.15,head=(kf(t,(0,.0),(1.6,-.4),(2.7,-.4),(3.4,.05)),kf(t,(0,-.3),(1.4,.05),(2.8,.0),(3.6,-.32)),s*2),look=(kf(t,(.8,0),(1.3,-.4),(2.7,-.4),(3.2,.0)),kf(t,(0,-.3),(1.3,.15),(2.8,.0),(3.4,-.35))),lid=blink(t,(1.1,3.2),.06),brow=(.2,.9),hands=[(OUTP[0]+.26+s,OUTP[1]-.78,3.95+s),(OUTP[0]-.2+s,OUTP[1]-.82,3.85-s)],hrot=[(.8,0,.9),(.8,0,-.9)])
def decide(t):         # 9: window -> cup -> photograph
    mood('storm'); rain(); C2.location=FAR; steam(0,top(A),.6)
    camera((1.9,-5.0,4.25),(-1.78,.3,4.05),60,.3,focus=(-1.6,-.1,4.2))
    man(t,head=(kf(t,(1.1,.95),(1.9,.3),(2.9,.3),(3.7,.5)),kf(t,(1.1,.08),(1.9,-.22),(2.9,-.22),(3.7,.17)),kf(t,(3.5,0),(4.6,.07))),look=(kf(t,(1.0,.4),(1.5,.25),(2.8,.25),(3.2,.3)),kf(t,(1.0,.05),(1.5,-.35),(2.8,-.35),(3.2,.22))),lid=blink(t,(1.3,2.9,4.6),kf(t,(0,.15),(1.8,.42),(3.4,.1))),brow=(kf(t,(0,.4),(1.8,0),(3.6,.6),(5,.35)),kf(t,(0,.6),(3.6,1.0),(5,.35))),low=kf(t,(3.8,0),(4.8,.12)),breath=kf(t,(3.4,0),(4.2,.03),(5.2,0)))
def take(t):           # 10: the cup leaves its place
    mood('storm'); rain(); camera((2.45,-4.9,3.95),(.92,-.15,3.0),52,.28,focus=(1.05,-.6,2.75))
    p=kf(t,(1.5,FAR),(3.1,(FAR[0]-.35,.6,TZ+2.6))); C2.location=p; steam(1,top(p),.7)
    h=kf(t,(.1,(-.8,.3,TZ+.7)),(1.1,(FAR[0]-.44,FAR[1]-.08,TZ+.36))) if t<1.5 else (p[0]-.44,p[1]-.08,p[2]+.36)
    man(t,lean=.3,hands=[None,h],hrot=[None,(0,0,1.35)])
def offer(t):          # 11
    mood('storm','warm',.4); rain(); WOM.show(True); WOM.wet(True); s=shiver(t)*(t<1.6)
    camera((.1,-1.5,4.6),(.16,5.1,4.5),45,.3,focus=(.16,4.6,4.8))
    c=kf(t,(.4,(-.9,2.7,2.0)),(1.7,(-.36,3.35,3.62))); C2.location=c; C2.rotation_euler=(0,0,2.9); steam(1,top(c),.9)
    MAN.show(True); MAN.pose(loc=(-6,-30,0),hands=[None,(c[0]-.42,c[1]-.1,c[2]+.32)],hrot=[None,(0,0,-1.2)],sh=[None,(-1.9,1.3,2.0)])
    k=kf(t,(2.9,0),(4.0,1)); g=(c[0]+.42,c[1]+.35,c[2]+.35)
    hb=(OUTP[0]-.35,OUTP[1]-.7,3.8); hd=tuple(a+(b-a)*k for a,b in zip(hb,g))
    wom(t,loc=(OUTP[0]+s,OUTP[1],OUTP[2]),yaw=-.12,head=(kf(t,(1.2,.05),(1.9,-.15)),kf(t,(1.2,-.32),(1.9,-.12),(2.5,-.1),(3.2,.06)),0),look=(kf(t,(1.0,0),(1.4,-.3),(2.4,-.3),(2.8,-.05)),kf(t,(1.0,-.35),(1.4,-.45),(2.4,-.4),(2.8,.05))),lid=blink(t,(2.45,),kf(t,(1,.22),(1.6,.0),(3.6,.1))),brow=(kf(t,(1,.1),(1.7,.9)),kf(t,(1,.9),(3.6,.55))),low=kf(t,(2.9,0),(3.8,.45)),hands=[hd,(OUTP[0]+.32+s,OUTP[1]-.66,3.75)],hrot=[(.4,0,.3),(.8,0,.9)])
def together(t):       # 12
    mood('warm'); clock(8.3); rain(); WOM.show(True); WOM.wet(False)
    camera((0,-12.4,5.0),(0,.9,4.35),45,.5,focus=(0,-.1,3.6))
    q=kf(t,(2.6,0),(3.6,1),(4.9,1),(5.9,0)); w=kf(t,(2.9,0),(3.9,1),(5.2,1),(6.2,0))
    c1=(-1.0-.2*q,-.35-.05*q,TZ+1.02*q); C1.location=c1; C1.rotation_euler=(Matrix.Rotation(-.5*q,3,'Y')@Matrix.Rotation(-2.4,3,'Z')).to_euler(); c2=(1.0+.2*w,-.35-.05*w,TZ+.92*w); C2.location=c2; C2.rotation_euler=(Matrix.Rotation(.5*w,3,'Y')@Matrix.Rotation(-.7,3,'Z')).to_euler()
    steam(0,top(c1),.8*(1-q)); steam(1,top(c2),.8*(1-w)); KET.location=(.0,.8,TZ); KET.rotation_euler=(0,0,.3)
    nod=.1*math.sin((t-6.6)*6.283)*(6.6<t<7.6)
    man(t,lean=.05*q,hands=[(c1[0]-.36,c1[1]-.12,c1[2]+.3),(c1[0]+.1,c1[1]+.38,c1[2]+.3)],hrot=[(0,0,.2),(0,0,1.9)],head=(kf(t,(0,.3),(2.5,.3),(3.4,.05),(5.6,.05),(6.4,.32)),kf(t,(0,0),(2.6,0),(3.5,-.2),(5,-.2),(6,.02))+nod,.03),look=(kf(t,(2.4,.3),(3.2,0),(5.4,0),(6,.3)),kf(t,(2.4,0),(3.2,-.3),(5.4,-.2),(6,0))),lid=blink(t,(1.4,7.2),kf(t,(2.8,.22),(3.6,.6),(5,.6),(5.8,.25))),low=.15,brow=(.35,.2))
    wom(t,hands=[(c2[0]-.1,c2[1]+.38,c2[2]+.3),(c2[0]+.36,c2[1]-.12,c2[2]+.3)],hrot=[(0,0,-1.9),(0,0,-.2)],head=(kf(t,(0,-.05),(1.5,-.3),(3,-.05),(5.8,-.05),(6.7,-.32)),kf(t,(0,-.22),(1.5,0),(3,-.05),(3.9,-.22),(5.2,-.2),(6.4,.02)),0),look=(kf(t,(1,0),(1.6,-.12),(2.8,0),(5.8,0),(6.3,-.12)),kf(t,(1,-.35),(1.6,0),(2.8,-.3),(5.8,-.2),(6.3,0))),lid=blink(t,(1.2,6.4),kf(t,(3,.15),(3.8,.55),(5.3,.55),(6,.18))),low=.15,brow=(.3,.35))
def last(t):           # 13: both cups, finally empty
    mood('dawn'); C1.location=(.05,-.35,TZ); C2.location=(1.05,-.4,TZ); C1.rotation_euler=(0,0,-2.6); C2.rotation_euler=(0,0,-.5); tea(T1,.05); tea(T2,.05); KET.location=(-.9,.85,TZ)
    man(t); MAN.show(False); camera((1.25,-4.6,4.9),(.68,-.15,2.9),41,.3,focus=(.55,-.6,2.75))
SHOTS=[('s01',pour,6.8),('s02',place,6.4),('s03',photo,3.8),('s04',face,4.8),('s05',cold,5.5),
 ('s06a',lambda t:again(t,'grey'),1.5),('s06b',lambda t:again(t,'noon'),1.4),('s06c',lambda t:again(t,'dusk'),1.6),
 ('s07',arrive,6.6),('s08',window,4.5),('s09',decide,5.4),('s10',take,3.3),('s11',offer,4.6),('s12',together,8.4),('s13',last,5.2)]
TITLE='The Second Cup'; SIZE=(810,1440); TITLE_Y=.80
RATE={'s04':8,'s09':8,'s06a':8,'s06b':8,'s06c':8}
ZOOM=dict(s01=(1.0,1.05,.5,.5),s02=(1.0,1.08,.45,.52),s03=(1.0,1.1,.5,.45),s04=(1.0,1.08,.5,.45),s05=(1.0,1.05,.5,.6),s06a=(1.04,1.04,.5,.6),s06b=(1.04,1.04,.5,.6),s06c=(1.04,1.04,.5,.6),s07=(1.0,1.1,.5,.48),s08=(1.0,1.07,.5,.45),s09=(1.02,1.12,.5,.42),s10=(1.04,1.04,.5,.6),s11=(1.0,1.06,.5,.42),s12=(1.1,1.0,.5,.52),s13=(1.08,1.0,.5,.55))
FLASH={'s07':[.6],'s08':[3.1]}; GAIN={k:1.12 for k in('s07','s08','s09','s10','s11','s12')}; RAIN_SCALE={'s07':.8,'s12':.8,'s08':1.9,'s11':1.9}
def _bg(): MAN.show(False); WOM.show(False); show([KET,C1,C2],False)
HIDE={k:_bg for k in('s07','s08','s11','s12')}
OUT.location=(-1.0,4.0,5.65); OUT.rotation_euler=(Vector((.16,4.7,4.6))-OUT.location).to_track_quat('-Z','Y').to_euler(); OUT.data.size=1.0
MOOD['storm']['out']=26; MOOD['warm']['out']=24
WINL.location=(.15,3.98,4.8)   # was touching her nose
WIN={'s07':[.36,.37,.675,.578],'s12':[.36,.37,.675,.578],'s08':[.04,.225,.95,.81],'s11':[.01,.185,.99,.81]}
WIN.update({'s09':[0,0,0,0],'s10':[.37,0,1,.255]})   # no rain inside the room
