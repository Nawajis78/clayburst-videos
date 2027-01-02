// INK engine: 3D skeleton + 3D camera, drawn as 2D ink cartoon with real light passes. Own code, Skia canvas.
const {createCanvas,GlobalFonts,Path2D}=require('@napi-rs/canvas');
const W=1080,H=1920,PI=Math.PI,INK='#15101c';
const fs=require('fs'),fd=__dirname+'/node_modules/@fontsource/';
GlobalFonts.registerFromPath(fd+'montserrat/files/montserrat-latin-900-normal.woff2','Cap');
GlobalFonts.registerFromPath(fd+'poppins/files/poppins-latin-700-normal.woff2','Pop');
GlobalFonts.registerFromPath(fd+'special-elite/files/special-elite-latin-400-normal.woff2','Type');
// ---------- maths
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,u)=>a+(b-a)*u,mix=(a,b,u)=>a.map((v,i)=>v+(b[i]-v)*u);
const ease=u=>{u=clamp(u);return u*u*(3-2*u)},outC=u=>1-Math.pow(1-clamp(u),3),inC=u=>Math.pow(clamp(u),3),
 back=u=>{u=clamp(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)},
 elast=u=>{u=clamp(u);return u===0?0:u===1?1:Math.pow(2,-9*u)*Math.sin((u*9-.75)*2*PI/3)+1};
// kf(t,[t0,v0],[t1,v1,ease?]...)
function kf(t,...k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0]){const u=(k[i][2]||ease)((t-k[i-1][0])/(k[i][0]-k[i-1][0]));const a=k[i-1][1],b=k[i][1];return Array.isArray(a)?mix(a,b,u):lerp(a,b,u)}return k[k.length-1][1]}
const hash=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const noise=(t,s=0)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return lerp(hash(i+s*57.3),hash(i+1+s*57.3),u)*2-1};
const add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],mul=(a,k)=>[a[0]*k,a[1]*k,a[2]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],len=a=>Math.hypot(...a),norm=a=>mul(a,1/(len(a)||1)),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const rotY=(p,a)=>{const c=Math.cos(a),s=Math.sin(a);return[p[0]*c+p[2]*s,p[1],-p[0]*s+p[2]*c]},rotX=(p,a)=>{const c=Math.cos(a),s=Math.sin(a);return[p[0],p[1]*c-p[2]*s,p[1]*s+p[2]*c]},rotZ=(p,a)=>{const c=Math.cos(a),s=Math.sin(a);return[p[0]*c-p[1]*s,p[0]*s+p[1]*c,p[2]]};
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),rgb=(a,o=1)=>`rgba(${a.map(v=>Math.round(clamp(v,0,255))).join(',')},${o})`,
 col=(c,k=1,o=1)=>{const a=hex(c);return rgb(k<=1?a.map(v=>v*k):a.map(v=>v+(255-v)*(k-1)),o)},mixc=(a,b,u,o=1)=>rgb(mix(hex(a),hex(b),u),o);
// ---------- camera: x right, y up, z into the picture
const cam={p:[0,1.2,-5],yaw:0,pitch:0,roll:0,f:1.6,cx:W/2,cy:H/2};
let T=0;
function look(p,to,f=1.6,roll=0){cam.p=p;const d=sub(to,p);cam.yaw=Math.atan2(d[0],d[2]);cam.pitch=Math.atan2(d[1],Math.hypot(d[0],d[2]));cam.f=f;cam.roll=roll}
function shake(t,a,s=1){cam.p=add(cam.p,[noise(t*s,1)*a,noise(t*s,2)*a,0]);cam.roll+=noise(t*s*.8,3)*a*.25}
const view=p=>rotZ(rotX(rotY(sub(p,cam.p),-cam.yaw),cam.pitch),-cam.roll);
const pv=q=>{const k=cam.f*W/q[2];return{x:cam.cx+q[0]*k,y:cam.cy-q[1]*k,s:k,z:q[2]}};
const P=p=>{const q=view(p);if(q[2]<.05)q[2]=.05;return pv(q)};
function clipN(v,n=.06){const o=[];for(let i=0;i<v.length;i++){const a=v[i],b=v[(i+1)%v.length];if(a[2]>=n)o.push(a);if((a[2]>=n)!==(b[2]>=n)){const u=(n-a[2])/(b[2]-a[2]);o.push(mix(a,b,u))}}return o}
// ---------- drawing in the world
const mk=(w=W,h=H)=>{const c=createCanvas(w,h);return c.getContext('2d')};
function trace(g,pts){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p.x,p.y):g.moveTo(p.x,p.y));g.closePath()}
function poly(g,pts,fill,ink=0,inkc=INK){const v=clipN(pts.map(view));if(v.length<3)return;const q=v.map(pv);trace(g,q);if(fill){g.fillStyle=fill;g.fill()}if(ink){g.lineWidth=ink;g.strokeStyle=inkc;g.lineJoin='round';g.stroke()}return q}
// gradient between two world points
function grad(g,a,b,...st){const p=P(a),q=P(b),G=g.createLinearGradient(p.x,p.y,q.x,q.y+.01);st.forEach((s,i)=>Array.isArray(s)?G.addColorStop(s[0],s[1]):G.addColorStop(i/(st.length-1),s));return G}
function glow(g,x,y,r,c,a=1,mode='screen',sq=1){g.save();g.globalCompositeOperation=mode;g.globalAlpha=a;g.translate(x,y);g.scale(1,sq);const G=g.createRadialGradient(0,0,0,0,0,r);G.addColorStop(0,c);G.addColorStop(.35,c.replace(/[\d.]+\)$/,m=>parseFloat(m)*.45+')'));G.addColorStop(1,c.replace(/[\d.]+\)$/,'0)'));g.fillStyle=G;g.fillRect(-r,-r,2*r,2*r);g.restore()}
function line(g,a,b,w,c=INK){let u=view(a),v=view(b);if(u[2]<.06&&v[2]<.06)return;if(u[2]<.06)u=mix(u,v,(.06-u[2])/(v[2]-u[2]));if(v[2]<.06)v=mix(v,u,(.06-v[2])/(u[2]-v[2]));const p=pv(u),q=pv(v),a1=Math.max(.3,w*p.s/2),b1=Math.max(.3,w*q.s/2),l=Math.hypot(q.x-p.x,q.y-p.y)||1,nx=-(q.y-p.y)/l,ny=(q.x-p.x)/l;g.beginPath();g.moveTo(p.x+nx*a1,p.y+ny*a1);g.lineTo(q.x+nx*b1,q.y+ny*b1);g.lineTo(q.x-nx*b1,q.y-ny*b1);g.lineTo(p.x-nx*a1,p.y-ny*a1);g.closePath();g.fillStyle=c;g.fill()}
// box: centre c, half size h, colour, optional yaw; each face gets its own light
const LD={d:norm([-.5,.8,-.5])};
function box(g,c,h,color,o={}){const yaw=o.yaw||0,V=[];for(const x of[-1,1])for(const y of[-1,1])for(const z of[-1,1])V.push(add(c,rotY([x*h[0],y*h[1],z*h[2]],yaw)));
 const F=[[[0,1,3,2],[-1,0,0]],[[4,6,7,5],[1,0,0]],[[0,4,5,1],[0,-1,0]],[[2,3,7,6],[0,1,0]],[[0,2,6,4],[0,0,-1]],[[1,5,7,3],[0,0,1]]];
 for(const[id,n0]of F){const n=rotY(n0,yaw),m=id.reduce((a,i)=>add(a,mul(V[i],.25)),[0,0,0]);if(dot(n,sub(m,cam.p))>=0)continue;const l=.5+.5*dot(n,LD.d),k=lerp(.42,1.12,l);const q=id.map(i=>V[i]);
  poly(g,q,o.flat?col(color,k):grad(g,mix(q[1],q[2],.5),mix(q[0],q[3],.5),col(color,k*1.1),col(color,k*.78)),o.ink??2.5,o.inkc||INK);if(o.face)o.face(g,n0,q,k)}}
// flat picture on a plane: o origin (top left), u and v edge vectors; draw(g) works in 0..w,0..h units
function decal(g,o,u,v,w,h,draw){const a=P(o),b=P(add(o,u)),c=P(add(o,v));g.save();g.transform((b.x-a.x)/w,(b.y-a.y)/w,(c.x-a.x)/h,(c.y-a.y)/h,a.x,a.y);draw(g);g.restore()}
// ---------- skeleton
function ik(a,c,l1,l2,pole){let d=sub(c,a),L=len(d);const M=(l1+l2)*.999;if(L>M){c=add(a,mul(d,M/L));d=sub(c,a);L=M}if(L<1e-4)L=1e-4;const n=mul(d,1/L),x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x));let p=sub(pole,mul(n,dot(pole,n)));p=norm(p);return[a,add(add(a,mul(n,x)),mul(p,h)),c]}
/* pose: {p,yaw,lean(forward),side,twist,hip,head:[yaw,pitch,roll],hands:[L,R] local targets,feet:[L,R] local,poles,squash}
   local space: x to the person's left.. we use x = screen right when facing the camera (yaw 0), z- = towards camera */
function solve(c,o){const k=c.k||1,sq=o.squash||1,B=o.p,yaw=o.yaw||0,hy=(o.hip??.80);
 const L=q=>add(B,mul(rotY(q,yaw),k));const spine=q=>{let r=[q[0]/Math.sqrt(sq),q[1]*sq,q[2]/Math.sqrt(sq)];r=rotY(r,o.twist||0);r=rotX(r,-(o.lean||0));r=rotZ(r,o.side||0);return add([o.hx||0,hy,o.hz||0],r)};
 const J={k,yaw,L,S:q=>L(spine(q)),hip:L(spine([0,0,0])),chest:L(spine([0,.44,0])),neck:L(spine([0,.52,0]))};
 const hc=add(spine([0,.50,0]),rotZ(rotX([0,.31,0],-(o.lean||0)*.4-(o.head?.[1]||0)*-.25),(o.side||0)*.4+(o.head?.[2]||0)));J.head=L(hc);J.hr=.30*k;J.hyaw=yaw+(o.head?.[0]||0);J.hpitch=(o.head?.[1]||0);J.hroll=(o.head?.[2]||0)+(o.side||0)*.5;
 J.arm=[0,1].map(i=>{const s=i?1:-1,a=spine([s*.185,.40,0]);let h=o.hands?.[i]||[s*.30,.72+.02*Math.sin(T*2),-.06];if(h.w){h=rotY(mul(sub(h.w,B),1/k),-yaw)}const pl=o.poles?.[i]||[s*.7,-.5,.6];return ik(a,h,.30,.30,pl).map(L)});
 J.leg=[0,1].map(i=>{const s=i?1:-1,a=spine([s*.085,-.02,0]),f=o.feet?.[i]||[s*.12,.045,0];return ik([a[0],a[1],a[2]],f,.40,.40,o.knees?.[i]||[s*.12,.1,-1]).map(L)});
 J.fa=o.fa||[0,0];J.fyaw=o.fyaw||[0,0];J.o=o;return J}
// walk cycle: ph in steps; returns feet,hands,hip
function walk(ph,st=.34,o={}){const f=i=>{const u=((ph+i)/2%1+1)%1;let z,y=.045,a=0;if(u<.5){z=lerp(-st,st,u*2)}else{const v=(u-.5)*2;z=lerp(st,-st,ease(v));y+=Math.sin(v*PI)*.17;a=Math.sin(v*PI)*.7*(v<.6?1:-.5)}return[[(i?1:-1)*.07,y,z],a]};const A=f(0),B=f(1),s=Math.sin(ph*PI);
 return{feet:[A[0],B[0]],fa:[A[1],B[1]],hip:.775+.030*Math.abs(Math.cos(ph*PI)),hands:[[-.25,.78+.05*Math.abs(s),-.30*s*(o.arm??1)-.05],[.25,.78+.05*Math.abs(s),.30*s*(o.arm??1)-.05]],twist:.13*s,lean:.07,side:.02*Math.cos(ph*PI)}}
// ---------- ink strokes
const boil=(s,a=.9)=>noise(Math.floor(T*9)*1.7+s*13.7,s)*a;
function tube(g,pts,w,c,ow,hl){const p=pts;g.lineCap='round';g.lineJoin='round';const path=()=>{g.beginPath();g.moveTo(p[0].x,p[0].y);if(p.length===3){const m=p[1],r=.34,a={x:lerp(m.x,p[0].x,r),y:lerp(m.y,p[0].y,r)},b={x:lerp(m.x,p[2].x,r),y:lerp(m.y,p[2].y,r)};g.lineTo(a.x,a.y);g.quadraticCurveTo(m.x,m.y,b.x,b.y)}for(let i=p.length===3?2:1;i<p.length;i++)g.lineTo(p[i].x,p[i].y)};
 path();g.strokeStyle=INK;g.lineWidth=w+ow*2;g.stroke();path();g.strokeStyle=c;g.lineWidth=w;g.stroke();if(hl){g.save();g.translate(-w*.22,-w*.16);path();g.strokeStyle=hl;g.lineWidth=w*.28;g.stroke();g.restore()}}
function hand(g,p,el,r,skin,pose,ow,flip=1){const a=Math.atan2(p.y-el.y,p.x-el.x);g.save();g.translate(p.x,p.y);g.rotate(a);g.scale(1,flip);const F=pose==='open'?[[-.55,1.5,.42],[-.18,1.75,.42],[.2,1.7,.42],[.55,1.4,.40]]:pose==='point'?[[-.35,2.1,.44]]:pose==='hold'?[[-.5,1.0,.48],[-.12,1.12,.48],[.28,1.08,.48],[.6,.9,.44]]:[[-.45,.75,.5],[0,.85,.5],[.42,.75,.5]];
 const th=pose==='open'?[[.1,-.75],[.75,-1.5]]:[[.2,-.6],[.95,-.95]];
 const dr=(c,x)=>{g.strokeStyle=c;g.fillStyle=c;g.lineCap='round';for(const[y,l,w]of F){g.beginPath();g.moveTo(r*.3,y*r);g.lineTo(l*r,y*r*1.25);g.lineWidth=w*r+x;g.stroke()}g.beginPath();g.moveTo(th[0][0]*r,th[0][1]*r);g.lineTo(th[1][0]*r,th[1][1]*r);g.lineWidth=.44*r+x;g.stroke();g.beginPath();g.ellipse(r*.15,0,r*.85+x/2,r*.85+x/2,0,0,7);g.fill()};dr(INK,ow*2);dr(skin,0);
 if(pose!=='open'&&pose!=='point'){g.strokeStyle='rgba(20,15,30,.55)';g.lineWidth=ow*.7;for(const y of[-.2,.2]){g.beginPath();g.moveTo(r*.45,y*r);g.lineTo(r*1.0,y*r*1.1);g.stroke()}}g.restore()}
// light for characters: dir on screen (x right, y up), key and shade colour, rim
const LIGHT={d:[-.6,.8],key:'rgba(255,236,200,1)',ka:.30,shade:'rgba(18,20,60,1)',sa:.55,rim:'rgba(255,240,210,1)',ra:.9,rw:5,floor:[.5,-1,.35],fa:.45};
const L1=mk(),L2=mk(),L3=mk();
const SH=mk(W/3,H/3);
function shadow(g0,J,c,ground=0){const g=SH;g.clearRect(0,0,W/3,H/3);g.strokeStyle=g.fillStyle='rgba(8,8,30,1)';g.lineCap='round';const d=LIGHT.floor,pr=p=>{const h=Math.max(0,p[1]-ground),u=h/-d[1],q=P([p[0]+d[0]*u,ground+.002,p[2]+d[2]*u]);return{x:q.x/3,y:q.y/3,s:q.s/3}};const nr=Math.max(.5,view(J.hip)[2]*.45),ok=p=>{const h=Math.max(0,p[1]-ground),u=h/-d[1];return view([p[0]+d[0]*u,ground,p[2]+d[2]*u])[2]>nr};const st=(a,w)=>{a=a.filter(ok);if(a.length<2)return;const q=a.map(pr);g.beginPath();q.forEach((p,i)=>i?g.lineTo(p.x,p.y):g.moveTo(p.x,p.y));g.lineWidth=w*q[0].s;g.stroke()};
 J.leg.forEach(l=>st(l,.08*J.k));J.arm.forEach(l=>st(l,.07*J.k));st([J.hip,J.chest],.34*J.k);const hok=ok(J.head)&&ok(add(J.head,[0,.3*J.k,0]));const q=pr(J.head),q2=pr(add(J.head,[0,.3*J.k,0])),a=Math.atan2(q2.y-q.y,q2.x-q.x);g.beginPath();g.ellipse(q.x,q.y,Math.max(q.s*J.hr*.35,Math.hypot(q2.x-q.x,q2.y-q.y)),q.s*J.hr*.8,a,0,7);if(hok)g.fill();
 const b=P(J.hip).s;g0.save();g0.globalCompositeOperation='multiply';g0.globalAlpha=LIGHT.fa;g0.filter=`blur(${Math.max(2,b*.012)}px)`;g0.drawImage(SH.canvas,0,0,W,H);g0.restore()}
// unit vector on the head (az: + = to screen right when facing camera, el up) -> view space
function headDir(J,az,el){let d=[Math.sin(az)*Math.cos(el),Math.sin(el),-Math.cos(az)*Math.cos(el)];d=rotX(d,-J.hpitch);d=rotZ(d,J.hroll);d=rotY(d,J.hyaw);return rotZ(rotX(rotY(d,-cam.yaw),cam.pitch),-cam.roll)}
function headPt(J,C,R,az,el,r=1){const d=headDir(J,az,el);return{x:C.x+d[0]*R*r,y:C.y-d[1]*R*r,f:-d[2]}}
function region(J,C,R,b,r=1){const c=headDir(J,0,0),D=b.map(([az,el])=>headDir(J,az,el)),o=[];const rim=(p,q)=>{const u=p[2]/(p[2]-q[2]),m=mix(p,q,u),l=Math.hypot(m[0],m[1])||1;return[m[0]/l,m[1]/l,0,1]};
 for(let i=0;i<D.length;i++){const p=D[i],q=D[(i+1)%D.length];if(p[2]<=0)o.push(p);if((p[2]<=0)!==(q[2]<=0))o.push(rim(p,q))}
 const z=[];for(let i=0;i<o.length;i++){const p=o[i],q=o[(i+1)%o.length];z.push(p);if(p[3]&&q[3]){const a=Math.atan2(p[1],p[0]);let e=Math.atan2(q[1],q[0])-a;while(e>PI)e-=2*PI;while(e<-PI)e+=2*PI;const ok=x=>Math.cos(a+x/2)*c[0]+Math.sin(a+x/2)*c[1];const f=e>0?e-2*PI:e+2*PI;if(ok(f)>ok(e))e=f;for(let k=1;k<12;k++)z.push([Math.cos(a+e*k/12),Math.sin(a+e*k/12),0])}}
 return z.map(d=>({x:C.x+d[0]*R*r,y:C.y-d[1]*R*r,f:-d[2]}))}
function smooth(g,p,close=true){const n=p.length;g.beginPath();if(close){const m=(a,b)=>[(a.x+b.x)/2,(a.y+b.y)/2];g.moveTo(...m(p[n-1],p[0]));for(let i=0;i<n;i++)g.quadraticCurveTo(p[i].x,p[i].y,...m(p[i],p[(i+1)%n]));g.closePath()}else{g.moveTo(p[0].x,p[0].y);for(let i=1;i<n-1;i++)g.quadraticCurveTo(p[i].x,p[i].y,(p[i].x+p[i+1].x)/2,(p[i].y+p[i+1].y)/2);g.lineTo(p[n-1].x,p[n-1].y)}}
// face: {lid 0..1 closed, brow raise, mad (-sad..+angry), look:[x,y], mouth:{o open,w wide,s smile}}
function head(g,J,c,f,ow){const C=P(J.head),R=C.s*J.hr,wob=boil(c.id||1,.6);const q=(a,e,r)=>headPt(J,C,R,a,e,r);
 const back=()=>{if(c.hair==='bun'){const b=q(PI,.55,1.18);g.beginPath();g.arc(b.x,b.y,R*.42,0,7);g.fillStyle=INK;g.fill();g.beginPath();g.arc(b.x,b.y,R*.42-ow,0,7);g.fillStyle=c.hc;g.fill()}};
 const bunF=q(PI,.55).f;if(c.hair==='bun'&&bunF<=0)back();
 const ears=[-1,1].map(s=>q(s*1.52,-.05,1.02));for(const e of ears)if(e.f<.55){g.beginPath();g.ellipse(e.x,e.y,R*.13,R*.18,0,0,7);g.fillStyle=c.skin;g.fill();g.lineWidth=ow;g.strokeStyle=INK;g.stroke()}
 const hr=c.hair&&c.hair!=='none'?1.06:1,vis=q(0,0).f;const G=g.createRadialGradient(C.x+LIGHT.d[0]*R*.45,C.y-LIGHT.d[1]*R*.45,R*.1,C.x,C.y,R*1.15);G.addColorStop(0,col(c.skin,1.35));G.addColorStop(.55,c.skin);G.addColorStop(1,col(c.skin,.74));
 g.beginPath();g.ellipse(C.x+wob,C.y,R+ow,R+ow,0,0,7);g.fillStyle=INK;g.fill();g.beginPath();g.ellipse(C.x,C.y,R,R,0,0,7);g.fillStyle=G;g.fill();
 if(hr>1){const hl=c.hairline||(a=>.62-.10*Math.cos(a*2)),b=[];for(let a=-1.34;a<=1.341;a+=.134)b.push([a,hl(a)]);for(const e of[.25,0,-.3,-.7,-1.1])b.push([1.42,e]);for(let a=1.2;a>=-1.2;a-=.3)b.push([a,-1.35]);for(const e of[-1.1,-.7,-.3,0,.25])b.push([-1.42,e]);
  const fr=region(J,C,R,b),u=headDir(J,0,PI/2),ul=Math.hypot(u[0],u[1])||1,ux=u[0]/ul,uy=-u[1]/ul,nl=lerp(-.62,-.02,clamp(vis*1.1+.15))*R;
  g.save();g.beginPath();const A=[C.x+ux*nl,C.y+uy*nl],k=R*3;g.moveTo(A[0]-uy*k,A[1]+ux*k);g.lineTo(A[0]+uy*k,A[1]-ux*k);g.lineTo(A[0]+uy*k+ux*k,A[1]-ux*k+uy*k);g.lineTo(A[0]-uy*k+ux*k,A[1]+ux*k+uy*k);g.closePath();g.clip();
  const shape=(rr)=>{g.beginPath();g.ellipse(C.x,C.y,rr,rr,0,0,7);g.closePath();if(fr.length>2){g.moveTo(fr[0].x,fr[0].y);for(const p of fr)g.lineTo(p.x,p.y);g.closePath()}};
  shape(R*hr+ow);g.fillStyle=INK;g.fill('evenodd');shape(R*hr);const Hg=g.createLinearGradient(C.x+LIGHT.d[0]*R,C.y-LIGHT.d[1]*R,C.x-LIGHT.d[0]*R,C.y+LIGHT.d[1]*R);Hg.addColorStop(0,col(c.hc,1.35));Hg.addColorStop(.5,c.hc);Hg.addColorStop(1,col(c.hc,.7));g.fillStyle=Hg;g.fill('evenodd');
  g.save();shape(R*hr);g.clip('evenodd');g.strokeStyle='rgba(255,255,255,.17)';g.lineCap='round';for(let i=0;i<22;i++){const a=-PI+i*.286+(c.part||0)*.3,pp=[-.3,.1,.45,.8,1.1,1.35].map(e=>q(a,e,1.03));if(pp[2].f<0)continue;smooth(g,pp,false);g.lineWidth=R*.026;g.stroke()}g.restore();
  if(fr.length>2){trace(g,fr);g.lineWidth=ow;g.strokeStyle=INK;g.stroke()}g.restore();
  for(const e of ears)if(e.f>=-.1&&e.f<.98&&vis<.97&&Math.abs(e.x-C.x)<R*.97){g.beginPath();g.ellipse(e.x,e.y,R*.12*(.5+e.f*.5),R*.17,0,0,7);g.fillStyle=c.skin;g.fill();g.lineWidth=ow;g.strokeStyle=INK;g.stroke()}}
 // features
 const M=f.mouth||{},lk=f.look||[0,0];
 const fore=p=>clamp(p.f*1.25,0,1);
 if(c.cheek!==0)for(const s of[-1,1]){const p=q(s*.62,-.28);if(p.f>.1)glow(g,p.x,p.y,R*.24,'rgba(255,120,110,.5)',.6*fore(p),'multiply')}
 if(c.wrinkle)for(const s of[-1,1]){const p=[q(s*.34,-.10),q(s*.52,-.17),q(s*.70,-.10)];if(p[1].f>.1){smooth(g,p,false);g.lineWidth=ow*.6;g.strokeStyle='rgba(40,20,30,.5)';g.stroke()}}
 const eyes=[-1,1].map(s=>({s,p:q(s*.36,.06)}));
 if(!c.shades)for(const{s,p}of eyes)if(p.f>.05){const wx=R*.155*Math.max(.25,fore(p)),wy=R*.215,l=clamp(f.lid||0);g.save();g.translate(p.x,p.y);g.rotate(-J.hroll);
   if(l>.85){g.beginPath();g.arc(0,-wy*.1,wx*1.05,.15*PI,.85*PI);g.lineWidth=ow*1.25;g.strokeStyle=INK;g.stroke()}
   else{g.beginPath();g.ellipse(0,0,wx,wy*(f.wide||1),0,0,7);g.fillStyle=INK;g.fill();g.save();g.clip();g.beginPath();g.ellipse(-wx*.3+lk[0]*wx*.5,-wy*.35-lk[1]*wy*.3,wx*.36,wx*.40,0,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(wx*.35+lk[0]*wx*.3,wy*.4-lk[1]*wy*.3,wx*.17,0,7);g.fillStyle='rgba(255,255,255,.7)';g.fill();
    if(l>.05){g.fillStyle=col(c.skin,.92);g.fillRect(-wx*2,-wy*1.6,wx*4,wy*.6+wy*2*l)}g.restore();if(l>.05){const y=-wy+wy*2*l;const hw=wx*Math.sqrt(Math.max(0,1-(y/wy)**2));g.beginPath();g.moveTo(-hw,y);g.lineTo(hw,y);g.lineWidth=ow;g.strokeStyle=INK;g.stroke()}
    if(c.lash){for(const d of[.2,.65]){g.beginPath();g.moveTo(s*wx*.85,-wy*.5-d*wy*.4);g.lineTo(s*wx*1.55,-wy*(.75+d*.75));g.lineWidth=ow*.95;g.strokeStyle=INK;g.stroke()}}}g.restore()}
 if(c.shades){const gp=eyes.map(({s,p})=>({s,p}));g.lineWidth=ow*1.4;g.strokeStyle=INK;const br=q(0,.10);if(br.f>0&&gp[0].p.f>-.2&&gp[1].p.f>-.2){g.beginPath();g.moveTo(gp[0].p.x,gp[0].p.y-R*.05);g.quadraticCurveTo(br.x,br.y-R*.06,gp[1].p.x,gp[1].p.y-R*.05);g.stroke()}
  for(const{s,p}of gp){const e=q(s*1.45,.08);if(p.f>-.1&&e.f>-.35){g.beginPath();g.moveTo(p.x,p.y-R*.08);g.lineTo(e.x,e.y);g.stroke()}if(p.f>.05){const wx=R*.27*Math.max(.3,fore(p)),wy=R*.205;g.save();g.translate(p.x,p.y-R*.02);g.rotate(-J.hroll);g.beginPath();g.moveTo(-wx,-wy*.8);g.quadraticCurveTo(0,-wy*1.15,wx,-wy*.8);g.quadraticCurveTo(wx*1.1,wy*.5,s*wx*.1,wy*1.15);g.quadraticCurveTo(-wx*1.1,wy*.9,-wx,-wy*.8);const S=g.createLinearGradient(0,-wy,0,wy);S.addColorStop(0,'#0a0a14');S.addColorStop(1,'#39304d');g.fillStyle=S;g.fill();g.lineWidth=ow;g.stroke();g.clip();g.fillStyle=f.glint||'rgba(255,255,255,.55)';g.beginPath();const o=(f.gl||0)*wx;g.moveTo(-wx*.6+o,-wy*1.2);g.lineTo(-wx*.2+o,-wy*1.2);g.lineTo(-wx*.7+o,wy*1.2);g.lineTo(-wx*1.1+o,wy*1.2);g.fill();g.restore()}}}
 // brows
 const br=f.brow||0,md=f.mad||0;for(const s of[-1,1]){const y=.40+br*.16+(c.shades?.02:0),p=[q(s*.16,y-md*.16),q(s*.36,y+.05),q(s*.56,y-.02+md*.10)];if(p[1].f>.05){smooth(g,p,false);g.lineWidth=R*(c.browW||.085);g.strokeStyle=c.bc||c.hc||INK;g.lineCap='round';g.stroke()}}
 // nose shadow + mouth
 const nz=q(.0,-.10);if(nz.f>.1){const n2=q(.07,-.13);g.beginPath();g.moveTo(q(-.02,-.02).x,q(-.02,-.02).y);g.quadraticCurveTo(q(.12,-.10).x,q(.12,-.10).y,q(-.02,-.145).x,q(-.02,-.145).y);g.lineWidth=ow*.75;g.strokeStyle='rgba(30,15,35,.65)';g.stroke()}
 const o=M.o||0,w=.19*(1+(M.w||0)*.5-.25*o),sm=M.s||0,my=-.38;if(q(0,my).f>.05){const up=[],dn=[];for(let i=0;i<=6;i++){const u=i/6*2-1;up.push(q(u*w,my+sm*.10*u*u+o*.05*(1-u*u)));dn.push(q(u*w,my+sm*.10*u*u-o*.30*(1-u*u)))}
  if(o>.06){smooth(g,[...up,...dn.reverse()]);g.fillStyle='#3a0f1c';g.fill();g.save();g.clip();const t=q(0,my-o*.25);g.beginPath();g.ellipse(t.x,t.y,R*.13,R*.08,0,0,7);g.fillStyle='#e2566a';g.fill();if(o>.35){const a=q(0,my+.07);g.fillStyle='#fff';g.fillRect(a.x-R*.16,a.y-R*.01,R*.32,R*.055)}g.restore();smooth(g,[...up,...dn]);g.lineWidth=ow;g.strokeStyle=INK;g.stroke()}
  else{smooth(g,up,false);g.lineWidth=ow*1.15;g.strokeStyle=INK;g.lineCap='round';g.stroke()}}
 if(c.stache){const p=[q(-.24,-.27),q(-.10,-.19),q(0,-.22),q(.10,-.19),q(.24,-.27),q(.1,-.28),q(-.1,-.28)];if(q(0,-.2).f>0){smooth(g,p);g.fillStyle=c.hc||INK;g.fill();g.lineWidth=ow*.6;g.strokeStyle=INK;g.stroke()}}
 if(c.hair==='bun'&&bunF>0)back();
 if(c.hat)c.hat(g,J,C,R,ow,q)}
// torso with clothes that turn with the body
function torso(g,J,c,ow){const s=P(J.chest).s*J.k,S=(a,v,r=1)=>{const w=lerp(.158,.172,Math.sin(v*PI*.9))*(v>.86?lerp(1,.62,(v-.86)/.14):1)*(v<.1?lerp(.9,1,v/.1):1)*(c.fat||1);return J.S([Math.sin(a)*w*r,v*.52-.05,-Math.cos(a)*w*.82*r])};
 const nf=a=>{const n=sub(S(a,.5),S(a+PI,.5));return -dot(n,sub(S(a,.5),cam.p))};J.surf=S;J.nf=nf;
 // silhouette: extreme points left and right at each height
 const sil=(ex=0,v0=0,v1=1)=>{const l=[],r=[];for(let i=0;i<=9;i++){const v=lerp(v0,v1,i/9);let mn=null,mx=null;for(let a=0;a<12;a++){const p=P(S(a/12*2*PI,v));if(!mn||p.x<mn.x)mn=p;if(!mx||p.x>mx.x)mx=p}l.push(mn);r.push(mx)}return[...l,...r.reverse()]};const q=sil();smooth(g,q);const a=P(S(-1.2,.5)),b=P(S(1.2,.5));const x0=Math.min(...q.map(p=>p.x)),x1=Math.max(...q.map(p=>p.x));const lx=LIGHT.d[0]<0;const G=g.createLinearGradient(lx?x0:x1,0,lx?x1:x0,0);G.addColorStop(0,col(c.coat,1.22));G.addColorStop(.35,c.coat);G.addColorStop(1,col(c.coat,.55));g.fillStyle=G;g.fill();g.lineWidth=ow*2;g.strokeStyle=INK;g.stroke();g.fill();
 g.save();smooth(g,q);g.clip();const pl=(L,fill,ink=ow*.8)=>{if(!L.some(([a])=>nf(a)>0))return;const z=L.map(([a,v,r])=>P(S(a,v,r||1.01)));trace(g,z);if(fill){g.fillStyle=fill;g.fill()}if(ink){g.lineWidth=ink;g.strokeStyle=INK;g.stroke()}};if(c.cloth)c.cloth(g,J,pl,S,nf,ow,s);g.restore();return q}
function person(g,c,o,f={}){const J=solve(c,o);J.c=c;if(!o.noshadow&&LIGHT.fa)shadow(g,J,c,o.ground||0);
 const G=L1;G.clearRect(0,0,W,H);const s=P(J.chest).s*J.k,ow=clamp(s*.0085,1.6,9);const depth=p=>view(p)[2];
 const legs=[0,1].sort((a,b)=>depth(J.leg[b][1])-depth(J.leg[a][1])),arms=[0,1].sort((a,b)=>depth(J.arm[b][1])-depth(J.arm[a][1]));
 const leg=i=>{const q=J.leg[i].map(P);tube(G,q,s*(c.legW||.072),c.pants,ow,col(c.pants,1.25,.7));const fy=J.yaw+(J.fyaw[i]||0),A=J.leg[i][2],fd=rotY(rotX([0,0,-1],-(J.fa[i]||0)),fy),up=rotY(rotX([0,1,0],-(J.fa[i]||0)),fy),pt=(z,y,x=0)=>P(add(add(add(A,mul(fd,z*J.k)),mul(up,y*J.k)),mul(rotY([1,0,0],fy),x*J.k)));
  // shoe as hull of side profile, fatter when seen from the front
  const pf=[[-.055,-.045],[-.06,.035],[.02,.055],[.10,.025],[.165,-.005],[.17,-.045]].flatMap(([z,y])=>[pt(z,y,-.042),pt(z,y,.042)]);const h=hull(pf);smooth(G,h);G.fillStyle=c.shoe||'#241a22';G.fill();G.lineWidth=ow*1.6;G.strokeStyle=INK;G.stroke();G.fill();const sh=[pt(.06,.035),pt(.12,.012)];G.beginPath();G.moveTo(sh[0].x,sh[0].y);G.lineTo(sh[1].x,sh[1].y);G.strokeStyle='rgba(255,255,255,.35)';G.lineWidth=ow;G.stroke()};
 const arm=i=>{const A=J.arm[i],q=A.map(P);tube(G,q,s*(c.armW||.070),c.sleeve||c.coat,ow,col(c.sleeve||c.coat,1.3,.55));const e=mix(A[1],A[2],.93);if(c.cuff){const a=P(mix(A[1],A[2],.84)),b=P(mix(A[1],A[2],.94));G.beginPath();G.moveTo(a.x,a.y);G.lineTo(b.x,b.y);G.lineCap='butt';G.lineWidth=s*.080+ow*1.4;G.strokeStyle=INK;G.stroke();G.lineWidth=s*.080;G.strokeStyle=c.cuff;G.stroke()}hand(G,q[2],q[1],s*.047,c.glove||c.skin,(o.grip||[])[i]||'fist',ow,i?1:-1);if(o.held&&o.held[i])o.held[i](G,q[2],s,J,i,ow)};
 const dep=(a)=>depth(mix(J.arm[a][1],J.arm[a][2],.5))-depth(J.chest);const behind=arms.filter(a=>(o.front?.[a]??(dep(a)<.02))===false),front=arms.filter(a=>!behind.includes(a));
 behind.forEach(arm);if(o.back)o.back(G,J,s,ow);legs.forEach(leg);
 const hb=depth(J.head)>depth(J.chest)+.12;if(hb)head(G,J,c,f,ow);torso(G,J,c,ow);if(c.over)c.over(G,J,s,ow);
 if(!hb){const n=P(J.S([0,.47,0])),h=P(J.head);G.beginPath();G.moveTo(n.x,n.y);G.lineTo(h.x,h.y);G.lineWidth=s*.10;G.strokeStyle=INK;G.stroke();G.lineWidth=s*.10-ow*1.6;G.strokeStyle=col(c.skin,.72);G.stroke();head(G,J,c,f,ow)}
 if(o.mid)o.mid(G,J,s,ow);front.forEach(arm);if(o.over)o.over(G,J,s,ow);
 relight(G,J,s);g.drawImage(G.canvas,0,0);return J}
function hull(p){p=[...p].sort((a,b)=>a.x-b.x||a.y-b.y);const c=(o,a,b)=>(a.x-o.x)*(b.y-o.y)-(a.y-o.y)*(b.x-o.x),l=[],u=[];for(const q of p){while(l.length>1&&c(l[l.length-2],l[l.length-1],q)<=0)l.pop();l.push(q)}for(const q of[...p].reverse()){while(u.length>1&&c(u[u.length-2],u[u.length-1],q)<=0)u.pop();u.push(q)}l.pop();u.pop();return l.concat(u)}
// light passes on a layer: soft side shade, warm key, sharp rim
function relight(G,J,s,ctr){const C=ctr||P(mix(J.hip,J.head,.5)),R=s*1.0,d=LIGHT.d;G.save();G.globalCompositeOperation='source-atop';let q=G.createLinearGradient(C.x+d[0]*R*.55,C.y-d[1]*R*.55,C.x-d[0]*R*.75,C.y+d[1]*R*.75);const z=LIGHT.shade,a=o=>z.replace(/[\d.]+\)$/,o+')');q.addColorStop(0,a(0));q.addColorStop(.45,a(LIGHT.sa*.35));q.addColorStop(1,a(LIGHT.sa));G.globalCompositeOperation='source-atop';G.fillStyle=q;G.fillRect(0,0,W,H);
 if(LIGHT.ka){q=G.createRadialGradient(C.x+d[0]*R,C.y-d[1]*R,0,C.x+d[0]*R,C.y-d[1]*R,R*1.5);const k=o=>LIGHT.key.replace(/[\d.]+\)$/,o+')');q.addColorStop(0,k(LIGHT.ka));q.addColorStop(1,k(0));G.fillStyle=q;G.fillRect(0,0,W,H)}G.restore();
 if(LIGHT.ra){const w=LIGHT.rw*clamp(s/500,.35,2.2);L2.clearRect(0,0,W,H);L2.globalCompositeOperation='source-over';L2.drawImage(G.canvas,0,0);L2.globalCompositeOperation='source-in';L2.fillStyle=LIGHT.rim;L2.fillRect(0,0,W,H);L2.globalCompositeOperation='destination-out';L2.drawImage(G.canvas,-d[0]*w,d[1]*w);L2.globalCompositeOperation='source-over';G.save();G.globalCompositeOperation='source-atop';G.globalAlpha=LIGHT.ra;G.drawImage(L2.canvas,0,0);G.restore()}}
// draw anything on its own layer and light it like a person
function lit(g,fn,ctr,s){L3.clearRect(0,0,W,H);fn(L3);relight(L3,null,s||500,ctr||{x:W/2,y:H/2});g.drawImage(L3.canvas,0,0)}
// ---------- air: beams, dust, fog, bloom, grain
const B1=mk(W/4,H/4),B2=mk(W/6|0,H/6|0);
function beam(g,pts,c,a,bl=6){B1.clearRect(0,0,W/4,H/4);B1.save();B1.filter=`blur(${bl}px)`;const v=clipN(pts.map(view));if(v.length>2){const q=v.map(pv).map(p=>({x:p.x/4,y:p.y/4}));trace(B1,q);const G=B1.createLinearGradient((q[0].x+q[1].x)/2,(q[0].y+q[1].y)/2,(q[q.length-1].x+q[q.length-2].x)/2,(q[q.length-1].y+q[q.length-2].y)/2);G.addColorStop(0,c);G.addColorStop(1,c.replace(/[\d.]+\)$/,'0)'));B1.fillStyle=G;B1.fill()}B1.restore();g.save();g.globalCompositeOperation='screen';g.globalAlpha=a;g.imageSmoothingEnabled=true;g.drawImage(B1.canvas,0,0,W,H);g.restore()}
function dust(g,t,n,c,o={}){g.save();g.globalCompositeOperation='screen';for(let i=0;i<n;i++){const d=hash(i*3.1),x=((hash(i)+t*(.008+.02*d)*(o.vx||1)+.02*noise(t*.4,i))%1+1)%1*W,y=((hash(i*7.7)+t*(.006+.012*d)*(o.vy||-1))%1+1)%1*H,r=(1+4*d*d)*(o.r||1);g.globalAlpha=(.15+.5*hash(i*1.9))*(.6+.4*Math.sin(t*2+i))*(o.a||1);g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill()}g.restore()}
const NT=[0,1,2,3].map(k=>{const g=mk(360,640),d=g.createImageData(360,640);for(let i=0;i<d.data.length;i+=4){const v=128+(Math.random()-.5)*70;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0);return g.canvas});
// hand painted paper texture so that flat areas are never flat
const PT=(()=>{const a=mk(135,240),d=a.createImageData(135,240);for(let i=0;i<d.data.length;i+=4){const v=128+(Math.random()-.5)*150;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}a.putImageData(d,0,0);const b=mk();b.filter='blur(5px)';b.drawImage(a.canvas,0,0,W,H);b.filter='none';return b.canvas})();
function paint(g,a=.35){g.save();g.globalCompositeOperation='overlay';g.globalAlpha=a*.42;g.drawImage(PT,0,0);g.restore()}
function post(g,t,o={}){g.save();g.globalCompositeOperation='soft-light';g.globalAlpha=o.con??.55;g.drawImage(g.canvas,0,0);g.restore();const b=B2;b.globalCompositeOperation='source-over';b.filter='blur(7px)';b.drawImage(g.canvas,0,0,b.canvas.width,b.canvas.height);b.filter='none';b.globalCompositeOperation='multiply';b.drawImage(b.canvas,0,0);b.globalCompositeOperation='source-over';g.save();g.globalCompositeOperation='screen';g.globalAlpha=o.bloom??.38;g.drawImage(b.canvas,0,0,W,H);
 if(o.grade){g.globalCompositeOperation='soft-light';g.globalAlpha=(o.ga??.35)*.9;const G=g.createLinearGradient(0,0,0,H);G.addColorStop(0,o.grade[0]);G.addColorStop(1,o.grade[1]);g.fillStyle=G;g.fillRect(0,0,W,H)}
 g.globalCompositeOperation='multiply';g.globalAlpha=1;const V=g.createRadialGradient(W/2,H*.46,H*.28,W/2,H*.48,H*.72);V.addColorStop(0,'rgba(255,255,255,1)');V.addColorStop(1,o.vig||'rgba(70,62,96,1)');g.fillStyle=V;g.fillRect(0,0,W,H);g.globalCompositeOperation='overlay';g.globalAlpha=.07;const n=Math.floor(t*24);g.drawImage(NT[n%4],0,0,W,H);g.restore()}
module.exports={W,H,PI,INK,mk,clamp,lerp,mix,ease,outC,inC,back,elast,kf,hash,noise,add,sub,mul,norm,len,dot,cross,rotX,rotY,rotZ,col,mixc,rgb,cam,look,shake,view,P,pv,clipN,trace,poly,grad,glow,line,box,LD,decal,ik,solve,walk,tube,hand,LIGHT,person,shadow,head,headPt,smooth,hull,lit,relight,beam,dust,paint,post,boil,Path2D,region,setT:t=>{T=t},L3};
