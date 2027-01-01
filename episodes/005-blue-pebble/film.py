from people import *; from fx import *
import contextlib
PI=math.pi
@contextlib.contextmanager
def group(L):
    a=set(bpy.data.objects); yield; L.extend(o for o in bpy.data.objects if o not in a and o.parent is None)
def lerp(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
def aim(l,p,to): l.location=p; l.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler()
sky.location=(0,110,30); sky.scale=(260,170,1)
# a sky with a soft gradient: colours come from top= and sky= (near the hills) in the mood
_n=SKY.node_tree; _g=_n.nodes.new('ShaderNodeNewGeometry'); _s=_n.nodes.new('ShaderNodeSeparateXYZ'); _m=_n.nodes.new('ShaderNodeMapRange'); _m.inputs['From Min'].default_value=14; _m.inputs['From Max'].default_value=46
MIXS=_n.nodes.new('ShaderNodeMix'); MIXS.data_type='RGBA'; _n.links.new(_g.outputs['Position'],_s.inputs[0]); _n.links.new(_s.outputs['Z'],_m.inputs[0]); _n.links.new(_m.outputs[0],MIXS.inputs[0]); _n.links.new(MIXS.outputs[2],SKYE.inputs[0])
def _skyc(m): MIXS.inputs[6].default_value=(*m['sky'],1); MIXS.inputs[7].default_value=(*m.get('top',m['sky']),1)
ON_MOOD.append(_skyc)
BLUE='1652c8'; WHITE='f3ede0'; BRY=30
# =============================================================== the river valley
LAND=[]; BRIDGE=[]; JET=[]
def grid(x0,x1,y0,y1,nx,ny,f,m):
    X=np.linspace(x0,x1,nx); Y=np.linspace(0,1,ny)**1.6*(y1-y0)+y0
    V=[(x,y,f(x,y)) for y in Y for x in X]; F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    me=bpy.data.meshes.new('g'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); return link(me,'g')
with group(LAND):
    def wav(x,y): return -.06+.055*math.sin(y*1.9+1.6*math.sin(x*.45)+.5*x)+.05*noise.noise(Vector((x*.5,y*1.3,0)))+.03*noise.noise(Vector((x*1.6,y*3,4)))
    WATER=grid(-34,34,-16,75,170,330,wav,mat('4f958c',.24,.35,.25,spec=.6))
    G1=mat('7c9c4e',.85,.8,.22); G2=mat('93ab58',.85,.8,.22); SOIL=mat('a07a54',.85,.8,.3)
    for s in(-1,1):
        blob([(s*17,y,-.6,7.2+.8*math.sin(y*.3+s),5,2.6) for y in range(-6,64,4)],SOIL,vox=.3,lump=.25,freq=.5)
        blob([(s*(19.2-.4*math.sin(y*.4)),y,.4,7.4+.7*math.sin(y*.33+s),5,3.4+2.6*math.exp(-((y-BRY)/11)**2)) for y in range(-6,64,4)],G1 if s<0 else G2,vox=.3,lump=.3,freq=.5)
    for x,y,z,a,b,c,col in((-22,74,-2,20,9,15,'86a86a'),(20,76,-2,22,9,18,'7da075'),(0,86,-3,24,9,14,'9bb58a'),(-34,94,0,24,8,27,'a9bfa6'),(26,98,0,30,8,30,'b4c6b4')): blob([(x,y,z,a,b,c)],mat(col,.9,.7,.12),vox=.7,lump=.9,freq=.16)
    for i,(x,y,z,k) in enumerate(((-13.6,20,4.4,1.5),(-15.5,26,6,1.9),(13.4,22,4.6,1.6),(16,18,4.3,2.0),(-12.4,42,4.4,1.7),(12.6,44,4.3,1.8),(-14.5,10,3.8,1.5),(15,8,3.8,1.4),(-15,50,4,2.2),(15,54,4,2.2))):
        blob([(x,y,z+.3*k,.17*k,.17*k,1.0*k)],mat('6a4a34',.8),vox=.14); blob([(x,y,z+1.9*k,.9*k,.9*k,.95*k),(x+.55*k,y,z+1.45*k,.6*k,.6*k,.6*k),(x-.55*k,y,z+1.55*k,.6*k,.6*k,.55*k)],mat(('5d8a4a','6f9a4c','4f7d4e')[i%3],.85,.8),vox=.16,lump=.2,freq=1.1)
    for x,y,z,k in((-9.5,24,.5,1),(9.3,18,.4,.8),(9.8,38,.5,1.2),(-9.4,12,.4,.8)): blob([(x,y,z,.9*k,.8*k,.7*k),(x+.9*k,y-.4,z-.2,.5*k,.5*k,.4*k)],mat('9d978a',.8,.7),vox=.12,lump=.1,freq=1.3)
    for q,(x,z,k) in enumerate(((-15,44,1.5),(17,52,1.9),(-3,58,1.2))): blob([(x+dx*k,104,z+dz*k,r*k,1.2*k,r*.55*k) for dx,dz,r in((-3.4,0,2.0),(-1,.7,2.6),(1.6,.3,2.4),(3.8,-.1,1.6))],mat('fff6ea',.9,.5,.2,emit=.25),vox=.4,lump=.25,freq=.5)
PX=5.0
def deckz(x): return 6.9+.55*(1-(x/11)**2)
with group(BRIDGE):       # looks like her three pebbles: two grey stones and a blue one with a white line
    ST=mat('a39d92',.8,.8,.3)
    for s in(-1,1): blob([(s*PX,BRY,2.6,1.75,1.9,4.2),(s*PX,BRY,-.2,1.9,2.0,1.8)],ST,vox=.16,lump=.12,freq=.7)
    blob([(x,BRY,deckz(x),1.3,2.0,.78) for x in np.linspace(-11.5,11.5,50)],mat(BLUE,.35,.5,.3,spec=.5),vox=.13,lump=.05,freq=.8)
    blob([(x,BRY-2.0,deckz(x)+.02,.14,.12,.10) for x in np.linspace(-11.5,11.5,260)],mat(WHITE,.6,.3),vox=.06,lump=0)
    for x in np.linspace(-11,11,12): blob([(x,BRY-1.75,deckz(x)+1.15,.10,.10,.62)],mat(WHITE,.6,.3),vox=.06,lump=0)
    blob([(x,BRY-1.75,deckz(x)+1.75,.16,.11,.10) for x in np.linspace(-11.5,11.5,220)],mat(WHITE,.6,.3),vox=.06,lump=0)
WK=[]
for c,h in(('c8553d','2a1d18'),('e8d9b8','5a3a28'),('7a4f8a','1d1614'),('3f8a6a','c9c2b8'),('d88a3a','2a1d18')):
    e=empty(); blob([(0,0,1.0,.48,.4,.85),(0,0,1.6,.36,.32,.4)],mat(c,.75),vox=.07,parent=e); blob([(0,0,2.25,.36,.35,.4)],mat('a8714c',.6),vox=.06,parent=e); blob([(0,.1,2.45,.38,.37,.32)],mat(h,.8),vox=.06,parent=e); WK.append(e)
def walkers(t):
    for i,e in enumerate(WK):
        d=(1,-1)[i%2]; x=((i*5.3+3+d*t*(1.25+.12*i)+12)%24)-12; show(e,True); e.location=(x,BRY-.5+.55*(i%3),deckz(x)+.72+.12*abs(math.sin(t*7+i))); e.rotation_euler=(0,.05*math.sin(t*7+i),0)
with group(JET):
    PL=mat('9a7048',.7,.7); PD=mat('6b4a33',.7,.7)
    for i in range(9): box(.62,4.2,.16,PL,(.72+i*.66,-.2+R.uniform(-.08,.08),.87),vox=.06,lump=.03)
    for x in(.75,3.4,6.0):
        for y in(-2.1,1.7): blob([(x,y,.45,.17,.17,1.0)],PD,vox=.06)
# =============================================================== boat
BOAT=empty(); L_=3.9; WD=mat('8f5c38',.6,.7); WD2=mat('b98a58',.6,.6); RIMM=mat('e6d3a6',.6,.5)
def hw(u): return 1.30*(1-abs(u)**2.7)+.04
def rim(u): return 1.12+.62*u**4
def hull():
    nu,nv=61,21; V=[];F=[]
    for i in range(nu):
        u=-1+2*i/(nu-1)
        for j in range(nv): v=-1+2*j/(nv-1); zb=-.35+.55*u**4; V.append((u*L_*(1+.05*abs(v)**2*abs(u)),hw(u)*math.copysign(abs(v)**.75,v),zb+(rim(u)-zb)*abs(v)**2.2))
    for i in range(nu-1):
        for j in range(nv-1): a=i*nv+j; F.append((a,a+nv,a+nv+1,a+1))
    me=bpy.data.meshes.new('h'); me.from_pydata(V,[],F); me.update(); o=link(me,'h',BOAT); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.14; md.offset=0
    bpy.context.view_layer.update(); m2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=m2; finish(o,WD,.05,3,.025,1.6)
hull()
for s in(-1,1):
    blob([(u*L_*1.04,s*hw(u),rim(u)+.02,.12,.11,.09) for u in np.linspace(-1,1,150)],RIMM,vox=.04,lump=.012,parent=BOAT)
    for z in(.35,.75): blob([(u*L_*(1.0),s*(hw(u)*(.80+.24*z)+.07),z+.35*u**4,.10,.05,.045) for u in np.linspace(-.93,.93,120)],mat('7a4a2c',.7,.6),vox=.04,lump=.01,parent=BOAT)
    blob([(-.35,s*1.30,1.26,.10,.09,.16)],mat('4a4440',.4),vox=.03,parent=BOAT)      # oar lock
box(5.6,1.75,.1,WD2,(0,0,.14),vox=.06,parent=BOAT)
for x,w in((-1.45,2.2),(.72,2.35),(2.15,1.95)): box(.78,w,.15,WD2,(x,0,.86),vox=.05,lump=.02,parent=BOAT)
WAKE=[blob([(x,s*(1.15+.22*(x/3)+.10*math.sin(x*3)),.05,.30,.07,.05) for x in np.linspace(-3,4.6-.5*k,34)],mat('dbe9e0',.4,.3),vox=.045,lump=.03,freq=3,parent=BOAT) for k,s in enumerate((-1,1))]
OAR=[]
for s in(-1,1):
    e=empty(); blob(path([(-.25,0,0,.075),(3.4,0,0,.07)],60),mat('c79a62',.6,.5),vox=.035,lump=.008,parent=e); blob([(3.9,0,0,.75,.24,.06)],mat('c79a62',.6,.5),vox=.035,parent=e); OAR.append(e)
def W(x,y,z):
    a=BOAT.rotation_euler[2]; l=BOAT.location; return (l[0]+x*math.cos(a)-y*math.sin(a),l[1]+x*math.sin(a)+y*math.cos(a),l[2]+z)
def boat(loc=(0,0,0),rz=0,wake=False): show(BOAT,True); BOAT.location=loc; BOAT.rotation_euler=(0,0,rz); show(WAKE,wake)
def oars(hands):
    """oars through the locks; hands in world"""
    for s,e,h in zip((-1,1),OAR,hands):
        show(e,True); k=Vector(W(-.35,s*1.34,1.38)); h=Vector(h); e.location=h; e.rotation_euler=(k-h).to_track_quat('X','Z').to_euler()
def stroke(t,T=1.9):
    a=2*PI*t/T; return .95+.34*math.cos(a),1.72+.13*math.sin(a),-.10+.15*math.cos(a)      # forward, height, lean(back..)
# =============================================================== people
def wrap(p,c):        # cloth tied around the head
    blob([(0,.08,1.08,.58,.56,.34)],mat(c,.85,.8),parent=p.neck,lump=.03,freq=3); blob([(.545*math.cos(a),.05+.53*math.sin(a),1.20-.10*math.sin(a)+.02*math.sin(5*a),.13,.13,.105) for a in np.linspace(0,2*PI,46)],mat(c,.85,.8),parent=p.neck,lump=.03,freq=4)
def man(hair): 
    p=Person('broad',skin='a46c46',nose='985f3e',cloth='6a6f4e',trim='4f5238',shirt='e6dac0',hair=hair,style='balding',moustache=True,scale=1,legs='5a4a40',shoes='4a3326'); wrap(p,'c4502f')
    p.ban=[blob([(.158*math.cos(a),-.05+.03*math.sin(a)+.05*q,.03+.150*math.sin(a),.040,.045,.040) for q in(-1,1) for a in np.linspace(0,2*PI,40)],mat('efe6d2',.9,.5),vox=.022,lump=.008,parent=h) for h in p.hand]; return p
MAN=man('2c221d'); OLD=man('efeae0')
SKG='9c6444'
GIRL=Person('slim',skin=SKG,nose='905a3c',cloth='e2a12c',trim='d8452f',hair='1f1512',style='braids',scale=.64,legs='5b4636',shoes='5a3626')
bag=blob([(0,.78,1.15,.52,.24,.55)],mat('8a4a30',.6,.6),parent=GIRL.root)
for q in(-1,1): blob(path([(q*.33,-.36,2.0,.05),(q*.42,-.56,1.45,.05),(q*.56,-.48,.95,.05)],12),mat('8a4a30',.6),vox=.035,parent=GIRL.root,lump=.01)
WOM=Person('slim',skin=SKG,nose='905a3c',cloth='e2a12c',trim='d8452f',hair='1f1512',style='braids',scale=.92,legs='46546a',shoes='4a3326')
for q in(-1,1): blob(path([(q*.04,-.60,1.80,.05),(q*.22,-.52,1.96,.10),(q*.36,-.36,2.06,.08)],10),mat('f0e6d0',.7),vox=.03,parent=WOM.root,lump=.01)
HELM=empty((0,0,0),WOM.neck); HMT=mat('f7f4ea',.3,.25,spec=.5)
blob([(0,.05,1.08,.66,.66,.42)],HMT,vox=.04,lump=.008,parent=HELM); blob([(.70*math.cos(a),.03+.72*math.sin(a),1.03,.10,.10,.05) for a in np.linspace(0,2*PI,60)]+[(x,-.72,1.03,.2,.16,.05) for x in(-.2,0,.2)],HMT,vox=.035,lump=.006,parent=HELM); blob(path([(0,-.50,1.35,.07),(0,.05,1.53,.07),(0,.6,1.35,.07)],12),HMT,vox=.035,lump=0,parent=HELM)
def tearon(p):
    return blob([(0,0,0,.036,.028,.045),(0,.004,.037,.02,.018,.03)],mat('cfe6f5',.05,0,emit=.25,spec=1),vox=.012,smooth=2,lump=0,parent=p.neck)
TEAR=tearon(OLD)
def sit(p,seat,**k):
    """seat 'row' faces the passenger, seat 'pas' faces the rower; everything in the boat's own directions"""
    rz=BOAT.rotation_euler[2]; row=seat=='row'; x=-1.45 if row else 2.15; d=1 if row else -1; kk=p.k
    fx=x+d*.95*(.8 if kk<.8 else 1); q=-d
    f=[W(fx,s*d*.3*kk,.27 if kk>.8 else .42) for s in(-1,1)]
    a=dict(loc=W(x,0,.99-.0*kk),yaw=rz+(PI/2 if row else -PI/2),feet=f,lid=.2); a.update(k)
    p.show(True); p.pose(**a)
    if p in(MAN,OLD): show(p.ban,p.bw); 
    if p is OLD: show(TEAR,False)
    if p is WOM: show(HELM,p.hel)
MAN.bw=False; OLD.bw=True; WOM.hel=False
def hl(p,seat,x,y,z): return W(x,y,z)
def rowing(p,t,T=1.9,**k):
    f,z,l=stroke(t,T); q=[W(-1.45+f*(.95 if p is WOM else 1),s*.52,z) for s in(-1,1)]; oars(q); k.setdefault('lean',l*.9); sit(p,'row',hands=q,hrot=[(0,0,BOAT.rotation_euler[2]+PI/2)]*2,**k); return q
# =============================================================== pebbles, jar, big hands for close shots
def stone(r,c,line=False):
    e=empty(); o=blob([(0,0,0,*r)],mat(c,.38,.5,.6,spec=.5),vox=.02,smooth=2,lump=.012,freq=5,parent=e)
    if line: blob([(r[0]*.98*math.cos(a),.25*r[1]*math.sin(a*1)*.0-.0+r[1]*1.0*math.sin(a),.012*math.sin(3*a),.016,.016,.014) for a in np.linspace(0,2*PI,150)],mat(WHITE,.5,.1),vox=.008,smooth=1,lump=0,parent=e)
    return e
PEB=stone((.21,.15,.095),BLUE,True)
def put(e,loc,rot=(0,0,0),k=1): show(e,True); e.location=loc; e.rotation_euler=rot; e.scale=(k,)*3
UP=[stone((.10,.11,.17),c) for c in('a39d92','b3aa9b')]
GREY=['a39d92','c0a88c','8c8a8c','d8cdb8','a88270','b3aa9b']
ST_=[stone((.125,.11,.085),GREY[i%6]) for i in range(20)]
JAR=empty(); GLM=mat('dff0ee',.06,0,alpha=.10,spec=.9)
lathe([(0,.0),(.36,0),(.42,.05),(.43,.5),(.42,.85),(.33,.98),(.33,1.06)],GLM,lump=.004,parent=JAR); blob([(.34*math.cos(a),.34*math.sin(a),1.07,.045) for a in np.linspace(0,2*PI,60)],mat('cfe3de',.15,0,alpha=.55,spec=.9),vox=.02,lump=0,parent=JAR)
JP=[]; _r=random.Random(8)
for i in range(20): lay=i//7; a=(i%7)*PI/3+lay*.5+.5; q=.27 if i%7<6 else .0; JP.append((q*math.cos(a),q*math.sin(a),.13+.165*lay+(.04 if q==0 else 0)))
def sleeve(c,pts,p): blob(pts,mat(c,.75,.7),vox=.045,parent=p,lump=.03,freq=2)
def openhand(skin,cl,ban):
    """palm up, fingers to +x, arm to -x"""
    e=empty(); f=[]
    for i,y in enumerate((-.27,-.09,.09,.26)): l=(.80,.92,.88,.70)[i]; f+=path([(.20,y*.95,.0,.115),(.55*l,y*1.1,-.01,.108),(l,y*1.15,.13,.088)],9)
    blob([(0,0,-.02,.40,.38,.15),(-.14,-.22,.05,.22,.16,.14),(-.14,.22,.05,.24,.15,.13)]+f+path([(-.12,-.30,.04,.13),(.10,-.50,.08,.115),(.34,-.58,.17,.085)],9)+path([(-.3,0,-.03,.24),(-1.3,0,-.12,.22)],12),mat(skin,.55,.55),vox=.026,smooth=3,lump=.012,parent=e)
    for a,b in(((.20,-.24),(-.02,.22)),((.12,-.26),(-.22,.02))): blob(path([(a[0],a[1],.135,.014),((a[0]+b[0])/2+.05,(a[1]+b[1])/2,.128,.016),(b[0],b[1],.135,.012)],14),mat('7d4c30',.7,.1),vox=.012,smooth=1,lump=0,parent=e)
    sleeve(cl,path([(-.95,0,-.09,.34),(-2.6,0,-.25,.42)],14),e); blob([(-.95+.0*a,.33*math.cos(a),-.09+.33*math.sin(a),.07) for a in np.linspace(0,2*PI,40)],mat('e6dac0',.8),vox=.035,parent=e)
    B=blob([(-.36+.10*q+.03*math.sin(a),.34*math.cos(a),-.03+.25*math.sin(a),.07,.06,.055) for q in(-1,0,1) for a in np.linspace(0,2*PI,50)],mat('efe6d2',.9,.5),vox=.026,lump=.01,parent=e) if ban else None
    return e
PALM=openhand('a46c46','6a6f4e',False); PALMO=openhand('a46c46','6a6f4e',True)
def pinch(skin,cl,cuff):
    """fingers pointing down, the stone is held at (0,0,0); arm goes up to +x"""
    e=empty(); f=[]
    for y in(-.12,0,.12): f+=path([(-.10,y,.50,.085),(-.24,y*.9,.28,.08),(-.20,y*.7,.02,.062)],8)
    f+=path([(.14,-.02,.50,.09),(.27,-.02,.28,.08),(.20,0,.03,.066)],8)
    blob([(.03,0,.60,.24,.20,.22)]+f+path([(.10,.02,.72,.17),(.62,.14,1.35,.16)],12),mat(skin,.55,.5),vox=.024,smooth=3,lump=.008,parent=e)
    sleeve(cl,path([(.50,.10,1.20,.25),(1.8,.5,2.9,.36)],14),e); return e
PCH=pinch(SKG,'e2a12c','d8452f'); PMAN=pinch('a46c46','6a6f4e','e6dac0')
CASE=empty(); box(1.15,.42,.85,mat('a8442e',.5,.6),(0,0,.43),vox=.05,parent=CASE); blob(path([(-.2,0,.86,.05),(-.17,0,1.03,.05),(.17,0,1.03,.05),(.2,0,.86,.05)],8),mat('4a3326',.5),vox=.025,parent=CASE); [box(.1,.46,.88,mat('d8b878',.5),(x,0,.43),vox=.04,parent=CASE) for x in(-.35,.35)]
ROLL=empty(); blob(path([(-.75,0,0,.13),(.75,0,0,.13)],20),mat('f4f0e4',.7,.3),vox=.03,lump=.006,parent=ROLL); blob([(0,.135*math.cos(a),.135*math.sin(a),.05,.03,.03) for a in np.linspace(0,2*PI,30)],mat('d8452f',.6),vox=.018,lump=0,parent=ROLL)
SPL=[lathe([(1,.0),(1.03,.035),(1.07,0)],mat('dcebe4',.2,.1),seg=44,lump=.01) for _ in range(6)]
# =============================================================== light
M0=dict(MOOD['noon'])
MOOD.update(
 morn=dict(M0,sky=(1.0,.76,.46),top=(.50,.72,.95),ss=.95,sun=3.6,sc=(1,.84,.64),key=300,kc=(1,.90,.78),fill=190,fc=(.72,.82,1),win=0,rim=0,amb=.42),
 day =dict(M0,sky=(.70,.88,1.0),top=(.20,.50,.92),ss=.95,sun=3.8,sc=(1,.95,.84),key=300,fill=200,win=0,rim=0,amb=.45),
 gold=dict(M0,sky=(1.0,.52,.20),top=(.62,.50,.66),ss=.95,sun=4.4,sc=(1,.70,.42),key=290,kc=(1,.84,.66),fill=180,fc=(.68,.76,1),win=0,rim=0,amb=.38),
 rain=dict(M0,sky=(.46,.55,.62),top=(.22,.29,.38),ss=.8,sun=.7,sc=(.8,.88,1),key=260,kc=(.84,.92,1),fill=170,fc=(.66,.78,1),win=0,rim=0,amb=.42),
 pale=dict(M0,sky=(.86,.84,.78),top=(.46,.58,.70),ss=.9,sun=1.9,sc=(.95,.96,1),key=270,kc=(.93,.96,1),fill=190,fc=(.72,.82,1),win=0,rim=0,amb=.46))
for m in MOOD.values(): m['out']=0; m['lamp']=0
def reset(t):
    show(LAND,True)
    for L in(BRIDGE,JET,WK,OAR,UP,ST_,SPL): show(L,False)
    show([BOAT,PEB,JAR,PALM,PALMO,PCH,PMAN,CASE,ROLL],False); [p.show(False) for p in(MAN,OLD,GIRL,WOM)]
    MAN.bw=False; WOM.hel=False
def light_(m,y=0,sun=(-8,-9,10)):
    mood(m); SUN.rotation_euler=(-Vector(sun)).to_track_quat('-Z','Y').to_euler(); aim(KEY,(-5.5,y-7,8.5),(0,y,2.6)); aim(FILL,(6.5,y-8,5),(0,y,2.6))
# =============================================================== shots
def closecam(): camera((.25,-4.3,5.35),(.10,.02,2.86),50,.5,focus=(.1,-.05,3.05))
def s_palm(t):            # a hand waits for a coin. it gets a stone
    light_('morn'); closecam(); put(PALM,(-.25,0,2.95),(0,0,.10)); d=kf(t,(-.35,0),(1.15,1)); r=kf(t,(1.85,0),(2.0,1)); u=kf(t,(2.1,0),(3.0,1))
    w=.03*math.sin(t*9)*(1 if 1.1<t<1.8 else 0); h=lerp((1.0,.65,4.1),(-.02,.0,3.34),d); h=(h[0]+w,h[1],h[2]); put(PCH,lerp(h,(1.5,1.1,4.8),u),(.0,0,.35),.72)
    put(PEB,h if r==0 else lerp(h,(-.02,0,3.17),r),(0,0,.35),1.05)
def jcam(): camera((.35,-10.4,4.35),(.16,.4,2.75),42,.5,focus=(.3,.2,3.3))
def jboat(y=0): boat((-1.42,y+.55,0),-1.30)
GP=(1.72,-.55,.95+1.38*.64)
def s_letin(t):
    light_('morn'); show(JET,True); jcam(); jboat(); c=kf(t,(1.5,0),(2.2,1)); g=kf(t,(2.3,0),(3.1,1)); ph=lerp((.30,-.40,2.55),(-.72,-.05,2.75),c)
    sit(MAN,'row',yaw=.42,hands=[W(-.5,-.55,1.65),lerp(ph,(.42,-.55,2.45),g)],hrot=[None,(0,0,1.2)],head=(kf(t,(0,.12),(1,.12),(1.5,.28)),kf(t,(.2,-.22),(1.1,-.22),(1.6,.02),(2.5,.0),(2.8,-.12),(3.1,.0)),kf(t,(2.3,0),(3,.10))),look=(kf(t,(.9,.2),(1.3,.3)),kf(t,(.9,-.3),(1.3,.0))),lid=blink(t,(1.25,3.3),.18),low=kf(t,(2.3,0),(3,.35)),brow=(kf(t,(.3,.0),(1.1,.2)),.35),lean=.06)
    if t<2.1: put(PEB,(ph[0]+.02,ph[1]-.16,ph[2]+.24),(0,0,.4),.8)
    GIRL.show(True); b=kf(t,(2.5,0),(3.2,1)); GIRL.pose(loc=GP,yaw=-.55,feet=[(GP[0]-.18,GP[1],.98),(GP[0]+.2,GP[1]-.05,.98)],hands=[(1.28,-1.02,1.95),(1.72,-1.18,1.95)],head=(-.12,kf(t,(0,-.25),(.9,-.25),(1.6,.10)),kf(t,(2.5,0),(3.2,-.1))),look=(-.3,kf(t,(.8,-.3),(1.3,.08))),lid=blink(t,(.6,2.3),.12),brow=(kf(t,(1.5,-.05),(2.8,.15)),kf(t,(1.2,1.1),(3.0,.3))),low=.3*b)
def widecam(): camera((0,-27,8.6),(0,20,3.4),47,2.0,focus=(0,0,2))
def wide(m): light_(m); widecam(); KEY.data.energy*=.45; FILL.data.energy*=.45
def s_cross(t):
    wide('morn'); x=1.9-.75*t; boat((x,0,-.05+.04*math.sin(t*3)),.10,True)
    rowing(MAN,t,head=(0,.0,0),look=(0,0)); sit(GIRL,'pas',hands=[W(1.5,.25,1.35),W(1.5,-.25,1.35)],head=(.5,.12,0),look=(.2,.1),brow=(.1,.2))
def s_jar(t):             # day after day after day
    st=0 if t<1.1 else 1 if t<1.8 else 2 if t<2.5 else 3; light_(('morn','gold','pale','morn')[st]); camera((.1,-4.9,2.75),(.0,0,1.60),48,.5,focus=(0,-.3,1.5)); boat((-.72,0,0),0)
    J=(0,0,.95); put(JAR,J); n=(0,6,11,18)[st]; t0=(0,1.1,1.8,2.5)[st]; u=t-t0
    a=.35 if st==0 else .12; T=.20; z0=2.75; rel=u>=a
    put(PMAN if st==0 else PCH,(J[0]+.02,J[1],z0+.06+1.0*kf(u,(a+.1,0),(a+.6,1))),(0,0,.3),.72 if st==0 else .58)
    def fall(e,p,k,rot):
        q=min(1,max(0,(u-a)/T)); put(e,(J[0]+p[0]*q,J[1]+p[1]*q,z0+(J[2]+p[2]-z0)*q*q),rot,k)
    B=(.02,-.27,.14)
    if st==0: fall(PEB,B,.85,(.35*min(1,max(0,(u-a)/T)),0,.1))
    else:
        put(PEB,tuple(J[i]+B[i] for i in(0,1,2)),(.35,0,.1),.85)
        for i in range(n):
            if JP[i][1]<-.12 and abs(JP[i][0])<.24 and JP[i][2]<.2: continue
            p=JP[i]; put(ST_[i],tuple(J[c]+p[c] for c in(0,1,2)),(i*.7,i*.4,i*1.1))
        fall(ST_[19],(.05,-.05,JP[n-1][2]+.15),1,(.3,.2,.5))
def archcam(y=0): camera((.05,y-3.9,2.22),(.0,y+4,1.50),42,1.6,focus=(0,y,1.3))
AY=0; BT=.94
def arch(y,drop=0,tl=0):
    for s,e in zip((-1,1),UP): put(e,(s*(.15+.09*tl),y-.02,BT+.16-.06*tl),(0,s*1.45*tl,0))
def s_three(t):           # clue: she builds something small, the boat rocks, it falls
    light_('day'); archcam(); boat((-.72,0,0),0); d=kf(t,(.0,0),(.9,1)); r=t>=1.1; up=kf(t,(1.15,0),(1.8,1)); f=kf(t,(2.1,0),(2.4,1))
    arch(0,0,f); top=BT+.33+.085; h=lerp((.55,.1,2.35),(0,-.02,top+.05),d); put(PCH,lerp(h,(.75,.2,2.6),up),(0,0,.25),.62)
    p=h if not r else (0,-.02,top); p=lerp(p,(.10,-.12,BT+.10),f); put(PEB,p,(0,-.35*math.sin(f*PI),.0+.6*f),1.28)
def rowcam(): camera((.55,-9.4,4.1),(.05,.2,2.75),50,.5,focus=(0,1,3.2))
def s_rain(t):            # his hands
    light_('rain'); MAN.bw=True; rowcam(); boat((0,0,0),-1.45); rain(); f,z,l=stroke(t*(t<1.55)+1.55*(t>=1.55),1.55); s1=kf(t,(1.55,0),(1.8,1),(2.9,1),(3.25,0)); j=.035*(1 if int(t*12)%2 else -1)*(1.8<t<2.8)
    q=[W(-1.45+f,-.52,z),W(-1.45+f,.52,z)]; oars(q); pr=W(-.62,.18,2.42); q2=lerp(q[1],(pr[0]+j,pr[1],pr[2]-j*.5),s1)
    sit(MAN,'row',hands=[q[0],q2],hrot=[(0,0,-1.45+PI/2),(.9*s1,0,-1.45+PI/2)],lean=l*1.1+.05,head=(kf(t,(1.5,0),(1.9,.10),(2.8,.10),(3.2,0)),kf(t,(1.5,-.02),(1.9,-.34),(2.8,-.34),(3.2,-.02)),0),look=(.05,kf(t,(1.5,.0),(1.8,-.3),(2.8,-.3),(3.1,.05))),lid=blink(t,(1.65,),kf(t,(0,.34),(1.5,.34),(1.9,.3))),low=.25,brow=(-.05,1.0))
def s_sees(t):            # she has seen it
    light_('rain'); rain(); boat((0,0,0),1.50); camera((-.45,-3.5,3.25),(.13,2.1,2.28),54,.35,focus=(.15,1.75,2.5)); b=W(1.62,0,1.45)
    BP=(b[0],b[1]-.05,b[2]); put(PEB,(BP[0],BP[1]-.14,BP[2]+.13),(.5,0,0),.9)
    sit(GIRL,'pas',hands=[(b[0]-.17,b[1],b[2]),(b[0]+.17,b[1],b[2])],hrot=[(0,0,.5),(0,0,-.5)],head=(kf(t,(.2,.12),(1.2,.0)),kf(t,(0,-.02),(1.1,-.02),(1.8,-.26),(2.3,-.26)),kf(t,(1.2,0),(1.9,.05))),look=(0,kf(t,(0,.02),(.3,-.1),(.9,-.1),(1.4,-.35))),lid=blink(t,(1.15,),kf(t,(0,.06),(1.0,.06),(1.7,.28))),brow=(kf(t,(0,.1),(1.4,-.05)),kf(t,(0,.6),(1.0,1.2))))
def s_leaves(t):          # years later she goes away; he gives the blue stone back
    light_('gold'); show(JET,True); jcam(); jboat(); MAN.bw=True; WP=(1.80,-.35,.95+1.38*.92); g=kf(t,(.1,0),(.8,1)); tk=kf(t,(1.0,0),(1.5,1)); bk=kf(t,(1.7,0),(2.4,1))
    m=lerp((-.5,-.2,2.4),(.55,-.62,2.55),g); m2=lerp(m,(-.55,-.1,2.5),bk); w=lerp(lerp((1.35,-.95,2.3),(.62,-.66,2.86),tk),(1.72,-1.2,3.0),bk)
    sit(MAN,'row',yaw=.48,hands=[W(-.5,-.55,1.65),m2],hrot=[None,(0,0,1.2)],head=(.22,kf(t,(0,-.1),(.8,.06)),kf(t,(1.6,0),(2.4,.08))),look=(.25,.10),lid=blink(t,(1.35,),.2),low=kf(t,(1.5,0),(2.3,.35)),brow=(.1,kf(t,(0,.5),(2.2,.9))),lean=.06)
    WOM.show(True); show(HELM,False); WOM.pose(loc=WP,yaw=-.6,feet=[(WP[0]-.25,WP[1],1.0),(WP[0]+.3,WP[1]-.05,1.0)],hands=[w,(2.55,-.75,2.0)],hrot=[(0,0,-.9),None],head=(-.15,kf(t,(0,-.22),(1.3,-.28),(2.2,-.1)),kf(t,(1.7,0),(2.4,-.08))),look=(-.2,-.2),lid=blink(t,(1.6,),.15),low=kf(t,(1.5,0),(2.3,.3)),brow=(.05,kf(t,(0,.5),(2.2,.9))))
    put(CASE,(.98,-1.55,.96),(0,0,.25),.78); p=(m[0]+.02,m[1]-.16,m[2]+.25)
    put(PEB,p if tk<1 else (w[0]-.03,w[1]-.24,w[2]+.02),(0,0,.4),.85)
def s_bridge(t):          # a bridge now. nobody needs the boat
    wide('pale'); show(BRIDGE,True); walkers(t); boat((.4,0,-.05),.10); KEY.data.energy*=1.2
    sit(OLD,'row',hands=[W(-.75,-.35,1.25),W(-.75,.35,1.25)],head=(-.5,kf(t,(1.2,-.15),(2.2,.15)),0),look=(-.2,0),brow=(0,.8),lean=.12); oars([W(-.7,-.95,1.35),W(-.7,.95,1.35)])
OY=6
def ocam(): camera((.75,OY-8.9,2.75),(.10,OY+.6,3.75),47,.9,focus=(0,OY+.9,3.3))
def s_nobody(t):
    light_('pale',OY); show(BRIDGE,True); walkers(t+4); ocam(); boat((0,OY,0),-1.45); h=W(-.45,.30,1.95); o=kf(t,(.3,0),(1.0,1)); hh=lerp(W(-.55,.32,1.55),h,o)
    sit(OLD,'row',hands=[W(-.65,-.38,1.5),hh],hrot=[None,(.7*o,0,.0)],head=(kf(t,(1.5,0),(2.2,-.16)),kf(t,(0,-.28),(1.4,-.30),(2.3,.16)),0),look=(kf(t,(1.4,0),(1.8,-.1)),kf(t,(0,-.35),(1.4,-.35),(1.9,.22))),lid=blink(t,(1.45,2.9),kf(t,(0,.3),(1.5,.3),(2.0,.16))),brow=(kf(t,(1.4,-.1),(2.2,.05)),1.1),low=.1,lean=.08,breath=kf(t,(2.2,0),(2.7,.02),(3.3,-.02)))
def s_pour(t):            # he lets the years go
    light_('pale'); camera((.55,-5.6,4.2),(.52,-.55,1.62),45,.7,focus=(.3,-1.3,1.9)); boat((-.2,1.55,0),.04); tl=kf(t,(.5,0),(1.5,1)); a=.15+1.85*tl; J=(-.42+.2*tl,-.35,2.15)
    put(JAR,J,(0,a,0)); M=Matrix.Translation(J)@Euler((0,a,0)).to_matrix().to_4x4(); mouth=M@Vector((-.12,0,1.1)); g=9.
    for i in range(18):
        r0=1.05+.085*(17-i); s=t-r0; rt=(i*.7+max(0,s)*6,i*.4,i)
        if s<-.15: q=M@Vector(JP[i])
        elif s<0: q=(M@Vector(JP[i])).lerp(mouth,1+s/.15)
        else: q=mouth+Vector((.55*s+.06*math.sin(i*2),.10*math.sin(i*5)*s*2,-.5*g*s*s))
        if q[2]>-.05: put(ST_[i],tuple(q),rt)
    for k in range(6):
        s=t-(1.72+.30*k)
        if 0<s<.9: put(SPL[k],(mouth[0]+.38+.1*math.sin(k*4),mouth[1]+.12*math.sin(k*7),.02),(0,0,k),1); w=.12+.55*s; SPL[k].scale=(w,w*.8,1-s)
    OLD.show(True); show(OLD.ban,True); m=M@Vector((-.40,-.05,.35)); n=M@Vector((.10,-.30,.12)); OLD.pose(loc=(-1.5,1.5,1),hands=[tuple(n+Vector((-.10,-.22,-.05))),tuple(m+Vector((-.08,.2,-.05)))],hrot=[(0,0,PI/2+.3),(0,0,PI/2)],sh=[(-2.3,.2,3.9),(-2.0,1.5,3.9)]); show(OLD.root,False)
def s_again(t):           # the same picture as the first one
    light_('gold'); closecam(); put(PALMO,(-.25,0,2.95),(0,0,.10)); d=kf(t,(.35,0),(1.45,1)); r=kf(t,(1.7,0),(1.85,1)); u=kf(t,(1.95,0),(2.8,1)); h=lerp((1.3,.9,4.7),(-.02,0,3.34),d)
    put(PCH,lerp(h,(1.5,1.1,4.9),u),(0,0,.35),1.0); put(PEB,h if r==0 else lerp(h,(-.02,0,3.17),r),(0,0,.35),1.05)
def s_face(t):
    light_('gold',OY); show(BRIDGE,True); camera((.45,OY-5.6,3.15),(.02,OY+.9,3.42),56,.45,focus=(0,OY+.6,3.4)); boat((0,OY,0),-1.45); h=W(-.50,.05,2.12)
    sit(OLD,'row',hands=[W(-.62,-.34,1.95),h],hrot=[None,(.5,0,-.2)],head=(kf(t,(1.0,0),(2.0,-.20)),kf(t,(0,-.32),(.9,-.32),(2.0,.10)),kf(t,(2.2,0),(3.2,.05))),look=(kf(t,(.9,0),(1.5,-.12)),kf(t,(0,-.38),(.9,-.38),(1.5,.20))),lid=blink(t,(.85,2.3),kf(t,(0,.34),(.9,.34),(1.5,.02))),brow=(kf(t,(.9,-.05),(1.8,.3)),kf(t,(.9,.7),(2.4,1.0))),breath=kf(t,(1.0,0),(1.7,.03),(3,.0)))
    put(PEB,(h[0]+.0,h[1]-.13,h[2]+.235),(.15,0,.2),.85)
def s_her(t):             # the girl. she is a builder now
    light_('gold',OY); show([BRIDGE,JET],True); [setattr(o,'location',o.location) for o in JET]; camera((1.15,OY-7.3,3.1),(1.75,OY,3.85),54,1.0,focus=(1.85,OY-.4,4.0)); P=(1.85,OY-.1,.95+1.38*.92); p=(P[0]-.05,P[1]-1.0,2.72)
    WOM.show(True); show(HELM,True); k=kf(t,(.5,0),(1.3,1)); WOM.pose(loc=P,yaw=-.28,feet=[(P[0]-.25,P[1],1.0),(P[0]+.3,P[1],1.0)],hands=[(p[0]-.42,p[1]+.05,p[2]),(p[0]+.42,p[1]+.05,p[2]+.1)],hrot=[(0,0,.2),(0,0,-.5)],head=(-.08,-.10+.0*k,kf(t,(.8,0),(1.8,.10))),look=(-.1,-.14),lid=blink(t,(.45,2.4),.05),low=kf(t,(.8,.0),(1.7,.24)),brow=(.06,kf(t,(0,1.0),(1.8,.7))),breath=kf(t,(.3,0),(1,.02),(2.2,-.01)))
    put(ROLL,p,(0,-.12,-.25),.95)
def s_reveal(t):          # three pebbles, and behind them the same thing, big
    light_('gold'); show(BRIDGE,True); archcam(); boat((-.72,0,0),0); d=kf(t,(.1,0),(1.1,1)); r=t>=1.3; up=kf(t,(1.35,0),(2.1,1)); arch(0); top=BT+.33+.085
    h=lerp((.55,.1,2.35),(0,-.02,top+.05),d); put(PCH,lerp(h,(1.1,.3,3.1),up),(0,0,.25),.88); put(PEB,h if not r else (0,-.02,top),(0,0,0),1.28)
def tear(x,z):
    y=max(.62*math.sqrt(max(0,1-(x/.66)**2-((z-.62)/.72)**2)),.1+.55*math.sqrt(max(0,1-(x/.6)**2-((z-.4)/.5)**2))); show(TEAR,True); TEAR.location=(x,-y-.02,z)
def s_knows(t):
    light_('gold',OY); camera((.35,OY-5.0,3.35),(.0,OY+.9,3.42),58,.4,focus=(0,OY+.6,3.4)); boat((0,OY,0),-1.45); h=W(-.50,.05,2.12)
    sit(OLD,'row',hands=[W(-.62,-.34,1.95),h],hrot=[None,(.5,0,-.2)],head=(kf(t,(.9,.12),(1.9,-.20)),kf(t,(0,.16),(.9,.16),(1.9,.06)),kf(t,(1.5,0),(2.5,.08))),look=(kf(t,(.8,.15),(1.3,-.15)),kf(t,(.8,.22),(1.3,.14))),lid=blink(t,(1.1,2.5),kf(t,(0,.02),(1.5,.06),(2.6,.20))),low=kf(t,(1.5,0),(2.6,.42)),brow=(.25,kf(t,(0,1.0),(2.6,.9))),breath=kf(t,(.2,0),(1.0,.03),(2.0,-.01)))
    if t>=1.5: tear(-.30-.03*kf(t,(1.5,0),(3,1)),kf(t,(1.5,.53),(2.1,.51),(3.3,.43)))
def s_home(t):            # now she rows
    wide('gold'); show(BRIDGE,True); x=2.0-.62*t; boat((x,0,-.05+.04*math.sin(t*3)),.10,True); KEY.data.energy*=1.2
    rowing(WOM,t,T=2.0,head=(0,.02,0)); sit(OLD,'pas',hands=[W(1.35,.35,1.5),W(1.35,-.35,1.5)],head=(kf(t,(1.5,.15),(2.8,1.05)),kf(t,(1.5,.05),(2.8,.24)),0),look=(.2,.15),brow=(.2,.5),low=.3)
SHOTS=[('s01',s_palm,2.5),('s02',s_letin,3.6),('s03',s_cross,3.2),('s04',s_jar,3.3),('s05',s_three,3.0),('s06',s_rain,3.5),('s07',s_sees,2.6),('s08',s_leaves,3.2),('s09',s_bridge,3.2),('s10',s_nobody,3.4),('s11',s_pour,4.0),('s12',s_again,3.0),('s13',s_face,3.4),('s14',s_her,3.0),('s15',s_reveal,4.2),('s16',s_knows,3.4),('s17',s_home,6.0)]
TITLE='The Blue Pebble'; SIZE=(810,1440); TITLE_Y=.78
MARGIN=dict(s02=50,s08=50)
RATE=dict(s07=8,s10=8,s13=8,s14=8,s16=8)
ZOOM=dict(s01=(1.0,1.07,.5,.45),s09=(1.0,1.08,.5,.45),s13=(1.0,1.08,.5,.42),s14=(1.0,1.06,.5,.42),s15=(1.0,1.05,.5,.5),s16=(1.02,1.12,.5,.42),s17=(1.08,1.0,.5,.6))
import os
def thumb(t):             # only for the thumbnail:  THUMB=1 python3 ../../engine/render.py thumb tt:0
    light_('gold',OY); show(BRIDGE,False); MIXS.inputs[6].default_value=(.10,.30,.42,1); MIXS.inputs[7].default_value=(.02,.08,.16,1); SUN.data.energy*=.22; BG.inputs[1].default_value=.20; boat((0,OY,0),-1.45)
    aim(KEY,(-3.4,OY-6.0,6.2),(0,OY+.6,3.6)); KEY.data.energy=420; KEY.data.color=(1,.78,.52); FILL.data.energy=60; aim(RIM,(3.6,OY+3.6,5.6),(0,OY+.9,3.8)); RIM.data.energy=520; RIM.data.color=(.45,.72,1)
    camera((.1,OY-5.5,4.25),(.0,OY+.9,3.62),50,1.1,focus=(0,OY+.1,3.5))
    sit(OLD,'row',hands=[W(-.9,-.6,1.2),W(-.9,.6,1.2)],head=(0,-.20,.05),look=(0,-.30),lid=.03,brow=(.22,1.15)); show([OLD.arm[0].o,OLD.hand[0]],False); tear(-.27,.50)
    put(PALMO,(-.30,OY-1.55,2.62),(-.12,0,.10),.92); put(PEB,(-.02,OY-1.58,2.90),(.25,0,.25),1.5)
if os.environ.get('THUMB'): SHOTS.append(('tt',thumb,1.0))
