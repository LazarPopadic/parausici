/* ---------- Sveska: every man on his own ruled line, in the author's hand ---------- */
{
const Y0=1735,Y1=2023,LAST={milovan1:1768,sava2:1800,radovan2:1813,stanko:1838,lazar3:1849,simeun3:1845,milan:1848,milos4:1873,zelen:1879,djuro:1914,vule:1995,mirko:1995,milisav:1950};
const UN=["zorka","zeljka","lazar9"],dad=i=>i==="zeljka"?"zorka":i==="lazar9"?"zeljka":P[i].f;
let host,built=false,W=0,X,ROWS=[],AT={},H=50;
/* sons stand under their father, the youngest first: that way no line down to a brother crosses a name */
const order=()=>{const o=[],ids=[...ORDER,...UN],walk=i=>{o.push(i);ids.filter(j=>dad(j)===i).sort((a,b)=>(UN.includes(b)?0:P[b].b)-(UN.includes(a)?0:P[a].b)).forEach(walk)};walk("milovan1");return o};
const cx=document.createElement("canvas").getContext("2d"),wide=(s,f)=>{cx.font=f;return cx.measureText(s).width};
function build(){host.innerHTML=`<div class="sheet"><div class="years" aria-hidden="true"></div><div class="chart"><svg aria-hidden="true"></svg><ol class="rows"></ol></div></div><section class="pages"><h2></h2><p></p><div class="grid"></div></section>`;ROWS=order();grid()}
function grid(){$(".pages h2",host).textContent=t("allpages");$(".pages p",host).textContent=t("blank");const miss=(n,s)=>`<div class="miss"><span>${n}</span><i>${s}</i></div>`,g=[miss("1",t("missing"))];
  PAGES.forEach(n=>{if(n===38)g.push(miss("34–37",t("missing")));const m=IMG.pages[n];g.push(`<button type="button" data-page="${n}"><img src="${PAGESRC(n)}" width="${m[0]}" height="${m[1]}" alt="${t("page")} ${n}" loading="lazy" decoding="async"><span>${n}</span></button>`)});g.push(miss("",t("ends")));$(".grid",host).innerHTML=g.join("")}
function draw(){W=$(".chart",host).clientWidth;if(!W)return;const nar=W<620,pl=nar?10:26,pr=nar?9:26,ch=new Set(chain(S.sel||"lazar9"));$(".sheet",host).classList.toggle("nar",nar);
  /* wide: the printed name stands after the written one; narrow: above it */
  H=nar?68:50;const B=nar?51:38,K=nar?clamp(W*.00118,.4,.5):clamp(.4+W*.00019,.45,.66);X=y=>pl+(y-Y0)/(Y1-Y0)*(W-pl-pr);
  const right=W-pr,base=r=>r*H+B,T=H*ROWS.length,ff='"Golos Text","Segoe UI",sans-serif',fs=nar?14:15.5;
  $(".years",host).innerHTML=(nar?[1750,1800,1850,1900,1950,2000]:[1750,1775,1800,1825,1850,1875,1900,1925,1950,1975,2000]).map(y=>`<span style="left:${X(y).toFixed(1)}px">${y}</span>`).join("");
  let rules="",life="",tail="",red="",redt="",li="";AT={};ROWS.forEach((i,r)=>AT[i]=r);
  const drawn=(h,k,x)=>`<svg class="hw" viewBox="0 0 ${h.w} ${h.h}" style="left:${x.toFixed(1)}px;top:${(B-h.b*k-2).toFixed(1)}px;width:${(h.w*k).toFixed(1)}px;height:${(h.h*k).toFixed(1)}px"><path fill-rule="evenodd" d="${h.d}"/></svg>`;
  ROWS.forEach((i,r)=>{const p=P[i],y=base(r).toFixed(1),un=UN.includes(i),on=ch.has(i),f=dad(i);rules+=`M0 ${y}H${W}`;
    const h=ink(i),own=h===HW[i];let x,w,name;
    if(un){const k=K*.92;w=h.w*k+2;x=right-w;name=drawn(h,k,x);
      const q=`M${(x-3).toFixed(1)} ${y}H${right}`;on?red+=q:life+=q;
      const q0=i==="zorka"?`M${X(P.obrad.d).toFixed(1)} ${base(AT.obrad).toFixed(1)}H${right}V${y}`:`M${right} ${base(r-1).toFixed(1)}V${y}`;on?redt+=q0:tail+=q0}
    else{const b=X(p.b),e=X(p.d||LAST[i]);let q=`M${b.toFixed(1)} ${f?base(AT[f]).toFixed(1):y}V${y}H${e.toFixed(1)}`;on?red+=q:life+=q;if(!p.d){q=`M${e.toFixed(1)} ${y}H${Math.min(right,e+(X(1748)-X(1735))).toFixed(1)}`;on?redt+=q:tail+=q}
      const k=Math.min(K*(h.w>220?.84:1)*(own?1:.92),(right-b-3)/h.w);w=h.w*k;x=b+3;name=drawn(h,k,x)}
    /* printed name, years and wife, as much as there is room for */
    const yr=p.y[L],wf=p.w.filter(q=>!P[q].nameless).map(q=>P[q].n).join(", "),pn=own?plain(p):"",both=pn&&yr?`${pn}, ${yr}`:pn||yr;
    const lx=nar?x+1:x+w+12,room=right-lx+(nar?5:2),tries=un?[]:nar?[both,pn,yr]:[both+(wf?(L?", wife ":", žena ")+wf:""),both,pn,yr],fit=tries.find(s=>s&&wide(s,`400 ${fs}px ${ff}`)<room);
    li+=`<li style="height:${H}px"><button type="button" data-id="${i}" class="${on?"on":""}${S.sel===i?" sel":""}" aria-label="${esc(full(p)+(yr?", "+yr:""))}">${name}${fit?`<span style="left:${lx.toFixed(1)}px;top:${(nar?0:B-fs*1.42).toFixed(1)}px">${esc(fit)}</span>`:""}</button></li>`});
  const g=$(".chart>svg",host);g.setAttribute("viewBox",`0 0 ${W} ${T}`);g.setAttribute("width",W);g.setAttribute("height",T);
  g.innerHTML=`<path class="ru" d="${rules}"/><path class="li" d="${life}"/><path class="li ta" d="${tail}"/><path class="li red" d="${red}"/><path class="li red ta" d="${redt}"/>`;const a=document.activeElement,fi=a&&a.closest&&a.closest(".rows")&&a.dataset.id;$(".rows",host).innerHTML=li;
  if(fi){const b=$(`.rows [data-id="${fi}"]`,host);if(b)b.focus({preventScroll:true})}}
const top0=()=>$(".chart",host).offsetTop+$(".sheet",host).offsetTop;
/* bring a man's line to the upper middle of what is visible */
const see=(id,smooth)=>{const i=chain(id).find(x=>AT[x]!=null);if(i!=null)host.scrollTo({top:top0()+AT[i]*H-host.clientHeight*.42,behavior:smooth&&!calm.matches?"smooth":"auto"})};
const lay=()=>{host.style.right=S.sel&&!small()?panel.offsetWidth+"px":"0"};
/* the same man stays at the same height when the lines are drawn anew */
const redraw=()=>{const h0=H,r=(host.scrollTop-top0())/h0;draw();if(h0!==H&&r>0&&r<ROWS.length)host.scrollTop=r*H+top0()};
VIEWS.sveska={
  show(){host=$("#v-sveska");if(!built){built=true;build()}lay();draw();if(S.sel)see(S.sel);document.fonts&&document.fonts.ready.then(()=>S.look==="sveska"&&draw())},
  select(id,fly){const w0=W;lay();redraw();if(id)see(id,fly&&w0===W)},lang(){if(!built)return;grid();if(S.look==="sveska")draw()},script(){if(built&&S.look==="sveska")redraw()},resize(){lay();redraw()},
  home(){host.scrollTo({top:0,behavior:calm.matches?"auto":"smooth"})}};
}
