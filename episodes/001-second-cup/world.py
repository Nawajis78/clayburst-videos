from kit import *
SKIN,SKIN2='b9764c','9a5c3a'
WOOD=mat('7a4a2b',.5,.6); WOOD2=mat('5e3822',.55,.6); WALL=mat('6f8f86',.75,.75,.22); WAIN=mat('3f5f5a',.65,.6,.3); FLOOR=mat('4a3226',.6,.6,.3)
CREAM='f1e4c8'; ROSE='c65f63'; MUST='e8a31c'
# --- room
W=dict(x=.15,z0=3.05,z1=6.0,hw=1.65)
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
# --- outside
SKY=bpy.data.materials.new('sky'); SKY.use_nodes=True
sn=SKY.node_tree; sn.nodes.clear(); e=sn.nodes.new('ShaderNodeEmission'); ou=sn.nodes.new('ShaderNodeOutputMaterial'); sn.links.new(e.outputs[0],ou.inputs[0]); SKYE=e
bpy.ops.mesh.primitive_plane_add(size=1); sky=bpy.context.object; sky.scale=(60,34,1); sky.rotation_euler=(math.pi/2,0,0); sky.location=(0,24,8); sky.data.materials.append(SKY); sky.visible_shadow=False; sky.visible_diffuse=False
HL=mat('5b7a4a',.8,.6,.2); HL2=mat('3f6150',.8,.6,.2)
blob([(-5,19,-1.5,8,3,5)],HL2,vox=.25,lump=.3,freq=.5); blob([(7,16,-2.0,8,3,5)],HL,vox=.25,lump=.3,freq=.5)
for x,y,z in((-2.6,15,3.0),(-1.0,15.6,3.1),(3.4,14.0,2.6)):
    box(1.3,1,1.5,mat('c9a27e',.7),(x,y,z),vox=.09); blob(path([(x-.8,y,z+.8,.16),(x,y,z+1.5,.2),(x+.8,y,z+.8,.16)])+[(x,y,z+1,.6,.5,.4)],mat('8c4634',.7),vox=.08)
HWIN=[box(.35,.1,.42,mat('ffc65c',.5,0,emit=3),(x,y-.55,z),vox=.05,lump=.01) for x,y,z in((-2.6,15,3.1),(3.4,14.0,2.7))]
RAIN=[blob(path([(0,0,-.16,.012),(0,0,.2,.018)],8),mat('a9c6d6',.25,0,emit=.15),vox=.012,smooth=1,lump=0) for _ in range(4)]
RI=[]
for i in range(150): o=link(RAIN[i%4].data,'r'); RI.append(o)
for r in RAIN: r.location=(0,-60,-60)
# --- furniture
TZ=2.4
for i in range(4): box(5.2,.72,.2,WOOD,(0,-1.02+i*.735,TZ-.1),vox=.05,lump=.025)
for x in(-2.2,2.2):
    for y in(-.9,1.0): box(.26,.26,2.3,WOOD2,(x,y,1.12),vox=.06)
def chair(x,y,rz):
    e=empty((x,y,0),rot=(0,0,rz))
    box(1.5,1.4,.18,WOOD2,(0,0,1.45),parent=e)
    for a in(-.6,.6):
        box(.17,.17,1.45,WOOD2,(a,-.55,.72),parent=e); box(.17,.17,4.0,WOOD2,(a,.62,2.0),parent=e)
    for z in(2.4,3.0,3.6): box(1.25,.12,.3,WOOD2,(0,.62,z),parent=e)
    return e
chair(-2.75,.55,.8); chair(2.75,.55,-.8)
# pendant lamp
lamp=empty((.15,.6,7.0)); lathe([(.05,.75),(.2,.7),(.42,.45),(.8,.0),(.86,-.05),(.78,-.02),(.38,.4)],mat('b5502f',.5),parent=lamp)
BULB=blob([(0,0,.12,.2)],mat('ffd08a',.4,0,emit=6),vox=.04,lump=0,parent=lamp); cord=Tube(WOOD2); cord.set([(.15,.6,7.7),(.15,.6,13)],[.03,.03])
# clock
clk=empty((-3.6,3.4,5.6)); blob([(0,0,0,.72,.14,.72)],WOOD2,parent=clk); blob([(0,-.1,0,.58,.1,.58)],mat(CREAM),parent=clk)
HH=Tube(mat('241c18',.5,.2)); MH=Tube(mat('241c18',.5,.2))
for i in range(12): blob([(.46*math.sin(i*math.pi/6),-.2,.46*math.cos(i*math.pi/6),.035)],mat('241c18',.5,.2),vox=.015,lump=0,parent=clk)
# --- tableware
def cup(c):
    e=empty()
    lathe([(0,.04),(.25,.04),(.27,.0),(.29,.05),(.34,.3),(.385,.62),(.37,.655),(.345,.63),(.30,.3),(.25,.12),(0,.1)],mat(c,.32,.35,spec=.5),parent=e)
    blob(path([(.33,0,.5,.05),(.56,0,.47,.05),(.58,0,.28,.05),(.31,0,.18,.05)],10),mat(c,.32,.35,spec=.5),vox=.025,smooth=3,lump=.006,parent=e)
    e['tea']=0; t=lathe([(0,0),(.1,.002),(.2,0),(.33,.003)],mat('9a4f1c',.12,0,spec=.6),lump=.002,parent=e)
    return e,t
C1,T1=cup(CREAM); C2,T2=cup(ROSE)
def tea(t,l):
    show(t,l>.02); z=.14+.42*l; t.location=(0,0,z); s=(.27+.075*l)/.33; t.scale=(s,s,1)
KET=empty(); KET.scale=(.74,)*3; KM=mat('5f7f95',.35,.4,spec=.5)
lathe([(0,0),(.6,0),(.72,.12),(.74,.4),(.6,.75),(.36,.92),(0,.96)],KM,parent=KET); blob([(0,0,1.03,.12)],WOOD2,vox=.03,parent=KET)
blob(path([(.55,0,.3,.17),(.88,0,.5,.11),(1.08,0,.86,.08)],10),KM,vox=.035,lump=.01,parent=KET)
blob(path([(-.5,0,.72,.06),(-.42,0,1.35,.07),(.42,0,1.35,.07),(.45,0,.75,.06)],12),WOOD2,vox=.035,lump=.01,parent=KET)
STREAM=Tube(mat('9a4f1c',.15,0,spec=.6),lump=.006)
STM=mat('fff6e6',.9,0,alpha=.2,emit=.35)
STEAM=[[Tube(STM,ns=22,lump=.012) for _ in range(3)] for _ in range(2)]
def steam(i,pos,t,a):
    for k,tb in enumerate(STEAM[i]):
        show(tb.o,a>.03)
        if a<=.03: continue
        ph=t*1.7+k*2.1+i; h=(1.0+.25*math.sin(ph*.7))*(.35+.65*a); x,y,z=pos; x+=(k-1)*.13; b=.12*(math.sin(ph)*.5+.5)
        w=lambda q:.17*math.sin(ph*1.5+q*3.2)
        P=[(x,y,z+.1+b),(x+w(.4),y,z+.25*h+b),(x+w(1.)*1.6,y+.05,z+.55*h+b),(x+w(1.7)*2,y,z+.85*h+b),(x+w(2.3)*1.6,y,z+1.2*h+b)]
        tb.set(P,[.008,.05*a+.01,.065*a+.01,.04*a,.004])
# --- characters
class Person:
    def __init__(s,kind):
        man=kind=='man'; s.man=man; s.root=empty(); r=s.root; skin=SKIN if man else '8d5636'; s.skin=skin
        cloth=mat('8a5a3c' if man else MUST,.72 if man else .3,.65,spec=.35 if man else .55); s.cloth=cloth
        if man:
            s.body=[blob([(0,0,.75,.98,.82,.95),(0,.02,1.45,.86,.68,.75)],cloth,parent=r),
                blob([(0,-.42,1.45,.36,.36,.7)],mat('d9ccb0',.7),parent=r),                      # shirt
                blob(path([(-.36,-.5,2.02,.13),(-.3,-.74,1.3,.1),(-.1,-.84,.7,.09)])+path([(.36,-.5,2.02,.13),(.3,-.74,1.3,.1),(.1,-.84,.7,.09)]),mat('6d4229',.75),parent=r)]
        else:
            s.body=[blob([(0,0,.7,.86,.72,.95),(0,.02,1.42,.7,.56,.7)],cloth,parent=r)]
            for z in(.5,.95,1.4): blob([(0,-.7+.12*(z-.5),z,.07,.05,.07)],mat('5a3a12',.4),vox=.02,lump=0,parent=r)
        s.neck=empty((0,-.06,2.05),r); h=s.neck; s.scarf=[]
        if man:
            blob([(0,0,.62,.66,.62,.72),(0,-.1,.4,.6,.55,.5)],mat(skin,.5,.45),parent=h,lump=.035)
            blob([(0,-.7,.52,.19,.2,.17),(0,-.6,.68,.11,.13,.18)],mat('b06a44',.5,.4),vox=.03,parent=h)
            for q in(-1,1):
                blob([(q*.68,.0,.6,.11,.14,.2)],mat(skin,.5,.4),vox=.03,parent=h)
                blob(path([(0,-.66,.33,.13),(q*.22,-.66,.27,.13),(q*.46,-.52,.12,.045)],12),mat('ece6da',.8),vox=.028,lump=.025,freq=6,parent=h)
                blob([(q*.62,.16,.78,.16,.3,.26),(q*.56,.36,.6,.18,.24,.3),(q*.6,.02,.9,.1,.16,.14)],mat('ece6da',.8),vox=.035,lump=.05,freq=5,parent=h)
            blob([(0,.42,.7,.45,.25,.4)],mat('ece6da',.8),lump=.05,freq=5,parent=h)
        else:
            blob([(0,0,.6,.56,.54,.62),(0,-.08,.42,.5,.48,.45)],mat(skin,.5,.45),parent=h,lump=.02)
            blob([(0,-.58,.52,.1,.12,.1)],mat('824c2f',.5,.4),vox=.025,lump=.01,parent=h)
            hair=mat('231815',.4,.6)
            blob([(0,.13,.75,.62,.56,.58)]+path([(-.5,-.3,.95,.17),(-.1,-.46,1.06,.15),(.4,-.36,.98,.16)])+path([(-.55,-.12,.8,.14),(-.57,-.12,.3,.1)])+path([(.55,-.12,.8,.14),(.57,-.12,.3,.1)]),hair,parent=h,lump=.04,freq=4)
            s.bob=blob([(0,.25,.35,.62,.45,.5)],hair,parent=h,lump=.05,freq=4)
            s.hood=blob([(0,.3,.72,.74,.62,.74)]+[(.68*math.cos(a),-.2+.05*math.cos(a*2),.66+.68*math.sin(a),.13) for a in np.linspace(-.7,math.pi+.7,50)],cloth,parent=h,lump=.03)
            s.hooddn=blob([(0,.45,1.95,.62,.32,.3)],cloth,parent=r)
            sc=mat('b8452f',.85,.7)
            blob([(.5*math.cos(a),-.05+.46*math.sin(a),2.12+.04*math.sin(3*a),.17,.17,.2) for a in np.linspace(0,2*math.pi,40)]+path([(.25,-.52,2.05,.15),(.32,-.68,1.35,.16)]),sc,parent=r,lump=.035,freq=4)
        # face rig
        s.eye=[];s.lid=[];s.brow=[]; ex,ey,ez,er=(.25,-.5,.72,.165) if man else (.215,-.44,.64,.15); s.br=(ex,ey,ez,er)
        for q in(-1,1):
            blob([(q*ex,ey,ez,er)],mat('f4ecdd',.25,.1),vox=.028,smooth=2,lump=0,parent=h)
            p=empty((q*ex,ey,ez),h); s.eye.append(p); blob([(0,-er*.87,0,er*.56,er*.3,er*.56)],mat('1c1210',.15,0,spec=.7),vox=.014,smooth=2,lump=0,parent=p)
            blob([(-.035,-er*1.13,.04,er*.13)],mat('ffffff',.3,0,emit=.7),vox=.007,smooth=1,lump=0,parent=p)
            L=[]
            for sg in(1,-1):
                n=[(er*1.13*math.cos(a),er*1.13*math.sin(a)) for a in np.linspace(math.pi/2,0,9)]
                l=lathe(n+[(er*1.02,0)],mat(skin,.5,.2),seg=28,lump=.003,parent=h); l.location=(q*ex,ey,ez); L.append(l)
            s.lid.append(L)
            b=blob(path([(-.17,0,0,.05),(0,-.03,.035,.06),(.17,0,0,.045)],8),mat('ece6da' if man else '231815',.8),vox=.022,smooth=2,lump=.015 if man else .005,freq=7,parent=h); s.brow.append(b)
        s.arm=[Tube(cloth) for _ in(0,1)]; s.hand=[]
        for q in(-1,1):
            e=empty(); m=mat(skin,.5,.45)
            blob([(0,0,0,.2,.17,.2)]+path([(-.1,-.1,.08,.075),(-.1,-.27,.06,.065)],5)+path([(0,-.12,.09,.08),(.0,-.31,.07,.068)],5)+path([(.1,-.1,.08,.075),(.1,-.27,.05,.062)],5)+path([(-q*.14,-.02,0,.075),(-q*.24,-.16,.06,.065)],5),m,vox=.028,smooth=3,lump=.01,parent=e); s.hand.append(e)
    def pose(s,loc=(0,0,0),yaw=0,lean=0,head=(0,0,0),look=(0,0),lid=.25,low=.0,brow=(0,0),hands=None,hrot=None,sh=None,breath=0,jit=0):
        """head=(yaw,pitch,roll) look=(yaw,pitch) lid 0 open..1 closed brow=(raise,sadness)"""
        s.root.location=loc; s.root.rotation_euler=(lean,0,yaw); s.root.scale=(1+breath*.4,1+breath,1+breath*.6)
        s.neck.rotation_euler=(-head[1],head[2],head[0]); s.neck.location=(0,-.06,2.05+breath*.8)
        for p in s.eye: p.rotation_euler=(-look[1],0,look[0])
        for L in s.lid:
            L[0].rotation_euler=(math.radians(-38+lid*88)+0*math.pi,0,0); L[1].rotation_euler=(math.pi+math.radians(28-low*60),0,0)
        ex,ey,ez,er=s.br
        for q,b in zip((-1,1),s.brow):
            bz=ez+.235+brow[0]*.09; rr=(.66,.62,.72,.62) if s.man else (.56,.54,.62,.6); by=-rr[1]*math.sqrt(max(.05,1-(q*ex/rr[0])**2-((bz-rr[3])/rr[2])**2)); b.location=(q*ex*1.02,min(by-.035,-.40),bz); b.rotation_euler=(0,q*(.06+brow[1]*.38),q*.2)
        bpy.context.view_layer.update(); M=s.root.matrix_world
        for i,q in enumerate((-1,1)):
            S=M@Vector((q*(.74 if s.man else .6),.0,1.62)) if not(sh and sh[i]) else Vector(sh[i])
            H=Vector(hands[i]) if hands and hands[i] else M@Vector((q*.75,-.75,.75))
            mid=(S+H)/2; out=(M.to_3x3()@Vector((q*.5,.25,-.55))); d=(H-S).length; k=max(.12,(1.5 if s.man else 1.05)-d*.55)
            E=mid+out*k; s.arm[i].set([S+M.to_3x3()@Vector((-q*.12,0,.12)),S+M.to_3x3()@Vector((q*.12,0,-.05)),S*.4+E*.6+Vector((0,0,-.1)),E,H],[.05,.27,.3,.28,.26,.24,.2] if s.man else [.05,.23,.25,.23,.22,.2,.18])
            s.hand[i].location=H; s.hand[i].rotation_euler=(hrot[i] if hrot and hrot[i] else (0,0,yaw))
    def show(s,v):
        show(s.root,v)
        for a in s.arm: show(a.o,v)
        for h in s.hand: show(h,v)
    def wet(s,v): show(s.hood,v); show(s.bob,not v); show(s.hooddn,not v)
MAN=Person('man'); WOM=Person('woman')
# --- photograph over the empty chair
PH=empty((3.65,3.42,5.25)); 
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
# --- lights
def light(kind,loc,to,size=1,col=(1,1,1),e=100):
    l=bpy.data.lights.new('l',kind); l.color=col; l.energy=e
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    o=link(l,'L'); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
SUN=light('SUN',(5,14,11.5),(0,0,2),.02); KEY=light('AREA',(-6,-6,8),(0,.5,3),3.2); FILL=light('AREA',(7,-7,5),(0,1,3),7); WINL=light('AREA',(xc,4.3,4.8),(xc,0,2.4),2.6); LAMP=light('POINT',(.15,.6,6.75),(0,0,0),.25); RIM=light('AREA',(-6,2.5,7.5),(-2,.5,3.5),1.5); OUT=light('AREA',(-1.2,2.95,7.2),(xc,5.3,4.5),1.2)
OUT.location=(-2,3.95,8.2); OUT.rotation_euler=(Vector((xc,5.3,4.6))-OUT.location).to_track_quat('-Z','Y').to_euler()
sc=bpy.context.scene; wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; BG=[n for n in wd.node_tree.nodes if n.type=='BACKGROUND'][0]
#            sky            , sun(e,col), key(e,col), fill(e,col), win(e,col), lamp, rim, amb, outside
MOOD=dict(
 dawn =dict(sky=(1.0,.66,.36),ss=.85,sun=5.0,sc=(1,.72,.42),key=230,kc=(1,.86,.7),fill=130,fc=(.62,.75,1),win=120,wc=(1,.8,.55),lamp=0,rim=120,amb=.22,out=0),
 noon =dict(sky=(.6,.82,1.0),ss=.95,sun=3.6,sc=(1,.95,.85),key=330,kc=(1,.95,.88),fill=190,fc=(.75,.85,1),win=150,wc=(.9,.95,1),lamp=0,rim=100,amb=.3,out=0),
 dusk =dict(sky=(.95,.42,.28),ss=1.0,sun=2.2,sc=(1,.42,.2),key=70,kc=(1,.65,.5),fill=90,fc=(.45,.5,.95),win=90,wc=(1,.5,.35),lamp=0,rim=60,amb=.14,out=0),
 grey =dict(sky=(.55,.62,.7),ss=1.0,sun=0,sc=(1,1,1),key=140,kc=(.8,.88,1),fill=130,fc=(.65,.78,1),win=170,wc=(.7,.82,1),lamp=0,rim=60,amb=.22,out=0),
 storm=dict(sky=(.035,.066,.13),ss=.8,sun=0,sc=(1,1,1),key=45,kc=(.6,.72,1),fill=60,fc=(.4,.55,.95),win=70,wc=(.45,.62,1),lamp=330,rim=50,amb=.09,out=150),
 warm =dict(sky=(.04,.066,.135),ss=.8,sun=0,sc=(1,1,1),key=150,kc=(1,.74,.46),fill=70,fc=(.6,.62,.95),win=40,wc=(.5,.65,1),lamp=520,rim=130,amb=.12,out=120))
def mood(a,b=None,u=0,flash=0):
    m=dict(MOOD[a]); 
    if b:
        for k,v in MOOD[b].items(): m[k]=tuple(p+(q-p)*u for p,q in zip(m[k],v)) if isinstance(v,tuple) else m[k]+(v-m[k])*u
    SKYE.inputs[0].default_value=(*[min(3,c+flash*.9) for c in m['sky']],1); SKYE.inputs[1].default_value=m['ss']
    SUN.data.energy=m['sun']; SUN.data.color=m['sc']; KEY.data.energy=m['key']; KEY.data.color=m['kc']; FILL.data.energy=m['fill']; FILL.data.color=m['fc']
    WINL.data.energy=m['win']+900*flash; WINL.data.color=m['wc']; LAMP.data.energy=m['lamp']; LAMP.data.color=(1,.66,.34); RIM.data.energy=m['rim']; RIM.data.color=(1,.8,.6); OUT.data.energy=m['out']*(1+3*flash); OUT.data.color=(.75,.85,1)
    BG.inputs[0].default_value=(.55,.65,.85,1); BG.inputs[1].default_value=m['amb']; show(BULB,m['lamp']>50); show(HWIN,m['lamp']>50)
# --- camera
cam=bpy.data.cameras.new('c'); CAM=link(cam,'C'); sc.camera=CAM; cam.dof.use_dof=True; cam.sensor_width=36
def camera(loc,to,lens,fstop=.35,focus=None):
    CAM.location=loc; CAM.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cam.lens=lens
    cam.dof.focus_distance=(Vector(focus or to)-Vector(loc)).length; cam.dof.aperture_fstop=fstop
def clock(h):
    a=h/12*2*math.pi; b=h*2*math.pi; x,y,z=clk.location; y-=.24
    HH.set([(x,y,z),(x+.27*math.sin(a),y,z+.27*math.cos(a))],[.035,.025]); MH.set([(x,y-.03,z),(x+.43*math.sin(b),y-.03,z+.43*math.cos(b))],[.03,.018])
def setup(w,h,spp):
    r=sc.render; r.engine='CYCLES'; r.resolution_x=w; r.resolution_y=h; r.use_persistent_data=True; r.film_transparent=False
    c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.06; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=1; c.transparent_max_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3
    sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=.75
    try: sc.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    r.image_settings.file_format='JPEG'; r.image_settings.quality=95
