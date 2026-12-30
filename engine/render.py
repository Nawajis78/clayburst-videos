"""python3 render.py est|still a:t ...|shots [names]|bg   (run inside the film's own folder; film.py must be there)
Locked cameras: only the parts of the picture that changed are rendered again. Finished shots are skipped, so a stopped render resumes."""
import sys,json,time,os
A_=sys.argv[:]; sys.argv=['x']; sys.path.insert(0,os.getcwd())
import fx, film as S
from stage import *
from bpy_extras.object_utils import world_to_camera_view as w2c
from PIL import Image,ImageDraw,ImageFilter
W_,H_=getattr(S,'SIZE',(810,1440)); SPP=getattr(S,'SPP',7); NAMES=[s[0] for s in S.SHOTS]
RATE=getattr(S,'RATE',{})
TUB=set(o.name for o in bpy.data.objects if o.type=='MESH' and o.data.name.startswith('t'))
OBJ=[o for o in bpy.data.objects if o.type=='MESH' and o.name!=sky.name]
def state():
    bpy.context.view_layer.update(); st={}
    for o in OBJ:
        if o.hide_render: continue
        M=np.array(o.matrix_world)
        if o.name in TUB:
            v=np.empty(len(o.data.vertices)*3,'f'); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); st[o.name]=v@M[:3,:3].T+M[:3,3]
        else: st[o.name]=(np.array(o.bound_box)@M[:3,:3].T)+M[:3,3]
    return st
def proj(P):
    x=[];y=[]
    for p in P:
        q=w2c(sc,CAM,Vector(p))
        if q.z>.05: x.append(q.x);y.append(1-q.y)
    return (min(x),min(y),max(x),max(y)) if x else None
def regions(a,b,mg=24):
    bx=[]; mx,my=mg/W_*W_/810,mg/H_*H_/1440
    mx,my=mg/810,mg/1440
    for n in set(a)|set(b):
        p,q=a.get(n),b.get(n)
        if p is not None and q is not None and np.abs(p-q).max()<2e-3: continue
        for P in(p,q):
            if P is not None:
                r=proj(P if len(P)<10 else P[::5])
                if r:
                    r=[max(0,r[0]-mx),max(0,r[1]-my),min(1,r[2]+mx),min(1,r[3]+my*1.3)]
                    if r[2]-r[0]>.004 and r[3]-r[1]>.004: bx.append(r)
    ch=True; ar=lambda r:(r[2]-r[0])*(r[3]-r[1])
    while ch:
        ch=False
        for i in range(len(bx)):
            for j in range(i+1,len(bx)):
                A,B=bx[i],bx[j]; U=[min(A[0],B[0]),min(A[1],B[1]),max(A[2],B[2]),max(A[3],B[3])]
                if (A[0]<B[2] and B[0]<A[2] and A[1]<B[3] and B[1]<A[3]) or ar(U)<1.1*(ar(A)+ar(B)): bx[i]=U; bx.pop(j); ch=True; break
            if ch: break
    return bx
TMP=f'/tmp/r{os.getpid()}.png'
def rend(out,spp,b=None):
    r=sc.render; sc.cycles.samples=spp; r.filepath=out; r.use_border=r.use_crop_to_border=bool(b)
    if b: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=b[0],b[2],1-b[3],1-b[1]
    bpy.ops.render.render(write_still=True); return Image.open(out).convert('RGB')
def init(w,h):
    setup(w,h,8); c=sc.cycles; c.use_adaptive_sampling=False; c.max_bounces=2; c.diffuse_bounces=2; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'
    sc.render.image_settings.file_format='PNG'; sc.render.image_settings.compression=5
def pose(i,t):
    fx.META.clear(); fx.META.update(steam=[],rain=False,snow=False)
    SUN.rotation_euler=(Vector((0,0,2))-Vector((5,14,11.5))).to_track_quat('-Z','Y').to_euler(); S.reset(t); S.SHOTS[i][1](t)
def light_key(): return tuple(round(x,3) for x in SUN.rotation_euler)+tuple(round(l.data.energy,1) for l in(SUN,KEY,FILL,WINL,LAMP,RIM,OUT)+tuple(getattr(S,'LIGHTS',())))
def shot(i):
    name,f,d=S.SHOTS[i]; D=f'fr/{name}'
    if os.path.exists(f'{D}/meta.json'): print('SKIP',name,flush=True); return
    fps=RATE.get(name,12); fx.LOCK.clear(); os.makedirs(D,exist_ok=True); meta=[]; prev=cur=lk=None; t0=time.time(); ar=0
    for n in range(round(d*fps)):
        pose(i,n/fps); st=state(); L=light_key()
        if cur is None or L!=lk: cur=rend(TMP,SPP*3 if cur is None else SPP*2); ar+=1
        else:
            for b in regions(prev,st,getattr(S,'MARGIN',{}).get(name,24)):
                b=[round(b[0]*W_)/W_,round(b[1]*H_)/H_,round(b[2]*W_)/W_,round(b[3]*H_)/H_]
                p=rend(TMP,SPP,b); m=Image.new('L',p.size,0); x0,y0=round(b[0]*W_),round(b[1]*H_); e=9
                ImageDraw.Draw(m).rectangle((e if x0>0 else -30,e if y0>0 else -30,p.width-1-e if b[2]<1 else p.width+30,p.height-1-e if b[3]<1 else p.height+30),fill=255)
                cur=cur.copy(); cur.paste(p,(x0,y0),m.filter(ImageFilter.GaussianBlur(4))); ar+=(b[2]-b[0])*(b[3]-b[1])
        prev=st; lk=L; cur.save(f'{D}/{n:03d}.jpg',quality=96,subsampling=0); meta.append(json.loads(json.dumps(fx.META)))
    if any(m['rain'] or m.get('snow') for m in meta) and name in getattr(S,'HIDE',{}):
        pose(i,getattr(S,'HIDE_T',{}).get(name,0.)); S.HIDE[name](); rend(f'{D}/bg.png',SPP*2)
    json.dump(meta,open(f'{D}/meta.json','w')); print('SHOT',name,'area',round(ar,1),'sec',round(time.time()-t0),flush=True)
def plan():
    json.dump(dict(shots=[[s[0],s[2]] for s in S.SHOTS],rate=RATE,zoom=getattr(S,'ZOOM',{}),win=getattr(S,'WIN',{}),flash=getattr(S,'FLASH',{}),gain=getattr(S,'GAIN',{}),title=S.TITLE,title_y=getattr(S,'TITLE_Y',.80),rain_scale=getattr(S,'RAIN_SCALE',{})),open('plan.json','w'))
plan(); m=A_[1]
if m=='est':
    init(W_,H_); tot=0
    for i,(name,f,d) in enumerate(S.SHOTS):
        fx.LOCK.clear(); prev=lk=None; ar=1; fps=RATE.get(name,12)
        for n in range(round(d*fps)):
            pose(i,n/fps); st=state(); L=light_key()
            if prev is not None: ar+=1 if L!=lk else sum((b[2]-b[0])*(b[3]-b[1]) for b in regions(prev,st,getattr(S,'MARGIN',{}).get(name,24)))
            prev=st; lk=L
        print('EST',name,round(ar,1),flush=True); tot+=ar
    print('EST total',round(tot,1),'= about',round(tot*.55),'minutes; keep it under 160'); print('film length',round(sum(s[2] for s in S.SHOTS)+2,1),'s')
elif m=='still':       # half size, quick look:  still shot:time ...
    init(W_//2,H_//2)
    for a in A_[2:]:
        n,t=a.split(':'); fx.LOCK.clear(); pose(NAMES.index(n),0.); fx.LOCK['c']=1; pose(NAMES.index(n),float(t)); os.makedirs('still',exist_ok=True); rend(f'{os.getcwd()}/still/{n}_{float(t):05.2f}.png',9)
elif m=='shots':
    init(W_,H_)
    for n in (A_[2:] or NAMES): shot(NAMES.index(n))
    print('ALLSHOTS',flush=True)
elif m=='thumb':       # full size still for the thumbnail:  thumb shot:time
    init(1080,1920); n,t=A_[2].split(':'); fx.LOCK.clear(); pose(NAMES.index(n),float(t)); rend(f'{os.getcwd()}/thumb_base.png',40)
