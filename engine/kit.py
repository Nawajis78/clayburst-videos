import bpy, math, random, bmesh, numpy as np, os
from mathutils import Vector, Matrix, Euler, noise
R=random.Random(3)
def hx(h):
    f=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
bpy.ops.wm.read_factory_settings(use_empty=True)
COL=bpy.context.collection
# ---- one tileable clay height map: lumps, thumbprints, tool scratches
def heightmap(p='/tmp/clay_h.png',n=1536):
    from scipy.ndimage import gaussian_filter as g
    from PIL import Image
    r=np.random.default_rng(5); H=np.zeros((n,n))
    for s,a in((60,1.),(24,.55),(9,.22),(2.2,.10),(.8,.035)):
        q=g(r.standard_normal((n,n)),s,mode='wrap'); H+=a*q/q.std()
    yy,xx=np.mgrid[0:n,0:n]
    for _ in range(26):
        cx,cy=r.integers(0,n,2); rad=r.uniform(75,125); ang=r.uniform(0,3.14)
        dx=(xx-cx+n/2)%n-n/2; dy=(yy-cy+n/2)%n-n/2
        u=dx*math.cos(ang)+dy*math.sin(ang); v=(-dx*math.sin(ang)+dy*math.cos(ang))*1.4
        d=np.hypot(u,v); m=np.clip((rad-d)/30,0,1)
        H+=m*(.26*np.sin(np.hypot(u+rad*.3,v*.9)*.44+1.2*np.sin(u*.03))-.55)
    H=(H-H.min())/(H.max()-H.min()); Image.fromarray((H*255).astype('uint8')).save(p); return p
IMG=bpy.data.images.load(heightmap()); IMG.colorspace_settings.name='Non-Color'
_M={}
def mat(c,rough=.55,bump=.5,scale=.42,emit=0,alpha=1,metal=0,spec=.35):
    k=(c,rough,bump,scale,emit,alpha,metal)
    if k in _M: return _M[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links
    b=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    b.inputs['Base Color'].default_value=hx(c)
    if emit: b.inputs['Emission Color'].default_value=hx(c); b.inputs['Emission Strength'].default_value=emit
    if alpha<1: b.inputs['Alpha'].default_value=alpha
    if bump:
        tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3
        oi=N.new('ShaderNodeObjectInfo'); L.new(oi.outputs['Random'],mp.inputs['Location'])
        L.new(tc.outputs['Object'],mp.inputs['Vector'])
        im=N.new('ShaderNodeTexImage'); im.image=IMG; im.projection='BOX'; im.projection_blend=.35; L.new(mp.outputs[0],im.inputs[0])
        bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.14*(.42/scale)**.7
        L.new(im.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
        hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value=hx(c)
        mr=N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.25; mr.inputs['From Max'].default_value=.75; mr.inputs['To Min'].default_value=.72; mr.inputs['To Max'].default_value=1.16
        L.new(im.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],hs.inputs['Value']); L.new(hs.outputs[0],b.inputs['Base Color'])
    _M[k]=m; return m
def link(me,name='o',parent=None):
    o=bpy.data.objects.new(name,me); COL.objects.link(o)
    if parent: o.parent=parent
    return o
def empty(loc=(0,0,0),parent=None,rot=(0,0,0)):
    o=link(None,'e',parent); o.location=loc; o.rotation_euler=rot; return o
def finish(o,m,vox,smooth,lump,freq):
    if vox:
        dg=bpy.context.evaluated_depsgraph_get()
        md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=vox
        s=o.modifiers.new('s','SMOOTH'); s.iterations=smooth; s.factor=.5
        bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
    me=o.data
    if lump:
        off=Vector((R.random()*50,R.random()*50,R.random()*50)); ns=[v.normal.copy() for v in me.vertices]
        for v,n in zip(me.vertices,ns): v.co+=n*lump*(noise.noise(v.co*freq+off)+.4*noise.noise(v.co*freq*2.4+off))
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.materials.clear(); me.materials.append(m); return o
_SPH=[]
def _sphere():
    if not _SPH:
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=14,radius=1); bm.verts.index_update(); _SPH.extend([np.array([v.co[:] for v in bm.verts]),[tuple(v.index for v in f.verts) for f in bm.faces]]); bm.free()
    return _SPH
def blob(l,m,vox=.045,smooth=5,lump=.03,freq=2,parent=None,loc=(0,0,0),rot=(0,0,0)):
    SV,SF=_sphere(); V=[]; F=[]; n=len(SV)
    for i,s in enumerate(l):
        x,y,z,rx=s[:4]; ry=s[4] if len(s)>4 else rx; rz=s[5] if len(s)>5 else rx
        V.append(SV*(rx,ry,rz)+(x,y,z)); F.extend(tuple(a+i*n for a in f) for f in SF)
    me=bpy.data.meshes.new('b'); me.from_pydata(np.concatenate(V).tolist(),[],F); me.update(); o=link(me,'b',parent); finish(o,m,vox,smooth,lump,freq); o.location=loc; o.rotation_euler=rot; return o
def path(pts,n=10):
    out=[]
    for a,b in zip(pts,pts[1:]):
        for i in range(n+1): out.append(tuple(a[j]+(b[j]-a[j])*i/n for j in range(4)))
    return out
def box(sx,sy,sz,m,loc=(0,0,0),rot=(0,0,0),vox=.06,smooth=4,lump=.03,freq=1.2,parent=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Diagonal((sx,sy,sz,1)))
    me=bpy.data.meshes.new('x'); bm.to_mesh(me); bm.free(); o=link(me,'x',parent); finish(o,m,vox,smooth,lump,freq); o.location=loc; o.rotation_euler=rot; return o
def lathe(prof,m,seg=40,lump=.012,freq=3,parent=None,loc=(0,0,0)):
    V=[];F=[];n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in prof: V.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(seg):
        for j in range(n-1):
            k=(i+1)%seg; F.append((i*n+j,k*n+j,k*n+j+1,i*n+j+1))
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); me.update(); o=link(me,'l',parent); finish(o,m,0,0,lump,freq); o.location=loc; return o
class Tube:
    """re-posable clay sausage"""
    def __init__(s,m,ns=18,nr=14,lump=.02):
        s.ns,s.nr=ns,nr; F=[]
        for i in range(ns-1):
            for j in range(nr): k=(j+1)%nr; F.append((i*nr+j,i*nr+k,(i+1)*nr+k,(i+1)*nr+j))
        F.append(tuple(range(nr-1,-1,-1))); F.append(tuple((ns-1)*nr+j for j in range(nr)))
        me=bpy.data.meshes.new('t'); me.from_pydata([(0,0,0)]*(ns*nr),[],F); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m)
        s.o=link(me,'t'); s.j=np.random.default_rng(R.randrange(999)).uniform(-lump,lump,(ns,nr,1))
        s.j=(s.j+np.roll(s.j,1,1)+np.roll(s.j,1,0))/2
    def set(s,P,rad):
        """P: control points (bezier any degree) ; rad list"""
        t=np.linspace(0,1,s.ns)[:,None]; Q=[np.array(p,float)[None]*np.ones((s.ns,1)) for p in P]
        while len(Q)>1: Q=[a*(1-t)+b*t for a,b in zip(Q,Q[1:])]
        C=Q[0]; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
        up=np.array([.13,.31,.94]); A=np.cross(T,up); A/=np.linalg.norm(A,axis=1)[:,None]+1e-9; B=np.cross(T,A)
        r=np.interp(t[:,0],np.linspace(0,1,len(rad)),rad)[:,None,None]
        a=np.linspace(0,2*math.pi,s.nr,endpoint=False)[None,:,None]
        V=C[:,None]+(r+s.j*np.minimum(1,r*5))*(np.cos(a)*A[:,None]+np.sin(a)*B[:,None])
        s.o.data.vertices.foreach_set('co',V.astype('f').ravel()); s.o.data.update()
def show(o,v):
    if isinstance(o,(list,tuple)):
        for q in o: show(q,v)
        return
    o.hide_render=not v
    for c in o.children: show(c,v)
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def kf(t,*k):
    if t<=k[0][0]: return k[0][1]
    for (a,x),(b,y) in zip(k,k[1:]):
        if t<=b:
            u=ease((t-a)/(b-a))
            return tuple(p+(q-p)*u for p,q in zip(x,y)) if isinstance(x,tuple) else x+(y-x)*u
    return k[-1][1]
