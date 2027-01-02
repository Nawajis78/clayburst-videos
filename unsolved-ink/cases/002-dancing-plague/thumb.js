const K=require('./ink.js'),C=require('./cast.js'),S=require('./sets.js'),O=require('./old.js'),D=require('./dance.js'),fs=require('fs');const{W,H,PI,look,person,glow,P,hash}=K;
// thumbnail case 002: she cannot stop, hundreds behind her, the red shoe flies at us
K.setT(.6);K.cam.cy=H/2;const g=K.mk();O.mood('dusk',{d:[-.55,.75],key:'rgba(255,214,140,1)',ka:.50,sa:.42,rim:'rgba(255,200,90,1)',rw:13,fa:0});
look([0,2.0,-3.2],[0,1.2,4],1.5,.05);O.square(g,1,{cx:-3.6});glow(g,W/2,760,900,'rgba(255,150,70,.9)',.75);O.crowd(g,.3,'dusk',O.spread(46,-4.6,4.6,2.2,12.5,8));glow(g,W/2,900,760,'rgba(255,190,90,.6)',.5);
look([0,1.10,-1.72],[0,.93,0],1.62,-.07);person(g,{...C.trof,shoe:'#ff2a22'},{p:[0,-.10,0],yaw:.06,hip:.80,lean:.02,side:.07,hands:[[-.36,1.50,-.12],[.38,1.54,-.10]],grip:['open','open'],feet:[[-.12,.05,0],[.34,.62,-.62]],fa:[0,-.7],sw:[-.14,-.05],flare:.7,head:[.02,.02,.09],noshadow:1},{wide:1.4,brow:.42,mad:-1.35,mouth:{o:1.35,w:.5},look:[0,0]});
O.end(g,1,{n:40,post:{ga:.12,bloom:.25,vig:'rgba(120,96,150,1)',con:.6}});S.text(g,'NO MUSIC.',W/2,1430,163,'#fff','Cap',40);S.text(g,"CAN'T STOP",W/2,1605,147,'#ffe600','Cap',40);
fs.writeFileSync('/home/claude/work/thumb-dance.jpg',g.canvas.toBuffer('image/jpeg',92));
