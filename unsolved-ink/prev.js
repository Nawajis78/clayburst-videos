// node prev.js name:t:d ... -> /tmp/o/p_*.jpg (540 wide)
const K=require('./ink.js'),X=require('./shots.js'),fs=require('fs');const g=K.mk();
for(const a of process.argv.slice(2)){const[n,t,d]=a.split(':');const t0=Date.now();g.globalCompositeOperation='source-over';g.globalAlpha=1;g.filter='none';K.setT(+t);K.cam.cy=K.H/2;try{X[n](g,+t,+d,()=>.6)}catch(e){console.log(n,e.stack.split('\n').slice(0,3).join('|'));continue}const s=K.mk(540,960);s.drawImage(g.canvas,0,0,540,960);fs.writeFileSync(`/tmp/o/p_${n}_${t}.jpg`,s.canvas.toBuffer('image/jpeg',90));console.log(n,t,Date.now()-t0,'ms')}
