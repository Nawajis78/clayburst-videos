from people import *; from fx import *
import contextlib, paint
from scipy.interpolate import LinearNDInterpolator
sky.scale=(90,70,1)
@contextlib.contextmanager
def group(L):
    a=set(bpy.data.objects); yield; L.extend(o for o in bpy.data.objects if o not in a and o.parent is None)
def lerp(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
WOOD=mat('8a5a36',.5,.6); WOOD2=mat('5a3a28',.55,.6); FR=mat('e9dfca',.6,.5); PI=math.pi
RED='c8322b'
# =============================================================== paper: a real sheet that can be crumpled and smoothed
NU,NV=27,35; PW,PH_=1.2,1.56
_u=np.linspace(-1,1,NU)[None,:]*np.ones((NV,1)); _v=np.linspace(-1,1,NV)[:,None]*np.ones((1,NU))
def folds(seed,n,dim):
    q=np.random.default_rng(seed); p=np.concatenate([q.uniform(-1,1,(n,2)),[(-1.1,-1.1),(1.1,-1.1),(1.1,1.1),(-1.1,1.1)]]); return LinearNDInterpolator(p,q.standard_normal((n+4,dim)))(np.stack([_u,_v],2))
class Sheet:
    """flat painting <-> crumpled ball. set(c,cr): c 0 flat .. 1 ball, cr = how creased the flat sheet still is"""
    def __init__(s,pic,seed):
        me=bpy.data.meshes.new('tsheet'); me.from_pydata([(0,0,0)]*(NU*NV),[],[(j*NU+i,j*NU+i+1,(j+1)*NU+i+1,(j+1)*NU+i) for j in range(NV-1) for i in range(NU-1)])
        uv=me.uv_layers.new(name='uv'); 
        for l in me.loops: i,j=l.vertex_index%NU,l.vertex_index//NU; uv.data[l.index].uv=(i/(NU-1),j/(NV-1))
        m=bpy.data.materials.new('p'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]; b.inputs['Roughness'].default_value=.75; b.inputs['Specular IOR Level'].default_value=.2
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(paint.pic(pic),check_existing=True); u=N.new('ShaderNodeUVMap'); u.uv_map='uv'; L.new(u.outputs[0],t.inputs[0])
        g=N.new('ShaderNodeNewGeometry'); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(g.outputs['Backfacing'],x.inputs[0]); L.new(t.outputs[0],x.inputs[6]); x.inputs[7].default_value=hx('e6dcc6'); L.new(x.outputs[2],b.inputs['Base Color'])
        me.materials.append(m); s.o=link(me,'t'); s.h=folds(seed,75,1)[...,0]; B=folds(seed+50,46,3); r=np.linalg.norm(B,axis=2,keepdims=True); s.b=B/r*np.clip(.20+.16*r/r.mean(),.2,.38); s.mid=folds(seed+90,16,1)[...,0]; s.k=None; s.set(0,0)
    def set(s,c=0,cr=1,curl=0):
        if s.k==(c,cr,curl): return
        s.k=(c,cr,curl); F=np.stack([_u*PW/2,_v*PH_/2,.030*cr*s.h+curl*_v**2],2); e=c
        w=math.sin(PI*min(1,c)); P=F*(1-e)+s.b*e; P[...,2]+=w*.16*s.mid+w*.12; P[...,:2]*=1-.22*w
        s.o.data.vertices.foreach_set('co',P.astype('f').ravel()); s.o.data.update()
    def put(s,loc,rot=(0,0,PI),k=1,c=0,cr=1,curl=0): show(s.o,True); s.set(c,cr,curl); s.o.location=loc; s.o.rotation_euler=rot; s.o.scale=(k,)*3
WALLR=(PI/2,0,0)
BIRD=Sheet('bird',1); LADY=Sheet('lady',7); FISH=Sheet('fish',2); TREE=Sheet('tree',3); FOX=Sheet('fox',4); SH=(BIRD,LADY,FISH,TREE,FOX)
def pin(p,c=RED,r=.055): return blob([(p[0],p[1]-.05,p[2],r)],mat(c,.3,.1,spec=.5),vox=.02,lump=0)
# =============================================================== classroom
CL=[]; DX=-.55; TZ=2.4; WX,WH,WZ0,WZ1=-1.95,1.0,3.75,6.9; BX=1.4; BINP=(1.65,-.35,0)
SPOT=[(BX+i*1.0,3.38,z) for z in(6.95,5.55) for i in(-1,0,1)]
with group(CL):
    WA=mat('8c9ab4',.75,.75,.22); WN=mat('56608a',.65,.6,.3); FL=mat('8a6a4e',.6,.6,.3)
    def wl(x0,x1,z0,z1): box(x1-x0,.35,z1-z0,WA,((x0+x1)/2,3.75,(z0+z1)/2),vox=.11,lump=.05,freq=.8,smooth=2)
    wl(-8,WX-WH,-.2,13); wl(WX+WH,8,-.2,13); wl(WX-WH-.1,WX+WH+.1,-.2,WZ0); wl(WX-WH-.1,WX+WH+.1,WZ1,13)
    for i in range(15): box(.96,.16,2.9,WN,(-7+i*.98,3.52,1.45),vox=.06,lump=.03)
    box(15,.24,.2,WN,(0,3.48,2.95),vox=.06,lump=.03)
    for i in range(15): box(15,1.06,.3,FL,(R.uniform(-.3,.3),3.2-i*1.09,-.15),vox=.09,lump=.04)
    box(15,17,.1,WOOD2,(0,-4,-.36),vox=0,lump=0)
    zm=(WZ0+WZ1)/2; zh=WZ1-WZ0
    for s in(-1,0,1): box(.24 if s else .12,.4,zh+.3,FR,(WX+s*WH,3.62,zm))
    box(2*WH+.25,.4,.24,FR,(WX,3.62,WZ1)); box(2*WH,.3,.12,FR,(WX,3.62,zm+.4)); box(2*WH+.55,.8,.2,FR,(WX,3.45,WZ0))
    POT=(WX-.45,3.35,WZ0+.1); lathe([(0,0),(.17,0),(.24,.36),(.2,.36),(0,.3)],mat('b5654e',.6),loc=POT); blob([(POT[0]+dx,3.33,POT[2]+.5+dz,.16,.13,.2) for dx,dz in((0,.12),(-.17,0),(.17,.03),(.05,.3))],mat('5d8a58',.7),vox=.04,lump=.05,freq=5)
    blob([(-6,20,-1.5,9,3,6)],mat('5f8a68',.8,.6,.2),vox=.25,lump=.3,freq=.5); blob([(3,18,-3,9,3,6)],mat('6f9a62',.8,.6,.2),vox=.25,lump=.3,freq=.5)
    for x,r in((-4.2,1.0),(-2.4,.8)): blob([(x,14,2.0,.16,.16,1.4),(x,14,3.8,r,r,r*1.1),(x+.5*r,14,3.3,r*.7,r*.7,r*.7)],mat('4f7d55',.8),vox=.1,lump=.12,freq=1.6)
    # pin board
    box(3.45,.12,3.05,mat('c79a68',.9,.7,.5),(BX,3.5,6.25),vox=.06,lump=.02)
    for a in((3.7,.16,0,1.58),(3.7,.16,0,-1.58),(.16,3.3,1.78,0),(.16,3.3,-1.78,0)): box(a[0],.2,a[1],WOOD,(BX+a[2],3.45,6.25+a[3]),vox=.05,lump=.02)
    for i,n in((0,'o1'),(2,'o2'),(3,'o3'),(4,'o4'),(5,'o5')):
        s=Sheet(n,20+i); s.set(0,.15); s.o.location=SPOT[i]; s.o.rotation_euler=(PI/2,R.uniform(-.04,.04),0); s.o.scale=(.74,)*3; pin((SPOT[i][0],3.36,SPOT[i][2]+.5))
        x,z=SPOT[i][0]+.36,SPOT[i][2]-.46; G_=mat('f0b52c',.35,.2,spec=.5)      # rosette
        blob([(x+.115*math.cos(a),3.3,z+.115*math.sin(a),.05,.035,.05) for a in np.linspace(0,5.6,9)]+[(x,3.28,z,.1,.04,.1)],G_,vox=.022,smooth=2,lump=0)
        for q in(-1,1): blob(path([(x+q*.03,3.32,z-.1,.035),(x+q*.08,3.32,z-.3,.035)],6),mat('c8443a',.6),vox=.02,lump=0)
    # low shelf with books and globe
    box(3.5,.75,.14,WOOD,(BX,3.0,2.25)); box(3.5,.75,.14,WOOD,(BX,3.0,1.15)); [box(.14,.75,2.3,WOOD,(BX+x,3.0,1.15)) for x in(-1.7,0,1.7)]
    x=BX-1.5
    for i in range(18):
        w=R.uniform(.12,.2)
        if abs(x-BX)>.16: box(w,.42,R.uniform(.62,.85),mat(R.choice(['a5503f','3f6a72','c9a45a','6a4a63','4f7a55','c0b08e']),.7),(x,2.9,1.62),vox=.04)
        x+=w+.015
        if x>BX+1.55: break
    blob([(BX+1.1,2.95,2.98,.36)],mat('4f8fb0',.35),vox=.04,lump=.01); blob([(BX+.95,2.68,3.05,.15,.1,.17),(BX+1.2,2.66,2.9,.12,.1,.15)],mat('79a860',.5),vox=.03); lathe([(0,0),(.26,0),(.2,.07),(.05,.12),(.05,.35),(0,.35)],WOOD2,loc=(BX+1.1,2.95,2.32))
    # desk of the boy
    TOP=mat('b98450',.45,.6)
    for i in range(3): box(2.7,.75,.16,TOP,(DX,-.75+i*.75,TZ-.08),vox=.05,lump=.02)
    box(2.4,.12,1.2,TOP,(DX,-.7,1.65),vox=.05,lump=.02)
    LEG=mat('3f4658',.4,.4)
    for x in(-1.15,1.15):
        for y in(-.85,.85): box(.15,.15,2.3,LEG,(DX+x,y,1.12),vox=.05)
CHAIR=[]
with group(CHAIR): chair(DX,2.0,0,'6b4a34')
BROOM=[]
with group(BROOM):
    b=Tube(mat('c79a5a',.5,.4)); b.set([(3.05,2.5,.3),(3.2,3.2,5.0)],[.07,.065]); box(.9,.28,.5,mat('b0563f',.8,.7),(3.03,2.45,.35),vox=.05,lump=.05,freq=6)
BIN=[]
with group(BIN):
    BM=mat('6d8794',.4,.4,spec=.5); lathe([(0,.04),(.5,.0),(.53,.06),(.66,1.32),(.72,1.38),(.70,1.43),(.63,1.38),(.5,.12),(0,.1)],BM,loc=BINP)
    for z in(.42,.9): blob([((.53+.1*z+.015)*math.cos(a)+BINP[0],(.53+.1*z+.015)*math.sin(a)+BINP[1],z,.035) for a in np.linspace(0,6.28,90)],BM,vox=.03,lump=0)
    for i,(x,y,z,c) in enumerate(((-.22,.12,.62,'e6dcc6'),(.25,.15,.6,'cfd6d4'),(.02,-.22,.55,'e9e2d2'),(.0,.1,.4,'d8cdb4'))): o=blob([(0,0,0,.3)],mat(c,.8,.3),vox=.09,smooth=0,lump=.14,freq=4,loc=(BINP[0]+x,BINP[1]+y,z)); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
# =============================================================== paint box and brush
PB=empty(); box(1.05,.6,.17,mat(RED,.3,.3,spec=.55),(0,0,.09),vox=.035,lump=.012,parent=PB); box(.9,.46,.05,mat('efe8da',.35,.2),(0,0,.17),vox=.025,lump=.005,parent=PB)
for i,c in enumerate(('f5b921','e8662c','c43a5a','3f6fb5','3f9a6a','6a4a90','2a2630','f6f0e2')): blob([(-.33+.22*(i%4),.1-.2*(i//4),.2,.085,.075,.035)],mat(c,.3,.2,spec=.5),vox=.022,smooth=2,lump=.006,parent=PB)
def pbox(p,rot=(0,0,0),k=1): show(PB,True); PB.location=p; PB.rotation_euler=rot; PB.scale=(k,)*3
BR=empty(); blob(path([(0,0,-.35,.028),(0,0,.15,.04),(0,0,.95,.022)],14),mat('d8a24a',.4,.2),vox=.02,smooth=2,lump=0,parent=BR); blob(path([(0,0,-.36,.04),(0,0,-.5,.042),(0,0,-.62,.012)],8),mat('f0ae22',.5,.2),vox=.016,smooth=2,lump=0,parent=BR)
# =============================================================== the broom room, where she kept them
CO=[]; COD=[]
KEPT=['fish','tree','boat','whale','moon','balloon',None,'fox','hills','cat','flower','bike']; KP=[]
for i,n in enumerate(KEPT): KP.append((-1.98+1.32*(i%4)+R.uniform(-.05,.05),3.42,8.35-1.72*(i//4)+R.uniform(-.06,.06)))
with group(CO):
    CW=mat('6f7f78',.8,.75,.22); box(8,.35,13,CW,(0,3.75,6.3),vox=.14,lump=.05,freq=.8,smooth=2); [box(.35,9,13,CW,(s*3.35,-.5,6.3),vox=.16,lump=.05,freq=.8,smooth=2) for s in(-1,1)]
    box(8,17,.1,WOOD2,(0,-4,-.36),vox=0,lump=0)
    for i in range(11): box(7,1.06,.3,FL,(R.uniform(-.2,.2),3.2-i*1.09,-.15),vox=.09,lump=.04)
    for i,n in enumerate(KEPT):
        pin((KP[i][0],3.36,KP[i][2]+.70),'d8a53a')
        if n: s=Sheet(n,30+i); s.set(0,1.25); s.o.location=KP[i]; s.o.rotation_euler=(PI/2,R.uniform(-.06,.06),0); s.o.scale=(1.0,)*3
    # shelf with buckets, bottles
    box(2.3,.8,.14,WOOD2,(-2.0,3.0,2.75)); [box(.14,.8,2.75,WOOD2,(-2.0+x,3.0,1.35)) for x in(-1.1,1.1)]; box(2.3,.8,.14,WOOD2,(-2.0,3.0,1.2))
    lathe([(0,0),(.38,0),(.5,.7),(.46,.7),(.36,.1),(0,.1)],mat('4f8fb0',.4),loc=(-2.4,2.95,2.82)); [ (lathe([(0,0),(.15,0),(.16,.45),(.06,.6),(.06,.72),(0,.72)],mat(c,.35),loc=(x,2.9,2.82))) for x,c in((-1.65,'79a860'),(-1.25,'d8a53a'))]
    lathe([(0,0),(.4,0),(.5,.75),(.46,.75),(.36,.1),(0,.1)],mat('8a8f98',.35),loc=(-2.2,2.95,1.28)); blob([(-1.4,2.9,1.5,.3,.25,.22)],mat('d8cdb4',.9),vox=.05,lump=.05)
    m=Tube(mat('c79a5a',.5,.4)); m.set([(2.75,2.7,.5),(2.95,3.3,5.2)],[.07,.065]); blob([(2.72+.13*math.cos(a)*q,2.6+.13*math.sin(a)*q,.3-.04*q,.11,.11,.32) for a in np.linspace(0,5.5,7) for q in(1,2)],mat('d9d2c0',.95,.8),vox=.05,lump=.08,freq=6)
CCH=[]
with group(CCH): chair(1.75,1.7,PI-.25,'7a5236')
BULB=empty((.0,.9,9.0)); blob([(0,0,0,.2,.2,.24)],mat('ffd08a',.4,0,emit=7),vox=.04,lump=0,parent=BULB); lathe([(0,.2),(.12,.2),(.12,.42),(0,.45)],WOOD2,parent=BULB)
for o in BULB.children: o.visible_shadow=False
_c=Tube(WOOD2); _c.set([(0,.9,9.4),(0,.9,14)],[.03,.03]); CORD=_c.o; CORD.visible_shadow=False
FRAME=[]
with group(FRAME):     # the door frame we look through
    dm=mat('4a3a44',.6,.6); [box(.5,.5,14,dm,(s*2.0,-4.2,5),vox=.12) for s in(-1,1)]
BACK=[]                # the wall and open door behind the boy
with group(BACK):
    for x0,x1 in((-7,-1.9),(.9,7)): box(x1-x0,.35,13,CW,((x0+x1)/2,3.6,5),vox=.14,lump=.05,freq=.8)
    for x in(-1.9,.9): box(.3,.6,13,FR,(x,3.5,5),vox=.07)
    box(8,.3,13,mat('4c5a82',.8,.7),(0,9,5),vox=.2)
BL_=light('POINT',(0,.9,8.75),(0,0,0),.3,(1,.70,.38),0); DL=light('AREA',(5,-3.0,4.2),(DX,1.2,3.6),1.6,(1,.68,.36),0); LIGHTS=[BL_,DL]
# =============================================================== people
BOY=Person('slim',skin='7d5036',nose='734830',cloth='4f8a5c',trim='e9e2d2',hair='1d1614',style='short',scale=.86,legs='3b4256',shoes='d8d2c4')
blob([(0,.42,1.95,.5,.3,.24)],BOY.cloth,parent=BOY.root)      # hood of the sweater
for q in(-1,1): blob(path([(q*.16,-.50,1.92,.03),(q*.19,-.68,1.45,.028)],10),mat('e9e2d2',.7),vox=.02,lump=0,parent=BOY.root)
LAD=Person('slim',skin='dba27c',nose='d08c6a',cloth='b8553c',trim='f0e6d0',hair='bdb8b0',style='bun',scale=.95,legs='4a4652',shoes='4a3630')
GL=mat('8f2f2a',.3,.1,spec=.6)
for q in(-1,1):
    blob([(q*.215+.185*math.cos(a),-.605+.03*abs(math.cos(a)),.64+.185*math.sin(a),.021) for a in np.linspace(0,6.28,64)],GL,vox=.013,smooth=2,lump=0,parent=LAD.neck)
    blob(path([(q*.39,-.575,.68,.02),(q*.55,-.35,.68,.02),(q*.60,.0,.66,.02)],16),GL,vox=.014,smooth=2,lump=0,parent=LAD.neck)
blob(path([(-.04,-.62,.67,.02),(.04,-.62,.67,.02)],4),GL,vox=.013,lump=0,parent=LAD.neck)
for q in(-1,1): blob(path([(q*.04,-.60,1.80,.05),(q*.22,-.52,1.96,.10),(q*.36,-.36,2.06,.08)],10),mat('f0e6d0',.7),vox=.03,parent=LAD.root,lump=.01)      # collar
SITB=(DX,1.75,1.5)
M0=dict(MOOD['noon'])
MOOD.update(
 day =dict(M0,sky=(.55,.80,1.0),sun=4.2,sc=(1,.93,.8),key=430,fill=260,win=110,amb=.4,rim=60),
 gold=dict(M0,sky=(1.0,.62,.34),ss=.9,sun=5.2,sc=(1,.66,.36),key=330,kc=(1,.84,.68),fill=230,fc=(.66,.75,1),win=110,wc=(1,.72,.45),rim=60,amb=.34),
 grey=dict(M0,sky=(.6,.67,.74),sun=0,key=330,kc=(.86,.92,1),fill=260,fc=(.7,.8,1),win=170,wc=(.8,.88,1),rim=40,amb=.36),
 night=dict(M0,sky=(.03,.06,.16),ss=1,sun=0,key=190,kc=(1,.80,.58),fill=130,fc=(.5,.6,1),win=50,wc=(.45,.6,1),lamp=620,rim=40,amb=.2),
 kept=dict(M0,sky=(.05,.07,.12),ss=1,sun=0,key=560,kc=(1,.78,.55),fill=230,fc=(.7,.72,1),win=0,rim=0,lamp=0,amb=.24))
for m in MOOD.values(): m['out']=0
LAMP.location=(.6,-2.6,9.0); LAMP.data.shadow_soft_size=.6
def reset(t):
    for L in(CL,CHAIR,BROOM,BIN,CO,CCH,FRAME,BACK): show(L,False)
    show([PB,BR,BULB,CORD]+[s.o for s in SH],False); BOY.show(False); LAD.show(False)
    BL_.data.energy=0; DL.data.energy=0; WINL.location=(WX,4.1,5.2)
    KEY.location=(-6,-6,8); FILL.location=(7,-7,5); KEY.rotation_euler=(Vector((0,.5,3))-KEY.location).to_track_quat('-Z','Y').to_euler(); FILL.rotation_euler=(Vector((0,1,3))-FILL.location).to_track_quat('-Z','Y').to_euler()
_bs=BOY.show
def _show(v): _bs(v); show(TEAR,False)
def aim(l,p,to): l.location=p; l.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler()
TEAR=blob([(0,0,0,.034,.026,.042),(0,.004,.035,.02,.018,.03)],mat('cfe6f5',.05,0,emit=.25,spec=1),vox=.012,smooth=2,lump=0,parent=BOY.neck)
BOY.show=_show
def tear(x,z):
    y=max(.54*math.sqrt(max(0,1-(x/.56)**2-((z-.6)/.62)**2)),.08+.48*math.sqrt(max(0,1-(x/.5)**2-((z-.42)/.45)**2))); show(TEAR,True); TEAR.location=(x,-y-.02,z)
def room(m): mood(m); show([CL,CHAIR,BIN],True)
def arms(p,hands,hrot,sh):
    """only the arms of p, for looking down over somebody's own hands"""
    p.show(True); p.pose(loc=(DX,1.9,1.5),hands=hands,hrot=hrot,sh=sh); show(p.root,False)
# =============================================================== shots
def dcam(): camera((DX,2.35,6.9),(DX,-.02,2.4),41,.5,focus=(DX,.1,2.4))
DS=[(DX-.75,2.3,3.4),(DX+.75,2.3,3.4)]
def paintpos(t): return (DX-.36+.09*math.sin(t*7),.42+.12*math.sin(t*3.5+.5),TZ+.40)
def nosun(): SUN.data.energy=0; KEY.data.energy*=1.35; FILL.data.energy*=1.2
def brush(h): show(BR,True); BR.location=(h[0]+.10,h[1]-.16,h[2]+.02); BR.rotation_euler=(-.5,.25,0)
def s_crumple(t):
    room('gold'); nosun(); dcam(); pbox((DX+.62,-.86,TZ),(0,0,PI+.12))
    c=kf(t,(1.75,0),(2.35,.55),(2.5,.52),(3.0,1)); BIRD.put((DX,.2,TZ+.03+.22*c),(0,0,PI+.03+.5*c),1.0,c,.05+.9*min(1,c*3))
    lay=kf(t,(.95,0),(1.4,1)); g=kf(t,(1.45,0),(1.8,.4),(2.35,1),(3.0,1.25)); p=paintpos(t)
    if t<1.15: brush(lerp(p,(DX-1.0,.1,TZ+.35),lay))
    else: show(BR,True); BR.location=(DX-1.08,-.35,TZ+.05); BR.rotation_euler=(PI/2-.0,0,.25)
    rt=lerp(lerp(p,(DX-.66,.35,TZ+.2),lay),(DX-.34,.22,TZ+.28),g); lt=lerp((DX+.68,.45,TZ+.2),(DX+.34,.2,TZ+.28),g)
    arms(BOY,[rt,lt],[(0,0,.25+.5*g),(0,0,-.25-.5*g)],DS)
def wide(): camera((.1,-12.6,5.3),(.1,.9,3.62),50,.5,focus=(DX,.6,3.6))
def boysit(t,**k):
    d=dict(loc=SITB,yaw=0,lid=.25,brow=(-.05,.7),hands=[(DX-.55,.55,TZ+.2),(DX+.55,.55,TZ+.2)],hrot=[(0,0,.5),(0,0,-.5)],feet=[(DX-.35,.6,.05),(DX+.35,.6,.05)]); d.update(k); BOY.show(True); BOY.pose(**d)
BINTOP=(BINP[0],BINP[1],1.0)
def throw(S,t,a,p0,T=.5,h=1.3,spin=3):
    u=min(1,max(0,(t-a)/T)); p=lerp(p0,BINTOP,u); p=(p[0],p[1],p[2]+h*4*u*(1-u)*.5); S.put(p,(spin*u,1.5*u,.4),.8,1,1)
def s_throw(t):
    room('gold'); wide(); pbox((DX-.75,-.45,TZ),(0,0,.12))
    h=kf(t,(.0,(DX+.35,.3,TZ+.5)),(.5,(DX+.75,.75,TZ+1.15)),(.75,(DX+1.1,-.1,TZ+1.0)),(1.6,(DX+.55,.55,TZ+.2)))
    if t<.7: BIRD.put((h[0]+.02,h[1]-.25,h[2]+.12),(0,0,.4),.8,1,1)
    else: throw(BIRD,t,.7,(h[0],h[1]-.25,h[2]+.12) if t<.71 else (DX+1.12,-.35,TZ+1.1))
    boysit(t,hands=[(DX-.55,.55,TZ+.2),h],head=(kf(t,(0,.1),(.6,.45),(1.5,.45),(2.5,.75),(3.4,.75),(4.2,0)),kf(t,(0,-.2),(.6,-.15),(1.4,-.25),(2.4,.3),(3.4,.3),(4.3,-.38)),0),look=(kf(t,(0,.1),(.6,.4),(1.5,.4),(2.2,.55),(3.3,.55),(3.9,0)),kf(t,(0,-.2),(1.4,-.3),(2.3,.3),(3.3,.3),(4,-.35))),lid=blink(t,(1.9,3.7),.2),lean=kf(t,(3.4,0),(4.3,.14)))
def s_board(t): room('gold'); show(BIN,False); camera((BX-.15,-4.2,6.0),(BX,3.4,6.35),52,.5)
def bcam(): camera((DX+.35,-5.0,4.35),(DX,1.2,3.72),58,.3,focus=(DX,1.0,3.9))
def s_sad(t):
    room('gold'); show(BIN,False); bcam()
    boysit(t,head=(kf(t,(.7,.42),(1.6,.05)),kf(t,(.7,.22),(1.8,-.26)),kf(t,(.8,0),(2.0,.06))),look=(kf(t,(.6,.4),(1.2,0)),kf(t,(.6,.28),(1.3,-.35))),lid=blink(t,(.45,),kf(t,(.7,.14),(1.6,.42))),brow=(kf(t,(0,.15),(1.6,-.05)),kf(t,(0,.8),(1.6,1.1))),breath=kf(t,(.9,0),(1.5,.025),(2.7,-.02)))
LP=(1.85,1.0,1.4*.95)
def lad(t,**k):
    d=dict(loc=LP,yaw=-.12,feet=[(LP[0]-.3,LP[1],.1),(LP[0]+.3,LP[1],.1)],lid=.2,brow=(.1,.35),hands=[(LP[0]-.8,.4,2.3),(LP[0]+.8,.4,2.3)]); d.update(k); LAD.show(True); LAD.pose(**d)
def ncam(): camera((.95,-9.6,4.9),(1.1,.6,3.2),45,.4,focus=(1.6,.2,3.4))
def s_find(t):
    room('night'); show(BROOM,True); ncam()
    b=kf(t,(.3,0),(1.3,1),(1.75,1),(2.9,0)); hp=kf(t,(.3,(1.1,.1,2.6)),(1.35,(1.62,-.3,1.35)),(1.75,(1.62,-.3,1.35)),(2.9,(1.55,-.05,3.0)))
    BIRD.put((hp[0]+.02,hp[1]-.2,hp[2]+.16) if t>1.6 else BINTOP,(.3,.2,.4+(.5*kf(t,(2.9,0),(3.8,1)))),.8,1,1)
    lad(t,lean=.52*b,hands=[hp,kf(t,(.3,(2.55,.4,2.3)),(1.3,(2.5,.2,2.2)),(2.0,(2.5,.2,2.2)),(3.2,(2.1,-.02,2.85)))],hrot=[(0,0,-.2),(0,0,.6)],head=(kf(t,(0,.2),(1.3,-.05),(3,-.1)),kf(t,(0,-.1),(1.2,-.3),(2.9,-.28)),kf(t,(3,0),(3.8,.09))),look=(-.1,kf(t,(0,-.2),(2.8,-.32))),lid=blink(t,(2.3,3.6),.2),brow=(kf(t,(2,.1),(3.4,.3)),.4))
def s_open(t):         # her hands open the ball: the same movement as the first shot, backwards
    room('night'); camera((LP[0],2.5,5.9),(LP[0],-.25,2.9),46,.35,focus=(LP[0],-.1,3.1)); c=kf(t,(.35,1),(1.0,.55),(1.2,.57),(2.0,0)); p=(LP[0],-.05,3.05); b=.62
    BIRD.put(p,(b*(1-c)+.1*c,0,PI+.5*c),1.0,c,1.35); g=1-c; X=.17+.50*g; Y=-.2*g
    q=[(p[0]-X,p[1]+.16+.02*g,p[2]-.12),(p[0]+X,p[1]+.16+.02*g,p[2]-.12)]
    LAD.show(True); LAD.pose(loc=(LP[0],2.2,1.4),hands=q,hrot=[(.5,0,.5),(.5,0,-.5)],sh=[(LP[0]-.8,2.3,3.3),(LP[0]+.8,2.3,3.3)]); show(LAD.root,False)
def lcam(): camera((LP[0]-.35,-5.4,4.55),(LP[0]-.02,.8,3.72),56,.3,focus=(LP[0],.3,4.0))
def s_moved(t):
    room('night'); lcam(); p=(LP[0]-.03,-.12,2.72); BIRD.put(p,(.9,0,PI),.9,0,1.3)
    lad(t,yaw=0,hands=[(p[0]-.56,p[1]+.06,p[2]),(p[0]+.56,p[1]+.06,p[2])],hrot=[(.3,0,.4),(.3,0,-.4)],head=(kf(t,(1.7,0),(2.5,-.42)),kf(t,(0,-.32),(.4,-.32),(1.1,-.24),(1.8,-.2),(2.5,-.02)),kf(t,(.8,0),(1.7,.10),(2.5,.0))),look=(kf(t,(1.6,0),(2.1,-.35)),kf(t,(0,-.4),(1.6,-.35),(2.1,-.08))),lid=blink(t,(1.5,),kf(t,(.2,.35),(.8,.04),(1.8,.18))),low=kf(t,(.9,0),(1.7,.35)),brow=(kf(t,(.2,0),(.8,.22)),kf(t,(.2,.3),(1.4,.75))),breath=kf(t,(.3,0),(1.0,.03),(2.4,0)))
def ccam(): camera((BINP[0]-.1,-4.9,5.2),(BINP[0],-.3,1.45),48,.4,focus=(BINP[0],-.4,1.3))
def again(i,t):        # day after day
    S,m=((FISH,'grey'),(TREE,'gold'),(FOX,'day'))[i]; nt=t>=.85; room('night' if nt else m); show(CHAIR,False); ccam(); r0=(BINP[0]-(1.6,1.2,1.5)[i],-.1,4.6)
    if t<1.2: throw(S,t,-.1,r0,.5,.4,(3,-2,4)[i])
    if nt:
        KEY.data.energy*=.6; FILL.data.energy*=.8; LAMP.data.energy*=.7
        h=kf(t,(.85,(BINP[0]+.35,.5,2.9)),(1.15,(BINP[0]+.08,-.12,1.32)),(1.25,(BINP[0]+.08,-.12,1.32)),(1.75,(BINP[0]+.3,.3,3.4)))
        if t>=1.2: S.put((h[0]-.06,h[1]-.22,h[2]-.2),((3,-2,4)[i],1.5,.4),.8,1,1)
        LAD.show(True); LAD.pose(loc=(LP[0],1.6,1.4),hands=[(LP[0]-2,3,3),h],hrot=[None,(-.5,0,-.2)],sh=[None,(LP[0]+.5,1.6,4.6)]); show(LAD.root,False); show(LAD.arm[0].o,False); show(LAD.hand[0],False)
def s_quit(t):         # the paint box itself
    room('grey'); show(CHAIR,False); ccam(); u=kf(t,(0,0),(1.0,.62),(1.7,.66),(2.3,1)); z=2.9-1.72*u; tl=kf(t,(1.7,0),(2.4,1)); p=(BINP[0],-.42,z); pbox(p,(.45+.15*tl,-.30*tl,0),1.0)
    o=kf(t,(2.35,0),(3.0,1)); y=.62*0+.55; q=[(p[0]+s*(.60+.12*min(1,o*3)),p[1]+.12+.5*o,z+.12+2.3*o+(.16*tl if s>0 else -.0)) for s in(-1,1)]
    BOY.show(True); BOY.pose(loc=(BINP[0],2,1.4),hands=q,hrot=[(0,0,-.7),(0,0,.7)],sh=[(BINP[0]-.65,1.3,4.7),(BINP[0]+.65,1.3,4.7)]); show(BOY.root,False)
BOXB=(BINP[0],-.42,1.45)
def s_heart(t):        # she finds the paint box, looks at his empty place, and decides
    room('night'); show(BROOM,False); camera((LP[0]-.45,-6.9,4.6),(LP[0]-.12,.8,3.42),50,.3,focus=(LP[0],.3,4.0)); b=0; p=(LP[0]-.05,-.18,2.62+.05*math.sin(t*1.5)*0); pbox(p,(.62,0,0),1.0)
    lad(t,yaw=0,hands=[(p[0]-.62,p[1]+.05,p[2]+.05),(p[0]+.62,p[1]+.05,p[2]+.05)],hrot=[(0,0,-.6),(0,0,.6)],head=(kf(t,(1.2,0),(2.0,-.55),(3.1,-.55),(3.9,.5)),kf(t,(0,-.34),(1.2,-.34),(2.0,-.1),(3.1,-.1),(3.9,.06)),kf(t,(.2,0),(1.1,.07),(2,0))),look=(kf(t,(1.1,0),(1.6,-.45),(3.0,-.45),(3.4,.5)),kf(t,(1.1,-.42),(1.6,-.15),(3.0,-.15),(3.4,.05))),lid=blink(t,(.8,2.6,3.15),kf(t,(0,.3),(1.6,.12),(2.8,.24),(3.5,.02))),brow=(kf(t,(0,.0),(3.0,.05),(3.7,.25)),kf(t,(0,.9),(2.6,1.15),(3.8,.5))),low=kf(t,(3.6,0),(4.2,.25)),breath=kf(t,(2.0,0),(2.7,-.02),(3.6,.03)))
def s_back(t):         # morning: something lies on his desk
    room('day'); show(BIN,False); camera((DX+.45,-6.3,5.5),(DX+.02,.75,3.12),54,.4,focus=(DX,.7,3.2)); pbox((DX+.72,.25,TZ),(0,0,-.15)); BIRD.put((DX-.18,.0,TZ+.06),(0,0,PI+.1),1.0,0,1.3)
    DL.data.energy=round(kf(t,(2.3,0),(2.9,1))*4)/4*330
    BOY.show(True); r=kf(t,(.7,0),(1.5,1)); hh=lerp((DX-1.0,1.0,1.9),(DX-.62,.32,TZ+.2),r)
    BOY.pose(loc=(DX,1.55,1.2),lean=.10,feet=[(DX-.3,1.6,.1),(DX+.3,1.6,.1)],hands=[hh,(DX+.85,1.0,TZ+.05)],hrot=[(0,0,.2),None],head=(kf(t,(0,.1),(2.3,.0),(3.1,.62)),kf(t,(0,-.16),(2.3,-.16),(3.1,-.0)),kf(t,(1,0),(2,-.05))),look=(kf(t,(2.2,0),(2.6,.5)),kf(t,(2.2,-.4),(2.6,0))),lid=blink(t,(.55,2.35),kf(t,(0,.22),(.5,.22),(1.0,.0))),brow=(kf(t,(.5,-.05),(1.1,.05)),kf(t,(.5,.4),(1.5,.8))))
def kept(): mood('kept'); show([CO,BULB,CORD],True); BL_.data.energy=620; aim(KEY,(-1.6,-8.5,7),(0,0,3)); aim(FILL,(1.7,-10,3.5),(0,0,3)); KEY.data.energy=330; FILL.data.energy=150
def s_room(t):         # the broom room
    kept(); show([FRAME,CCH],True); camera((0,-11.6,5.2),(0,1.5,5.05),41,.6,focus=(0,2.5,5.5)); u=kf(t,(0,0),(1.6,1)); y=-3.4+3.0*u; k=.86; st=t*6*(t<1.6)
    f=[(-.3,y+.25*math.sin(st),.1+.12*max(0,math.cos(st))),(.3,y-.25*math.sin(st),.1+.12*max(0,-math.cos(st)))]
    BOY.show(True); BOY.pose(loc=(0,y,1.2+.03*abs(math.sin(st))),yaw=PI,feet=f[::-1],hands=[(.62,y+.25,1.85),(-.62,y+.25+.1*math.sin(st),1.7)],hrot=[(0,0,PI),(0,0,PI)],head=(kf(t,(1.6,0),(2.3,.30),(3.2,.30),(4.0,-.30)),kf(t,(.8,-.05),(1.9,.24)),0))
    BIRD.put((.78,y+.38,1.55),(-.1,PI/2-.25,0),.62,0,1.2) if 0 else None
def s_wall(t): kept(); camera((-.5,-2.9,6.2),(-.62,3.4,6.72),46,.5)
def s_seen(t):         # the heart of the film
    mood('kept'); show(BACK,True); show(BULB,False); KEY.location=(-2.5,-6.5,6.5); KEY.rotation_euler=(Vector((0,0,3.7))-KEY.location).to_track_quat('-Z','Y').to_euler(); KEY.data.energy=420; FILL.data.energy=170; camera((.25,-5.3,3.75),(.02,0,3.5),56,.28,focus=(0,-.45,3.55)); BOY.show(True)
    BOY.pose(loc=(0,0,1.2),yaw=.04,hands=[(-.7,-.3,1.4),(.7,-.3,1.4)],head=(kf(t,(.3,-.22),(1.1,-.22),(1.9,.24),(2.7,.24),(3.4,.0)),kf(t,(0,.05),(.8,.16),(2.7,.16),(3.6,-.02)),kf(t,(2.9,0),(3.9,.06))),look=(kf(t,(.2,-.2),(.9,-.3),(1.5,.3),(2.5,.3),(3.0,.0)),kf(t,(.1,.0),(.6,.2),(2.6,.2),(3.2,.05))),lid=blink(t,(1.25,2.75,3.9),kf(t,(.2,.2),(.7,.0),(2.9,.0),(3.7,.06))),low=kf(t,(3.0,0),(3.9,.30)),brow=(kf(t,(.1,-.1),(.8,.04)),kf(t,(.3,.5),(2.8,1.3),(4,1.0))),breath=kf(t,(.3,0),(1.0,.035),(2.4,.025),(3.4,-.015),(4.2,.02)))
    show(TEAR,False)
    if t>=3.2: tear(-.24-.03*kf(t,(3.2,0),(4.5,1)),kf(t,(3.2,.46),(3.7,.43),(4.6,.27)))
def s_give(t):         # she holds out the paint box
    kept(); camera((.1,-9.6,4.6),(.1,1,3.6),50,.45,focus=(0,0,3.6)); g=kf(t,(.3,0),(1.2,1)); h=kf(t,(1.9,0),(2.8,1)); p=(.12-.10*g,-.55,2.45+.2*g)
    pbox(p,(.45,0,0),1.0)
    LAD.show(True); LAD.pose(loc=(1.12,.25,1.33),yaw=-.85,lean=.08*g,feet=[(1.0,.4,.1),(1.35,-.1,.1)],hands=[(p[0]+.42,p[1]-.22,p[2]+.03),(p[0]+.56,p[1]+.30,p[2]+.1)],hrot=[(0,0,-1.3),(0,0,-1.3)],head=(-.15,-.14,kf(t,(2.6,0),(3.6,.08))),look=(-.12,-.18),lid=blink(t,(1.5,3.9),.16),low=kf(t,(2.4,.1),(3.2,.42)),brow=(.2,.55))
    BOY.show(True); BOY.pose(loc=(-1.05,.2,1.2),yaw=.95,feet=[(-1.3,.0,.1),(-.95,.4,.1)],hands=[lerp((-.95,-.7,1.75),(p[0]-.44,p[1]-.22,p[2]+.02),h),lerp((-.4,.5,1.7),(p[0]-.56,p[1]+.28,p[2]+.05),h)],hrot=[(0,0,1.3),(0,0,1.3)],head=(kf(t,(0,.0),(4,.05)),kf(t,(.3,-.2),(1.3,-.25),(2.6,-.15),(3.4,.13)),kf(t,(2.8,0),(3.6,-.05))),look=(.12,kf(t,(.4,-.3),(2.5,-.35),(3.1,.2))),lid=blink(t,(1.0,2.9),.1),low=kf(t,(3.1,0),(3.8,.42)),brow=(.2,kf(t,(0,.8),(3.6,.45))))
def s_new(t):          # the first picture again: this time it is not thrown away
    room('day'); nosun(); dcam(); pbox((DX+.62,-.86,TZ),(0,0,PI+.12)); lay=kf(t,(1.0,0),(1.5,1)); g=kf(t,(1.7,0),(2.2,1)); l=kf(t,(2.6,0),(3.6,1)); p=paintpos(t); p=(p[0]+.1,p[1]-.05,p[2])
    LADY.put((DX,.2+.55*l,TZ+.03+1.0*l),(.45*l,0,PI+.02),1.0,0,.12)
    if t<1.2: brush(lerp(p,(DX-1.0,.1,TZ+.35),lay))
    else: show(BR,True); BR.location=(DX-1.08,-.35,TZ+.05); BR.rotation_euler=(PI/2,0,.25)
    e=(0,.5*l,.95*l); r=lerp(lerp(p,(DX-.80,.45,TZ+.18),lay),(DX-.62,.42,TZ+.14),g); lf=lerp((DX+.78,.45,TZ+.18),(DX+.62,.42,TZ+.14),g)
    arms(BOY,[tuple(a+b for a,b in zip(r,e)),tuple(a+b for a,b in zip(lf,e))],[(0,0,.35),(0,0,-.35)],DS)
def s_end(t):          # the empty place is filled
    room('gold'); show([CHAIR,BIN],False); camera((BX-.05,-8.6,4.9),(BX,3.0,4.55),50,.5,focus=(BX,3.0,6.0)); LADY.put(SPOT[1],WALLR,.74,0,.35); show(PIN_,True)
    n=kf(t,(2.0,0),(3.2,1)); 
    LAD.show(True); LAD.pose(loc=(BX+.68,1.85,1.33),yaw=PI,feet=[(BX+1,1.85,.1),(BX+.4,1.85,.1)],hands=[(BX+1.45,2.0,1.9),lerp((BX+.1,2.0,1.9),(BX-.45,1.45,2.62),kf(t,(1.8,0),(2.8,1)))],hrot=[None,(0,0,PI/2)],head=(kf(t,(1.0,0),(2.0,1.05)),kf(t,(0,.25),(1.0,.25),(2,-.1)),-.1*n),look=(kf(t,(1,0),(1.6,.3)),-.1),lid=blink(t,(2.5,),.2),low=.4,brow=(.2,.5))
    BOY.show(True); BOY.pose(loc=(BX-.72,1.85,1.2),yaw=PI,feet=[(BX-.4,1.85,.1),(BX-1,1.85,.1)],hands=[(BX-.1,2.0,1.75),(BX-1.4,2.0,1.75)],head=(kf(t,(1.5,0),(2.5,-1.0)),kf(t,(0,.25),(1.5,.25),(2.5,.12)),.08*n),look=(kf(t,(1.5,0),(2.1,-.3)),.1),lid=blink(t,(2.2,3.6),.15),low=.42,brow=(.0,.5))
PIN_=pin((SPOT[1][0],3.36,SPOT[1][2]+.5)); CL.append(PIN_)
SHOTS=[('s01',s_crumple,3.8),('s02',s_throw,4.6),('s03',s_board,2.4),('s04',s_sad,2.8),('s05',s_find,4.0),('s06',s_open,2.8),('s07',s_moved,3.0),
 ('s08a',lambda t:again(0,t),1.8),('s08b',lambda t:again(1,t),1.8),('s08c',lambda t:again(2,t),1.8),('s09',s_quit,3.4),('s10',s_heart,4.6),('s11',s_back,3.8),
 ('s12',s_room,4.4),('s13',s_wall,2.4),('s14',s_seen,4.6),('s15',s_give,4.6),('s16',s_new,4.0),('s17',s_end,5.4)]
MARGIN=dict(s02=60,s05=70,s12=80,s17=50)
TITLE='The Paper Bird'; SIZE=(810,1440); TITLE_Y=.80
RATE={k:8 for k in('s04','s07','s10','s14')}
ZOOM=dict(s03=(1.0,1.12,.5,.35),s13=(1.0,1.1,.5,.5),s14=(1.02,1.12,.5,.45),s10=(1.0,1.08,.5,.4),s12=(1.0,1.08,.5,.45),s17=(1.08,1.0,.5,.4),s08a=(1.03,1.03,.5,.6),s08b=(1.03,1.03,.5,.6),s08c=(1.03,1.03,.5,.6),s09=(1.03,1.06,.5,.6))
import os
def thumb(t):          # only for the thumbnail:  THUMB=1 python3 render.py thumb tt:0
    kept(); aim(KEY,(-2.2,-8,6.5),(0,-1,4)); KEY.data.energy=330; camera((.0,-7.2,4.3),(0,-1,3.22),48,.45,focus=(0,-1.4,4.4)); BOY.show(True); p=(0,-1.95,2.98); BIRD.put(p,(PI/2-.12,0,0),.92,0,1.3)
    BOY.pose(loc=(0,-1,1.75),yaw=0,hands=[(-.60,-1.98,2.9),(.60,-1.98,2.9)],hrot=[(0,0,.3),(0,0,-.3)],head=(0,.10,.05),look=(0,.05),lid=.02,brow=(.04,1.1)); tear(-.25,.42)
if os.environ.get('THUMB'): SHOTS.append(('tt',thumb,1.0))
