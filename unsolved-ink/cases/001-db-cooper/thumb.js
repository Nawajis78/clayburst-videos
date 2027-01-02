const K=require('./ink.js'),C=require('./cast.js'),S=require('./sets.js'),fs=require('fs');const{W,H,PI,INK,mk,look,person,glow,cam,hash,P,beam,dust}=K;
const X=require('./shots.js'),{rgb,LIGHT}=K;let g=mk();
// thumbnail for the first case
{K.setT(.6);const q=mk();cam.cy=H/2;S.fillv(q,'#050a2a','#1b3ea8','#3f7bff');glow(q,W/2,930,1000,'rgba(120,190,255,.9)',.8);const N=S.clouds('n','#8ea6dc','#3c4f8e','#121a44');for(let i=0;i<5;i++)S.cl(q,N,i,i*290-40,1560+60*(i%2),1000,.9);
 look([7,-3,-60],[0,-13.5,0],1.75);S.jet(q,{p:[-1,1.5,0],yaw:-PI/2-.35,roll:-.12,s:1,stairs:1,t:2,amb:.62,ld:[-.4,.6,-.7]});
 look([0,0,-2.35],[0,.16,0],1.9);S.light({d:[-.5,.8],key:'rgba(255,225,150,1)',ka:.42,shade:'rgba(10,14,70,1)',sa:.52,rim:'rgba(255,190,90,1)',rw:13,fa:0});
 const bb=(n,z0,z1,sd)=>{for(let i=0;i<n;i++){const xx=(hash(i*1.7+sd)-.5)*3.0;S.bill(q,[xx,(hash(i*3.9+sd)-.45)*3.2,z0+(z1-z0)*hash(i)],i*1.3,i*2,i*3,.34)}};bb(12,.8,1.8,3);
 person(q,C.cooperP,{p:[.13,-1.36,0],yaw:-.12,lean:.10,side:.10,poles:[[-.6,.2,.7],[.6,.2,.7]],hands:[[-.62,1.02,-.30],[.62,1.42,-.1]],grip:['hold','open'],noshadow:1,held:[(G,p,s,J,i,ow)=>S.sack(G,p.x+s*.02,p.y+s*.20,s*.25,ow,.12)],head:[.02,.02,.06]},{mouth:{s:.9},brow:.35,mad:.45,gl:.3,glint:'rgba(120,220,255,.95)'});
 [[-.95,.98,-.9,.4],[.98,-.50,-.95,2.2]].forEach(([X0,y,z,r])=>S.bill(q,[X0*.75,y*.6,z],r,r*2,r*3,.36));
 K.post(q,0,{ga:.01,grade:['#ffffff','#ffffff'],vig:'rgba(150,140,180,1)',con:.6,bloom:.25});S.text(q,'45 YEARS',W/2,1430,178,'#fff','Cap',40);S.text(q,'NO NAME',W/2,1605,180,'#ffe600','Cap',40);
 fs.writeFileSync('/home/claude/work/thumb-cooper.jpg',q.canvas.toBuffer('image/jpeg',92));}
