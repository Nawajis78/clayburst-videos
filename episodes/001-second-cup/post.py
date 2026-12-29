import cv2,numpy as np,json,math,sys,subprocess,os,random
from PIL import Image,ImageDraw,ImageFont
OW,OH=1920,1080
SHOTS=[('s01',6.8),('s02',6.4),('s03',3.8),('s04',4.8),('s05',5.5),('s06a',1.5),('s06b',1.4),('s06c',1.6),('s07',6.6),('s08',4.5),('s09',5.4),('s10',3.3),('s11',4.6),('s12',8.4),('s13',5.2)]
RATE={'s04':8,'s09':8,'s06a':8,'s06b':8,'s06c':8}
# zoom start,end, focus x,y (camera pushes)
Z=dict(s01=(1.0,1.06,.5,.55),s02=(1.0,1.07,.42,.5),s03=(1.0,1.12,.5,.45),s04=(1.0,1.08,.5,.5),s05=(1.0,1.05,.6,.6),s06a=(1.05,1.05,.6,.6),s06b=(1.05,1.05,.6,.6),s06c=(1.05,1.05,.6,.6),
 s07=(1.0,1.09,.5,.45),s08=(1.0,1.07,.5,.45),s09=(1.02,1.12,.48,.42),s10=(1.05,1.05,.6,.6),s11=(1.0,1.06,.5,.42),s12=(1.10,1.0,.5,.52),s13=(1.08,1.0,.5,.55))
FL={'s07':.6+.0,'s08':3.1}
yy,xx=np.mgrid[0:OH,0:OW].astype('f'); VIG=(1-.30*np.clip(((xx/OW-.5)**2*1.15+(yy/OH-.5)**2*1.4)*2.2,0,1)**1.3)[...,None]
gr=np.random.default_rng(3); GRAIN=[cv2.GaussianBlur(gr.standard_normal((OH+64,OW+64)).astype('f'),(0,0),.8)*3.0 for _ in range(5)]
def steam_layer(items,t,soft):
    m=np.zeros((OH//2,OW//2),'f')
    for i,x,y,s,a in items:
        X,Y,S=x*OW/2,y*OH/2,s*OH/2
        for k in range(3):
            ph=t*1.05+k*2.1+i*1.3; lay=np.zeros_like(m); n=60; hgt=(1.25+.2*math.sin(ph))*(.5+.5*a)
            P=[]
            for j in range(n):
                u=j/(n-1); px=X+S*((k-1)*.13+(.03+.20*u)*math.sin(u*4.2-ph*1.5+k)+.05*u*math.sin(ph*.6)); py=Y-S*(hgt*u-.02)
                P.append((px,py,S*(.018+.055*math.sin(math.pi*min(1,u*1.15))),(math.sin(math.pi*u)**.8)*(1-.45*u)))
            for (x0,y0,r,al),(x1,y1,_,_) in zip(P,P[1:]):
                cv2.line(lay,(int(x0*8),int(y0*8)),(int(x1*8),int(y1*8)),float(al),max(1,int(r*1.6)),cv2.LINE_AA,3)
            m=np.maximum(m,cv2.GaussianBlur(lay,(0,0),max(1.2,S*soft))*a)
    return cv2.resize(m,(OW,OH))[...,None]
def rain_layer(tick,scale):
    r=random.Random(tick*7+1); m=np.zeros((OH,OW),'f')
    for d,(cnt,L,w,al) in enumerate(((620,26,1,.42),(330,46,2,.5),(110,84,3,.42))):
        for _ in range(int(cnt/scale)):
            x=r.uniform(-60,OW+60); y=r.uniform(-80,OH); l=L*scale*r.uniform(.7,1.3); cv2.line(m,(int(x),int(y)),(int(x-l*.10),int(y+l)),al*r.uniform(.5,1),max(1,int(w*scale*.8)),cv2.LINE_AA)
    return cv2.GaussianBlur(m,(0,0),.9*scale)[...,None]
def flash(t,a):
    f=0
    for d,g in((0,1),(.09,.25),(.17,.75),(.25,.35),(.33,.15)):
        if 0<=t-a-d<.0834: f=max(f,g)
    return f
_mk={}
def rmask(name,im):
    """where rain may show: window opening minus the woman"""
    if name in _mk: base=_mk[name]
    else:
        base=np.zeros((OH,OW),'f'); x0,y0,x1,y1=WIN[name]; base[int(y0*OH):int(y1*OH),int(x0*OW):int(x1*OW)]=1; base=cv2.GaussianBlur(base,(0,0),4 if name in('s07','s12') else 14); _mk[name]=base
    m=base
    p=f'bg_{name}.png'
    if os.path.exists(p):
        if name+'b' not in _mk: _mk[name+'b']=cv2.GaussianBlur(cv2.resize(cv2.imread(p),(OW,OH)).astype('f'),(0,0),2)
        d=np.abs(cv2.GaussianBlur(im,(0,0),2)-_mk[name+'b']).max(2); w=cv2.morphologyEx((d>16).astype('uint8'),cv2.MORPH_CLOSE,np.ones((25,25),'uint8')).astype('f'); m=m*(1-cv2.GaussianBlur(w,(0,0),3))
    return m[...,None]
WIN=json.load(open('win.json')) if os.path.exists('win.json') else {}
F=lambda s:ImageFont.truetype('/home/claude/film/title.ttf',s)
def title(txt,size,sp,y):
    im=Image.new('L',(OW,OH),0); d=ImageDraw.Draw(im); f=F(size); w=sum(d.textlength(c,font=f)+sp for c in txt)-sp; x=(OW-w)/2
    for c in txt: d.text((x,y),c,font=f,fill=255); x+=d.textlength(c,font=f)+sp
    return (np.asarray(im).astype('f')/255)[...,None]
def smooth(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def render_shot(name,d,ticks=None,still=False):
    fps=RATE.get(name,12); meta=json.load(open(f'fr/{name}/meta.json')); n24=round(d*24); z0,z1,fx,fy=Z[name]
    pr=None
    if not still:
        tmp=f'v/{name}.tmp.mp4'; os.makedirs('v',exist_ok=True)
        pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-video_track_timescale','24000',tmp],stdin=subprocess.PIPE)
    last=None; T1=title('The Second Cup',96,6,858) if name=='s01' else None; T2=title('ClayBurst',64,6,488) if name=='s13' else None
    for k in range(n24):
        if ticks is not None and k not in ticks: continue
        t=k/24; tk=k//2; i=min(len(meta)-1,int(t*fps+1e-6)); key=(i,tk)
        if key!=last:
            im=cv2.resize(cv2.imread(f'fr/{name}/{i:03d}.jpg'),(OW,OH),interpolation=cv2.INTER_LANCZOS4).astype('f'); im+=(im-cv2.GaussianBlur(im,(0,0),1.6))*.35; gn=1.0 if name in('s07','s08','s09','s10','s11','s12') else 1.17; g_=im.mean(2,keepdims=True); im=(g_+(im-g_)*1.08)*gn
            M=meta[i]
            if M['rain'] and name in WIN:
                sc=2.0 if name in('s08','s11') else .8; mk=rmask(name,im); im=im+mk*rain_layer(tk,sc)*np.array([215,200,185],'f')*.75
            if M['steam']:
                s=steam_layer(M['steam'],tk/12,.012 if name in('s02','s07','s12') else .02); im=im+(np.array([225,236,244],'f')-im)*s*.5
            if name in FL:
                f=flash(tk/12,FL[name]-.0)
                if f: im=im*(1+f*np.array([.75,.6,.5],'f'))+f*10
            last=key; base=im
        z=z0+(z1-z0)*smooth(t/d) if name not in('s06a','s06b','s06c') else z0
        A=np.array([[z,0,fx*OW*(1-z)],[0,z,fy*OH*(1-z)]]); o=cv2.warpAffine(base,A,(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*VIG
        if T1 is not None:
            a=smooth((t-.5)/.9)*(1-smooth((t-3.0)/.8)); sh=cv2.GaussianBlur(T1,(0,0),9)[...,None]
            o=o*(1-sh*.55*a)*(1-.22*a); o=o*(1-T1*a)+T1*a*np.array([214,236,250],'f')
        if name=='s01': o=o*smooth(t/.7)
        if name=='s13':
            o=o*(1-smooth((t-3.6)/1.3)); 
        o=o+GRAIN[k%5][(k*13)%64:(k*13)%64+OH,(k*29)%64:(k*29)%64+OW][...,None]*(.4+.6*np.clip(o.mean(2,keepdims=True)/90,0,1))
        o=np.clip(o,0,255).astype('uint8')
        if still: yield k,o
        else: pr.stdin.write(o.tobytes())
    if not still:
        if name=='s13':      # end mark
            for k in range(48):
                a=smooth(k/14)*(1-smooth((k-34)/13)); pr.stdin.write(np.clip(T2*a*np.array([214,236,250],'f'),0,255).astype('uint8').tobytes())
        pr.stdin.close(); assert pr.wait()==0; os.rename(tmp,f'v/{name}.mp4')
if __name__=='__main__':
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:
            n,k=a.split(':')
            for q,o in render_shot(n,dict(SHOTS)[n],[int(k)],True): cv2.imwrite(f'ps_{n}_{q}.jpg',o)
    else:
        for n in sys.argv[1:]:
            for _ in render_shot(n,dict(SHOTS)[n]): pass
            print('V',n,flush=True)
