import sys,json,time,hashlib
A_=sys.argv[:]; sys.argv=['x','none']
import shots as S, world as Wd, kit
from shots import *
from bpy_extras.object_utils import world_to_camera_view as w2c
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
W_,H_=1440,810
RATE={'s04':8,'s08':12,'s09':8,'s06a':8,'s06b':8,'s06c':8}
META={}
def steam(i,pos,t,a):
    if a>.03:
        bpy.context.view_layer.update()
        p=w2c(sc,CAM,Vector(pos)); q=w2c(sc,CAM,Vector((pos[0],pos[1],pos[2]+1))); META['steam'].append([i,p.x,1-p.y,(q.y-p.y),float(a)])
def rain(t,on): META['rain']=on
lock={}
_cam=Wd.camera
def camera(*a,**k):
    if 'c' not in lock: lock['c']=1; _cam(*a,**k)
S.steam=steam; S.rain=rain; S.camera=camera
show(RI,False); [show(tb.o,False) for g in Wd.STEAM for tb in g]
TUB=[o for o in bpy.data.objects if o.type=='MESH' and o.data.name.startswith('t')]
IGN=set(o.name for o in RI)|set(tb.o.name for g in Wd.STEAM for tb in g)
OBJ=[o for o in bpy.data.objects if o.type=='MESH' and o.name not in IGN and o.name!=sky.name]
def state():
    bpy.context.view_layer.update(); st={}
    for o in OBJ:
        if o.hide_render: continue
        M=np.array(o.matrix_world)
        if o in TUB:
            v=np.empty(len(o.data.vertices)*3,'f'); o.data.vertices.foreach_get('co',v); st[o.name]=v.reshape(-1,3).copy()
        else: st[o.name]=(np.array(o.bound_box)@M[:3,:3].T)+M[:3,3]
    return st
def proj(P):
    x=[];y=[]
    for p in P:
        q=w2c(sc,CAM,Vector(p))
        if q.z>.05: x.append(q.x);y.append(1-q.y)
    return (min(x),min(y),max(x),max(y)) if x else None
def regions(a,b,mg=.028):
    bx=[]
    for n in set(a)|set(b):
        p,q=a.get(n),b.get(n)
        if p is not None and q is not None and np.abs(p-q).max()<2e-3: continue
        for P in(p,q):
            if P is not None:
                r=proj(P if len(P)<10 else P[::5])
                if r:
                    r=[max(0,r[0]-mg),max(0,r[1]-mg*1.7),min(1,r[2]+mg),min(1,r[3]+mg*2)]
                    if r[2]-r[0]>.004 and r[3]-r[1]>.004: bx.append(r)
    ch=True
    while ch:
        ch=False
        for i in range(len(bx)):
            for j in range(i+1,len(bx)):
                A,B=bx[i],bx[j]
                U=[min(A[0],B[0]),min(A[1],B[1]),max(A[2],B[2]),max(A[3],B[3])]; ar=lambda r:(r[2]-r[0])*(r[3]-r[1])
                if (A[0]<B[2] and B[0]<A[2] and A[1]<B[3] and B[1]<A[3]) or ar(U)<1.1*(ar(A)+ar(B)): bx[i]=U; bx.pop(j); ch=True; break
            if ch: break
    return bx
def rend(out,spp,b=None):
    r=sc.render; sc.cycles.samples=spp; r.filepath=out
    r.use_border=r.use_crop_to_border=bool(b)
    if b: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=b[0],b[2],1-b[3],1-b[1]
    bpy.ops.render.render(write_still=True); return Image.open(out).convert('RGB')
def init(w,h):
    setup(w,h,8); c=sc.cycles; c.use_adaptive_sampling=False; c.max_bounces=2; c.diffuse_bounces=2; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'
    sc.render.image_settings.file_format='PNG'; sc.render.image_settings.compression=5
def pose(i,t):
    META.clear(); META.update(steam=[],rain=False); S.SHOTS[i][1]
    SUN.rotation_euler=(Vector((0,0,2))-Vector((5,14,11.5))).to_track_quat('-Z','Y').to_euler(); reset(t); S.SHOTS[i][1](t)
def shot(i,spp):
    name,f,d=S.SHOTS[i]; FPS=RATE.get(name,12); lock.clear(); D=f'fr/{name}'; os.makedirs(D,exist_ok=True); meta=[]; prev=None; cur=None; t0=time.time(); nr=0; ar=0; lk=None
    for n in range(round(d*FPS)):
        t=n/FPS; pose(i,t); st=state(); L=tuple(round(x,3) for x in SUN.rotation_euler)+(round(KEY.data.energy,1),)
        if cur is None or L!=lk: cur=rend('/tmp/r.png',max(28,spp*3) if cur is None else 14); nr+=1; ar+=1
        else:
            for b in regions(prev,st):
                w,h=sc.render.resolution_x,sc.render.resolution_y
                b=[round(b[0]*w)/w,round(b[1]*h)/h,round(b[2]*w)/w,round(b[3]*h)/h]
                p=rend('/tmp/r.png',spp,b); m=Image.new('L',p.size,0); x0,y0=round(b[0]*w),round(b[1]*h); e=9
                ImageDraw.Draw(m).rectangle((e if x0>0 else -30,e if y0>0 else -30,p.width-1-e if b[2]<1 else p.width+30,p.height-1-e if b[3]<1 else p.height+30),fill=255)
                cur=cur.copy(); cur.paste(p,(x0,y0),m.filter(ImageFilter.GaussianBlur(4))); nr+=1; ar+=(b[2]-b[0])*(b[3]-b[1])
        prev=st; lk=L; cur.save(f'{D}/{n:03d}.jpg',quality=96,subsampling=0); meta.append(json.loads(json.dumps(META)))
    json.dump(meta,open(f'{D}/meta.json','w')); print('SHOT',name,'renders',nr,'area',round(ar,1),'sec',round(time.time()-t0),flush=True)
if A_[1]=='est':
    init(W_,H_); tot=0
    for i,(name,f,d) in enumerate(S.SHOTS):
        lock.clear(); prev=None; ar=0;nr=0
        for n in range(round(d*12)):
            pose(i,n/12); st=state()
            if prev is not None:
                g=regions(prev,st); nr+=len(g); ar+=sum((b[2]-b[0])*(b[3]-b[1]) for b in g)
            prev=st
        print('EST',name,nr,round(ar,1),flush=True); tot+=ar
    print('EST total',tot)
elif A_[1]=='bg':
    init(W_,H_)
    for i,n in((9,'s08'),(12,'s11')):
        lock.clear(); pose(i,0.); WOM.show(False); MAN.show(False); show(C2,False); rend(f'/home/claude/film/bg_{n}.png',12)
elif A_[1]=='still':
    init(800,450)
    for a in A_[2:]:
        i,t=a.split(':'); lock.clear(); pose(int(i),float(t)); rend(f'/home/claude/film/st_{int(i):02d}_{t}.png',10)
else:
    init(W_,H_)
    for a in A_[2:]: shot(int(a),int(A_[1]))
