from people import *; from fx import *
import contextlib
PI=math.pi
@contextlib.contextmanager
def group(L):
    a=set(bpy.data.objects); yield; L.extend(o for o in bpy.data.objects if o not in a and o.parent is None)
def lerp(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
def aim(l,p,to): l.location=p; l.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler()
YEL='ffb400'; CREAM_='e9dfc6'
# =============================================================== the underpass
def tiles(c1,c2,mortar,w,h,rough=.28,off=.5):
    """glazed tiles: uv in metres"""
    m=bpy.data.materials.new('tile'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]; b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.4
    t=N.new('ShaderNodeTexBrick'); u=N.new('ShaderNodeUVMap'); u.uv_map='uv'; L.new(u.outputs[0],t.inputs['Vector']); t.offset=off
    for k,v in(('Color1',hx(c1)),('Color2',hx(c2)),('Mortar',hx(mortar)),('Scale',1),('Mortar Size',.022),('Mortar Smooth',.5),('Brick Width',w),('Row Height',h)): t.inputs[k].default_value=v
    L.new(t.outputs['Color'],b.inputs['Base Color']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.7; bp.inputs['Distance'].default_value=.05; bp.invert=True
    im=N.new('ShaderNodeTexImage'); im.image=IMG; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.22,.22,.22); L.new(u.outputs[0],mp.inputs[0]); L.new(mp.outputs[0],im.inputs[0]); b2=N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.5; b2.inputs['Distance'].default_value=.16
    L.new(im.outputs[0],b2.inputs['Height']); L.new(t.outputs['Fac'],bp.inputs['Height']); L.new(b2.outputs[0],bp.inputs['Normal']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def sheet(P,y0,y1,m,u0=0):
    """a strip: profile points P (x,z) pulled along y"""
    V=[];F=[];U=[]; s=[u0]
    for a,b in zip(P,P[1:]): s.append(s[-1]+math.dist(a,b))
    for (x,z),q in zip(P,s): V+=[(x,y0,z),(x,y1,z)]; U+=[(y0,q),(y1,q)]
    for i in range(len(P)-1): F.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('w'); me.from_pydata(V,[],F); uv=me.uv_layers.new(name='uv')
    for l in me.loops: uv.data[l.index].uv=U[l.vertex_index]
    me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(m); return link(me,'w')
HW=2.75; SP=3.7; YB=12.5
TC=tiles('dfd2b2','d0c19c','a89a80',.62,.31); TG=tiles('2f6a5c','3a7a68','8f9a86',.62,.31); TF=tiles('8d8375','a09583','6b6257',1.15,1.15,.42,0)
TUN=[]; WL=[]; WLF=[]; WRF=[]; FAR=[]
def side(q,y0,y1):
    sheet([(q*HW,0),(q*HW,1.86)],y0,y1,TG); sheet([(q*HW,1.86),(q*HW,SP)]+[(q*HW*math.cos(a),SP+HW*math.sin(a)) for a in np.linspace(0,PI/2,16)[1:]],y0,y1,TC)
    box(.16,y1-y0,.16,mat('b98a4c',.5,.5),(q*(HW-.03),(y0+y1)/2,1.9),vox=.05,lump=.015); box(.14,y1-y0,.26,mat('3c4a46',.6,.5),(q*(HW-.03),(y0+y1)/2,.13),vox=.05,lump=.015)
with group(TUN):
    sheet([(-9,0),(9,0)],-16,YB,TF); side(1,-2.6,YB)
    for y in(3.6,7.2,10.8): box(.34,1.5,.12,mat('fff0cf',.4,0,emit=5),(0,y,SP+HW-.16),vox=.05,lump=0)
with group(WL): side(-1,-2.6,YB)
with group(WRF): side(1,-14,-2.6)
with group(FAR):       # stairs up to the daylight
    ST=mat('b3a68f',.7,.6,.3); n=11
    for i in range(n): box(2*HW,.62,.36*(1 if i else 1),ST,(0,YB+.3+i*.58,.18+i*.33),vox=.08,lump=.03)
    for q in(-1,1): box(.5,9,7,mat('cdbf9f',.8,.6,.3),(q*(HW+.25),YB+4.5,2.2),vox=.16,lump=.05,freq=.8)
    RM=mat('3c4a46',.4,.3)
    for q in(-1.9,1.9): blob(path([(q,YB+.2,1.3,.07),(q,YB+6.2,4.9,.07)],40),RM,vox=.05,lump=0)
    for q in(-1.9,1.9): [blob(path([(q,YB+.3+k*1.5,.2+k*.85,.045),(q,YB+.3+k*1.5,1.3+k*.9,.045)],12),RM,vox=.03,lump=0) for k in range(5)]
    for x,w,h,c in((-4.4,3.2,8.6,'b98a78'),(-1.2,2.6,6.9,'d3b48c'),(1.6,2.6,7.9,'9aa6b0'),(4.4,3.0,9.2,'c79a80')):
        box(w,1.5,h,mat(c,.8,.6),(x,YB+15,h/2),vox=.16,lump=.06)
        for zz in(4.6,5.7,6.8):
            if zz<h-.6: [box(.42,.2,.62,mat('5c6a7c',.3,.2),(x+dx,YB+14.2,zz),vox=.08,lump=.01) for dx in(-w*.24,w*.24)]
# =============================================================== the drum
DT=2.62; DR=[]; TEAL='1f7f86'
with group(DR):
    def dr(z): return .74+.22*math.sin(PI*min(1,max(0,(z-.25)/(DT-.25)))**.9)
    lathe([(0,.25)]+[(dr(z),z) for z in np.linspace(.25,DT-.06,16)]+[(dr(DT)+.02,DT-.05)],mat(TEAL,.38,.6,spec=.5),seg=56,lump=.02)
    lathe([(0,DT),(.4,DT+.004),(.72,DT),(.80,DT-.03),(.82,DT-.16)],mat('f0e3c6',.6,.35),seg=56,lump=.006)
    RP=mat('efe2c4',.8,.5)
    for z,r in((DT-.15,dr(DT-.15)+.05),(DT-.30,dr(DT-.3)+.03),(.42,dr(.42)+.04)): blob([(r*math.cos(a),r*math.sin(a),z,.052) for a in np.linspace(0,2*PI,110)],RP,vox=.03,lump=.008,freq=8)
    Z0,Z1=.46,DT-.34; pts=[]; K=22
    for i in range(K+1):
        a0=2*PI*i/K; z0=Z0 if i%2 else Z1
        if i<K:
            a1=2*PI*(i+1)/K; z1=Z1 if i%2 else Z0
            for j in range(30): u=j/30; a=a0+(a1-a0)*u; z=z0+(z1-z0)*u; r=dr(z)+.02; pts.append((r*math.cos(a),r*math.sin(a),z,.03))
    blob(pts,RP,vox=.024,smooth=2,lump=0)
    for a in(.5,2.6,4.7): blob(path([(.62*math.cos(a),.62*math.sin(a),.35,.10),(.78*math.cos(a),.78*math.sin(a),.07,.09)],8),mat('4a3426',.5),vox=.04)
SKINM=None
# sticks
STK=[]
for i in(0,1):
    e=empty(); blob(path([(0,0,.22,.05),(0,0,-.85,.042)],26)+[(0,0,-.95,.095,.095,.12)],mat('c98a4a',.45,.4),vox=.022,smooth=2,lump=.004,parent=e); STK.append(e)
def stick(i,h,tip): e=STK[i]; show(e,True); e.location=h; e.rotation_euler=(Vector(tip)-Vector(h)).to_track_quat('-Z','Y').to_euler()
# balloons
BM_=mat(YEL,.13,.12,.3,emit=.10,spec=.65); BAL=[]
for i in range(6):
    e=empty(); o=blob([(0,0,.03,.55,.55,.60),(0,0,-.12,.46,.46,.56),(0,0,-.62,.10,.10,.12)],BM_,vox=.05,smooth=8,lump=.006,parent=e); blob([(0,0,-.72,.045),(0,0,-.78,.085,.085,.035)],BM_,vox=.02,smooth=2,lump=0,parent=e)
    s=Tube(mat('f4ead6',.8,.2),ns=14,nr=6,lump=0); s.set([(0,0,-.78),(.15,-.05,-1.1),(-.14,.04,-1.4),(.06,0,-1.75)],[.014,.014]); s.o.parent=e; BAL.append(e)
def bal(i,p,rot=(0,0,0),k=1,sq=0): e=BAL[i]; show(e,True); e.location=p; e.rotation_euler=rot; e.scale=(k*(1+sq),k*(1+sq),k*(1-sq))
SCR=[]; _q=random.Random(4)
for i in range(11):
    a=_q.uniform(.10,.19); o=blob([(0,0,0,a,a*.7,.03),(a*.6,a*.3,.03,a*.6,a*.5,.03),(-a*.5,-a*.3,.05,a*.4,a*.6,.028)],BM_,vox=.02,smooth=2,lump=.02,freq=6); SCR.append(o)
# hat with coins
HAT=empty(); HM=mat('5b4a5e',.85,.7); lathe([(0,.05),(.42,.05),(.47,.0),(.56,.42),(.60,.47),(.98,.44),(1.02,.48),(.98,.52),(.58,.53),(.50,.45),(.42,.12),(0,.10)],HM,seg=48,lump=.025,parent=HAT); blob([(.575*math.cos(a),.575*math.sin(a),.36,.035,.035,.07) for a in np.linspace(0,2*PI,70)],mat('c9b28a',.7),vox=.03,lump=0,parent=HAT)
COIN=[]
for c in('c98a5a','d8d2c6','c98a5a','d8d2c6'): o=lathe([(0,-.03),(.15,-.03),(.165,-.015),(.165,.015),(.15,.03),(.12,.02),(0,.02)],mat(c,.28,.25,spec=.6),seg=28,lump=.004); COIN.append(o)
HP=(1.62,-1.45,0)
def hat(n=3,p=HP):
    show(HAT,True); HAT.location=p
    for i in range(n): show(COIN[i],True); COIN[i].location=(p[0]+(-.16,.17,.02,-.05)[i],p[1]+(-.05,.03,-.2,.16)[i],p[2]+.25+.04*i); COIN[i].rotation_euler=((.1,-.12,.25,.1)[i],(.1,.15,-.1,.2)[i],i)
# =============================================================== people
SKM='6b4430'; SKG='d9a27a'
MAN=Person('broad',skin=SKM,nose='643e2c',cloth='7c2f42',trim='5c2233',shirt='d9ccb0',hair='c9c4bb',style='bald',scale=1.0,legs='39404e',shoes='2e2420')
_b=mat('c9c4bb',.85,.7); J=[(-.60,.0,.50,.10),(-.56,-.16,.28,.15),(-.38,-.42,.05,.235),(0,-.53,.0,.23),(.38,-.42,.05,.235),(.56,-.16,.28,.15),(.60,.0,.50,.10)]
blob(path(J,8)+[(0,-.60,.20,.30,.12,.10),(0,-.52,-.14,.24,.15,.17)],_b,vox=.032,lump=.045,freq=5,parent=MAN.neck)
blob([(0,.10,1.20,.56,.54,.30),(0,.14,1.38,.38,.38,.20)]+[(.56*math.cos(a),.08+.53*math.sin(a),1.17-.10*math.sin(a),.085,.085,.10) for a in np.linspace(0,2*PI,60)],mat('5f6b3c',.95,.9),vox=.035,lump=.03,freq=4,parent=MAN.neck)
GIRL=Person('slim',skin=SKG,nose='cf9069',cloth='4a6f9e',trim='f0e6d0',hair='1f1a1c',style='long',scale=.68,legs='3b3a48',shoes='c8543a')
blob([(.46*math.cos(a),-.06+.42*math.sin(a),2.02+.03*math.sin(2*a),.13,.13,.11) for a in np.linspace(0,2*PI,40)],mat('f0e6d0',.85,.7),vox=.035,parent=GIRL.root,lump=.02)
WOM=Person('slim',skin='e6b592',nose='d99f7c',cloth='8a6688',trim='e0d3c0',hair='6a3f28',style='bun',scale=.97,legs='4a4652',shoes='3a2a2a')
YOU=Person('slim',skin='a8704c',nose='9a6444',cloth='5d8a5a',trim='dfe6d6',hair='2a1c18',style='short',scale=1.0,legs='3a4258',shoes='e6e0d4')
SUI=Person('broad',skin='efc3a2',nose='e2a98a',cloth='66707f',trim='525b69',shirt='efe8da',hair='8a5a34',style='balding',scale=.97,legs='4a515e',shoes='2e2420')
WH=mat('f3efe6',.35,.15,spec=.5); HPH=empty((0,0,0),YOU.neck)
blob([(.66*math.cos(a),.06,.66+.74*math.sin(a),.055) for a in np.linspace(0,PI,50)],WH,vox=.03,lump=0,parent=HPH); [blob([(q*.68,.0,.58,.12,.2,.24)],mat('c8543a',.4),vox=.03,lump=.01,parent=HPH) for q in(-1,1)]
HPN=empty((0,0,0),YOU.root); blob([(.60*math.cos(a),-.10+.52*math.sin(a),2.02,.055) for a in np.linspace(.2,PI-.2,40)],WH,vox=.03,lump=0,parent=HPN); [blob([(q*.42,-.50,1.94,.17,.10,.2)],mat('c8543a',.4),vox=.03,lump=.01,parent=HPN) for q in(-1,1)]
_ys=YOU.show
def _yshow(v): _ys(v); show(HPN,False)
YOU.show=_yshow
def phones_off(): show(HPH,False); show(HPN,True)
# crossed legs for sitting on the floor
CLG=empty((0,0,0),GIRL.root); _lm=mat('3b3a48',.75,.6); blob(path([(-.35,-.15,-.08,.30),(-.98,-.78,-.02,.27),(-.10,-1.18,-.14,.21)],12)+path([(.35,-.15,-.08,.30),(.98,-.78,-.02,.27),(.15,-1.02,-.10,.21)],12),_lm,vox=.045,parent=CLG,lump=.03)
blob([(.12,-1.24,-.16,.30,.18,.17)],mat('c8543a',.5,.5),vox=.035,parent=CLG); blob([(-.16,-1.06,-.10,.22,.17,.16)],mat('c8543a',.5,.5),vox=.035,parent=CLG)
_gs=GIRL.show
def _gshow(v): _gs(v); show(CLG,False)
GIRL.show=_gshow
TEAR=blob([(0,0,0,.036,.028,.045),(0,.004,.037,.021,.019,.032)],mat('cfe6f5',.05,0,emit=.25,spec=1),vox=.012,smooth=2,lump=0,parent=MAN.neck)
_ms=MAN.show
def _mshow(v): _ms(v); show(TEAR,False)
MAN.show=_mshow
ALL=(MAN,GIRL,WOM,YOU,SUI)
_pp=Person.pose
def _pose(s,*a,feet=None,**k): _pp(s,*a,feet=[(f[0],f[1],f[2]-.085) for f in feet] if feet else None,**k)      # soles on the tiles
Person.pose=_pose
# =============================================================== light
M0=dict(MOOD['noon'])
B=dict(M0,sun=0,win=0,rim=0,lamp=300)
MOOD.update(
 d1=dict(B,sky=(.72,.86,1.0),ss=1.25,key=560,kc=(1,.92,.80),fill=230,fc=(.72,.82,1),amb=.36),
 d2=dict(B,sky=(1.0,.80,.52),ss=1.25,key=540,kc=(1,.86,.68),fill=230,fc=(.72,.80,1),amb=.34),
 d3=dict(B,sky=(.62,.72,.82),ss=1.1,key=500,kc=(.92,.95,1),fill=250,fc=(.70,.80,1),amb=.36),
 d4=dict(B,sky=(1.0,.70,.36),ss=1.35,key=600,kc=(1,.84,.62),fill=250,fc=(.76,.82,1),amb=.38))
for m in MOOD.values(): m['out']=0
LAMP.location=(0,4.2,5.7); LAMP.data.shadow_soft_size=.7
RL=light('AREA',(1.9,5.2,5.4),(0,1.2,3.6),1.3,(1,.80,.55),0); LIGHTS=[RL]
def room(m,cam='front'):
    mood(m); show([TUN,FAR,DR],True); show(WL,cam!='side'); show(WRF,cam=='side'); RL.data.energy=260
    if cam=='side': aim(KEY,(-6.5,-3.5,7.5),(0,0,2.6)); aim(FILL,(-7,4.5,4.5),(0,0,2.6)); KEY.data.energy*=.9
    else: aim(KEY,(-4.2,-9,7.6),(0,0,2.5)); aim(FILL,(4.5,-10.5,4.0),(0,0,2.4))
def reset(t):
    for L in(TUN,WL,WRF,FAR,DR): show(L,False)
    show([HAT]+STK+BAL+SCR+COIN,False); [p.show(False) for p in ALL]
# =============================================================== acting
REST=.35
def up(t,hits):
    for a in hits:
        if a-.46<=t<a+.16: return kf(t,(a-.46,REST),(a-.13,1),(a,0),(a+.15,REST))
    return REST
MP=(0,1.72,1.42)
def man(t,hr=(),hl=(),amp=1,sticks=True,**k):
    """he stands behind the drum; hr / hl = times at which the right / left stick hits"""
    H=[];
    for i,(q,hits) in enumerate(((-1,hr),(1,hl))):
        u=up(t,hits)*amp; h=(q*.78,.62,3.02+.62*u); tip=(q*(.24+.16*u),-.02+.2*u,DT+.10+1.15*u); H.append(h)
        if sticks: stick(i,(h[0],h[1]-.16,h[2]+.07),tip)
    d=dict(loc=MP,yaw=0,lid=.25,brow=(-.05,.6),hands=H,hrot=[(.1,0,.5),(.1,0,-.5)],feet=[(-.35,1.72,.1),(.35,1.72,.1)]); d.update(k); MAN.show(True); MAN.pose(**d)
GP=(.24,-1.50,.30); BP=(-.72,-1.22,2.04)
def girl(t,hold=True,**k):
    """she sits on the floor, her back against the drum, the balloon between her cheek and the drum"""
    d=dict(loc=GP,yaw=0,lid=.3,brow=(.05,.25),hands=[(BP[0]-.02,BP[1]-.62,BP[2]-.16),(BP[0]+.40,BP[1]-.44,BP[2]-.44)] if hold else [(-.25,-2.25,.95),(.65,-2.25,.95)],hrot=[(-1.35,0,-.25),(-.1,0,-1.35)] if hold else None,feet=None,head=(-.22,-.05,-.10),look=(-.2,-.1)); d.update(k); GIRL.show(True); GIRL.pose(**d); show(CLG,d['feet'] is None)
def walk(p,t,a,b,T,yaw,step=.95,hold=None,**k):
    u=min(1,t/T); L=math.dist(a,b); s=L*u; dx,dy=(b[0]-a[0])/L,(b[1]-a[1])/L; q=s/step; kk=p.k; feet=[]
    for i,sg in((0,-1),(1,1)):
        n=math.floor((q+i)/2); w=((q+i)/2)%1; o=(2*n-i+.5)*step; z=0
        if w>.5: v=ease((w-.5)*2); o+=2*step*v; z=.3*math.sin(PI*v)*kk
        fx_=a[0]+dx*o+sg*.27*kk*math.cos(yaw); fy_=a[1]+dy*o+sg*.27*kk*math.sin(yaw); feet.append((fx_,fy_,.1+z))
    x,y=a[0]+dx*s,a[1]+dy*s; loc=(x,y,1.40*kk+.05*abs(math.sin(q*PI))); c,s_=math.cos(yaw),math.sin(yaw); W=lambda X,Y,Z:(x+c*X-s_*Y,y+s_*X+c*Y,loc[2]+Z); sw=.28*math.sin(q*PI)
    p.show(True); p.pose(loc=loc,yaw=yaw,hands=hold(W,sw) if hold else [W(-.85,-.1+sw,.1),W(.85,-.1-sw,.1)],feet=feet,**k)
# =============================================================== shots
def acam(): camera((0,-10.6,3.75),(0,.2,2.36),56,.55,focus=(0,-.6,3))
def wcam(): camera((0,-10.6,3.75),(0,.2,2.46),47.5,.6,focus=(0,-.6,3))
def s_hook(t):         # he plays for her, she turns her back
    room('d1'); acam(); man(t,(.62,1.9),(0.0,1.26),head=(.05,kf(t,(0,-.30),(1.4,-.34)),kf(t,(0,0),(1.6,.07))),look=(.1,-.45),lid=blink(t,(1.1,),.12),brow=(.0,kf(t,(0,.8),(1.5,1.15))))
    bal(0,(BP[0],BP[1],BP[2]+.0),(0,-.10,0)); girl(t,head=(kf(t,(0,-.1),(.8,-.42)),-.02,kf(t,(0,-.02),(.9,-.13))),look=(kf(t,(0,.1),(.6,-.35)),-.02),lid=blink(t,(1.5,),.22))
def s_pass(t):         # nobody stops
    room('d1'); camera((.15,-5.6,4.25),(.05,1.5,3.80),52,.3,focus=(0,1.1,4.0))
    man(t,(.5,1.8),(1.15,2.45),head=(kf(t,(.3,-.05),(1.0,.52),(1.9,.52),(2.5,.0)),kf(t,(0,-.05),(1.9,.0),(2.5,-.25)),kf(t,(1.9,0),(2.6,.06))),look=(kf(t,(.2,0),(.7,.45),(1.8,.5),(2.2,0)),kf(t,(0,0),(1.8,0),(2.3,-.35))),lid=blink(t,(1.95,),kf(t,(0,.12),(1.9,.15),(2.5,.38))),brow=(kf(t,(.3,.2),(1.8,.2),(2.5,-.1)),kf(t,(.3,.6),(2.4,1.1))))
    walk(YOU,t,(1.55,7.2),(1.7,-1.3),3.3,0,head=(.15,-.1,0),look=(.1,-.2),lid=.35,brow=(0,.1))
def s_hat(t):          # three coins, and feet that do not stop
    room('d1'); p=(.95,-2.5,0); hat(3,p); show(DR,False); camera((.95,-7.2,2.5),(.95,-2.2,.95),50,.5,focus=p)
    walk(SUI,t+.25,(1.95,2.2),(2.0,-4.4),2.7,0); walk(WOM,t+.3,(-.25,-5.0),(-.2,2.6),2.9,PI)
def s_again(t):        # next day: she comes, he hopes, she turns round and sits down
    room('d2'); acam(); hat(2); a=kf(t,(1.35,0),(2.15,1)); s=kf(t,(2.0,0),(2.9,1)); yaw=PI-.25-(PI-.25)*a+0; st=(.55,-2.15,.95); p=lerp(st,GP,s); c,sn=math.cos(yaw),math.sin(yaw)
    bf=(p[0]+.0*c+.86*sn,p[1]-.86*c,p[2]+1.05); b=lerp(bf,BP,s); bal(0,b,(0,-.1*s,0)); d=s
    h0=[(b[0]-.44*c-.18*sn,b[1]-.44*sn+.18*c,b[2]-.3),(b[0]+.44*c-.18*sn,b[1]+.44*sn+.18*c,b[2]-.3)]; h1=[(BP[0]-.02,BP[1]-.62,BP[2]-.16),(BP[0]+.40,BP[1]-.44,BP[2]-.44)]
    f0=[(p[0]-.2*c,p[1]-.2*sn,.1),(p[0]+.2*c,p[1]+.2*sn,.1)]; f1=[(.05,-2.45,.1),(.45,-2.45,.1)]; fz=.18*math.sin(PI*s)
    girl(t,loc=p,yaw=yaw,hands=[lerp(x,y,s) for x,y in zip(h0,h1)],hrot=[(-1.35*s,0,yaw-.25),(-.1*s,0,yaw-1.35*s)],feet=[tuple(np.add(lerp(x,y,s),(0,0,fz))) for x,y in zip(f0,f1)] if s<.8 else None,head=(-.3*s,kf(t,(0,.28),(1.2,.28),(1.9,0)),-.12*s),look=(-.25*s,0),lid=blink(t,(1.7,3.2),.22))
    man(t,(3.5,),(),head=(.06,kf(t,(0,-.12),(.7,-.18),(2.4,-.2),(3.2,-.34)),kf(t,(0,0),(.7,-.06),(2.2,-.06),(3.2,.08))),look=(.12,kf(t,(0,-.35),(2.4,-.38),(3,-.48))),lid=blink(t,(1.9,),kf(t,(0,.15),(.6,.0),(2.0,.02),(3.1,.34))),brow=(kf(t,(.1,0),(.7,.55),(1.9,.5),(2.8,-.1)),kf(t,(.1,.6),(.7,.3),(1.9,.35),(3.0,1.15))))
def tremble(t,hits):
    for a in hits:
        if 0<=t-a<.55: return math.sin((t-a)*40)*.045*(1-(t-a)/.55)
    return 0
def s_cheek(t):        # clue: cheek, balloon, drum; she closes her eyes
    room('d2'); H=(.35,1.1,1.85); camera((-.40,-5.9,2.75),(-.16,-.9,2.02),57,.35,focus=(0,-1.7,2.2)); q=tremble(t,H); bal(0,(BP[0]+.3*q,BP[1],BP[2]),(0,-.1,0),1,q); man(t,(.35,1.85),(1.1,))
    girl(t,head=(kf(t,(0,-.2),(.9,-.38)),-.02,kf(t,(.2,-.04),(1.1,-.20))),look=(kf(t,(0,-.25),(.7,-.4)),-.05),lid=kf(t,(.5,.25),(1.3,1)),low=kf(t,(.8,0),(1.5,.25)),brow=(kf(t,(.4,.05),(1.3,.18)),.45),breath=kf(t,(.6,0),(1.5,.03)))
def s_drop(t):         # clue: a stick falls right beside her; she does not look
    room('d3'); acam(); bal(0,BP,(0,-.1,0)); g=max(0,t-.75); fl=min(1,g/.42); z0=3.35; y=-.95-.35*fl; z=max(.07,z0-.3*g-9*g*g*1.05)
    man(t,(),(.5,) if 0 else (),sticks=False,loc=(0,1.72,1.42),lean=kf(t,(.9,0),(1.6,.10)),hands=[(-.78,.62,3.1),kf(t,(0,(.95,.35,3.4)),(.55,(1.15,-.35,3.5)),(1.3,(1.15,-.3,3.45)),(2.2,(.8,.55,3.1)))],head=(kf(t,(0,.1),(.5,.22),(1.9,.22),(2.7,.1)),kf(t,(0,-.2),(.6,-.38),(2.9,-.36)),kf(t,(1.6,0),(2.6,.10))),look=(kf(t,(.3,.2),(1.1,.28),(1.7,.1)),-.5),lid=blink(t,(1.65,),kf(t,(0,.1),(.9,.02),(2.0,.05),(2.8,.36))),brow=(kf(t,(.3,.3),(1.2,.45),(2.0,.3),(2.8,-.1)),kf(t,(.4,.5),(1.6,.5),(2.8,1.2))))
    stick(0,(-.78,.46,3.17),(-.2,-.1,DT+.5))
    if g<=0: h=kf(t,(0,(.95,.35,3.4)),(.55,(1.15,-.35,3.5)),(1.3,(1.15,-.3,3.45))); stick(1,(h[0],h[1]-.16,h[2]+.07),(h[0],h[1]-1.0,h[2]+.02))
    else:
        show(STK[1],True); bz=abs(math.sin(min(PI*2,(g-.6)*9)))*.32*max(0,1-(g-.6)/.7) if g>.6 else 0; STK[1].location=(1.15+.22*min(1,g/.6),-.95-.60*min(1,g/.6),max(.1,z)+bz); u=min(1,g/.6); STK[1].rotation_euler=(-PI/2*1.0+(.7*math.sin(u*PI)+.6*bz),0,-.06*u)
    girl(t,head=(-.38,-.02,-.2),look=(-.35,-.05),lid=blink(t,(2.3,),.42),low=.15,brow=(.1,.35))
def s_hurt(t):         # enough: both sticks go up
    room('d3'); show(WRF,False); camera((-.1,-5.0,4.05),(0,1.5,4.02),54,.3,focus=(0,1.1,4.1)); u=kf(t,(.9,0),(1.75,1))
    hs=[(q*(.80+.22*u),.55,3.0+1.55*u) for q in(-1,1)]; [stick(i,(h[0],h[1]-.16,h[2]+.07),(h[0]*.72,h[1]+.1-.5*(1-u),h[2]+.9*(2*u-1)+.05)) for i,h in enumerate(hs)]
    man(t,sticks=False,hands=hs,head=(.04,kf(t,(0,-.34),(.9,-.30),(1.6,-.02)),0),look=(.08,kf(t,(0,-.45),(1.0,-.40),(1.6,-.25))),lid=blink(t,(.55,),kf(t,(0,.32),(1.0,.22),(1.6,.10))),brow=(kf(t,(.7,-.05),(1.5,.0)),kf(t,(.6,1.1),(1.5,.25))),breath=kf(t,(.5,0),(1.5,.05)))
POP=1.5
SRC=[(_q.uniform(-1,1),_q.uniform(-1,.3),_q.uniform(.2,1.5),_q.uniform(-6,6),_q.uniform(-6,6),_q.uniform(0,6)) for _ in SCR]
def scraps(g,o=BP,floor=.06,keep=None):
    for i,(s,(a,b,c,r1,r2,r3)) in enumerate(zip(SCR,SRC)):
        v=1-math.exp(-g*5); x=o[0]+a*1.1*v+.12*math.sin(g*5+i); y=o[1]+b*.9*v-.05; z=o[2]+c*.9*v-1.5*max(0,g-.1)**1.3
        f=min(1,max(0,(z-floor)/.3)); show(s,True); s.location=(x,y,max(floor,z)); s.rotation_euler=((r1*g)*f,(r2*g)*f,r3+g*f)
def s_pop(t):          # harder and harder
    room('d3'); camera((-.15,-5.4,4.75),(-.22,-.35,2.62),50,.5,focus=(-.3,-.5,2.7)); hr=(.34,1.0,POP); hl=(.67,1.28)
    man(t,hr,hl,1.25); girl(t,hold=t<POP,head=(-.38,-.02,-.2),look=(-.35,-.05),lid=.5)
    if t<POP:
        if t>1.02: h=(-.90,.35,3.02+.75*up(t,(POP,))); u=up(t,(POP,)); stick(0,(h[0],h[1]-.16,h[2]+.07),(-.66,-.62-.1*(1-u),DT+.05+1.3*u))
        bal(0,(BP[0],BP[1]+.02,BP[2]+.14),(0,-.1,0),1,tremble(t,(.34,.67,1.0,1.28)))
    else:
        scraps((t-POP)*1.0+.05,(BP[0],BP[1],BP[2]+.14)); girl(t,hands=[(BP[0]-.02,BP[1]-.62,BP[2]-.16),(BP[0]+.40,BP[1]-.44,BP[2]-.44)],hrot=[(-1.35,0,-.25),(-.1,0,-1.35)],head=(-.38,-.02,-.2),look=(-.35,-.05),lid=.5)
EH=[(BP[0]-.02,BP[1]-.62,BP[2]-.16),(BP[0]+.40,BP[1]-.44,BP[2]-.44)]
def ears(p,t,x,y,yaw,j,**k):
    """jumps and covers both ears"""
    kk=p.k; z=1.40*kk+.42*math.sin(PI*min(1,t/.34)); c,s=math.cos(yaw),math.sin(yaw); w=(.86 if p.man else .74)*kk; hz=z+2.62*kk; u=kf(t,(0,.55),(.25,1)); W=lambda X,Y,Z:(x+c*X-s*Y,y+s*X+c*Y,Z); f=.36*math.sin(PI*min(1,t/.34))
    p.show(True); p.pose(loc=(x,y,z),yaw=yaw,lean=.04,hands=[W(-w,-.20,hz-1.1*(1-u)),W(w,-.20,hz-1.1*(1-u))],hrot=[(-1.5,0,yaw-.2),(-1.5,0,yaw+.2)],feet=[W(-.28,0,.1+f),W(.28,0,.1+f)],**k)
def s_jump(t):         # everybody jumps, only she does not
    room('d3'); camera((0,-10.6,3.75),(0,.2,2.50),43.5,.6,focus=(0,-.6,3)); scraps(t+.12); ears(WOM,t,-1.66,.45,.28,0,head=(kf(t,(.3,.0),(1.0,.35)),-.06,0),look=(kf(t,(.4,0),(.9,.2)),kf(t,(.4,.05),(.9,-.2))),lid=blink(t,(1.7,),.0),brow=(.16,.9)); ears(SUI,t-.04 if t>.04 else 0,1.66,.4,-.28,1,head=(kf(t,(.3,0),(1.0,-.35)),-.06,0),look=(kf(t,(.4,0),(.9,-.2)),kf(t,(.4,.05),(.9,-.2))),lid=blink(t,(2.0,),.0),brow=(.5,.9))
    j=.16*math.sin(PI*min(1,t/.3)); u=kf(t,(0,.3),(.35,1)); hs=[(q*(.80+.05*u),.75,3.0+.95*u+j) for q in(-1,1)]; [stick(i,(h[0],h[1]-.16,h[2]+.07),(h[0]*.92,h[1]-.1,h[2]+.9)) for i,h in enumerate(hs)]
    man(t,sticks=False,loc=(0,1.85,1.42+j),lean=-.06,hands=hs,head=(-.1,kf(t,(0,0),(.5,-.28)),0),look=(-.15,kf(t,(0,-.1),(.5,-.45))),lid=0,brow=(.5,.95))
    girl(t,hands=EH,hrot=[(-1.35,0,-.25),(-.1,0,-1.35)],head=(-.36,-.02,-.18),look=(-.35,-.05),lid=blink(t,(2.0,),.34),brow=(.05,.3))
def s_empty(t):        # she feels that it is gone
    room('d3'); camera((-.05,-6.2,2.65),(.20,-1.3,1.72),56,.3,focus=(.2,-1.75,2.1)); scraps(9)
    g=kf(t,(.9,0),(1.8,1)); show(SCR[0],True); SCR[0].location=(.24,-2.42,1.16); SCR[0].rotation_euler=(.55,0,.4); SCR[0].scale=(1.25,)*3
    e=[(.04,-2.30,1.0),(.45,-2.30,1.0)]; h=[lerp(a,b,g) for a,b in zip(EH,e)]
    if g<1: SCR[0].location=lerp((-.35,-1.95,1.75-.45*kf(t,(0,0),(.9,1))),(.24,-2.42,1.16),g)
    girl(t,hands=h,hrot=[(-1.35+1.45*g,0,-.25+.65*g),(.1*g,0,-1.35+.95*g)],head=(kf(t,(.3,-.30),(1.0,-.34),(1.8,-.02)),kf(t,(.3,0),(1.9,-.22)),kf(t,(.5,-.12),(1.8,0),(2.8,.10))),look=(kf(t,(.2,-.3),(.8,-.4),(1.5,-.05)),kf(t,(.3,0),(1.5,-.45))),lid=blink(t,(.45,1.25,2.5),kf(t,(0,.15),(1.4,.14))),brow=(kf(t,(.4,.1),(1.8,.05)),kf(t,(.4,.3),(2.0,1.0))))
def s_test(t):         # he knocks his sticks together behind her head: nothing
    room('d3'); camera((0,-8.6,4.0),(.05,0,2.86),66,.45,focus=(.1,-.6,2.9)); scraps(9); K=(11/12,17/12); g=kf(t,(0,0),(.7,1)); o=.30
    for a in K:
        if a-.25<t<a+.25: o=kf(t,(a-.25,.30),(a-.1,.42),(a,.035),(a+.25,.30))
    c=(.34,-.72,3.16); hs=[lerp((-.78,.62,3.1),(c[0]-.62-o*.5,.02,3.38),g),lerp((.78,.62,3.1),(c[0]+.62+o*.5,.02,3.38),g)]; [stick(i,(h[0],h[1]-.16,h[2]+.04),(c[0]+(-1,1)[i]*o*.9,c[1],c[2]+.05)) for i,h in enumerate(hs)]
    man(t,sticks=False,loc=(.05,1.60,1.42),lean=.26*g,hands=hs,head=(.06,kf(t,(0,-.15),(.7,-.05),(1.7,-.05),(2.5,-.10)),kf(t,(1.7,0),(2.4,.08))),look=(.08,-.5),lid=blink(t,(1.95,),.04),brow=(kf(t,(.2,.2),(1.6,.3),(2.2,.5)),kf(t,(.3,.6),(1.6,.5),(2.4,1.2))))
    show(SCR[0],True); SCR[0].location=(.24,-2.42,1.16); SCR[0].rotation_euler=(.55,0,.4); girl(t,hands=[(.04,-2.30,1.0),(.45,-2.30,1.0)],hrot=[(.1,0,.4),(.1,0,-.4)],head=(-.02,-.22,.06),look=(-.05,-.45),lid=blink(t,(2.1,),.16),brow=(.05,1.0))
def s_heart(t):        # he understands
    room('d3'); camera((.05,-3.9,4.0),(0,1.5,3.92),55,.28,focus=(0,1.1,4.1)); d=kf(t,(1.6,0),(3.0,1)); hs=[(-.72,.55,3.15-.75*d),(.72,.55,3.15-.75*d)]
    man(t,sticks=False,hands=hs,head=(kf(t,(1.1,.05),(1.9,-.22),(2.6,-.22),(3.3,.04)),kf(t,(0,-.22),(1.2,-.16),(2.6,-.30),(3.5,-.26)),kf(t,(2.2,0),(3.4,.09))),look=(kf(t,(1.0,.08),(1.5,-.4),(2.4,-.35),(2.9,.08)),kf(t,(0,-.45),(1.3,-.5),(3.0,-.45))),lid=blink(t,(.9,2.55),kf(t,(0,.05),(.5,.0),(2.2,.02),(3.3,.26))),low=kf(t,(2.4,0),(3.4,.22)),brow=(kf(t,(.1,.35),(.7,.5),(2.4,.25),(3.4,.10)),kf(t,(.1,.7),(2.0,1.1),(3.2,1.45))),breath=kf(t,(.3,0),(1.1,.035),(1.8,.03),(2.8,-.02)))
    if t>=2.5: show(TEAR,True); TEAR.location=(-.29-.03*kf(t,(2.5,0),(4,1)),-.60,kf(t,(2.5,.53),(3.0,.50),(4.0,.36)))
GS=(.0,-1.42,.95)      # where she stands facing the drum
def palm(x=.16,y=-.50): return (x,y,DT+.10)
def s_palm(t):         # she gets up and lays her hand on the drum: again, please
    room('d3','side'); camera((-8.6,-.9,4.0),(0,.05,2.62),43,.5,focus=(0,-.6,2.9)); g=kf(t,(.15,0),(.95,1)); h=lerp((.42,-1.9,2.2),palm(),g); k=kf(t,(1.5,0),(2.2,1))
    GIRL.show(True); GIRL.pose(loc=GS,yaw=PI+.35,lean=.10*g,feet=[(.2,-1.45,.1),(-.2,-1.45,.1)],hands=[h,(-.55,-1.55,1.75)],hrot=[(0,0,PI),(0,0,PI)],head=(0,kf(t,(.2,-.18),(.9,-.16),(1.6,.24)),kf(t,(1.5,0),(2.3,.10))),look=(0,kf(t,(.9,-.35),(1.5,.35))),lid=blink(t,(1.1,2.6),.12),brow=(.1,kf(t,(.9,.5),(1.9,1.0))))
    man(t,sticks=False,loc=(0,1.78,1.42),yaw=-.25,lean=.06*k,hands=[(-.75,.95,2.35),(.75,.95,2.35)],head=(0,kf(t,(0,-.3),(3,-.38)),kf(t,(1.5,0),(2.6,-.10))),look=(0,-.4),lid=blink(t,(1.7,),.12),brow=(kf(t,(.8,.1),(1.5,.35)),1.1))
def s_tap(t):          # his fingers tap; the yellow scrap dances; she feels it
    room('d3'); show(DR,True); camera((-.45,-3.5,5.1),(.02,.02,2.66),56,.45,focus=(.0,-.2,2.75)); H=(.75,1.65,2.25); u=.0
    for a in H:
        if a-.3<t<a+.2: u=kf(t,(a-.3,0),(a-.1,1),(a,-.0),(a+.2,0)) if t<a else 0
    if t<.45: u=1
    hm=(-.10+.0*t,.58,DT+.17+.34*u); MAN.show(True); MAN.pose(loc=(0,2.15,1.42),lean=.12,hands=[hm,(.95,1.6,2.4)],hrot=[(-.10+.45*u,0,0),None]); q=0
    for a in H:
        if 0<=t-a<.42: q=math.sin(PI*(t-a)/.42)
    show(SCR[0],True); SCR[0].location=(-.34,-.05,DT+.05+.34*q); SCR[0].rotation_euler=(.9*q,.5*q,.6+.5*sum(t>=a for a in H)); SCR[0].scale=(1.3,)*3
    GIRL.show(True); GIRL.pose(loc=(.25,-1.9,.9),yaw=PI,hands=[(.34,-.34,DT+.10),None],hrot=[(0,0,PI+.1),None],sh=[(.6,-1.75,2.1),None]); show(GIRL.root,False); show(GIRL.arm[1].o,False); show(GIRL.hand[1],False)
def s_feel(t):         # her face
    room('d3','side'); camera((-3.9,1.5,4.0),(-.02,-1.20,2.74),68,.8,focus=(-.2,-1.1,2.75)); aim(KEY,(-6.5,1.5,7),(0,-1.2,2.6)); aim(FILL,(-3,7,4.5),(0,-1,2.6)); RL.data.energy=90; KEY.data.energy*=.9
    GIRL.show(True); GIRL.pose(loc=GS,yaw=PI+.6,lean=.06,feet=[(.2,-1.45,.1),(-.2,-1.45,.1)],hands=[palm(.52,-.42),(-.60,-1.5,1.6)],hrot=[(0,0,PI),(0,0,PI)],head=(kf(t,(0,.1),(1.2,.2)),kf(t,(0,-.12),(.6,-.05),(1.6,.08)),kf(t,(1.0,0),(2.0,-.10))),look=(kf(t,(.6,0),(1.0,.1)),kf(t,(.2,-.35),(.8,.05))),lid=blink(t,(),kf(t,(.2,.3),(.5,.0),(1.3,.0),(2.0,1))),low=kf(t,(1.0,0),(1.8,.45)),brow=(kf(t,(.25,0),(.6,.16)),kf(t,(.3,.9),(1.9,.6))),breath=kf(t,(.3,0),(1.0,.04)))
def s_coins(t):        # his last coins
    room('d3'); camera((1.0,-5.4,3.1),(1.38,-1.4,.72),58,.5,focus=HP); hat(0); g=kf(t,(.1,0),(.75,1)); l=kf(t,(1.05,0),(1.9,1)); h=(HP[0]-.02+.15*(1-g),HP[1]+.30,HP[2]+.62+2.1*(1-g)+2.3*l)
    for i in range(3):
        b=Vector((HP[0]+(-.16,.17,.02)[i],HP[1]+(-.05,.03,-.2)[i],.14+.03*i)); show(COIN[i],True); COIN[i].location=b if t<1.0 else (h[0]+(-.09,.09,0)[i],h[1]-.17-.03*i,h[2]-.07+.03*i); COIN[i].rotation_euler=(.1+.5*(t>1),.1,i)
    MAN.show(True); MAN.pose(loc=(HP[0]-.2,1.4,1.2),lean=.5,hands=[h,None],hrot=[(-.55,0,0),None],sh=[(HP[0]+.25,.9,3.7),None]); show(MAN.root,False); show(MAN.arm[1].o,False); show(MAN.hand[1],False)
def s_gift(t):         # next day: a new one
    room('d4'); camera((.0,-10.2,3.55),(-.03,-1.2,2.35),54,.5,focus=(0,-1.6,2.8)); g=kf(t,(.25,0),(1.2,1)); h=kf(t,(1.35,0),(2.2,1)); b=lerp(lerp((-.55,-2.0,2.05),(-.02,-2.15,2.25),g),(.62,-2.18,2.02),h); bal(0,b,(0,.06*math.sin(t*2),0))
    for i,(x,z,r) in enumerate(((-.25,4.35,-.12),(.45,4.1,.06),(1.05,3.8,.2))): bal(i+1,(x+.02*math.sin(t*1.3+i),.25,z),(0,r,0))
    MAN.show(True); rel=kf(t,(2.0,0),(2.8,1)); MAN.pose(loc=(-1.02,-1.35,.98),yaw=.85,lean=.05,feet=[(-1.15,-1.75,.1),(-.95,-.85,.1)],hands=[lerp((b[0]-.50,b[1]-.34,b[2]-.34),(-.85,-2.15,1.6),rel),lerp((b[0]-.46,b[1]+.32,b[2]-.30),(-.35,-1.55,1.55),rel)],hrot=[(.6,0,1.1),(.6,0,1.3)],head=(kf(t,(0,-.0),(2.8,.1)),kf(t,(0,-.18),(3,-.14)),kf(t,(2.4,0),(3.3,.08))),look=(.1,-.22),lid=blink(t,(1.0,2.7),.12),low=kf(t,(2.3,.1),(3.0,.5)),brow=(.25,kf(t,(0,.8),(3.0,.5))))
    w=kf(t,(.7,0),(1.35,1)); GIRL.show(True); GIRL.pose(loc=(1.12,-1.65,.95),yaw=-.85+.45*rel,feet=[(.95,-1.55,.1),(1.25,-1.85,.1)],hands=[lerp((.75,-2.2,1.45),(b[0]-.02+.02,b[1]-.52,b[2]-.16),h if h>0 else .35*w),lerp((1.35,-1.35,1.5),(b[0]+.45,b[1]-.20,b[2]-.36),h if h>0 else .2*w)],hrot=[(.8,0,-.8),(.8,0,-.4)],head=(kf(t,(0,0),(2.2,0),(3.2,-.12)),kf(t,(0,.15),(1.0,.0),(1.9,-.02),(2.9,.14)),kf(t,(2.3,0),(3.2,-.16))),look=(kf(t,(0,-.05),(2.4,-.1)),kf(t,(0,.2),(.9,-.1),(2.3,-.1),(2.8,.2))),lid=blink(t,(.6,2.5),kf(t,(.2,.2),(.8,.0),(2.4,.05),(3.2,.16))),low=kf(t,(2.2,0),(3.0,.5)),brow=(kf(t,(.3,0),(.9,.24)),.5))
def s_end(t):          # the first picture again. Now everybody listens her way
    room('d4'); wcam(); H=(.5,2.0,3.5,5.0); hat(4); man(t,(.5,3.5),(2.0,5.0),.8,head=(.05,kf(t,(0,-.30),(1.6,-.30),(2.6,.02)),kf(t,(1.6,0),(2.8,.07))),look=(.08,-.45),lid=kf(t,(0,.16),(1.5,.2),(2.3,1)),low=.45,brow=(kf(t,(0,.2),(2.4,.3)),.55))
    q=tremble(t,H); bal(0,BP,(0,-.1,0),1,q*.8); girl(t,head=(-.36,-.02,kf(t,(0,-.14),(1.2,-.20))),look=(-.3,-.05),lid=kf(t,(.3,.2),(1.0,1)),low=.35,brow=(.18,.45),breath=.02*math.sin(t*1.6))
    for p,i,x,y,yaw,lt,hd in((WOM,1,-1.62,.75,.45,.9,-.12),(YOU,2,1.64,.7,-.45,.5,.12)):
        kk=p.k; c,s=math.cos(yaw),math.sin(yaw); W=lambda X,Y,Z:(x+c*X-s*Y,y+s*X+c*Y,Z); b=W(0,-.98,2.62); bal(i,b,(0,0,0),.95,tremble(t-.04,H)*.5); p.show(True)
        p.pose(loc=(x,y,1.4*kk),yaw=yaw,feet=[W(-.27,0,.1),W(.27,0,.1)],hands=[W(-.46,-1.12,2.36),W(.46,-1.12,2.36)],hrot=[(.7,0,yaw-.5),(.7,0,yaw+.5)],head=(0,-.14,hd),lid=kf(t,(lt,.3),(lt+.7,1)),low=.35,brow=(.15,.5))
    phones_off()
SHOTS=[('s01',s_hook,2.2),('s02',s_pass,2.6),('s03',s_hat,1.8),('s04',s_again,3.8),('s05',s_cheek,2.6),('s06',s_drop,3.0),('s07',s_hurt,2.0),('s08',s_pop,2.1),('s09',s_jump,2.6),('s10',s_empty,3.2),('s11',s_test,3.0),('s12',s_heart,4.0),
 ('s13',s_palm,3.2),('s14',s_tap,3.0),('s15',s_feel,2.6),('s16',s_coins,2.0),('s17',s_gift,4.0),('s18',s_end,6.0)]
TITLE='She Turned Her Back'; SIZE=(810,1440); TITLE_Y=.80
MARGIN=dict(s02=40,s03=45,s04=40)
RATE={k:8 for k in('s05','s07','s10','s12','s15','s17','s18')}
ZOOM=dict(s01=(1.0,1.05,.5,.45),s12=(1.0,1.12,.5,.42),s10=(1.0,1.08,.5,.42),s18=(1.22,1.0,.5,.52),s09=(1.0,1.04,.5,.5))
import os
def thumb(t):          # THUMB=1 python3 ../../engine/render.py thumb tt:0
    room('d3'); mood('d3'); aim(KEY,(-3.2,-8,6.5),(0,-1,3.2)); KEY.data.energy=420; FILL.data.energy=120; LAMP.data.energy=90; RL.data.energy=420; show(DR,False); camera((0,-7.6,3.6),(0,-1,2.72),55,1.3,focus=(0,-2.3,3.0))
    bal(0,(-.50,-2.75,2.20),(0,-.12,0),.95); GIRL.show(True); GIRL.pose(loc=(.46,-2.4,.92),yaw=0,hands=[(-.48,-3.36,2.02),(-.12,-3.16,1.72)],hrot=[(-1.35,0,-.25),(-.1,0,-1.35)],head=(-.18,.02,-.14),look=(.25,.0),lid=.02,brow=(.08,1.0))
    hs=[(-.95,.0,3.95),(.98,.0,4.0)]; MAN.show(True); MAN.pose(loc=(.0,.9,1.48),yaw=0,hands=hs,head=(0,-.2,.05),look=(0,-.4),lid=.05,brow=(.1,1.0)); [stick(i,(h[0],h[1]-.16,h[2]+.07),(h[0]*.8,h[1]-.3,h[2]+.9)) for i,h in enumerate(hs)]
if os.environ.get('THUMB'): SHOTS.append(('tt',thumb,1.0))
