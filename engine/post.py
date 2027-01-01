"""python3 post.py still name:second ... | all      makes v/*.mp4, then film.mp4 with sfx.wav"""
import cv2,numpy as np,json,math,sys,subprocess,os,random
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); P=json.load(open('plan.json')); SH=dict(P['shots'])
_f=cv2.imread(f"fr/{next(n for n,_ in P['shots'] if os.path.exists(f'fr/{n}/000.jpg'))}/000.jpg"); OW,OH=(1080,1920) if _f.shape[0]>_f.shape[1] else (1920,1080); K=min(OW,OH)/1080
yy,xx=np.mgrid[0:OH,0:OW].astype('f'); VIG=(1-.26*np.clip(((xx/OW-.5)**2*1.2+(yy/OH-.5)**2*1.2)*2.2,0,1)**1.3)[...,None]
gr=np.random.default_rng(3); GRAIN=[cv2.GaussianBlur(gr.standard_normal((OH+64,OW+64)).astype('f'),(0,0),.8)*3.0 for _ in range(5)]
def steam_layer(items,t):
    m=np.zeros((OH//2,OW//2),'f')
    for i,x,y,s,a in items:
        X,Y,S=x*OW/2,y*OH/2,s*OH/2
        for k in range(3):
            ph=t*1.05+k*2.1+i*1.3; lay=np.zeros_like(m); hgt=(1.25+.2*math.sin(ph))*(.5+.5*a); Q=[]
            for j in range(60):
                u=j/59; Q.append((X+S*((k-1)*.13+(.03+.20*u)*math.sin(u*4.2-ph*1.5+k)+.05*u*math.sin(ph*.6)),Y-S*(hgt*u-.02),S*(.018+.055*math.sin(math.pi*min(1,u*1.15))),(math.sin(math.pi*u)**.8)*(1-.45*u)))
            for (x0,y0,r,al),(x1,y1,_,_) in zip(Q,Q[1:]): cv2.line(lay,(int(x0*8),int(y0*8)),(int(x1*8),int(y1*8)),float(al),max(1,int(r*1.6)),cv2.LINE_AA,3)
            m=np.maximum(m,cv2.GaussianBlur(lay,(0,0),max(1.2,S*.018))*a)
    return cv2.resize(m,(OW,OH))[...,None]
def rain_layer(tick,sc):
    r=random.Random(tick*7+1); m=np.zeros((OH,OW),'f')
    for cnt,L,w,al in((620,26,1,.42),(330,46,2,.5),(110,84,3,.42)):
        for _ in range(int(cnt/sc)):
            x=r.uniform(-60,OW+60); y=r.uniform(-80,OH); l=L*sc*r.uniform(.7,1.3); cv2.line(m,(int(x),int(y)),(int(x-l*.1),int(y+l)),al*r.uniform(.5,1),max(1,int(w*sc*.8)),cv2.LINE_AA)
    return cv2.GaussianBlur(m,(0,0),.9*sc)[...,None]
_fl=random.Random(11); FLAKES=[(_fl.random(),_fl.random(),_fl.random(),_fl.uniform(0,6.3)) for _ in range(330)]
def snow_layer(t,sc):
    m=np.zeros((OH,OW),'f'); far=np.zeros((OH,OW),'f')
    for x,y,d,ph in FLAKES:
        v=.045+.10*d; Y=((y+t*v)%1.08-.04)*OH; X=((x+.022*math.sin(t*(.7+d)+ph)-t*.012*(1+d))%1.06-.03)*OW; R=(1.3+4.6*d**2.2)*sc
        cv2.circle(far if d<.72 else m,(int(X*8),int(Y*8)),int(R*8),.45+.4*d,-1,cv2.LINE_AA,3)
    return np.maximum(cv2.GaussianBlur(far,(0,0),.9*sc),cv2.GaussianBlur(m,(0,0),2.0*sc))[...,None]
_mk={}
def rmask(n,im):
    if n not in _mk:
        b=np.zeros((OH,OW),'f'); x0,y0,x1,y1=P['win'].get(n,[0,0,1,1]); b[int(y0*OH):int(y1*OH),int(x0*OW):int(x1*OW)]=1; _mk[n]=cv2.GaussianBlur(b,(0,0),5); p=f'fr/{n}/bg.png'
        _mk[n+'b']=cv2.GaussianBlur(tone(cv2.resize(cv2.imread(p),(OW,OH)).astype('f'),n),(0,0),2) if os.path.exists(p) else None
    m=_mk[n]; g=_mk[n+'b']
    if g is not None:
        w=cv2.morphologyEx((np.abs(cv2.GaussianBlur(im,(0,0),2)-g).max(2)>16).astype('uint8'),cv2.MORPH_CLOSE,np.ones((25,25),'uint8')).astype('f'); m=m*(1-cv2.GaussianBlur(w,(0,0),3))
    return m[...,None]
def text(txt,size,sp,y,font='title.ttf'):
    im=Image.new('L',(OW,OH),0); d=ImageDraw.Draw(im); f=ImageFont.truetype(f'{HERE}/{font}',size); w=sum(d.textlength(c,font=f)+sp for c in txt)-sp
    if w>OW*.86: return text(txt,int(size*.92),sp,y,font)
    x=(OW-w)/2
    for c in txt: d.text((x,y*OH),c,font=f,fill=255); x+=d.textlength(c,font=f)+sp
    return (np.asarray(im).astype('f')/255)[...,None]
def ss(u): u=min(1,max(0,u)); return u*u*(3-2*u)
INK=np.array([214,236,250],'f')
def tone(im,n):
    g=im.mean(2,keepdims=True); return (g+(im-g)*1.08)*P['gain'].get(n,1.12)
def grade(n,i,tk,meta):
    im=cv2.resize(cv2.imread(f'fr/{n}/{i:03d}.jpg'),(OW,OH),interpolation=cv2.INTER_LANCZOS4).astype('f'); im+=(im-cv2.GaussianBlur(im,(0,0),1.6))*.35
    im=tone(im,n); M=meta[i]
    if M['rain']: im=im+rmask(n,im)*rain_layer(tk,P['rain_scale'].get(n,1.2))*np.array([215,200,185],'f')*.75
    if M.get('snow'): a=rmask(n,im)*snow_layer(tk/12,P['rain_scale'].get(n,1.2))*.8; im=im+(np.array([245,232,222],'f')-im)*a
    if M['steam']: im=im+(np.array([225,236,244],'f')-im)*steam_layer(M['steam'],tk/12)*.5
    for a in P['flash'].get(n,[]):
        for d,q in((0,1),(.09,.25),(.17,.75),(.25,.35),(.33,.15)):
            if 0<=tk/12-a-d<.0834: im=im*(1+q*np.array([.75,.6,.5],'f'))+q*10; break
    return im
def frames(n,only=None):
    d=SH[n]; fps=P['rate'].get(n,12); meta=json.load(open(f'fr/{n}/meta.json')); z0,z1,fx,fy=P['zoom'].get(n,(1.0,1.06,.5,.45)); first=n==P['shots'][0][0]; last=n==P['shots'][-1][0]
    T=text(P['title'],int(104*K),5,P['title_y']) if first else None; key=None
    for k in range(round(d*24)):
        if only is not None and k!=only: continue
        t=k/24; tk=k//2; i=min(len(meta)-1,int(t*fps+1e-6))
        if (i,tk)!=key: base=grade(n,i,tk,meta); key=(i,tk)
        z=z0+(z1-z0)*ss(t/d); o=cv2.warpAffine(base,np.array([[z,0,fx*OW*(1-z)],[0,z,fy*OH*(1-z)]]),(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*VIG
        if first:
            a=ss((t-.7)/.35)*(1-ss((t-min(2.9,d-.4))/.35)); sh=cv2.GaussianBlur(T,(0,0),9)[...,None]; o=o*(1-sh*.6*a)*(1-.18*a); o=o*(1-T*a)+T*a*INK          # never fade in from black: the first frame decides whether people swipe
        if last: o=o*(1-ss((t-(d-.6))/.55))
        o=o+GRAIN[k%5][(k*13)%64:(k*13)%64+OH,(k*29)%64:(k*29)%64+OW][...,None]*(.4+.6*np.clip(o.mean(2,keepdims=True)/90,0,1)); yield np.clip(o,0,255).astype('uint8')
    if last and only is None:
        E=text('ClayBurst',int(72*K),6,.48)
        for k in range(28): yield np.clip(E*ss(k/6)*(1-ss((k-22)/6))*INK,0,255).astype('uint8')
def make(n):
    if os.path.exists(f'v/{n}.mp4') and os.path.getmtime(f'v/{n}.mp4')>max(os.path.getmtime(f'fr/{n}/meta.json'),os.path.getmtime('plan.json')): return
    os.makedirs('v',exist_ok=True); tmp=f'v/{n}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','24','-i','-','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-preset','veryfast','-crf','18','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','24000',tmp],stdin=subprocess.PIPE)
    for o in frames(n): p.stdin.write(o.tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(tmp,f'v/{n}.mp4'); print('V',n,flush=True)
if sys.argv[1]=='still':
    os.makedirs('still',exist_ok=True)
    for a in sys.argv[2:]:
        n,t=a.split(':')
        for o in frames(n,int(float(t)*24)): cv2.imwrite(f'still/post_{n}_{t}.jpg',o)
elif sys.argv[1]=='thumb':     # thumb "WORDS|WORDS" y [zoom cx cy]: thumb_base.png -> thumb.jpg and thumb_small.png (how it looks on a phone)
    im=cv2.imread('thumb_base.png').astype('f'); OW,OH=1080,1920; z,cx,cy=[float(q) for q in (sys.argv[4:7] if len(sys.argv)>6 else (1,.5,.5))]; L=[l for l in sys.argv[2].split('|') if l]
    if z>1: im=cv2.warpAffine(im,np.array([[z,0,OW*(.5-z*min(1-.5/z,max(.5/z,cx)))],[0,z,OH*(.5-z*min(1-.5/z,max(.5/z,cy)))]]),(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    g=im.mean(2,keepdims=True); im=(g+(im-g)*1.28)*1.16; d=np.hypot((xx/1080-.5)/.62,(yy/1920-.5)/.60)[...,None]; im=im*(1-.62*np.clip(d-.55,0,1)**1.1)      # colour up, corners down: the eye goes to the middle
    y=max(.085,min(float(sys.argv[3]),.905-.105*len(L))); assert len(sys.argv[2].replace('|',' ').split())<=4,'at most 4 words'
    for j,l in enumerate(L):      # all text stays in the part that YouTube never crops (y 150 to 1770); the last line is yellow
        T=text(l,212,2,y+j*.105,'lilita.ttf'); sh=np.clip(cv2.GaussianBlur(cv2.dilate(T,np.ones((25,25))),(0,0),4),0,1)[...,None]; im=im*(1-sh*.95); im=im*(1-T)+T*np.array([60,215,255] if j==len(L)-1 else [240,250,255],'f')
    im=np.clip(im,0,255).astype('uint8'); cv2.imwrite('thumb.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,90]); cv2.imwrite('thumb_small.png',cv2.resize(im,(120,213),interpolation=cv2.INTER_AREA))
elif sys.argv[1]=='check':     # run before every upload: stops with an error when the film or thumbnail breaks the rules
    v=cv2.VideoCapture('film.mp4'); fps=v.get(5); n=int(v.get(7)); F=[]; bad=[]
    for i in range(int(fps*2.6)): F.append(cv2.resize(v.read()[1],(270,480)).astype('f'))
    mid=np.median([q.mean() for q in F[24:]]); cut=next((i/fps for i in range(1,len(F)) if np.abs(F[i]-F[i-1]).mean()>22),None); mv=np.abs(F[12]-F[0]).mean(); ch=P['shots'][0][1]
    print('frame 0 brightness %.0f (normal %.0f), movement in first half second %.1f, first cut %s s, length %.1f s'%(F[0].mean(),mid,mv,cut,n/fps))
    if F[0].mean()<.8*mid or F[0].mean()<45: bad.append('first frame too dark')
    if mv<1.2: bad.append('nothing moves in the first half second')
    if cut is None: bad.append('no cut in the first 2.5 seconds')
    if not 45<=n/fps<=61.5: bad.append('length must be 50 to 60 s')
    t=cv2.imread('thumb.jpg')
    if t is None or t.shape[:2]!=(1920,1080) or os.path.getsize('thumb.jpg')>2e6: bad.append('thumb.jpg missing, wrong size or over 2 MB')
    print('CHECK OK' if not bad else 'CHECK FAILED: '+'; '.join(bad)); sys.exit(bool(bad))
else:
    for n,_ in P['shots']: make(n)
    open('l.txt','w').write(''.join(f"file 'v/{n}.mp4'\n" for n,_ in P['shots']))
    subprocess.check_call('ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i sfx.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=14,aresample=48000 -c:a aac -b:a 256k -shortest -movflags +faststart film.mp4',shell=True); print('FILM done')
