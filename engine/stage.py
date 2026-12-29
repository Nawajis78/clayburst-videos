from kit import *
CREAM='f1e4c8'; ROSE='c65f63'; ON_MOOD=[]   # append functions(m) that switch lamps or lit windows
SKY=bpy.data.materials.new('sky'); SKY.use_nodes=True
sn=SKY.node_tree; sn.nodes.clear(); e=sn.nodes.new('ShaderNodeEmission'); ou=sn.nodes.new('ShaderNodeOutputMaterial'); sn.links.new(e.outputs[0],ou.inputs[0]); SKYE=e
bpy.ops.mesh.primitive_plane_add(size=1); sky=bpy.context.object; sky.scale=(60,34,1); sky.rotation_euler=(math.pi/2,0,0); sky.location=(0,24,8); sky.data.materials.append(SKY); sky.visible_shadow=False; sky.visible_diffuse=False
def cup(c):
    e=empty()
    lathe([(0,.04),(.25,.04),(.27,.0),(.29,.05),(.34,.3),(.385,.62),(.37,.655),(.345,.63),(.30,.3),(.25,.12),(0,.1)],mat(c,.32,.35,spec=.5),parent=e)
    blob(path([(.33,0,.5,.05),(.56,0,.47,.05),(.58,0,.28,.05),(.31,0,.18,.05)],10),mat(c,.32,.35,spec=.5),vox=.025,smooth=3,lump=.006,parent=e)
    e['tea']=0; t=lathe([(0,0),(.1,.002),(.2,0),(.33,.003)],mat('9a4f1c',.12,0,spec=.6),lump=.002,parent=e)
    return e,t
def tea(t,l):
    show(t,l>.02); z=.14+.42*l; t.location=(0,0,z); s=(.27+.075*l)/.33; t.scale=(s,s,1)
def chair(x,y,rz,c='5e3822'):
    m=mat(c,.55,.6)
    e=empty((x,y,0),rot=(0,0,rz))
    box(1.5,1.4,.18,m,(0,0,1.45),parent=e)
    for a in(-.6,.6):
        box(.17,.17,1.45,m,(a,-.55,.72),parent=e); box(.17,.17,4.0,m,(a,.62,2.0),parent=e)
    for z in(2.4,3.0,3.6): box(1.25,.12,.3,m,(0,.62,z),parent=e)
    return e
# --- lights
def light(kind,loc,to,size=1,col=(1,1,1),e=100):
    l=bpy.data.lights.new('l',kind); l.color=col; l.energy=e
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    o=link(l,'L'); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
SUN=light('SUN',(5,14,11.5),(0,0,2),.02); KEY=light('AREA',(-6,-6,8),(0,.5,3),3.2); FILL=light('AREA',(7,-7,5),(0,1,3),7); WINL=light('AREA',(.15,4.3,4.8),(.15,0,2.4),2.6); LAMP=light('POINT',(.15,.6,6.75),(0,0,0),.25); RIM=light('AREA',(-6,2.5,7.5),(-2,.5,3.5),1.5); OUT=light('AREA',(-1.2,2.95,7.2),(.15,5.3,4.5),1.2)
OUT.location=(-2,3.95,8.2); OUT.rotation_euler=(Vector((.15,5.3,4.6))-OUT.location).to_track_quat('-Z','Y').to_euler()
sc=bpy.context.scene; wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; BG=[n for n in wd.node_tree.nodes if n.type=='BACKGROUND'][0]
#            sky            , sun(e,col), key(e,col), fill(e,col), win(e,col), lamp, rim, amb, outside
MOOD=dict(
 dawn =dict(sky=(1.0,.66,.36),ss=.85,sun=5.0,sc=(1,.72,.42),key=230,kc=(1,.86,.7),fill=130,fc=(.62,.75,1),win=120,wc=(1,.8,.55),lamp=0,rim=120,amb=.22,out=0),
 noon =dict(sky=(.6,.82,1.0),ss=.95,sun=3.6,sc=(1,.95,.85),key=330,kc=(1,.95,.88),fill=190,fc=(.75,.85,1),win=150,wc=(.9,.95,1),lamp=0,rim=100,amb=.3,out=0),
 dusk =dict(sky=(.95,.42,.28),ss=1.0,sun=2.2,sc=(1,.42,.2),key=70,kc=(1,.65,.5),fill=90,fc=(.45,.5,.95),win=90,wc=(1,.5,.35),lamp=0,rim=60,amb=.14,out=0),
 grey =dict(sky=(.55,.62,.7),ss=1.0,sun=0,sc=(1,1,1),key=140,kc=(.8,.88,1),fill=130,fc=(.65,.78,1),win=170,wc=(.7,.82,1),lamp=0,rim=60,amb=.22,out=0),
 storm=dict(sky=(.035,.066,.13),ss=.8,sun=0,sc=(1,1,1),key=95,kc=(.72,.8,1),fill=95,fc=(.4,.55,.95),win=70,wc=(.45,.62,1),lamp=330,rim=90,amb=.13,out=150),
 warm =dict(sky=(.04,.066,.135),ss=.8,sun=0,sc=(1,1,1),key=150,kc=(1,.74,.46),fill=70,fc=(.6,.62,.95),win=40,wc=(.5,.65,1),lamp=520,rim=130,amb=.12,out=120))
def mood(a,b=None,u=0,flash=0):
    m=dict(MOOD[a]); 
    if b:
        for k,v in MOOD[b].items(): m[k]=tuple(p+(q-p)*u for p,q in zip(m[k],v)) if isinstance(v,tuple) else m[k]+(v-m[k])*u
    SKYE.inputs[0].default_value=(*[min(3,c+flash*.9) for c in m['sky']],1); SKYE.inputs[1].default_value=m['ss']
    SUN.data.energy=m['sun']; SUN.data.color=m['sc']; KEY.data.energy=m['key']; KEY.data.color=m['kc']; FILL.data.energy=m['fill']; FILL.data.color=m['fc']
    WINL.data.energy=m['win']+900*flash; WINL.data.color=m['wc']; LAMP.data.energy=m['lamp']; LAMP.data.color=(1,.66,.34); RIM.data.energy=m['rim']; RIM.data.color=(1,.8,.6); OUT.data.energy=m['out']*(1+3*flash); OUT.data.color=(.75,.85,1)
    BG.inputs[0].default_value=(.55,.65,.85,1); BG.inputs[1].default_value=m['amb']; [f(m) for f in ON_MOOD]
# --- camera
cam=bpy.data.cameras.new('c'); CAM=link(cam,'C'); sc.camera=CAM; cam.dof.use_dof=True; cam.sensor_width=36
def camera(loc,to,lens,fstop=.35,focus=None):
    CAM.location=loc; CAM.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cam.lens=lens
    cam.dof.focus_distance=(Vector(focus or to)-Vector(loc)).length; cam.dof.aperture_fstop=fstop
def setup(w,h,spp):
    r=sc.render; r.engine='CYCLES'; r.resolution_x=w; r.resolution_y=h; r.use_persistent_data=True; r.film_transparent=False
    c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.06; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=1; c.transparent_max_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3
    sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=.75
    try: sc.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    r.image_settings.file_format='JPEG'; r.image_settings.quality=95
