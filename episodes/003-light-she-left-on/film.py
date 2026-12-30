from people import *; from fx import *
import contextlib
sky.scale=(90,70,1)
@contextlib.contextmanager
def group(L):
    a=set(bpy.data.objects); yield; L.extend(o for o in bpy.data.objects if o not in a and o.parent is None)
def lerp(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
SNOW=mat('dfe8f2',.6,.45,.3); WOOD=mat('7a4a2b',.5,.6); WOOD2=mat('4f3122',.55,.6); FR=mat('e9dcc2',.6,.5)
TEAL='2f9c98'; BERRY='93384f'; MUST='dda23a'
# =============================================================== far hills with small lit windows (seen from everywhere)
HILLS=[];HILLW=[]; TOWN=[]; STARS=[]; VAL=[]
with group(HILLS):
    blob([(-9,21,-1.5,11,2,9.5)],mat('33506a',.9,.6,.2),vox=.3,lump=.4,freq=.4); blob([(9,20,-3.0,12,2,11.5)],mat('3d5f78',.9,.6,.2),vox=.3,lump=.4,freq=.4)
with group(TOWN):
    for x,y,z,s in((-3.1,16,2.6,.8),(3.0,16.5,3.4,.8),(-6.4,17,3.6,.7)):
        box(1.5*s,1,1.4*s,mat('8f7f78',.7),(x,y,z),vox=.09); blob(path([(x-.95*s,y,z+.75*s,.16),(x,y,z+1.45*s,.2),(x+.95*s,y,z+.75*s,.16)])+[(x,y,z+.95*s,.62*s,.5,.4*s)],mat('5e3a3c',.7),vox=.08)
        box(.36*s,.1,.42*s,mat('ffc65c',.5,0,emit=3),(x,y-.55,z),vox=.05,lump=.01)
with group(STARS):
    for i in range(46): blob([(R.uniform(-11,11),22.6,R.uniform(9,21),R.uniform(.035,.085))],mat('dfe9ff',.5,0,emit=2.2),vox=.03,smooth=1,lump=0)
with group(VAL):                                   # the valley behind the walkers' faces
    blob([(0,17,-8,16,5,8)],mat('22384f',.9,.6,.2),vox=.3,lump=.4,freq=.4)
    for i in range(17):
        x,z=R.uniform(-5.5,5.5),R.uniform(-2.2,1.6); blob([(x,11.8,z,R.uniform(.06,.12))],mat('ffc56a',.5,0,emit=5),vox=.04,smooth=1,lump=0)
# =============================================================== lantern
LAN=empty(); RED=mat('c8352b',.32,.35,spec=.5)
lathe([(0,0),(.36,0),(.4,.05),(.4,.2),(.3,.3),(.22,.34),(0,.34)],RED,parent=LAN); lathe([(0,1.36),(.1,1.34),(.14,1.22),(.33,1.08),(.35,1.02),(.2,1.0),(0,1.0)],RED,parent=LAN)
for a in range(4): blob(path([(.27*math.cos(a*1.571+.78),.27*math.sin(a*1.571+.78),.28,.03),(.34*math.cos(a*1.571+.78),.34*math.sin(a*1.571+.78),.66,.03),(.27*math.cos(a*1.571+.78),.27*math.sin(a*1.571+.78),1.03,.03)],10),RED,vox=.018,smooth=2,lump=0,parent=LAN)
blob([(.36*math.cos(a),0,1.18+.5*math.sin(a),.032) for a in np.linspace(-.1,3.24,40)],mat('6b2a22',.4,.2),vox=.018,smooth=2,lump=0,parent=LAN)
GM=mat('ffcf83',.25,0,emit=1.0,spec=.6); GLOBE=blob([(0,0,.55,.22,.22,.24),(0,0,.76,.19,.19,.22)],GM,vox=.03,lump=0,parent=LAN)
GB=[n for n in GM.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
for o in LAN.children_recursive: o.visible_shadow=False
LANT=light('POINT',(0,0,0),(0,0,-1),.22,(1,.62,.27),0); LIGHTS=[LANT]
def lantern(p,on,e=55,rz=0):
    LAN.location=p; LAN.rotation_euler=(0,0,rz); LANT.location=(p[0],p[1],p[2]+.68); LANT.data.energy=e*on
    GB.inputs['Emission Strength'].default_value=2.4*on; GB.inputs['Base Color'].default_value=(*[a+(b-a)*min(1,on*2) for a,b in zip((.10,.12,.15),(1,.50,.14))],1)
def flick(t,at,n=.55):
    """lamp being lit: dark, spark, full (few steps = cheap)"""
    d=t-at
    return 0 if d<0 else .35 if d<.09 else .8 if d<.17 else .55 if d<.25 else 1
# =============================================================== OUTSIDE: house on the hill lane
EXT=[];FACE=[];SPRING=[];AUT=[];WIN_=[];GREEN=[];DOOR=[]
def hz(y): return -4.2*ease((1.6-y)/11.)
FAC=mat('8d9fa8',.8,.8,.22); PL=mat('5c6a72',.8,.8,.25); SHUT=mat('6d3f33',.6,.6); W0,W1,HW=3.1,5.75,1.3
with group(FACE):
    def fw(x0,x1,z0,z1): box(x1-x0,.5,z1-z0,FAC,((x0+x1)/2,4.05,(z0+z1)/2),vox=.1,lump=.06,freq=.9,smooth=3)
    fw(-2.7,-HW,-.3,7.6); fw(HW,4.7,-.3,7.6); fw(-HW-.1,HW+.1,-.3,W0); fw(-HW-.1,HW+.1,W1,7.6)
    for i in range(11): blob([(-2.4+i*.68,3.75,.25+.12*(i%2),.42,.2,.32)],PL,vox=.06,lump=.06)
    box(.24,.5,W1-W0+.45,FR,(-HW,3.86,(W0+W1)/2)); box(.24,.5,W1-W0+.45,FR,(HW,3.86,(W0+W1)/2)); box(2*HW+.25,.5,.24,FR,(0,3.86,W1)); box(2*HW+.6,1.15,.2,FR,(0,3.85,W0-.05))
    for s in(-1,1):
        box(.95,.14,W1-W0+.2,SHUT,(s*(HW+.62),3.7,(W0+W1)/2)); [box(.75,.1,.1,WOOD2,(s*(HW+.62),3.6,z),vox=.04) for z in(3.7,4.4,5.1)]
    box(2.7,.55,.42,WOOD,(0,3.4,2.62)); 
    # room behind the window
    IW=mat('b0866c',.8,.6,.25); box(5.5,.3,8,IW,(0,8.2,4),vox=.12); box(.3,4,8,IW,(-2.6,6.3,4),vox=.12); box(.3,4,8,IW,(2.6,6.3,4),vox=.12); box(5.5,4,.3,IW,(0,6.3,7.4),vox=.12); box(5.5,4,.3,WOOD2,(0,6.3,0),vox=.12)
    box(1.9,.5,.12,WOOD2,(1.2,7.8,5.35)); [blob([(x,7.75,5.55,.17,.17,h)],mat(c,.6),vox=.04) for x,h,c in((.6,.28,'5f7f95'),(1.05,.2,'c9a27e'),(1.6,.33,'6d7f4a'))]
with group(EXT):
    TILE=mat('6e4a48',.7,.7,.3)
    for i in range(7): box(8.6,.95,.2,TILE,(1,3.0+i*.62,6.95+i*.55),(.62,0,0),vox=.08,lump=.05,freq=1.5)
    box(.9,.9,2.2,PL,(3.2,6.2,10.4)); 
    box(1.75,.2,4.75,FR,(3.15,3.78,2.35)); box(1.45,.2,4.5,mat('3f6a72',.6,.6),(3.15,3.7,2.25)); blob([(2.62,3.55,2.3,.09)],mat('d2a84c',.3,.2),vox=.03,lump=0)
    box(2.2,1.2,.3,PL,(3.15,3.2,.1))
def terrain(m,lift,seed):
    V=[];F=[];nx,ny=70,80
    for j in range(ny):
        for i in range(nx):
            x=-13+26*i/(nx-1); y=-20+27*j/(ny-1); d=abs(x-lane(y)); V.append((x,y,hz(y)+lift+.12*noise.noise(Vector((x*.7,y*.7,seed)))+.42*ease((d-.95)/1.0)+.25*max(0,d-3)*.5))
    for j in range(ny-1):
        for i in range(nx-1): a=j*nx+i; F.append((a,a+1,a+nx+1,a+nx))
    me=bpy.data.meshes.new('g'); me.from_pydata(V,[],F); me.update(); o=link(me,'g'); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); return o
def lane(y): return kf(y,(-14,-1.7),(-7,-.8),(-2,.5),(3,2.7))
with group(GREEN):
    terrain(mat('55694c',.85,.8,.22),0,1)
    for i in range(15):
        y=-12.5+i*1.05; blob([(lane(y)+R.uniform(-.25,.25),y,hz(y)+.04,R.uniform(.55,.75),.42,.1)],mat('8f8a80',.8,.7),vox=.06,lump=.04)
with group(WIN_):
    terrain(SNOW,.06,2)
    for i in range(3): box(8.8,1.75,.3,SNOW,(1,3.05+i*1.45,7.2+i*1.28),(.62,0,0),vox=.09,lump=.1,freq=1.1)
    blob([(3.2,6.2,11.6,.55,.55,.2)],SNOW,vox=.07); blob([(x,3.35,2.9,.33,.27,.17+.04*(i%2)) for i,x in enumerate(np.linspace(-1.15,1.15,8))],SNOW,vox=.05,lump=.04)
    blob([(x,3.42,W0+.04,.3,.16,.08) for x in np.linspace(-1.3,1.3,8)],SNOW,vox=.04,lump=.03)
for L,g,fl in((SPRING,'5d7d46',('e8b04a','e9e2d2','d9788a')),(AUT,'7a5a35',('b9672e','8a4a2a'))):
    with group(L):
        blob([(x,3.4,2.9,.24,.26,.2) for x in np.linspace(-1.15,1.15,8)],mat(g,.8,.7),vox=.05,lump=.09,freq=5)
        for i in range(13): x=-1.2+i*.2; blob([(x,3.2+.1*(i%2),3.0+.12*((i*7)%3),.085)],mat(fl[i%len(fl)],.6,.4),vox=.03,lump=.02,freq=8)
FENCE=[]
with group(FENCE):
    for y in(-9.5,-7.2,-4.9):
        x=lane(y)-2.5; box(.2,.2,1.7,WOOD2,(x,y,hz(y)+1.0)); y2=y+1.15; box(.1,2.45,.16,WOOD2,(lane(y2)-2.5,y2,hz(y2)+1.35),(math.atan2(hz(y+2.3)-hz(y),2.3),0,-math.atan2(lane(y+2.3)-lane(y),2.3)))
# =============================================================== INSIDE
INT=[]; XC=.75; TZ=3.05
with group(INT):
    WA=mat('b98d74',.75,.75,.22); WN=mat('5b414a',.65,.6,.3); FL=mat('4d3428',.6,.6,.3)
    def wl(x0,x1,z0,z1): box(x1-x0,.35,z1-z0,WA,((x0+x1)/2,3.75,(z0+z1)/2),vox=.11,lump=.05,freq=.8,smooth=2)
    wl(-8,XC-1.3,-.2,13); wl(XC+1.3,8,-.2,13); wl(XC-1.4,XC+1.4,-.2,3.05); wl(XC-1.4,XC+1.4,6.0,13)
    for i in range(15): box(.96,.16,2.3,WN,(-7+i*.98,3.52,1.15),vox=.06,lump=.03)
    box(15,.24,.2,WN,(0,3.48,2.38),vox=.06,lump=.03)
    for i in range(9): box(15,1.06,.3,FL,(R.uniform(-.3,.3),3.2-i*1.09,-.15),vox=.09,lump=.04)
    blob([(.2,-.2,-.02,2.7,1.9,.1)],mat('7d3f4a',.9,.8),vox=.07,lump=.04); blob([(2.2*math.cos(a)+.2,1.45*math.sin(a)-.2,.07,.09,.09,.05) for a in np.linspace(0,6.28,90)],mat(MUST,.9,.7),vox=.05)
    zm=4.52; box(.26,.5,3.4,FR,(XC-1.3,3.62,zm)); box(.26,.5,3.4,FR,(XC+1.3,3.62,zm)); box(2.9,.5,.26,FR,(XC,3.62,6.0)); box(3.3,1.1,.24,FR,(XC,3.35,TZ-.12))
    for s in(-1,1): blob([p for k in range(3) for p in path([(s*k*.23,.05*(k%2),1.75,.19),(s*(k*.23+.06),.09*(k%2),0,.17),(s*(k*.2+.16),.05,-1.7,.19)],12)],mat('4f6f7d',.8,.6),loc=(XC+s*1.42,3.28,zm+.05),lump=.03)
    rod=Tube(WOOD2); rod.set([(XC-2.2,3.25,zm+1.85),(XC+2.2,3.25,zm+1.85)],[.08,.08])
    # armchair
    AC=empty((-1.15,.7,0),rot=(0,0,.55)); AM=mat('46603f',.85,.75)
    box(2.2,1.9,.75,AM,(0,0,1.02),vox=.08,smooth=9,parent=AC); box(2.3,.55,3.2,AM,(0,1.0,2.2),(-.1,0,0),vox=.08,smooth=10,parent=AC)
    for s in(-1,1): blob(path([(s*1.15,-.85,1.7,.33),(s*1.15,.9,1.85,.34)])+path([(s*1.15,-.75,.9,.3),(s*1.15,.9,.9,.3)]),AM,vox=.07,parent=AC); [box(.2,.2,.7,WOOD2,(s*.95,y,.33),parent=AC) for y in(-.75,1.0)]
    # little shelf and a child's drawing of a house with a yellow window
    box(1.9,.55,.14,WOOD,(-2.35,3.35,6.0)); [box(.2,.4,h,mat(c,.7),(x,3.35,6.07+h/2),(0,r_,0),vox=.04) for x,h,c,r_ in((-3.0,.75,'3f6a72',0),(-2.76,.62,'a5642f',0),(-2.52,.8,'6a4a63',0),(-2.2,.66,'c0b08e',.18))]
    blob([(-1.72,3.35,6.3,.2,.2,.24)],mat('5f7f95',.4),vox=.04)
    P_=empty((-1.75,3.5,7.75)); box(1.5,.08,1.25,mat('efe6d2',.8,.4),parent=P_,vox=.05,lump=.02)
    blob(path([(-.35,-.08,-.35,.035),(-.35,-.08,.1,.035),(0,-.08,.42,.035),(.35,-.08,.1,.035),(.35,-.08,-.35,.035),(-.35,-.08,-.35,.035)],14),mat('34586e',.7,.2),vox=.022,smooth=2,lump=0,parent=P_); box(.24,.05,.24,mat('f0b030',.6,.2),(0,-.08,-.05),vox=.03,lump=0,parent=P_)
CH=(-1.15,.6,1.62); CY=.55
# blanket: a real sheet that goes from "held by two hands" to "draped over a sitting person"
BU,BV=46,34; _u=np.linspace(-1,1,BU)[None,:]*np.ones((BV,1)); _v=np.linspace(0,1,BV)[:,None]*np.ones((1,BU))
_me=bpy.data.meshes.new('tblanket'); _me.from_pydata([(0,0,0)]*(BU*BV),[],[(j*BU+i,j*BU+i+1,(j+1)*BU+i+1,(j+1)*BU+i) for j in range(BV-1) for i in range(BU-1)])
for c in(MUST,'efe2c4','a8543a'): _me.materials.append(mat(c,.92,.85))
for f in _me.polygons:
    q=f.index//(BU-1); f.material_index=1 if q in(4,5,13,14,22,23) else 2 if q in(9,18,27) else 0; f.use_smooth=True
BL=link(_me,'t'); _s=BL.modifiers.new('s','SOLIDIFY'); _s.thickness=.09; _b=BL.modifiers.new('b','SUBSURF'); _b.levels=_b.render_levels=1
_rn=np.array([[noise.noise(Vector((i*.16,j*.16,3))) for i in range(BU)] for j in range(BV)])
def drape(u):
    a=_u*1.5; iv=lambda *q:np.interp(_v,np.linspace(0,1,len(q)),q)
    rx=iv(.86,1.0,1.12,1.18,1.2,1.22); ry=iv(.80,1.02,1.42,1.62,1.62,1.66); z=iv(1.38,.98,.62,.12,-.42,-.95)
    rp=(.10*np.sin(a*7+2*_v)+.05*np.sin(a*13+1))*np.clip(_v*1.6-.35,0,1)
    X=(rx+rp)*np.sin(a); Y=-(ry+rp)*np.cos(a)*1.0+.05; Z=z-.10*np.cos(a*2)*(1-_v)+.05*_rn-.16*np.abs(_u)**3*(1-_v)
    X2=_u*(1.0-.08*np.sin(_v*3)); Y2=-1.05+.10*np.sin(_u*9+_v*2)*(.3+_v)+.05*_rn; Z2=1.25-1.75*_v-.16*(1-_u**2)*(1-_v)
    P=np.stack([X2+(X-X2)*u,Y2+(Y-Y2)*u,Z2+(Z-Z2)*u],2)
    _me.vertices.foreach_set('co',P.astype('f').ravel()); _me.update()
SUIT=empty(); box(1.05,.42,.8,mat('8a5530',.5,.6),(0,0,-.55),parent=SUIT,smooth=6); [box(.1,.46,.84,mat('4a2c1c',.5,.4),(x,0,-.55),parent=SUIT,vox=.04) for x in(-.3,.3)]; blob([(.2*math.cos(a),0,-.13+.15*math.sin(a),.045) for a in np.linspace(0,3.14,24)],mat('4a2c1c',.5,.4),vox=.025,parent=SUIT)
BAG=empty(); blob([(0,0,-.6,.42,.3,.42)],mat('b59a6a',.85,.8),vox=.05,parent=BAG); blob([(.2*math.cos(a),0,-.2+.25*math.sin(a),.04) for a in np.linspace(0,3.14,24)],mat('7a6440',.8,.5),vox=.025,parent=BAG)
# =============================================================== people
SK='a2673f'; SKD='b0744a'
G=Person('slim',skin=SKD,nose='a4683f',cloth=TEAL,trim='e9dcc2',hair='231815',style='bob')
D=Person('slim',skin=SKD,nose='a4683f',cloth=TEAL,trim='e9dcc2',hair='231815',style='long',scarf='efe2c4',shoes='3a2a22')
M1=Person('slim',skin=SK,nose='965c36',cloth=BERRY,trim='d9a24a',hair='2a1d1a',style='bun',scarf='6a7f8c')
M2=Person('slim',skin=SK,nose='965c36',cloth=BERRY,trim='d9a24a',hair='85807c',style='bun')
M3=Person('slim',skin='9c6540',nose='90593a',cloth=BERRY,trim='d9a24a',hair='e4e0da',style='bun')
ALL=(G,D,M1,M2,M3)
def girl(k,hd): G.k=k; G.neck.scale=(hd,)*3
MOOD.update(
 xn=dict(sky=(.020,.045,.125),ss=1.0,sun=1.1,sc=(.55,.7,1),key=120,kc=(.5,.66,1),fill=115,fc=(.42,.55,1),win=0,wc=(1,1,1),lamp=0,rim=0,amb=.2,out=0),
 xs=dict(sky=(.034,.066,.15),ss=1.0,sun=.9,sc=(.6,.74,1),key=130,kc=(.56,.7,1),fill=120,fc=(.45,.58,1),win=0,wc=(1,1,1),lamp=0,rim=0,amb=.22,out=0),
 xd=dict(sky=(1.0,.60,.34),ss=.85,sun=4.2,sc=(1,.76,.5),key=520,kc=(1,.86,.72),fill=420,fc=(.68,.78,1),win=0,wc=(1,1,1),lamp=0,rim=0,amb=.45,out=0),
 il=dict(sky=(.055,.10,.215),ss=1.0,sun=0,sc=(1,1,1),key=270,kc=(1,.72,.45),fill=120,fc=(.55,.6,1),win=45,wc=(.45,.62,1),lamp=0,rim=60,amb=.14,out=0),
 idk=dict(sky=(.055,.10,.215),ss=1.0,sun=0,sc=(1,1,1),key=150,kc=(.5,.65,1),fill=140,fc=(.4,.54,1),win=210,wc=(.5,.68,1),lamp=0,rim=25,amb=.2,out=0))
def reset(t):
    for L in(EXT,FACE,SPRING,AUT,WIN_,GREEN,FENCE,INT,STARS,VAL,TOWN,HILLS): show(L,False)
    show([BL,SUIT,BAG],False); show(LAN,True)
    for p in ALL: p.show(False)
    rain(False); snow(False); LANT.data.energy=0
    KEY.location=(-6,-6,8); FILL.location=(7,-7,5); WINL.location=(XC,4.1,4.8)
    KEY.rotation_euler=(Vector((0,.5,3))-KEY.location).to_track_quat('-Z','Y').to_euler(); FILL.rotation_euler=(Vector((0,1,3))-FILL.location).to_track_quat('-Z','Y').to_euler()
def outside(season,wide):
    show(HILLS,wide); show(FACE,True); show(EXT,wide)
    show(WIN_,season=='snow'); show(GREEN,season!='snow' and wide); show(SPRING,season in('spring','rain')); show(AUT,season=='aut'); show(FENCE,False)
    if season=='snow': snow()
    if season=='rain': rain()
    if season in('spring','aut') and wide: show(STARS,True)
SILL=(-.72,3.95,W0+.05)
def wcam(): camera((.12,-3.6,4.75),(.05,4.4,4.38),45,.3,focus=(.1,5.0,4.6))
def xcam(): camera((.6,-18,1.6),(.75,4,3.05),36,1.2,focus=(0,-4,1))
def inside(): show(INT,True); show(HILLS,True); show(TOWN,True)
def walk(p,t,a,b,T,yaw,step=.95,hold=None,**k):
    """p walks from a to b (x,y) in T seconds on the terrain"""
    u=min(1,t/T); L=math.dist(a,b); s=L*u; dx,dy=(b[0]-a[0])/L,(b[1]-a[1])/L; q=s/step; kk=p.k; feet=[]
    for i,sg in((0,-1),(1,1)):
        n=math.floor((q+i)/2); w=((q+i)/2)%1; o=(2*n-i+.5)*step; z=0
        if w>.5: v=ease((w-.5)*2); o+=2*step*v; z=.3*math.sin(math.pi*v)*kk
        if u>=1: o=L+(-.05 if i else .05); z=0
        o=min(max(o,-.6),L+.4); fx_=a[0]+dx*o; fy_=a[1]+dy*o; fx_+=sg*.3*kk*math.cos(yaw); fy_+=sg*.3*kk*math.sin(yaw); feet.append((fx_,fy_,hz(fy_)+.1+z))
    x,y=a[0]+dx*s,a[1]+dy*s; bob=.05*abs(math.sin(q*math.pi))*(u<1); loc=(x,y,hz(y)+1.42*kk+bob)
    c,s_=math.cos(yaw),math.sin(yaw); W=lambda X,Y,Z:(x+c*X-s_*Y,y+s_*X+c*Y,loc[2]+Z); sw=.28*math.sin(q*math.pi)*(u<1)
    h=hold(W,sw) if hold else [W(-.85,-.1+sw,.1),W(.85,-.1-sw,.1)]
    p.pose(loc=loc,yaw=yaw,hands=h,feet=feet,**k); return h
# =============================================================== shots
def inwin(p,x,z,t,hands=None,**k):
    d=dict(loc=(x,5.45,z),yaw=-.05,lid=.1,brow=(.2,.5),hands=hands); d.update(k); p.show(True); p.pose(**d)
def light1(t):     # child lights the lamp, waits
    mood('xn'); outside('spring',False); wcam(); on=flick(t,.55); lantern(SILL,on)
    girl(.8,1.12); h=kf(t,(.75,(-.36,4.12,3.62)),(1.4,(.0,4.55,3.3)))
    inwin(G,.32,1.95,t,hands=[h,(.75,4.6,3.3)],hrot=[(.2,0,.4),(0,0,.1)],head=(kf(t,(.7,.35),(1.3,.0),(2.0,-.32),(2.6,-.32),(3.1,.1)),kf(t,(.7,-.25),(1.3,.05)),0),look=(kf(t,(.7,.3),(1.2,-.2),(2.4,-.3),(2.9,.1)),kf(t,(.7,-.3),(1.2,.0))),lid=blink(t,(2.75,),.05))
def climb(t):      # mother comes home, one light on the hill
    mood('xn'); outside('spring',True); xcam(); lantern(SILL,1,90); girl(.8,1.12); inwin(G,.32,1.95,t)
    M1.show(True); show(BAG,True)
    h=walk(M1,t,(-1.15,-8.8),(-.62,-5.4),4.0,math.pi-.15,step=.72,lean=.10,head=(0,kf(t,(0,-.35),(2.6,-.35),(3.6,.18)),0),hold=lambda W,s:[W(-.85,-.05,.05),W(.85,-.1-s,.1)]); BAG.location=(h[0][0],h[0][1],h[0][2]-.05); BAG.rotation_euler=(0,0,.1)
def outface(p,t,warm,**k):
    show(VAL,True); snow(False); show(LAN,False); camera((.25,-6.2,4.2),(.05,0,4.0),56,.28,focus=(0,-.6,4.1)); p.show(True)
    d=dict(loc=(0,0,1.42),yaw=.12,feet=[(-.3,0,0),(.3,0,0)],hands=[(-.8,-.3,1.4),(.8,-.3,1.4)]); d.update(k); p.pose(**d)
    if warm: KEY.data.color=(1,.70,.38); KEY.data.energy=210; KEY.location=(-3,-7,6)
def seen(t):       # her tired face finds the light
    mood('xn'); outface(M1,t,True,head=(.05,kf(t,(.3,-.28),(1.3,.12)),kf(t,(1.6,0),(2.8,.07))),look=(0,kf(t,(.2,-.3),(.9,.18))),lid=blink(t,(.5,2.3),kf(t,(.4,.55),(1.2,.16))),low=kf(t,(1.5,0),(2.4,.45)),brow=(kf(t,(.4,-.1),(1.3,.25)),kf(t,(.4,.75),(1.8,.55))),breath=kf(t,(1.0,0),(1.9,.02),(3.1,-.01)))
LSILL=(XC-.83,3.2,TZ)
def icam(): camera((.1,-10.2,4.9),(-.12,.9,3.72),50,.5,focus=(-.8,.4,3.4))
def blanket(p,k,yaw,u=1): show(BL,True); drape(u); BL.location=p; BL.scale=(k,)*3; BL.rotation_euler=(0,0,yaw)
def tuck(t,X,P,k,ck,ln=.42):      # X stands and covers P
    u=kf(t,(.7,0),(2.3,1)); a=(CH[0]+1.15,CH[1]-1.0,CH[2]+.55); b=(CH[0],CH[1],CH[2]-.02); p=lerp(a,b,u); p=(p[0],p[1],p[2]+.35*math.sin(math.pi*u)); blanket(p,k,CY,u)
    c,s=math.cos(CY),math.sin(CY); W=lambda x,y,z:(p[0]+(c*x-s*y)*k,p[1]+(s*x+c*y)*k,p[2]+z*k)
    r=kf(t,(2.6,0),(3.5,1)); head=(CH[0]+.45*ck[0],CH[1]-.42*ck[0],CH[2]+ck[1])
    h2=lerp(W(1.0,-.95+.5*u,1.15),head,r); h1=lerp(W(-.85,-1.1+.4*u,1.15),(1.0,-.7,2.6),kf(t,(2.3,0),(3.2,1)))
    X.show(True); X.pose(loc=(1.25,-.05,1.42),yaw=-1.05,lean=kf(t,(.3,.1),(2.0,ln),(2.6,ln),(3.5,ln*.72)),feet=[(1.3,.25,.1),(1.15,-.4,.1)],hands=[h1,h2],hrot=[(0,0,-1.1),(.3,0,-1.3)],head=(.1,kf(t,(0,-.15),(2,-.25)),kf(t,(3,0),(4,-.1))),look=(-.05,-.28),lid=blink(t,(1.6,),kf(t,(2.6,.3),(3.6,.48))),low=.25,brow=(.4,.55))
def asleep(p,t,k,**kw):
    d=dict(loc=CH,yaw=CY,lean=-.1,lid=1.0,low=.1,brow=(-.05,.45),head=(-.1,-.38,.33),breath=.012*math.sin(t*2.0),feet=[(CH[0]+.25,CH[1]-1.35*k,.55 if k<.9 else .12),(CH[0]+.8,CH[1]-1.05*k,.55 if k<.9 else .12)]); d.update(kw); p.show(True); p.pose(**d)
def home1(t):      # mother covers the sleeping child
    mood('il'); inside(); icam(); lantern(LSILL,1,120); girl(.74,1.15)
    asleep(G,t,.74,hands=[(CH[0]-.1,CH[1]-.75,2.0),(CH[0]+.55,CH[1]-.5,2.0)]); tuck(t,M1,G,.80,(.75,2.55))
def yearsG(i,t):   # the same window, she grows
    k,hd,z,s,m=((.86,1.07,2.15,'rain','xs'),(.95,1.02,2.22,'aut','xn'),(1.0,1.0,2.3,'snow','xs'))[i]
    mood(m); outside(s,False); wcam(); lantern(SILL,1); girl(k,hd)
    y=((-.25,.2),(.25,-.1),(-.15,.25))[i]; inwin(G,.3,z,t,hands=[(-.05,4.6,3.3),(.8,4.6,3.3)],head=(kf(t,(.2,y[0]),(.9,y[1])),.02,(.06,-.05,.04)[i]),look=(kf(t,(.1,y[0]),(.6,y[1])),0),lid=blink(t,(.45,),.08),brow=(.25,.35))
def leave(t):      # morning: she leaves, mother stays at the door
    mood('xd'); outside('spring',True); show(STARS,False); lantern(SILL,0); xcam(); D.show(True); M2.show(True); show(SUIT,True)
    back=kf(t,(2.6,0),(3.2,1),(4.2,1),(4.9,0))
    h=walk(D,t,(-.0,-2.6),(-.75,-6.0),3.0,-.18+.6*back,step=.75,head=(1.0*back,kf(t,(0,-.1),(3,.05)),0),look=(.5*back,.1*back),lid=blink(t,(1.6,4.6),.16),brow=(.2,.75),hold=lambda W,s:[W(-.8,-.1,.05),W(.85,-.1-s,.1)]); SUIT.location=h[0]; SUIT.rotation_euler=(0,0,1.2)
    w=kf(t,(.6,0),(1.4,1)); wv=.22*math.sin(t*5)*w; M2.pose(loc=(1.75,2.3,1.47),yaw=-.25,feet=[(1.45,2.3,.1),(2.05,2.3,.1)],hands=[lerp((.9,1.9,1.5),(.75+wv,1.75,4.35),w),(2.35,1.75,2.5)],hrot=[(-1.2,0,0),None],head=(-.1,-.1,0),look=(-.1,-.1),lid=.2,brow=(.2,.9))
def light2(t):     # the same gesture, now it is the mother
    mood('xn'); outside('spring',False); wcam(); on=flick(t,.55); lantern(SILL,on)
    h=kf(t,(.75,(-.36,4.12,3.62)),(1.4,(.0,4.55,3.3)))
    inwin(M2,.32,2.2,t,hands=[h,(.8,4.6,3.3)],hrot=[(.2,0,.4),(0,0,.1)],head=(kf(t,(.7,.35),(1.3,.0),(2.0,-.32),(2.7,-.32),(3.2,.05)),kf(t,(.7,-.25),(1.3,.05),(2.8,.05),(3.3,-.12)),0),look=(kf(t,(.7,.3),(1.2,-.2),(2.5,-.3),(3.0,.05)),kf(t,(.7,-.3),(1.2,.0),(2.7,0),(3.2,-.2))),lid=blink(t,(2.75,),.16),brow=(.1,.8))
def yearsM(i,t):
    s,m=(('rain','xs'),('aut','xn'),('snow','xs'))[i]; p=(M2,M2,M3)[i]
    mood(m); outside(s,False); wcam(); lantern(SILL,1); lid=(.2,.34,.5)[i]
    inwin(p,.3,(2.2,2.16,2.1)[i],t,hands=[(-.05,4.6,3.3),(.8,4.6,3.3)],head=(kf(t,(.2,(-.2,.2,-.1)[i]),(1.0,(.1,-.1,.0)[i])),(0,-.04,kf(t,(.3,-.02),(1.4,-.2)))[i],(.05,-.07,.12)[i]),look=(0,(0,-.05,-.15)[i]),lid=blink(t,(.5,),lid),brow=(0,.8))
def out(t):        # old, asleep, the flame dies
    mood('il','idk',0 if t<2.45 else 1); inside(); icam(); snow()
    on=1 if t<1.5 else .55 if t<1.75 else .85 if t<2.0 else .4 if t<2.25 else .15 if t<2.45 else 0; lantern(LSILL,on,120)
    asleep(M3,t,1,lid=blink(t,(.0,),kf(t,(.2,.6),(1.2,1.0))),head=(kf(t,(.0,.25),(1.3,-.1)),kf(t,(.1,-.1),(1.4,-.40)),kf(t,(.2,0),(1.4,.33))),hands=[(CH[0]-.25,CH[1]-1.0,2.25),(CH[0]+.75,CH[1]-.75,2.25)],hrot=[(0,0,.9),(0,0,.1)],look=(0,-.2))
def dark(t):       # she comes home in the snow; no light
    mood('xs'); outside('snow',True); xcam(); lantern(SILL,0); D.show(True); show(SUIT,True)
    h=walk(D,t,(-1.15,-8.8),(-.68,-5.8),3.2,math.pi-.15,step=.75,lean=.06,head=(0,kf(t,(0,-.25),(2.2,-.2),(3.2,.15)),0),hold=lambda W,s:[W(-.85,-.05,.05),W(.85,-.1-s,.1)]); SUIT.location=h[0]; SUIT.rotation_euler=(0,0,1.7)
def fear(t):       # the heart of the film
    mood('xs'); outface(D,t,False,head=(kf(t,(2.6,.05),(3.4,-.08)),kf(t,(.2,-.2),(1.0,.14),(3.0,.14),(3.8,-.02)),kf(t,(2.8,0),(4,.05))),look=(kf(t,(1.6,0),(1.9,-.18),(2.4,.14),(2.9,0)),kf(t,(.1,-.25),(.7,.2),(3.2,.2),(3.8,.05))),lid=blink(t,(1.45,3.1,4.3),kf(t,(.5,.22),(1.3,.02),(3.3,.02),(4.2,.14))),brow=(kf(t,(.5,-.1),(1.6,.12)),kf(t,(.5,.3),(1.8,1.35))),breath=kf(t,(.8,0),(1.5,.035),(2.6,.03),(3.6,-.015),(4.3,.02))); snow()
def find(t):       # face of the sleeping mother, a shadow, then daughter's hand
    mood('idk'); inside(); snow(False); lantern(LSILL,0); camera((1.55,-4.6,4.55),(-.72,.35,3.85),50,.3,focus=(-.9,.1,4.0))
    asleep(M3,t,1,hands=[(CH[0]-.25,CH[1]-1.0,2.25),(CH[0]+.75,CH[1]-.75,2.25)],hrot=[(0,0,.9),(0,0,.1)],breath=.03*math.sin(t*2.4))
def home2(t):
    mood('idk'); inside(); icam(); snow(); lantern(LSILL,0)
    asleep(M3,t,1,hands=[(CH[0]-.1,CH[1]-.9,2.1),(CH[0]+.7,CH[1]-.6,2.1)]); tuck(t,D,M3,1.0,(.75,3.2),.30)
def again(t):      # the lamp is lit; mother wakes
    on=flick(t,.55); mood('idk','il',1 if on else 0); inside(); snow(); camera((.0,-8.6,4.75),(-.02,.9,3.95),46,.35,focus=(-.5,.2,4.0)); lantern(LSILL,on,120)
    blanket((CH[0],CH[1],CH[2]-.02),1.0,CY)
    g=kf(t,(.8,0),(1.7,1)); D.show(True)
    D.pose(loc=lerp((.95,1.75,1.42),(1.2,.55,1.25),g),yaw=kf(t,(.7,2.45),(1.7,-1.0)),lean=.12*g,feet=[lerp((.7,1.8,.1),(1.25,.9,.1),g),lerp((1.2,1.6,.1),(1.5,.3,.1),g)],hands=[lerp((LSILL[0]+.42,2.85,3.7),(-.1,-.35,2.85),kf(t,(.8,0),(1.7,.55),(2.6,.55),(3.4,1))),kf(t,(.75,(1.5,1.1,2.4)),(1.5,(.75,-.2,2.35)),(2.6,(.75,-.2,2.35)),(3.4,(-.02,-.5,2.75)))],hrot=[(0,0,-1.3),(0,0,-1.3)],head=(kf(t,(2,-.1),(3,-.05)),-.05,kf(t,(3,0),(4,-.1))),look=(-.1,-.1),lid=blink(t,(2.2,4.4),.12),low=kf(t,(2.8,0),(3.6,.4)),brow=(.35,kf(t,(2,.8),(3.6,.4))))
    w=kf(t,(1.5,0),(2.7,1)); M3.show(True)
    M3.pose(loc=CH,yaw=CY,lean=-.05,feet=[(CH[0]+.25,CH[1]-1.35,.12),(CH[0]+.8,CH[1]-1.05,.12)],head=(kf(t,(1.6,-.15),(2.7,.62)),kf(t,(1.5,-.38),(2.5,.02)),kf(t,(1.5,.33),(2.6,0),(4,.06))),look=(.3*w,.05*w),lid=blink(t,(2.9,),kf(t,(1.5,1),(2.1,.45),(2.7,.08),(4,.14))),low=kf(t,(3,.1),(3.8,.45)),brow=(kf(t,(1.6,0),(2.8,.7)),kf(t,(1.6,.45),(2.8,.8),(4,.45))),hands=[(CH[0]-.1,CH[1]-.9,2.1),lerp((CH[0]+.7,CH[1]-.6,2.1),(.0,-.6,2.72),kf(t,(2.7,0),(3.6,1)))],hrot=[None,(0,0,1.0)])
def end(t):        # one light, two faces
    mood('xs'); outside('snow',False); wcam(); lantern(SILL,1)
    n=kf(t,(.6,0),(2.0,1)); M3.show(True); D.show(True)
    M3.pose(loc=(-.1,5.7,2.12),yaw=.12,head=(kf(t,(0,.2),(1.6,.1)),kf(t,(0,0),(1.6,-.05)),-.30*n),look=(kf(t,(0,.3),(1.2,0)),0),lid=blink(t,(1.0,),kf(t,(1.2,.2),(2.6,.5),(4.0,1.0))),low=.4,brow=(.4,.3),hands=[(-.3,5.0,3.0),(.3,5.0,3.0)])
    D.pose(loc=(.93,5.8,2.3),yaw=-.15,head=(kf(t,(0,-.2),(1.5,-.12)),kf(t,(0,-.05),(1.8,0)),.2*n),look=(kf(t,(0,-.35),(1.2,-.1)),0),lid=blink(t,(1.9,3.6),.18),low=.42,brow=(.4,.3),hands=[(.45,5.0,3.0),(1.1,5.0,3.0)])
SHOTS=[('s01',light1,4.0),('s02',climb,4.8),('s03',seen,3.4),('s04',home1,5.0),
 ('s05a',lambda t:yearsG(0,t),1.5),('s05b',lambda t:yearsG(1,t),1.5),('s05c',lambda t:yearsG(2,t),1.6),('s06',leave,5.4),
 ('s07',light2,4.0),('s08a',lambda t:yearsM(0,t),1.5),('s08b',lambda t:yearsM(1,t),1.5),('s08c',lambda t:yearsM(2,t),2.0),
 ('s09',out,4.4),('s10',dark,4.8),('s11',fear,5.0),('s12',find,2.8),('s13',home2,4.4),('s14',again,5.4),('s15',end,5.6)]
TITLE='The Light She Left On'; SIZE=(810,1440); TITLE_Y=.80
RATE={k:8 for k in('s03','s05a','s05b','s05c','s08a','s08b','s08c','s11','s12')}
ZOOM=dict(s01=(1.0,1.05,.5,.45),s02=(1.0,1.08,.5,.5),s03=(1.0,1.08,.5,.45),s04=(1.0,1.07,.45,.5),s05a=(1.03,1.03,.5,.45),s05b=(1.03,1.03,.5,.45),s05c=(1.03,1.03,.5,.45),s06=(1.0,1.05,.5,.5),s07=(1.0,1.05,.5,.45),s08a=(1.03,1.03,.5,.45),s08b=(1.03,1.03,.5,.45),s08c=(1.03,1.03,.5,.45),s09=(1.0,1.07,.45,.5),s10=(1.0,1.08,.5,.5),s11=(1.02,1.12,.5,.45),s12=(1.0,1.06,.5,.45),s13=(1.0,1.07,.45,.5),s14=(1.0,1.08,.45,.48),s15=(1.12,1.0,.5,.45))
MARGIN={'s02':110,'s06':160}     # walkers throw soft shadows: redraw a wider area or the edge shows
GAIN={'s02':1.3,'s10':1.2}; RAIN_SCALE={'s09':.6,'s13':.6,'s14':.6,'s02':1.0,'s10':1.0,'s05a':1.4,'s08a':1.4}
def _bg(): [p.show(False) for p in ALL]; show([LAN,BL],False)
HIDE={k:_bg for k in('s09','s13','s14')}; HIDE_T={'s14':3.0}
WIN={'s09':[.46,.253,.885,.545],'s13':[.46,.253,.885,.545],'s14':[.425,.277,.82,.575]}
