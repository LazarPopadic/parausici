/* ---------- Orah: one root, six trunks, six houses ---------- */
{
const GY=1190,WW=2720,WH=1720;
const HUSK="#a9b95e",STAIN="#23150c",SOIL="#2b1a10",KERNEL="#fdf9ec",ROOT="#86654a",LEAF="#7c9134",LEAF2="#93a549";
/* where each limb ends, how thick it is there, what it grows from (a person, or [limb, how far along]) and the direction it ends in */
const T={
 milovan1:{x:1360,y:1590,w:88},
 sava2:{x:1112,y:1482,w:54,from:"milovan1",a:-108},
 radovan2:{x:1598,y:1476,w:64,from:"milovan1",a:-72},
 stanko:{x:1146,y:1346,w:54,from:"sava2",a:-80},
 lazar3:{x:1408,y:1344,w:54,from:"radovan2",a:-112},
 simeun3:{x:1566,y:1340,w:40,from:"radovan2",a:-98},
 milan:{x:1748,y:1332,w:27,from:"radovan2",a:-104},

 jovan:{x:735,y:880,w:31,base:[1092,"stanko"],b0:-122,a:-146,w0:50},
 zivko:{x:440,y:690,w:24,from:"jovan",a:-134},
 branko:{x:246,y:492,w:12,from:"zivko",a:-112},

 milos4:{x:905,y:815,w:40,base:[1170,"stanko"],b0:-110,a:-128,w0:60},
 nedjeljko:{x:668,y:572,w:32,from:"milos4",a:-122},
 mile:{x:462,y:392,w:15,from:"nedjeljko",a:-126},
 mirko:{x:706,y:334,w:13,from:"nedjeljko",a:-76},

 sava4:{x:1080,y:800,w:43,base:[1252,"stanko"],b0:-100,a:-110,w0:70},
 djuro:{x:962,y:548,w:35,from:"sava4",a:-104},
 drago:{x:1166,y:640,w:9,from:["djuro",.24],a:-62},
 uros:{x:832,y:276,w:14,from:"djuro",a:-110},
 vojo:{x:1008,y:206,w:16,from:"djuro",a:-86},
 raso:{x:1098,y:410,w:10,from:["vojo",.14],a:-60},

 toma:{x:1364,y:822,w:47,base:[1372,"lazar3"],b0:-93,a:-90,w0:90},
 marko:{x:1222,y:984,w:9,from:["toma",.24],a:-128},
 zelen:{x:1258,y:766,w:11,from:["toma",.62],a:-114},
 mina:{x:1510,y:972,w:11,from:["toma",.24],a:-50},
 lazar5:{x:1378,y:602,w:41,from:"toma",a:-88},
 obrad:{x:1352,y:398,w:31,from:"lazar5",a:-93},
 vule:{x:1540,y:492,w:14,from:["obrad",.04],a:-58},
 milorad:{x:1262,y:300,w:10,from:["zorka",.04],a:-108,k:.92},
 zorka:{x:1356,y:264,w:20,from:"obrad",a:-86,k:1},
 zeljka:{x:1366,y:164,w:13,from:"zorka",a:-88,k:.92},
 lazar9:{x:1368,y:78,w:7,from:"zeljka",a:-90,k:1.12},

 pujo:{x:1664,y:832,w:42,base:[1490,"simeun3"],b0:-80,a:-62,w0:72},
 radosav:{x:1836,y:610,w:38,from:"pujo",a:-62},
 savic:{x:1700,y:456,w:16,from:["radosav",.8],a:-116},
 milovan6:{x:1750,y:312,w:14,from:["milun",.3],a:-108},
 milun:{x:1902,y:204,w:9,from:"radosav",a:-86},
 milisav:{x:2076,y:240,w:12,from:["milun",.4],a:-64},
 simeun6:{x:2134,y:396,w:14,from:["milun",.12],a:-50},
 miljan:{x:2184,y:552,w:14,from:"radosav",a:-30},

 jako:{x:1980,y:880,w:27,base:[1604,"milan"],b0:-60,a:-36,w0:48},
 milic:{x:2296,y:684,w:21,from:"jako",a:-42},
 blazo:{x:2488,y:496,w:9,from:"milic",a:-62,k:.8},
};
/* found by build/solve.js: where each name and each nut can stand without touching anything else */
const POS=/*POS*/{lab:{},nut:{}}/*END*/;
const cam={};let port,world,built=false,gHi,gHover,nodes={},hiId=null,anim=0;
const DEG=Math.PI/180,dir=a=>[Math.cos(a*DEG),Math.sin(a*DEG)];
const norm=v=>{const m=Math.hypot(v[0],v[1])||1;return [v[0]/m,v[1]/m]},mix=(a,b,t)=>norm([a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t]);
const pt=(a,b)=>a.toFixed(1)+" "+b.toFixed(1);
const R=rng(20231);
/* the longest names are written a little smaller */
const size=id=>{const h=HW[id]||LT[id],k=T[id].k||(h.w>220?.9:1.12);return [h.w*k,h.h*k,k]};
const LAB={},SM={};
/* a name in Latin letters takes the place of the one from the notebook: same writing line, same side, no wider */
const write=id=>{const h=ink(id),o=HW[id]||LT[id],l=LAB[id],k=size(id)[2],s=h===o?k:Math.min(k*.92,(l.w+8)/h.w),w=h.w*s,e=$(".ink",nodes[id]),y=l.y+o.b*k+(h.h-h.b)*s,[q,v]=SM[id];if(q)q.setAttribute("y",(y+20).toFixed(1));if(v)v.setAttribute("y",(y+43).toFixed(1));
  e.setAttribute("d",h.d);e.setAttribute("transform",`translate(${pt(l.an==="end"?l.x+l.w-w:l.an==="start"?l.x:l.x+(l.w-w)/2,l.y+o.b*k-h.b*s)}) scale(${s.toFixed(4)})`)};

/* one limb: a bent line with a width that swells where it leaves its parent */
function limb(p0,t0,p1,t1,w0,w1,flare=0,k0=.4,k1=.36){
  const D=Math.hypot(p1[0]-p0[0],p1[1]-p0[1]),a=[p0[0]+t0[0]*D*k0,p0[1]+t0[1]*D*k0],b=[p1[0]-t1[0]*D*k1,p1[1]-t1[1]*D*k1],n=Math.max(8,Math.round(D/10)),o=[];
  const f1=R()*6,f2=R()*6,sway=D>120?D*.011:0;
  for(let i=0;i<=n;i++){const t=i/n,u=1-t;let x=u*u*u*p0[0]+3*u*u*t*a[0]+3*u*t*t*b[0]+t*t*t*p1[0],y=u*u*u*p0[1]+3*u*u*t*a[1]+3*u*t*t*b[1]+t*t*t*p1[1];
    let dx=3*u*u*(a[0]-p0[0])+6*u*t*(b[0]-a[0])+3*t*t*(p1[0]-b[0]),dy=3*u*u*(a[1]-p0[1])+6*u*t*(b[1]-a[1])+3*t*t*(p1[1]-b[1]);const m=Math.hypot(dx,dy)||1;dx/=m;dy/=m;
    const s=Math.sin(Math.PI*t)*Math.sin(t*7+f1)*sway;x+=-dy*s;y+=dx*s;
    const w=w1+(w0-w1)*Math.pow(u,1.7)+flare*Math.exp(-t*D/52),j=.5*(1+.05*Math.sin(t*D/19+f1)+.035*Math.sin(t*D/8.5+f2));
    o.push({x,y,nx:-dy,ny:dx,w,l:w*j,r:w*(1-j)})}
  return o}
const poly=(s,a=0,b=s.length-1,g=0)=>{const l=[],r=[];for(let i=a;i<=b;i++){const p=s[i];l.push(pt(p.x+p.nx*(p.l+g),p.y+p.ny*(p.l+g)));r.push(pt(p.x-p.nx*(p.r+g),p.y-p.ny*(p.r+g)))}return "M"+l.concat(r.reverse()).join("L")+"Z"};
const LB={},ROOTS={},SL={},CUT={},RCUT={};
function build(){
  const at=(id,t)=>{const s=LB[id];return s[Math.round(t*(s.length-1))]};
  const make=id=>{if(LB[id]||ROOTS[id]||id==="milovan1")return;const n=T[id],p1=[n.x,n.y],t1=dir(n.a);
    if(n.base){const b=[n.base[0],GY+20];LB[id]=limb(b,dir(n.b0),p1,t1,n.w0,n.w,n.w0*.36,.42,.34);
      const q=T[n.base[1]];make(n.base[1]);ROOTS[id]=limb([q.x,q.y],dir(q.a),[b[0],GY-46],mix(dir(-90),dir(n.b0),.6),Math.min(q.w*.86,n.w0*1.1),n.w0*1.2,0,.42,.4);return}
    if(Array.isArray(n.from)){make(n.from[0]);const s=at(...n.from),d=norm([p1[0]-s.x,p1[1]-s.y]),tan=[s.ny,-s.nx];LB[id]=limb([s.x,s.y],mix(tan,d,.55),p1,t1,Math.min(s.w*.8,n.w*2.3),n.w);SL[id]=n.from;return}
    const q=T[n.from];make(n.from);const d=norm([p1[0]-q.x,p1[1]-q.y]),pd=n.from==="milovan1"?dir(p1[0]>q.x?-20:-160):dir(q.a);
    const s=limb([q.x,q.y],mix(pd,d,.32),p1,t1,Math.min(q.w*.94,n.w*1.9),n.w);if(n.y>GY)ROOTS[id]=s;else LB[id]=s};
  Object.keys(T).forEach(make);
  for(const i in LB)CUT[i]=cuts(LB[i]);for(const i in ROOTS)RCUT[i]=cuts(ROOTS[i])}
/* marks of the knife along the limb */
function cuts(s){const out=[],wm=s[s.length>>1].w;if(wm<8)return out;const lanes=Math.max(2,Math.round(s[0].w/8));
  for(let l=0;l<lanes;l++){const o=-.40+.8*(l+.5)/lanes+(R()-.5)*.05;let i=Math.floor(R()*8);
    while(i<s.length-4){const e=Math.min(s.length-2,i+3+Math.floor(R()*9)),lit=o<0?1:.62,a=[],b=[];
      if(s[e].w*(1-Math.abs(o)*1.6)>7){for(let k=i;k<=e;k++){const p=s[k],h=Math.sin(Math.PI*(k-i)/(e-i||1))*(.75+R()*.35)*lit*1.35,c=o*p.w;a.push(pt(p.x+p.nx*(c+h),p.y+p.ny*(c+h)));b.push(pt(p.x+p.nx*(c-h),p.y+p.ny*(c-h)))}
        out.push([i,e,"M"+a.concat(b.reverse()).join("L")+"Z"])}
      i=e+2+Math.floor(R()*(o<0?5:9))}}
  return out}
/* every piece of tree between a person and the one before: [points, cuts, from, to, under the ground] */
const pieces=id=>{const o=[],put=(s,c,a,b,u)=>s&&o.push([s,c,Math.round(a*(s.length-1)),Math.round(b*(s.length-1)),u]);
  const par=chain(id)[1],walk=(l,to)=>{if(l===par)return;if(SL[l])walk(SL[l][0],SL[l][1]);if(ROOTS[l]&&LB[l])put(ROOTS[l],RCUT[l],0,1,1);put(LB[l]||ROOTS[l],LB[l]?CUT[l]:RCUT[l],0,to,!LB[l])};walk(id,1);return o};

/* children without a limb of their own: each named child is one nut, unnamed brothers or sisters hang in a bunch */
const units=id=>P[id].kids.filter(c=>typeof c!=="string"||!T[c]).map(c=>typeof c==="string"?{id:c}:{n:c.u,s:c.s});
const ROWS=[[],[1],[2],[1,2],[1,2,1],[2,3],[1,2,3],[2,3,2],[2,3,3]],NR=13,GAP=29;
const bunch=(o,u,a,r)=>{const [c,s]=dir(a),q=[];ROWS[u.n||1].forEach((m,k)=>{for(let j=0;j<m;j++){const d=r+k*GAP*.88,v=(j-(m-1)/2)*GAP;q.push([o.x+c*d-s*v,o.y+s*d+c*v])}});return q};

/* a walnut leaf: three pairs of leaflets and a larger one at the end */
function leaf(x,y,a,z,bend=0){let d="",v="";const c0=Math.cos(a*DEG),s0=Math.sin(a*DEG),put=(px,py)=>pt(x+(px*c0-py*s0)*z,y+(px*s0+py*c0)*z);
  const lf=(ox,oy,an,l,w)=>{const c=Math.cos(an*DEG),s=Math.sin(an*DEG),q=(px,py)=>put(ox+px*c-py*s,oy+px*s+py*c);d+=`M${q(0,0)}C${q(l*.18,-w)} ${q(l*.62,-w*1.06)} ${q(l,0)}C${q(l*.62,w*1.06)} ${q(l*.18,w)} ${q(0,0)}Z`;v+=`M${q(l*.1,0)}L${q(l*.86,0)}`};
  const by=u=>bend*u*u*10;[[20,66,24,7.5],[37,58,30,9],[54,48,32,9.5]].forEach(q=>{lf(q[0],by(q[0]/60),-q[1],q[2],q[3]);lf(q[0],by(q[0]/60),q[1],q[2],q[3])});lf(62,by(1),bend*8,41,12);
  return [d,v,`M${put(0,0)}Q${put(34,0)} ${put(62,by(1))}`]}
const LEAFY={branko:9,mile:9,mirko:8,uros:9,vojo:10,raso:4,drago:3,marko:3,mina:4,zelen:4,vule:8,milorad:4,zorka:4,zeljka:5,lazar9:9,savic:8,milovan6:9,milun:8,milisav:9,simeun6:9,miljan:9,blazo:10};

const labelBox=id=>{const n=T[id],[w,h]=size(id),p=POS.lab[id]||[-w/2,-h-40];return {x:n.x+p[0],y:n.y+p[1],w,h,an:p[0]+w<=0?"end":p[0]>=0?"start":"middle"}};
function draw(){
  world.innerHTML="";const s=svg("svg",{viewBox:`0 0 ${WW} ${WH}`,width:WW,height:WH,role:"group"},world);s.style.overflow="visible";
  const f=(a,g=s)=>svg("path",a,g);
  let gl0=`-4000 ${GY}`;for(let x=-4000;x<=WW+4000;x+=19)gl0+=`L${pt(x,GY-24*Math.exp(-Math.pow((x-1340)/260,2))+(R()-.5)*6+2.5*Math.sin(x/47))}`;
  const g=`M-4000 ${WH+3000}L${gl0}L${WW+4000} ${WH+3000}Z`,defs=svg("defs",{},s);svg("path",{d:g},svg("clipPath",{id:"soil"},defs));svg("path",{d:`M-4000 -4000L${gl0}L${WW+4000} -4000Z`},svg("clipPath",{id:"air"},defs));
  const back=svg("g",{},s),lb=Object.keys(LB),rt=Object.keys(ROOTS);
  const wood=svg("g",{fill:STAIN},s);lb.forEach(i=>{f({d:poly(LB[i])},wood);svg("circle",{cx:T[i].x,cy:T[i].y,r:T[i].w/2},wood)});
  const twigs=svg("g",{fill:"none",stroke:STAIN,"stroke-width":3,"stroke-linecap":"round"},s);
  f({d:lb.map(i=>CUT[i].map(c=>c[2]).join("")).join(""),fill:HUSK});
  f({d:g,fill:SOIL});
  const under=svg("g",{"clip-path":"url(#soil)"},s);let rl="";
  for(let i=0;i<24;i++){const u=(i-11.5)/11.5,a=90-u*76+(R()-.5)*8,len=150+R()*320*(1-.3*Math.abs(u)),x0=T.milovan1.x+u*34,y0=T.milovan1.y+8;rl+=poly(limb([x0,y0],dir(90-u*46),[x0+Math.cos(a*DEG)*len*1.6,y0+Math.sin(a*DEG)*len*.6+18],dir(a),11,1.2))}
  f({d:rl,fill:"#5d4431"},under);
  const rg=svg("g",{fill:ROOT},under);rt.forEach(i=>f({d:poly(ROOTS[i])},rg));Object.keys(T).filter(i=>T[i].y>GY).forEach(i=>svg("circle",{cx:T[i].x,cy:T[i].y,r:T[i].w/2-1},rg));
  f({d:rt.map(i=>RCUT[i].map(c=>c[2]).join("")).join(""),fill:SOIL},under);
  gHover=svg("g",{fill:"none",stroke:KERNEL,"stroke-width":5,"stroke-linecap":"round","stroke-linejoin":"round"},s);
  gHi=svg("g",{},s);const front=svg("g",{},s);

  /* names and nuts keep their places; the leaves fill what is left */
  const boxes=[],nuts=[];
  for(const id in T){const l=LAB[id]=labelBox(id);boxes.push([l.x-9,l.y-8,l.x+l.w+9,l.y+l.h+(T[id].y>GY?8:HW[id]&&P[id].w.length?52:P[id].y[0]?28:8)])}
  for(const id in T)units(id).forEach((u,i)=>{const [a,r]=(POS.nut[id]||[])[i]||[-90+i*40,90],o=T[id],c=bunch(o,u,a,r);c.forEach(q=>boxes.push([q[0]-19,q[1]-19,q[0]+19,q[1]+19]));nuts.push({u,of:id,a,r,c,o})});
  const free=(x,y,r)=>boxes.every(b=>x+r<b[0]||x-r>b[2]||y+r<b[1]||y-r>b[3]);
  const A=["","",""],B=["","",""],used=[];
  const hang=(x,y,a,z,layer,pack)=>{const [c,q]=dir(a);for(const u of [24,50,78,100])if(!free(x+c*u*z,y+q*u*z,u<30?6:18*z))return 0;const mx=x+c*58*z,my=y+q*58*z;if(used.some(m=>Math.hypot(m[0]-mx,m[1]-my)<pack))return 0;used.push([mx,my]);const l=leaf(x,y,a,z,(R()-.5)*1.3);l.forEach((v,i)=>layer[i]+=v);return 1};
  for(const id in LEAFY){const n=T[id],m=LEAFY[id],s0=LB[id];let got=0;for(let k=0;k<m*26&&got<m;k++){const q=s0[Math.max(0,s0.length-1-Math.floor(Math.pow(R(),1.6)*Math.min(14,s0.length*.6)))],a=n.a+(R()-.5)*(200+k);got+=hang(q.x,q.y,a,(n.w<10&&m<6?.8:.95)+R()*.5,got%2?A:B,34)}}
  lb.forEach(id=>{const q=LB[id];if(T[id].w>34)return;for(let i=5;i<q.length-3;i+=2){if(R()<.45)continue;const p=q[i],e=R()<.5?1:-1,a=Math.atan2(p.ny*e,p.nx*e)/DEG+(R()-.5)*50-14*e*Math.sign(p.nx||1);hang(p.x+p.nx*e*p.w*.4,p.y+p.ny*e*p.w*.4,a,.8+R()*.45,R()<.5?B:A,62)}});
  [[B,LEAF2,back],[A,LEAF,front]].forEach(([l,c,to])=>{f({d:l[0],fill:c},to);f({d:l[2],stroke:c,"stroke-width":3,fill:"none"},to);f({d:l[1],stroke:HUSK,"stroke-width":1.6,fill:"none","stroke-linecap":"round"},to)});

  const gn=svg("g",{class:"nuts"},s);
  nuts.forEach(n=>{const nmd=!!n.u.id&&!P[n.u.id].nameless,un=n.o.y>GY,ln=un?ROOT:STAIN,[c,v]=dir(n.a),st=n.r-(nmd?0:GAP*.7),hx=n.o.x+c*st,hy=n.o.y+v*st,bend=(R()-.5)*16;let d=`M${pt(n.o.x,n.o.y)}Q${pt((n.o.x+hx)/2-v*bend,(n.o.y+hy)/2+c*bend)} ${pt(hx,hy)}`;n.c.forEach(q=>d+=`M${pt(hx,hy)}L${pt(q[0],q[1])}`);f({d,stroke:ln},un?under:twigs);
    const e=svg("g",{class:"nut"+(nmd?" nmd":""),"data-id":n.u.id,"data-of":n.u.id?null:n.of,"data-u":n.u.id?null:n.u.n+n.u.s},gn);
    n.c.forEach(q=>{svg("circle",{cx:q[0].toFixed(1),cy:q[1].toFixed(1),r:22,fill:"transparent"},e);svg("circle",{cx:q[0].toFixed(1),cy:q[1].toFixed(1),r:NR,fill:nmd?STAIN:un?SOIL:HUSK,stroke:ln,"stroke-width":3.2},e)});
    if(nmd){const [x,y]=n.c[0];f({d:"M0 -9.5C4 -5 -4 4 0 9.5M-6 -5.5C-3.5 -3 -7.5 3 -5 6M6 -5.5C8.5 -2 4 3 5.5 6",transform:`translate(${pt(x,y)})`,fill:"none",stroke:HUSK,"stroke-width":1.6,"stroke-linecap":"round"},e);
      const an=c>.35?"start":c<-.35?"end":"middle",h=LT[n.u.id],k=.46,w=h.w*k;["z2 ntr","z2 ntx"].forEach(cl=>f({class:cl,d:h.d,"fill-rule":"evenodd",transform:`translate(${pt(an==="start"?x+19:an==="end"?x-19-w:x-w/2,y+(an==="middle"?(v<0?-23:38):7)-h.b*k)}) scale(${k})`},e))}});

  const gs=svg("g",{class:"small"},s),gl=svg("g",{class:"names"},s);
  for(const id in T){const n=T[id],l=LAB[id],p=P[id],e=svg("g",{class:"nm"+(n.y>GY?" un":""),"data-id":id,tabindex:0,role:"button"},gl);
    svg("rect",{x:l.x-10,y:l.y-10,width:l.w+20,height:l.h+20,fill:"transparent"},e);
    f({class:"ink","fill-rule":"evenodd"},e);nodes[id]=e;
    const ax=(l.an==="end"?l.x+l.w:l.an==="start"?l.x+3:l.x+l.w/2).toFixed(1),tx=(on,c)=>on?svg("text",{class:c+(n.y>GY?" un":""),x:ax,"text-anchor":l.an,"data-id":id},gs):null;
    SM[id]=[tx(HW[id]||p.y[0],"yr z2"),tx(HW[id]&&p.w.length,"wf z2")];write(id)}
  const gh=svg("g",{class:"houses"},s);HX.forEach((x,i)=>{const e=svg("g",{"data-house":i,class:"hs",role:"img","aria-label":P[D.HOUSES[i].root].n},gh);svg("rect",{fill:"transparent"},e);f({"fill-rule":"evenodd"},e)});houses();
  words()}
const HX=[[285,405],[610,230],[1010,96],[1370,-10],[1870,110],[2400,360]];
const houses=()=>$$(".hs",world).forEach((e,i)=>{const r=D.HOUSES[i].root,h=ink(r),x=HX[i],k=P[r].n.length*54/LT[r].w*(h===LT[r]?1:1.1),b=$("rect",e),q=$("path",e);
  b.setAttribute("x",x[0]-h.w*k/2-20);b.setAttribute("y",x[1]-h.b*k-20);b.setAttribute("width",h.w*k+40);b.setAttribute("height",h.h*k+40);q.setAttribute("d",h.d);q.setAttribute("transform",`translate(${pt(x[0]-h.w*k/2,x[1]-h.b*k)}) scale(${k.toFixed(3)})`)});
function words(){if(!built)return;
  for(const id in nodes){const p=P[id],e=nodes[id],[y,w]=SM[id];e.setAttribute("aria-label",full(p)+(p.y[L]?", "+p.y[L]:""));if(y)y.textContent=[S.lat||!HW[id]?"":plain(p),p.y[L]].filter(Boolean).join(", ");if(w)w.textContent=wifeText(p)}
  $$(".nut[data-u]",world).forEach(x=>{const q=unnamed([{u:parseInt(x.dataset.u),s:x.dataset.u.slice(-1)}]);x.dataset.w=q});
  $("#olegend").innerHTML=`<span class="lg">${t("lineTo")} ${link("lazar9",L?"Lazar Popadić":"Lazara Popadića")}. </span>${t("empty")}`}
const wifeText=p=>{const w=p.w.filter(i=>!P[i].nameless).map(i=>P[i].n);return (L?"wife ":"žena ")+(w.join(", ")||(L?"(name unknown)":"(ime nepoznato)"))};

/* light up the way from Milovan to a person */
function light(id,animate){cancelAnimationFrame(anim);gHi.innerHTML="";for(const k in nodes)nodes[k].classList.remove("on","sel");if(!id)return;
  const c=chain(id).filter(i=>T[i]),parts=[];[...c].reverse().forEach(i=>{if(i!=="milovan1")pieces(i).forEach(q=>parts.push({q,i}));parts.push({c:T[i]})});
  c.forEach(i=>nodes[i].classList.add("on"));if(nodes[id])nodes[id].classList.add("sel");
  const lay=m=>{const g=svg("g",{"clip-path":`url(#${m})`},gHi);return [svg("g",{fill:KERNEL},g),svg("g",{fill:STAIN},g)]},under=lay("soil"),over=lay("air"),tot=parts.reduce((a,p)=>a+(p.q?p.q[3]-p.q[2]:0),0);
  parts.forEach(p=>{const [wood,bark]=(p.c?p.c.y>GY:p.q[4])?under:over;if(p.c)p.e=svg("circle",{cx:p.c.x,cy:p.c.y,r:p.c.w/2+.6,opacity:0},wood);else{p.e=svg("path",{d:""},wood);p.b=svg("path",{d:""},bark)}});
  const put=(p,to)=>{const [q,cu,a]=p.q;p.e.setAttribute("d",poly(q,a,to,.8));p.b.setAttribute("d",cu.filter(x=>x[0]>=a&&x[1]<=to).map(x=>x[2]).join(""))};
  const all=()=>parts.forEach(p=>p.c?p.e.setAttribute("opacity",1):put(p,p.q[3]));
  if(!animate||calm.matches||document.hidden){all();return}
  const t0=performance.now(),ms=clamp(tot*7,500,1900);let k=0;const step=n=>{const u=easeIO(clamp((n-t0)/ms,0,1));let left=u*tot;for(let j=0;j<parts.length;j++){const p=parts[j];if(p.c){if(left>0&&j<=k+1)p.e.setAttribute("opacity",1);continue}const len=p.q[3]-p.q[2];if(left<=1)break;if(j>=k){put(p,p.q[2]+Math.min(len,Math.floor(left)));k=j}left-=len}if(u<1)anim=requestAnimationFrame(step);else all()};anim=requestAnimationFrame(step)}
function hover(id){gHover.innerHTML="";if(!id||id===hiId||!T[id])return;let d="";chain(id).filter(i=>T[i]&&i!=="milovan1").forEach(i=>pieces(i).forEach(([s,,a,b])=>d+="M"+s.slice(a,b+1).map(p=>pt(p.x,p.y)).join("L")));svg("path",{d},gHover)}

const room=()=>port.clientWidth-(small()||!S.sel?0:panel.offsetWidth||440);
/* how large the whole tree is, and where it stands: clear of the buttons below its root and of the words beside its highest name */
const XL=50,XR=2706,XM=(XL+XR)/2,wide=(w,m)=>(w-2*m)/(XR-XL);
let spk="",sp=null,at="";
function spot(){const w=room(),h=port.clientHeight,key=[w,h,L,S.lat].join();if(key===spk)return sp;spk=key;
  if(small()){const k=flat()?clamp((h-172)/1330,.1,.3):Math.min(wide(w,9),h/(WH+22));return sp=[k,flat()?66:(h-WH*k)*.42]}
  const k0=Math.min(wide(w,16),(h-(h<560?70:0))/(WH+22)),bar=$(".looks"),side=parseFloat(getComputedStyle($("#top")).paddingRight)+$(".tools").offsetWidth;let k=k0,y=h-WH*k;
  if(h>=560){const top=w/2+(1548-XM)*k>w-side-10?54:6;
    if(w/2-(XM-1083)*k<bar.offsetWidth+6){const low=h-bar.offsetHeight-6;k=Math.min(k0,Math.max((low-top)/1637,.302));y=Math.min(h-WH*k,low-1637*k)}
    y=Math.max(y,top)}
  return sp=[k,y]}
const fit=()=>spot()[0],pose=()=>[cam.c.x,cam.c.y,cam.c.k].map(v=>v.toFixed(2)).join();
function whole(ms=700){const w=room(),[k,y]=spot();cam.c.fly(w/2-XM*k,y,k,ms)}
/* on a phone or tablet held upright, start with the middle trunk at full height, from Lazar Popadić's name down to Milovan's */
function home(ms=700){const w=room(),h=port.clientHeight;if(w<h&&!S.sel){const k=clamp((h-180)/1708,.32,w/660);cam.c.fly(w/2-1366*k,72-4*k,k,ms)}else whole(ms)}
function goto(id,ms=850){const g=T[chain(id).find(i=>T[i])],w=room(),h=port.clientHeight,k=clamp(Math.max(cam.c.k,small()?.78:Math.max(fit()*1.35,.8)),.2,1.5);cam.c.fly(w/2-g.x*k,h*.52-g.y*k,k,ms)}
VIEWS.orah={
  show(){port=$("#v-orah .port");world=$("#v-orah .world");
    if(!built){build();built=true;draw();
      cam.c=Camera(port,world,{bounds:k=>{const w=room(),h=port.clientHeight;return [Math.min(w*.5-WW*k,(w-WW*k)/2),Math.max(w*.5,(w-WW*k)/2),Math.min(h*.6-WH*k,h-WH*k),Math.max(h*.45,0)]},
        change:c=>{const z=c.k<.3?0:c.k<.74?1:2;if(world.dataset.z!==""+z)world.dataset.z=z;root.classList.toggle("away",c.k>fit()*1.04&&S.look==="orah");root.classList.toggle("soil",GY*c.k+c.y<port.clientHeight-84)},
        tap:(x,y,tg,k)=>{const h=tg.closest&&tg.closest("[data-house]");if(h){const a=[[500,680],[700,560],[1030,480],[1370,520],[1880,480],[2220,700]][+h.dataset.house],kk=small()?.6:.8;cam.c.fly(port.clientWidth/2-a[0]*kk,port.clientHeight*.5-a[1]*kk,kk,800);return}
          const e=tg.closest&&tg.closest("[data-id],[data-of]");let id=e&&(e.dataset.id||e.dataset.of);
          if(!id&&k>=.3){let best=34/k;for(const i in T){const d=Math.hypot(T[i].x-x,T[i].y-y);if(d<best){best=d;id=i}}}
          if(id)openPerson(id);else if(S.sel&&!small())closePerson()}});
      cam.c.min=.12;cam.c.max=2.4;
      port.addEventListener("pointerover",e=>{if(e.pointerType==="touch")return;const n=e.target.closest&&e.target.closest(".nm");hover(n?n.dataset.id:null)});
      port.addEventListener("keydown",e=>{const n=e.target.closest(".nm");if(n&&(e.key==="Enter"||e.key===" ")){e.preventDefault();openPerson(n.dataset.id)}});
      port.addEventListener("focusin",e=>{const n=e.target.closest(".nm");if(!n||!n.matches(":focus-visible"))return;const p=T[n.dataset.id],c=cam.c,X=p.x*c.k+c.x,Y=p.y*c.k+c.y,w=room(),h=port.clientHeight;if(X<80||X>w-80||Y<90||Y>h-60)c.fly(w/2-p.x*c.k,h/2-p.y*c.k,c.k,350)});
      home(0);light(hiId=S.sel||"lazar9",true)}
    else light(hiId=S.sel||"lazar9",false);
    S.sel?goto(S.sel,0):home(0);
    /* the widths of the words are known only once their typeface has come */
    at=pose();document.fonts&&document.fonts.ready.then(()=>{if(S.look==="orah"&&!S.sel&&pose()===at){spk="";home(0);at=pose()}})},
  select(id,fly){hiId=id||"lazar9";light(hiId,true);if(id&&fly)goto(id);else if(!id&&fly&&!small())whole(800)},
  lang:words,script(){if(built){for(const id in nodes)write(id);houses();words()}},resize(){S.sel?goto(S.sel,0):home(0)},home,whole,
  zoom(f){cam.c.zoomAt(room()/2,port.clientHeight/2,f,260)}};
/*DEV*/
}
