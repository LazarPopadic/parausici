/* ---------- Godovi: a ring for every year, a line for every life ---------- */
{
const Y0=1735,Y1=2023,FADE=13;
/* [angle of the life line, last year he is known to be alive where no death is recorded]. Angle 0 is the way down to Lazar Popadić.
   On each side of a father the later sons stand nearer to him, so no birth crosses a brother's life. */
const A={milovan1:[-40,1768],sava2:[-104,1800],radovan2:[22,1813],stanko:[-90,1838],lazar3:[0,1849],simeun3:[104,1845],milan:[49,1848],
 jovan:[-146],milos4:[-108,1873],sava4:[-68],marko:[-43],zelen:[-25,1879],toma:[12],mina:[-13],pujo:[114],jako:[40],
 zivko:[-155.5],nedjeljko:[-118],djuro:[-80,1914],drago:[-59],lazar5:[0],radosav:[104],milic:[49],
 branko:[-146],mile:[-132],mirko:[-108,1995],uros:[-97],vojo:[-88],raso:[-73],obrad:[12],vule:[-13,1995],
 savic:[77],milovan6:[134],milun:[86],milisav:[124,1950],simeun6:[95],miljan:[113.5],blazo:[58.5],milorad:[23.5],
 veljko:[-165],rajko_z:[-160.5],rajko_n:[-112.6],mirko_l:[-6.5],luka:[17],zlatana_o:[17],manja:[-34,1890]};
const BARK=["zorka","zeljka","lazar9"],TINY=new Set(["veljko","rajko_z","rajko_n","mirko_l","luka","zlatana_o","manja"]),IDS=Object.keys(A).filter(i=>P[i]&&P[i].b);
const end=i=>P[i].d||A[i][1],known=i=>!!P[i].d;
let host,cv,ctx,sv,rotor,tex=null,texR=0,built=false,raf=0,spin=0,grown=false,tw=null,moving=0,out,txt,range;
const G={cx:0,cy:0,R:0,rot:0,y:Y1},EL={},ST={};
const rnd=rng(3),ph=[...Array(7)].map(()=>rnd()*6.283),RAD=Math.PI/180;
const wob=(a,u)=>1+.018*Math.sin(a*2+ph[0])+.012*Math.sin(a*3+ph[1])+.007*Math.sin(a*5+ph[2]+u*2.4)+.004*Math.sin(a*9+ph[3]+u*6);
const share=y=>.035+.965*(y-Y0)/(Y1-Y0);
const rr=(y,deg)=>{const u=share(y);return u*G.R*wob(deg*RAD,u)};
const at=(y,deg)=>{const r=rr(y,deg);return (Math.cos(deg*RAD)*r).toFixed(1)+" "+(Math.sin(deg*RAD)*r).toFixed(1)};
const barkW=y=>Math.max(G.R,430)*(.008+.042*share(y));
const norm=d=>((d+180)%360+360)%360-180;

/* the wood: lines, tones and cracks are drawn once and then only turned.
   Where the three names stand, the bark is a little thicker and calmer, so that no letter hangs over its edge */
const calmBark=a=>{const v=clamp((43-Math.abs(norm(a/RAD-A.obrad[0])))/12,0,1);return v*v*(3-2*v)};
function ring(c,R,u,grow=0,rough=0){c.beginPath();const n=rough?620:240;for(let i=0;i<=n;i++){const a=i/n*6.28319,v=rough?calmBark(a):0,q=u*R*wob(a,u)+(rough?grow*(1+.17*v+(1-.8*v)*(.2*Math.sin(a*17+2*Math.sin(a*5))+.12*Math.sin(a*41+3*Math.sin(a*3))+.09*Math.sin(a*83+2*Math.sin(a*7))-.16*Math.pow(Math.max(0,Math.sin(a*29+4*Math.sin(a*2)+1)),8))):0);c.lineTo(Math.cos(a)*q,Math.sin(a)*q)}c.closePath()}
function texture(){const d=Math.min(2,devicePixelRatio||1),R=G.R,S=Math.ceil(R*1.05);if(tex&&texR===R)return;texR=R;tex=document.createElement("canvas");tex.width=tex.height=S*2*d;const c=tex.getContext("2d");c.scale(d,d);c.translate(S,S);tex.S=S;const w=R/(Y1-Y0);const r=rng(11);
  for(let y=Y0;y<Y1;y++){const u=share(y+.5),n=r()-.5;ring(c,R,u);c.lineWidth=w*1.15;c.strokeStyle=n>0?`rgba(255,226,180,${(n*.17).toFixed(3)})`:`rgba(20,8,2,${(-n*.3).toFixed(3)})`;c.stroke()}
  for(let y=Y0+1;y<=Y1;y++){ring(c,R,share(y));const ten=y%10===0;c.lineWidth=ten?1.25:.7;c.strokeStyle=ten?"rgba(22,10,4,.62)":`rgba(26,13,6,${(.13+r()*.16).toFixed(3)})`;c.stroke()}
  c.lineWidth=.8;for(let i=0;i<1500;i++){const a=r()*6.283,u=Math.sqrt(r()),l=.01+r()*.035;c.beginPath();c.moveTo(Math.cos(a)*u*R,Math.sin(a)*u*R);c.lineTo(Math.cos(a)*(u-l)*R,Math.sin(a)*(u-l)*R);c.strokeStyle=r()<.5?"rgba(255,228,190,.10)":"rgba(18,8,3,.16)";c.stroke()}
  for(const [a,u0,u1] of [[2.72,.06,.52],[2.95,.62,.93],[-1.42,.05,.2],[1.2,.03,.2],[2.62,.3,.8]]){c.beginPath();let b=a;const l=[],m=[];for(let u=u0;u<=u1;u+=.02){b+=(r()-.5)*.014;const h=2.4*Math.sin(Math.PI*(u-u0)/(u1-u0));l.push([Math.cos(b)*u*R-Math.sin(b)*h,Math.sin(b)*u*R+Math.cos(b)*h]);m.push([Math.cos(b)*u*R+Math.sin(b)*h,Math.sin(b)*u*R-Math.cos(b)*h])}l.concat(m.reverse()).forEach(p=>c.lineTo(p[0],p[1]));c.closePath();c.fillStyle="rgba(24,11,5,.72)";c.fill()}}
function wood(){const d=Math.min(2,devicePixelRatio||1),w=host.clientWidth,h=host.clientHeight;if(cv.width!==Math.round(w*d)||cv.height!==Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d)}
  const u=share(G.y),q=u*G.R;ctx.setTransform(d,0,0,d,0,0);ctx.clearRect(0,0,w,h);ctx.save();ctx.translate(G.cx,G.cy);ctx.rotate(G.rot*RAD);
  ring(ctx,G.R,u,barkW(G.y),1);ctx.fillStyle="#2a1a11";ctx.fill();ring(ctx,G.R,u);ctx.save();ctx.clip();
  const g=ctx.createRadialGradient(0,0,0,0,0,q*1.03);g.addColorStop(0,"#4a2d1d");g.addColorStop(.72,"#724a30");g.addColorStop(.78,"#a97b53");g.addColorStop(1,"#c0946a");ctx.fillStyle=g;ctx.fillRect(-q*1.1,-q*1.1,q*2.2,q*2.2);
  ctx.drawImage(tex,-tex.S,-tex.S,tex.S*2,tex.S*2);ctx.restore();ctx.restore()}

/* what a life looks like in a given year */
function lifePath(i){const [a]=A[i],b=P[i].b,e=Math.min(end(i),G.y);if(G.y<b)return "";let d="";const f=P[i].f;
  if(f&&A[f]){const a0=A[f][0],n=Math.max(2,Math.ceil(Math.abs(a-a0)/3));for(let k=0;k<=n;k++)d+=(k?"L":"M")+at(b,a0+(a-a0)*k/n);if(e>b)d+="L"+at(e,a)}else d=`M${at(b,a)}L${at(Math.max(e,b+.6),a)}`;return d}
const kk=()=>clamp(G.R*.00098,G.R<370?.4:.46,.72);
/* where along its life, and on which side, a name can stand without crossing a birth, another life or another name.
   Angle against year is a flat sheet, so all of this is boxes and straight lines. */
const SPOT={};
function spots(){const K=kk(),R=G.R,py=R*.965/(Y1-Y0),box=(i,sd,s)=>{const e=EL[i],a=A[i][0],w=e.wy,h=e.ink.h*K*e.s+5,da=h/(share(s+w/2)*R)/RAD;return sd<0?[a-da,a-.3,s,s+w]:[a+.3,a+da,s,s+w]};
  IDS.forEach(i=>{const e=EL[i];e.wy=e.ink.w*K*e.s/py;SPOT[i]={sd:-1,s:P[i].b+2.5};SPOT[i].b=box(i,-1,SPOT[i].s)});
  const cost=(i,q)=>{let c=0;for(const j of IDS){const [aj]=A[j],bj=P[j].b,f=P[j].f&&A[P[j].f];if(j!==i&&aj>q[0]&&aj<q[1]){const o=Math.min(q[3],end(j)+(known(j)?1:FADE))-Math.max(q[2],bj-1);if(o>0)c+=3+o*.5}
      if(f&&bj>q[2]-1.5&&bj<q[3]+1.5){const o=Math.min(q[1],Math.max(f[0],aj))-Math.max(q[0],Math.min(f[0],aj));if(o>0)c+=4+o*.4}
      if(j!==i){const b=SPOT[j].b,o=Math.min(q[1],b[1])-Math.max(q[0],b[0]),y=Math.min(q[3],b[3])-Math.max(q[2],b[2]);if(o>0&&y>0)c+=3+o*y*.12}}
    return c+(q[2]-P[i].b)*.03+Math.max(0,q[3]-end(i)-(known(i)?0:FADE))*.07+Math.max(0,q[3]-Y1+4)*3};
  for(let n=0;n<7;n++)IDS.forEach(i=>{let best=1e9;const b=P[i].b,w=EL[i].wy,to=Math.max(b+2.5,end(i)-w+16);for(const sd of [-1,1])for(let s=b+2.5;s<=to;s+=1.5){const q=box(i,sd,s),c=cost(i,q);if(c<best-1e-6){best=c;SPOT[i]={sd,s,b:q,c}}}})}
function build(){host.innerHTML=`<canvas></canvas><svg role="group"></svg><div class="gtext"><output for="gyear"></output><div class="gr"><input id="gyear" type="range" min="${Y0}" max="${Y1}" step="1" value="${Y1}"><svg viewBox="0 0 288 10" preserveAspectRatio="none" aria-hidden="true"></svg></div><div class="gstep"><button type="button" data-ev="-1"></button><button type="button" data-ev="1"></button></div><p></p></div>`;
  cv=$("canvas",host);ctx=cv.getContext("2d");sv=$("svg",host);out=$("output",host);txt=$(".gtext p",host);range=$("#gyear");
  $(".gr svg",host).innerHTML=D.E.map(e=>`<path d="M${e.y-Y0} 0V10"/>`).join("");
  rotor=svg("g",{},sv);const low=svg("g",{class:"rc"},rotor),mid=svg("g",{class:"rls"},rotor),top=svg("g",{},rotor);
  IDS.forEach(i=>{EL[i]={c:svg("path",{},low),l:svg("path",{class:"rl"+(TINY.has(i)?" tiny":"")},mid),t:known(i)?null:svg("path",{class:"rl tail"},mid)};ST[i]={r:0,o:0}});
  EL.lead=svg("path",{class:"rl tail on"},mid);
  for(const y of [1750,1800,1850,1900,1950,2000]){const e=svg("text",{class:"ry","text-anchor":"middle"},top);e.textContent=y;(EL.years=EL.years||[]).push([y,e])}
  IDS.forEach(i=>{const g=svg("g",{class:"rn"+(TINY.has(i)?" tiny":""),"data-id":i,tabindex:0,role:"button"},top);EL[i].g=g;EL[i].hit=svg("rect",{fill:"transparent",x:-8,y:-6},g);EL[i].p=svg("path",{"fill-rule":"evenodd"},g)});
  BARK.forEach(i=>{const g=svg("g",{class:"rn bark","data-id":i,tabindex:0,role:"button"},top);EL[i]={g,hit:svg("path",{class:"bh"},g),p:svg("path",{"fill-rule":"evenodd"},g),pts:points(LT[i==="zeljka"?"zeljka1":i])}});
  pens();
  events()}
/* the drawing of every name, in the script chosen now; the places along the lives are then looked for again */
function pens(){IDS.forEach(i=>{const e=EL[i],h=e.ink=ink(i);e.s=(h.w>220?.8:1)*(h===HW[i]?1:.9)*(TINY.has(i)?.68:1);e.p.setAttribute("d",h.d);e.hit.setAttribute("width",h.w+16);e.hit.setAttribute("height",h.h+12)});marks.R=0;marks.key=""}
/* names on the bark follow its curve: every point of the outline is carried over to the arc */
const points=h=>({w:h.w,b:h.b,l:h.d.split("M").slice(1).map(s=>{const v=s.match(/-?(?:\d+\.?\d*|\.\d+)/g).map(Number);let [x,y]=v;const o=[[x,y]];for(let i=2;i+3<v.length;i+=4){o.push([x+v[i],y+v[i+1]],[x+v[i+2],y+v[i+3]]);x+=v[i+2];y+=v[i+3]}return o})});
const bend=(n,k,s0,a0,dn)=>{const e=dn?-1:1,mid=barkW(Y1)*.5,R1=G.R+mid,q=([x,y])=>{const a=a0+e*(s0+x*k)/R1/RAD,r=rr(Y1,a)+mid+e*(n.b-y-16)*k;return (Math.cos(a*RAD)*r).toFixed(1)+" "+(Math.sin(a*RAD)*r).toFixed(1)};
  return n.l.map(o=>{let d="M"+q(o[0]);for(let i=1;i<o.length;i+=2)d+="Q"+q(o[i])+" "+q(o[i+1]);return d+"Z"}).join("")};
/* place everything for the year and the turn on screen now */
function frame(now){raf=0;let more=false;
  if(tw){const u=clamp((now-tw.t0)/tw.ms,0,1),e=tw.lin?u:easeIO(u);for(const k in tw.to)G[k]=tw.from[k]+(tw.to[k]-tw.from[k])*e;if(u<1)more=true;else{const f=tw.done;tw=null;f&&f()}}
  if(spin){G.rot+=spin*Math.min(34,now-(frame.last||now));spin*=Math.pow(.9952,Math.min(34,now-(frame.last||now)));if(Math.abs(spin)<.003)spin=0;else more=true}
  frame.last=now;texture();wood();if(marks(now))more=true;readout();
  if(more||tw||spin)ask();else frame.last=0}
const ask=()=>{if(!raf)raf=requestAnimationFrame(frame)};
function marks(){const y=G.y,yi=Math.round(y),K=kk(),R=G.R;let more=false;rotor.setAttribute("transform",`translate(${G.cx.toFixed(1)} ${G.cy.toFixed(1)}) rotate(${G.rot.toFixed(2)})`);
  const key=y+"/"+R;const redo=marks.key!==key;marks.key=key;if(marks.R!==R){marks.R=R;spots()}
  IDS.forEach(i=>{const e=EL[i],p=P[i],[a]=A[i],born=y>=p.b,last=end(i),alive=born&&y<last&&y<Y1;
    if(redo){const d=lifePath(i);e.l.setAttribute("d",d);e.c.setAttribute("d",d);if(e.t)e.t.setAttribute("d",y>last?`M${at(last,a)}L${at(Math.min(y,last+FADE),a)}`:"");const gone=!alive&&y<Y1;e.l.classList.toggle("gone",gone);e.g.classList.toggle("gone",gone);e.g.style.display=born?"":"none"}
    if(!born){ST[i].r=0;return}
    const s=K*e.s,w=e.ink.w*s,h=e.ink.h*s;
    const sp=SPOT[i],inside=!alive&&(y>=Y1||y>=sp.s+e.wy-1),rt=inside?rr(sp.s,a):rr(y,a)+barkW(y)*1.3+5,ot=inside?1:0,st=ST[i];if(e.in!==inside){e.in=inside;e.g.classList.toggle("out",!inside)}
    if(!st.r||calm.matches||frame.jump){st.r=rt;st.o=ot}else{const k=.2;if(!inside&&st.o<.02)st.r=rt;else{st.r+=(rt-st.r)*k}st.o+=(ot-st.o)*k;if(Math.abs(st.r-rt)>.4||Math.abs(st.o-ot)>.01)more=true}
    const flip=Math.cos((a+G.rot)*RAD)<0,above=(sp.sd<0)!==flip,base=-h/2,side=above?-h*.92-3:3;
    const ty=base+(side-base)*st.o;
    e.g.setAttribute("transform",`rotate(${flip?a+180:a}) translate(${(flip?-(st.r+w):st.r).toFixed(1)} ${ty.toFixed(1)}) scale(${s.toFixed(4)})`)});
  frame.jump=false;
  EL.years.forEach(([v,e])=>{e.style.display=v<=y?"":"none";if(v<=y){const a=166;e.setAttribute("transform",`rotate(${a}) translate(${rr(v,a).toFixed(1)} 0) rotate(${(-a-G.rot).toFixed(2)}) translate(0 5)`)}});
  /* no year is recorded for these three, so they stand on the bark */
  const full=y>=Y1-.01,ob=A.obrad[0],dn=Math.sin((ob+G.rot)*RAD)>.05;EL.lead.setAttribute("d",full?`M${at(P.obrad.d,ob)}L${at(Y1,ob)}`:"");
  if(full){if(redo||marks.dn!==dn){marks.dn=dn;const k=barkW(Y1)/84,a0=ob+(dn?3:-3);let x=0;
      BARK.forEach(i=>{const e=EL[i],w=e.pts.w*k,s=dn?-1:1,R1=G.R+barkW(Y1)*.5;e.p.setAttribute("d",bend(e.pts,k,x,a0,dn));let d="";for(let j=0;j<=8;j++){const a=a0+s*(x-5+(w+10)*j/8)/R1/RAD;d+=(j?"L":"M")+(Math.cos(a*RAD)*(rr(Y1,a)+barkW(Y1)*.5)).toFixed(1)+" "+(Math.sin(a*RAD)*(rr(Y1,a)+barkW(Y1)*.5)).toFixed(1)}e.hit.setAttribute("d",d);e.hit.style.strokeWidth=(barkW(Y1)*1.25).toFixed(1);x+=w+barkW(Y1)*.8})}
    BARK.forEach(i=>EL[i].g.style.display="")}
  else BARK.forEach(i=>EL[i].g.style.display="none");
  return more}
function events(){sv.addEventListener("pointerdown",e=>{if(e.button)return;tw&&!tw.to.y&&(tw=null);spin=0;const r=host.getBoundingClientRect();drag={id:e.pointerId,a:Math.atan2(e.clientY-r.top-G.cy,e.clientX-r.left-G.cx)/RAD,m:0,x:e.clientX,y:e.clientY,t:e.timeStamp,v:0,to:e.target}});
  let drag=null;
  sv.addEventListener("pointermove",e=>{if(!drag||e.pointerId!==drag.id)return;drag.m+=Math.hypot(e.clientX-drag.x,e.clientY-drag.y);drag.x=e.clientX;drag.y=e.clientY;const r=host.getBoundingClientRect(),dx=e.clientX-r.left-G.cx,dy=e.clientY-r.top-G.cy,a=Math.atan2(dy,dx)/RAD,d=norm(a-drag.a);drag.a=a;if(drag.m<7)return;if(!sv.hasPointerCapture(e.pointerId))try{sv.setPointerCapture(e.pointerId)}catch(_){}
    sv.classList.add("drag");const k=Math.min(1,Math.hypot(dx,dy)/(G.R*.18)),dt=Math.max(1,e.timeStamp-drag.t);G.rot+=d*k;drag.v=.6*(d*k/dt)+.4*drag.v;drag.t=e.timeStamp;ask()});
  const up=e=>{if(!drag||e.pointerId!==drag.id)return;sv.classList.remove("drag");const d=drag;drag=null;if(d.m<7){if(e.type==="pointerup"){const n=d.to.closest(".rn");if(n)openPerson(n.dataset.id);else if(S.sel&&!small())closePerson()}return}if(e.timeStamp-d.t<60&&!calm.matches){spin=clamp(d.v,-.5,.5);ask()}};
  sv.addEventListener("pointerup",up);sv.addEventListener("pointercancel",up);
  sv.addEventListener("wheel",e=>{e.preventDefault();G.rot+=clamp(e.deltaY+e.deltaX,-120,120)*.06;ask()},{passive:false});
  sv.addEventListener("keydown",e=>{const n=e.target.closest(".rn");if(n&&(e.key==="Enter"||e.key===" ")){e.preventDefault();openPerson(n.dataset.id)}});
  sv.addEventListener("focusin",e=>{const n=e.target.closest(".rn");if(n&&n.matches(":focus-visible")&&!S.sel)turn(n.dataset.id,450)});
  range.addEventListener("input",()=>{stop();G.y=+range.value;ask()});
  host.addEventListener("click",e=>{const b=e.target.closest("[data-ev]");if(!b)return;const y=Math.round(G.y),l=D.E.map(x=>x.y),n=+b.dataset.ev<0?l.filter(v=>v<y).pop():l.find(v=>v>y);if(n==null)return;year(n)})}
const stop=()=>{tw=null;spin=0;grown=true;host.classList.remove("growing")};
function year(y){stop();const d=Math.abs(y-G.y);go({y},clamp(d*22,350,1500))}
function go(to,ms,done,lin){for(const k in to)if(to[k]==null)delete to[k];if(tw)Object.assign(G,tw.to.y!=null&&to.y==null?{y:tw.to.y}:{});if(calm.matches||ms<=0||document.hidden){Object.assign(G,to);frame.jump=true;tw=null;done&&done();ask();return}const from={};for(const k in to)from[k]=G[k];tw={t0:performance.now(),ms,from,to,done,lin};ask()}
/* the year, and what the notebook says about it */
function readout(){const y=Math.round(G.y);if(readout.k===y+"/"+L)return;readout.k=y+"/"+L;out.textContent=y;if(+range.value!==y)range.value=y;range.setAttribute("aria-valuetext",y);
  const l=D.E.map(e=>e.y),pv=l.filter(v=>v<y).pop(),nx=l.find(v=>v>y),[a,b]=$$("[data-ev]",host);a.innerHTML=pv?"← "+pv:"";a.disabled=!pv;b.innerHTML=nx?nx+" →":"";b.disabled=!nx;a.setAttribute("aria-label",pv?t("evPrev")+", "+pv:t("evPrev"));b.setAttribute("aria-label",nx?t("evNext")+", "+nx:t("evNext"));
  const ev=D.E.find(e=>e.y===y);if(ev){txt.innerHTML=esc(ev.t[L]);return}
  const list=q=>q.map(i=>link(i)).join(", "),born=IDS.filter(i=>P[i].b===y&&/^\d{4}/.test(P[i].y[0])),died=IDS.filter(i=>P[i].d===y&&!P[i].y[0].includes("/")&&!/– oko/.test(P[i].y[0])),o=[];
  if(born.length)o.push((L?(born.length>1?"Born: ":"Born: "):"Rođeni: ".replace("i:",born.length>1?"i:":":")).replace("Rođen:",P[born[0]].sex==="f"?"Rođena:":"Rođen:")+list(born)+".");
  if(died.length)o.push((L?"Died: ":died.length>1?"Umrli: ":P[died[0]].sex==="f"?"Umrla: ":"Umro: ")+list(died)+".");
  if(!o.length){const pe=D.E.filter(e=>e.y<y).pop();if(pe)o.push(`<span class="dim">${pe.lab?pe.lab[L]:pe.y}. ${esc(pe.t[L])}</span>`)}
  txt.innerHTML=o.join("<br>")}

/* wide: the disc stands beside the text. Upright phone or tablet: a quarter of it, with its heart in the lower left corner, so the names on the bark stay in view.
   Phone on its side: also a quarter, between the text and the right edge, and the way to Lazar Popadić runs to the right */
const place=id=>{const w=host.clientWidth,h=host.clientHeight;let o;
  if(tall()){const cy=h-$(".looks").offsetHeight-$(".gtext",host).offsetHeight-30;o={R:Math.round(clamp((cy-(small()?70:88))/1.05,300,w*1.25)),cx:Math.max(w*.185,small()?84:0),cy}}
  else if(flat()){const cx=$(".gtext",host).offsetWidth+w*.035,cy=h-(small()?$(".looks").offsetHeight:0)-22;o={R:Math.round(clamp(w-cx-36,240,620)),cx,cy}}
  else{const R=Math.round(Math.min(h*.62,(w-360)*.72));o={R,cx:Math.max(366+R*1.06,w*.5),cy:Math.max(R*1.1+66,h*.5)}}
  if(!id||small())return o;
  const R=o.R,av=w-(panel.offsetWidth||440);if(BARK.includes(id))return {R,cx:av*.5,cy:R*1.05+86};
  const u=share((P[id].b+end(id))/2);return {R,cx:Math.max(av*.56-u*R,av-R*1.45),cy:h*.52}};
const onDisc=id=>{if(A[id]&&P[id].b||BARK.includes(id))return id;return chain(id).find(i=>A[i]||BARK.includes(i))};
const angle=(id,sel)=>{if(BARK.includes(id))return small()?rest():sel?-90-A.obrad[0]-10:null;return -A[id][0]-(small()?flat()?25:55:0)};
function turn(id,ms=900){const i=onDisc(id),a=angle(i,true);go({rot:a==null?null:G.rot+norm(a-G.rot)},ms)}
function lit(id){const c=new Set(chain(id||"lazar9"));IDS.forEach(i=>{EL[i].l.classList.toggle("on",c.has(i));EL[i].c.classList.toggle("on",c.has(i));EL[i].g.classList.toggle("on",c.has(i));if(EL[i].t)EL[i].t.classList.toggle("on",c.has(i))});EL.lead.style.display=c.has("zorka")?"":"none";BARK.forEach(i=>EL[i].g.classList.toggle("on",c.has(i)));
  const m=$(".rls",sv);IDS.filter(i=>c.has(i)).forEach(i=>m.appendChild(EL[i].l))}
const rest=()=>tall()?-88:flat()?-37:-160;
function names(){IDS.concat(BARK).forEach(i=>EL[i].g.setAttribute("aria-label",full(P[i])+(P[i].y[L]?", "+P[i].y[L]:"")));range.setAttribute("aria-label",t("year"));sv.setAttribute("aria-label",t("godovi"));readout.k="";readout()}
VIEWS.godovi={
  show(){host=$("#v-godovi");if(!built){built=true;build();names()}
    const id=S.sel&&onDisc(S.sel),p=place(id);Object.assign(G,{R:p.R,cx:p.cx,cy:p.cy});frame.jump=true;marks.key="";lit(S.sel);
    if(id){const a=angle(id,true);G.rot=a;grown=true;G.y=Y1}
    else if(!G.rot)G.rot=rest();
    if(!grown&&!calm.matches){host.classList.add("growing");G.y=Y0;G.rot=rest()-46;go({y:Y1,rot:rest()},3400,()=>{grown=true;host.classList.remove("growing")})}else ask();
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(ask)},
  select(id,fly){lit(id);const i=id&&onDisc(id),p=place(i),to={cx:p.cx,cy:p.cy};if(i){grown=true;host.classList.remove("growing");const a=angle(i,true);if(a!=null)to.rot=G.rot+norm(a-G.rot);to.y=Y1}
    go(to,fly?1000:0)},
  lang:()=>built&&names(),script(){if(!built)return;pens();if(S.look==="godovi"){frame.jump=true;ask()}},resize(){const p=place(S.sel&&onDisc(S.sel));Object.assign(G,p);marks.key="";frame.jump=true;ask()},
  home(){stop();const p=place();go({cx:p.cx,cy:p.cy,rot:G.rot+norm(rest()-G.rot),y:Y1},900)},hide(){stop();cancelAnimationFrame(raf);raf=0}};
}
