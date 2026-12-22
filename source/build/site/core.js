/* ---------- small helpers ---------- */
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const NS="http://www.w3.org/2000/svg";
const svg=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)if(a[k]!=null)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e};
const calm=matchMedia("(prefers-reduced-motion:reduce)");
const small=()=>innerWidth<760, flat=()=>innerHeight<=560&&innerWidth>innerHeight*1.25, tall=()=>!flat()&&(small()||innerWidth<1100&&innerHeight>innerWidth);
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const ease=t=>1-Math.pow(1-t,3), easeIO=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const rng=s=>()=>(s=(s*16807)%2147483647)/2147483647;

/* ---------- family ---------- */
const P=D.P, LINE=D.LINE;
const ORDER=Object.keys(P).filter(i=>P[i].major);            // the order in the notebook
const REST=Object.keys(P).filter(i=>!P[i].major);
let L=0;                                                      // 0 Montenegrin, 1 English
const UI={
 title:["Paraušići iz Skoka","The Paraušići of Skok"],
 tag:["Rodoslov bratstva iz Skoka, od 1735. godine","The family of Skok, Montenegro, from 1735"],
 orah:["Orah","Walnut"],godovi:["Godovi","Rings"],sveska:["Sveska","Notebook"],
 search:["Traži ime","Find a name"],story:["Priča o Skoku","The story of Skok"],searchS:["Traži","Find"],storyS:["Priča","Story"],close:["Zatvori","Close"],
 ph:["Ime, nadimak ili godina","Name, nickname or year"],none:["Nema tog imena u rodoslovu.","That name is not in the tree."],
 father:["Otac","Father"],mother:["Majka","Mother"],wife:["Žena","Wife"],wives:["Žene","Wives"],husband:["Muž","Husband"],kids:["Djeca","Children"],wrote:["Prezime","Surname"],
 prev:["Prethodni","Previous"],next:["Sljedeći","Next"],page:["Strana","Page"],pages:["Strane","Pages"],
 notes:["Uz ovaj tekst","About this text"],line:["Loza","Line"],house:["Kuća","House"],gtag:["Jedan god za svaku godinu od 1735.","One ring for every year since 1735."],
 lineTo:["Svijetla grana vodi od Milovana do","The pale limb leads from Milovan to"],whole:["Cijelo drvo","Whole tree"],wholeP:["Cijela strana","Whole page"],zin:["Uvećaj","Zoom in"],zout:["Umanji","Zoom out"],
 empty:["Prazan orah je dijete čije ime nije zapisano.","A hollow walnut is a child whose name was not written down."],
 lat:["Latinica","Latin letters"],cyr:["Ćirilica","Cyrillic letters"],latS:["Latinica","Latin"],cyrS:["Ćirilica","Cyrillic"],names:["imena na stablu","names on the tree"],
 looks:["Tri pogleda na isto drvo","Three views of the same tree"],lang:["Jezik","Language"],
 gen:["generacija","generation"],chapters:["Poglavlja","Chapters"],
 read:["Cijelu svesku čitaj ovdje","Read the whole notebook here"],
 pagePrev:["Prethodna strana","Previous page"],pageNext:["Sljedeća strana","Next page"],
 allpages:["Strane sveske","The pages of the notebook"],missing:["nedostaje","missing"],blank:["Strana 5, 6, 10, 13 i 14 takođe nema u skenu. One padaju između poglavlja, gdje je autor ostavljao listove za napomene. Takav je i list 25, a on je prazan.","Pages 5, 6, 10, 13 and 14 are not in the scan either. They fall between chapters, where the author kept sheets for remarks. Page 25 is such a sheet, and it is empty."],ends:["Ovdje prestaje sken","The scan ends here"],
 here:["Na ovoj strani","On this page"],year:["Godina","Year"],turn:["Okreni godove","Turn the rings"],alive:["Živi te godine","Alive that year"],
 beyond:["Iz drugih izvora","From other sources"],beyondAll:["Svi zapisi i izvori","All the records and sources"],izvori:["Drugi izvori","Other sources"],osvesci:["Sveska i prepis","The notebook and the typed copy"],
 evPrev:["Raniji događaj","Earlier event"],evNext:["Kasniji događaj","Later event"],
};
const t=k=>UI[k][L];
const nm=p=>L&&p.ne?p.ne:p.n;
const plain=p=>p.nick?`${nm(p)}-${p.nick}`:nm(p);
const full=p=>{ // "Lazar Tomin" / "Lazar, son of Toma"
  if(!p.major)return nm(p)+(p.nick?` (${p.nick})`:"");
  if(p.id==="milovan1")return p.n;
  return (L?`${p.n}, ${p.of[1]}`:`${p.n} ${p.of[0]}`)+(p.nick?` – ${p.nick}`:"");
};
const sub=p=>p.major?(p.id==="milovan1"?(L?"the forefather of the clan":"rodonačelnik bratstva"):""):p.of[L];
/* from a person up to Milovan: through the father, or through the mother where the father came from another family */
const chain=id=>{const o=[];let p=P[id];if(id==="slavoljub")p=P.zeljka;else if(p&&p.h&&P[p.h].id!=="slavoljub")p=P[p.h];while(p){o.push(p.id);p=p.f&&p.f!=="slavoljub"?P[p.f]:p.m?P[p.m]:null}return o};
const wordU=c=>{const n=c.u;if(L)return n===1?(c.s==="f"?"a daughter":"a son"):`${n} ${c.s==="f"?"daughters":"sons"}`;return n===1?(c.s==="f"?"jedna šćer":"jedan sin"):`${n} ${c.s==="f"?"šćeri":"sina"}`};
const unnamed=k=>{const u=k.filter(c=>c.u);if(!u.length)return "";const n=u.reduce((a,c)=>a+c.u,0);
  const list=u.map(wordU).join(L?" and ":" i ");const tail=n===1?(L?"name not recorded":"ime nije zapisano"):(L?"names not recorded":"imena nijesu zapisana");return `${list}, ${tail}`};
const link=(id,txt)=>`<button type="button" class="lk" data-id="${id}">${esc(txt||(P[id].major?plain(P[id]):full(P[id])))}</button>`;
const roman=["","I","II","III","IV","V","VI","VII","VIII","IX"];
/* a name as the author wrote it; or, for people he wrote no heading for and when the reader wants Latin letters, a name put together after his hand */
const ink=id=>S.lat&&LT[id]||HW[id]||LT[id];
const hw=(h,cls="hw")=>{if(typeof h==="string")h=HW[h];return h?`<svg class="${cls}" viewBox="0 0 ${h.w} ${h.h}" style="aspect-ratio:${h.w}/${h.h}" aria-hidden="true"><path fill-rule="evenodd" d="${h.d}"/></svg>`:""};

/* ---------- state ---------- */
const S={look:"orah",sel:null,lat:false};
const VIEWS={};
const root=document.documentElement;

/* ---------- pan and zoom, shared by the walnut and the notebook ---------- */
function Camera(port,inner,opt){
  const c={x:0,y:0,k:1,min:.1,max:3};let raf=0,idle=0,vel=null;
  const apply=()=>{inner.style.transform=`translate(${c.x}px,${c.y}px) scale(${c.k})`;opt.change&&opt.change(c)};
  const busy=()=>{inner.classList.add("moving");clearTimeout(idle);idle=setTimeout(()=>inner.classList.remove("moving"),160)};
  const bound=()=>{const b=opt.bounds(c.k);c.x=clamp(c.x,b[0],b[1]);c.y=clamp(c.y,b[2],b[3])};
  c.stop=()=>{cancelAnimationFrame(raf);raf=0;vel=null};
  c.set=(x,y,k)=>{c.k=clamp(k,c.min,c.max);c.x=x;c.y=y;bound();apply()};
  c.fly=(x,y,k,ms=750)=>{c.stop();k=clamp(k,c.min,c.max);
    const sx=c.x,sy=c.y,sk=c.k;c.k=k;c.x=x;c.y=y;bound();x=c.x;y=c.y;c.k=sk;c.x=sx;c.y=sy;
    if(calm.matches||ms<=0||document.hidden){c.set(x,y,k);return}
    const t0=performance.now(),W=port.clientWidth/2,H=port.clientHeight/2;
    // travel in world space so the middle of the screen moves in a straight line
    const wx0=(W-sx)/sk,wy0=(H-sy)/sk,wx1=(W-x)/k,wy1=(H-y)/k;
    const step=n=>{const u=easeIO(clamp((n-t0)/ms,0,1));const kk=sk*Math.pow(k/sk,u);const q=Math.abs(k-sk)<.02?u:clamp((1/sk-1/kk)/(1/sk-1/k),0,1);
      c.k=kk;c.x=W-(wx0+(wx1-wx0)*q)*kk;c.y=H-(wy0+(wy1-wy0)*q)*kk;busy();apply();if(u<1)raf=requestAnimationFrame(step);else{c.x=x;c.y=y;c.k=k;apply()}};
    raf=requestAnimationFrame(step)};
  c.zoomAt=(px,py,f,ms)=>{const k=clamp(c.k*f,c.min,c.max),r=k/c.k,x=px-(px-c.x)*r,y=py-(py-c.y)*r;ms?c.fly(x,y,k,ms):c.set(x,y,k);busy()};
  const pts=new Map();let moved=0,down=null,pinch=null,lastTap=0;
  port.addEventListener("pointerdown",e=>{if(e.button)return;c.stop();pts.set(e.pointerId,[e.clientX,e.clientY]);moved=0;down={t:e.target,time:e.timeStamp};vel=[0,0,e.timeStamp];
    if(pts.size===2){const [a,b]=[...pts.values()];pinch={d:Math.hypot(a[0]-b[0],a[1]-b[1])||1};moved=99}});
  port.addEventListener("pointermove",e=>{const p=pts.get(e.pointerId);if(!p)return;const r=port.getBoundingClientRect();
    if(pts.size===1){const dx=e.clientX-p[0],dy=e.clientY-p[1];moved+=Math.abs(dx)+Math.abs(dy);if(moved<7)return void pts.set(e.pointerId,[e.clientX,e.clientY]);
      if(!port.hasPointerCapture(e.pointerId))try{port.setPointerCapture(e.pointerId)}catch(_){}
      port.classList.add("drag");c.x+=dx;c.y+=dy;bound();apply();busy();const dt=Math.max(1,e.timeStamp-vel[2]);vel=[dx/dt*.6+vel[0]*.4,dy/dt*.6+vel[1]*.4,e.timeStamp];pts.set(e.pointerId,[e.clientX,e.clientY])}
    else if(pts.size===2){const o=[...pts.values()],m0=[(o[0][0]+o[1][0])/2,(o[0][1]+o[1][1])/2];pts.set(e.pointerId,[e.clientX,e.clientY]);const n=[...pts.values()],m1=[(n[0][0]+n[1][0])/2,(n[0][1]+n[1][1])/2],d=Math.hypot(n[0][0]-n[1][0],n[0][1]-n[1][1])||1;
      const k=clamp(c.k*d/pinch.d,c.min,c.max),q=k/c.k,ax=m0[0]-r.left,ay=m0[1]-r.top;c.x=ax-(ax-c.x)*q+m1[0]-m0[0];c.y=ay-(ay-c.y)*q+m1[1]-m0[1];c.k=k;pinch.d=d;bound();apply();busy()}});
  const up=e=>{if(!pts.has(e.pointerId))return;pts.delete(e.pointerId);port.classList.remove("drag");if(pts.size)return;
    if(moved<7&&e.type==="pointerup"){const r=port.getBoundingClientRect(),px=e.clientX-r.left,py=e.clientY-r.top;opt.tap&&opt.tap((px-c.x)/c.k,(py-c.y)/c.k,down.t,c.k,px,py);lastTap=e.timeStamp;return}
    if(vel&&e.timeStamp-vel[2]<60&&!calm.matches){let [vx,vy]=vel,n0=performance.now();const glide=n=>{const dt=Math.min(40,n-n0);n0=n;vx*=Math.pow(.994,dt);vy*=Math.pow(.994,dt);c.x+=vx*dt;c.y+=vy*dt;bound();apply();busy();if(Math.hypot(vx,vy)>.02)raf=requestAnimationFrame(glide)};raf=requestAnimationFrame(glide)}};
  port.addEventListener("pointerup",up);port.addEventListener("pointercancel",up);
  port.addEventListener("wheel",e=>{e.preventDefault();c.stop();const r=port.getBoundingClientRect(),u=e.deltaMode===1?18:1;
    if(opt.scroll&&!e.ctrlKey){c.x-=(e.shiftKey?e.deltaY:e.deltaX)*u;c.y-=(e.shiftKey?0:e.deltaY)*u;bound();apply();busy()}
    else c.zoomAt(e.clientX-r.left,e.clientY-r.top,Math.exp(-clamp(e.deltaY*u,-160,160)*(e.ctrlKey?.009:.0017)))},{passive:false});
  return c;
}

/* ---------- the person panel ---------- */
const panel=$("#panel"),pbody=$("#pbody");
const srcLine=p=>{const pg=p.pg.map(n=>`<button type="button" class="lk pgb" data-page="${n}">${n}</button>`).join(", ");
  const s=p.pg.length?(p.pg.length>1?(L?"Notebook, pages ":"Sveska, strane "):(L?"Notebook, page ":"Sveska, strana "))+pg+". ":"";
  const m={ms:["Tekst je upoređen sa rukopisom.","The text has been checked against the handwriting."],mix:["Dio je iz sveske, dio samo iz prepisa.","Part comes from the notebook, part only from the typed copy."],
   ws:["Strane 34–37 nedostaju u skenu sveske, pa je ovaj tekst samo iz prepisa.","Pages 34–37 are missing from the scan of the notebook, so this text comes from the typed copy only."],
   we:["Sken sveske prestaje na strani 57, pa je ovaj tekst samo iz prepisa.","The scan of the notebook stops at page 57, so this text comes from the typed copy only."],
   savic:["Tu se sken sveske prekida, poslije riječi „Rođen je 1892, a umro“. Ostalo je samo iz prepisa.","The scan of the notebook breaks off there, after the words “He was born in 1892 and died”. The rest comes from the typed copy only."],
   fam:["Nije u svesci. Upisano po kazivanju porodice.","Not in the notebook. Added from what the family says."]}[p.src][L];
  return s+m};
const strip=k=>{const f=IMG.figs[k];return `<figure class="strip"><img src="${FIGSRC(k)}" width="${f.w/2}" height="${f.h/2}" alt="${L?"Handwriting from page":"Rukopis sa strane"} ${f.p}" loading="lazy"><figcaption>${L?"Page":"Strana"} ${f.p}</figcaption></figure>`};
const seq=id=>{const o=[...ORDER,...["zorka","zeljka","lazar9"]];return o.indexOf(id)>=0?o:null};
/* a comma or a full stop never stands alone at the start of a line */
const nb=h=>h.replace(/(\(?)<(button|a)\b[^>]*>[^<]*<\/\2>([),.:]*)/g,(m,a,k,c)=>a||c?`<span class="nb">${m}</span>`:m);
/* records from outside the notebook, never mixed into the author's text */
const out=(u,x)=>`<a class="lk" href="${esc(u)}"${EXT}>${x}</a>`;
const rich=s=>nb(esc(s).replace(/\[([^|\]]+)\|([^\]]+)\]/g,(m,k,x)=>k[0]==="@"?out(D.SRC[k.slice(1)].u,x):`<button type="button" class="lk" ${k[0]==="#"?`data-chap="${k.slice(1)}"`:/^p\d+$/.test(k)?`data-page="${k.slice(1)}"`:`data-id="${k}"`}>${x}</button>`));
const beyond=id=>D.X[id]?`<div class="notes beyond"><h3>${t("beyond")}</h3>${D.X[id].map(([k,x])=>`${k?`<h4>${out(D.SRC[k].u,esc(D.SRC[k].n[L]))}</h4>`:""}<p>${rich(x[L])}</p>`).join("")}<p><button type="button" class="lk" data-chap="izvori">${t("beyondAll")}</button></p></div>`:"";
const card=id=>nb(sheet(id));
function sheet(id){
  const p=P[id],rows=[];const row=(k,v)=>v&&rows.push(`<dt>${t(k)}</dt><dd>${v}</dd>`);
  if(p.f)row("father",link(p.f));if(p.m)row("mother",link(p.m));if(p.h)row("husband",link(p.h));
  if(p.w.length)row(p.w.length>1?"wives":"wife",p.w.map(w=>link(w)).join(", "));else if(p.wn)row("wife",`<span class="dim">${p.wn[L]}</span>`);
  let kids=p.kids,par=null;if(!kids.length&&p.h&&P[p.h].kids.length){const own=P[p.h].kids.filter(c=>typeof c==="string"&&P[c].m===id);kids=own}
  if(kids.length){const a=kids.filter(c=>typeof c==="string").map(c=>link(c,P[c].major?plain(P[c]):nm(P[c]))),u=unnamed(kids.filter(c=>c.u));
    row("kids",a.join(", ")+(u?(a.length?(L?", and ":" i "):"")+`<span class="dim">${u}</span>`:""))}
  if(p.g>2){const c=chain(id).filter(x=>x!==id&&x!==p.h).reverse();if(c.length>1)row("line",c.map(x=>link(x,nm(P[x]).split(" ")[0])).join(", "))}
  const hs=D.HOUSES.find(h=>chain(id).includes(h.root));if(hs&&p.g>2)row("house",`${esc(hs.n[L])} <span class="dim">(${esc(hs.t[L].charAt(0).toLowerCase()+hs.t[L].slice(1))})</span>`);
  if(p.sur)row("wrote",esc(p.sur[L]));
  const s=seq(id),i=s?s.indexOf(id):-1;
  const nav=s?`<div class="pn">${i>0?`<button type="button" data-id="${s[i-1]}"><small>${t("prev")}</small>${esc(full(P[s[i-1]]))}</button>`:"<span></span>"}${i<s.length-1?`<button type="button" data-id="${s[i+1]}"><small>${t("next")}</small>${esc(full(P[s[i+1]]))}</button>`:"<span></span>"}</div>`:"";
  const life=p.life?p.life[L]:p.y[L];
  return `${hw(ink(id),"hw big")}
  <h2 id="pname" tabindex="-1">${esc(full(p))}</h2>
  ${sub(p)?`<p class="role">${esc(sub(p))}</p>`:""}${life?`<p class="life">${esc(life)}</p>`:""}
  ${rows.length?`<dl>${rows.join("")}</dl>`:""}
  <div class="bio">${p.bio[L].map(x=>`<p>${mark(id,esc(x))}</p>`).join("")}</div>
  ${(p.fig||[]).length||p.notes.length?`<div class="notes"><h3>${t("notes")}</h3>${p.notes.map(n=>`<p>${esc(n[L])}</p>`).join("")}${(p.fig||[]).map(strip).join("")}</div>`:""}
  <p class="src">${srcLine(p)}</p>${beyond(id)}${nav}`;
}
/* words that the notebook has and the typed copy changed or left out */
const MARKS={};
[["milic",["umro 1946"]],["obrad",["Milka","apoziciju","odvažnošću","skoro isključivo","12 uglednijih"]],["drago",["umro 1919"]],["simeun3",["[vala?]"]],["toma",["uguši se"]],["radosav",["Već u 18 godina"]]].forEach(([k,v])=>MARKS[k]=v);
const mark=(id,h)=>{if(L||!MARKS[id])return h;for(const w of MARKS[id])h=h.replace(w,`<mark>${w}</mark>`);return h};

const layers=()=>{const top=!viewer.hidden?viewer:!finder.hidden?finder:!story.hidden?story:small()&&S.sel?panel:null;[$("#top"),$("main"),$(".looks"),$(".zoom"),panel,story,finder,viewer].forEach(e=>e.inert=!!top&&e!==top)};
let back=null;
/* where the keyboard returns when the panel closes: to the same name, also when it has been drawn anew */
const seen=e=>e&&e.isConnected&&e.getClientRects().length>0;
const again=(e,id)=>seen(e)&&!panel.contains(e)?e:$$(`#v-${S.look} [data-id="${e&&e.dataset&&e.dataset.id||id}"]`).find(x=>x.tabIndex>=0&&seen(x));
function openPerson(id,{hash=true,fly=true,focus=true}={}){
  if(!P[id])return;if(!S.sel&&document.activeElement&&document.activeElement!==document.body)back=document.activeElement;
  S.sel=id;pbody.innerHTML=card(id);panel.hidden=false;pbody.scrollTop=0;panel.scrollTop=0;scanOn(S.look==="sveska"&&P[id].pg.length>0);
  root.classList.add("has-panel");requestAnimationFrame(()=>panel.classList.add("on"));
  if(S.look==="sveska")scanSide(id);
  if(hash)setHash(id);layers();
  VIEWS[S.look]&&VIEWS[S.look].select(id,fly);
  if(focus)$("#pname").focus({preventScroll:true});
}
function closePerson({hash=true}={}){
  const last=S.sel;if(!last)return;S.sel=null;panel.classList.remove("on");root.classList.remove("has-panel");
  setTimeout(()=>{if(!S.sel)panel.hidden=true},calm.matches?0:420);
  if(hash)setHash("");layers();VIEWS[S.look]&&VIEWS[S.look].select(null,true);const to=again(back,last);if(to)to.focus({preventScroll:true});back=null;
}
/* in the notebook look the scanned page stands beside the text */
const side=$("#pscan"),scanOn=v=>{panel.classList.toggle("scan",v);root.classList.toggle("scan-on",v)};
function scanSide(id){const pg=P[id].pg;if(!pg.length){side.innerHTML="";return}let i=0;
  const draw=()=>{const n=pg[i],m=IMG.pages[n];side.innerHTML=`<button type="button" class="scan" data-page="${n}" aria-label="${t("page")} ${n}"><img src="${PAGESRC(n)}" width="${m[0]}" height="${m[1]}" alt="${L?"Handwritten page":"Rukopis, strana"} ${n}"></button>
   <div class="scn">${pg.map((x,k)=>`<button type="button" class="${k===i?"on":""}" data-k="${k}" aria-label="${t("page")} ${x}">${x}</button>`).join("")}</div>`;
   side.onclick=e=>{const b=e.target.closest("[data-k]");if(b){i=+b.dataset.k;draw()}}};draw()}

/* ---------- finding a name ---------- */
const CY={а:"a",б:"b",в:"v",г:"g",д:"d",ђ:"đ",е:"e",ж:"ž",з:"z",и:"i",ј:"j",к:"k",л:"l",љ:"lj",м:"m",н:"n",њ:"nj",о:"o",п:"p",р:"r",с:"s",т:"t",ћ:"ć",у:"u",ф:"f",х:"h",ц:"c",ч:"č",џ:"dž",ш:"š"};
const fold=s=>s.toLowerCase().replace(/[а-џ]/g,c=>CY[c]||c).replace(/đ/g,"dj").normalize("NFD").replace(/[\u0300-\u036f]/g,"");
const finder=$("#finder"),q=$("#q"),list=$("#list");
const KEY={};Object.values(P).forEach(p=>KEY[p.id]=fold([p.n,p.ne||"",p.nick||"",p.of[0],p.of[1],p.y[0],p.life?p.life[0]:""].join(" ")));
const byGen=()=>{const g={};[...ORDER,...REST].forEach(i=>(g[P[i].g]=g[P[i].g]||[]).push(i));return g};
const MORE={};for(const k in D.ALSO)MORE[k]=fold(D.ALSO[k].join(" "));
const item=(i,s)=>{const p=P[i],more=s&&MORE[i]&&s.some(w=>!KEY[i].includes(w));return `<li><button type="button" data-id="${i}">${p.major?`<b>${esc(plain(p))}</b> <span>${esc(p.id==="milovan1"?sub(p):p.of[L])}</span>`:`<b>${esc(plain(p))}</b> <span>${esc(p.of[L])}</span>`}${p.y[L]?`<i>${esc(p.y[L])}</i>`:""}${more?`<i>${esc(D.ALSO[i][L])}</i>`:""}</button></li>`};
function fill(){const s=fold(q.value.trim()).split(/\s+/).filter(Boolean);
  if(!s.length){const g=byGen();list.innerHTML=Object.keys(g).map(n=>`<h3>${roman[n]} ${t("gen")}</h3><ul>${g[n].map(i=>item(i)).join("")}</ul>`).join("");return}
  const m=[...ORDER,...REST].filter(i=>s.every(w=>KEY[i].includes(w)||(MORE[i]||"").includes(w))).sort((a,b)=>(fold(P[b].n).startsWith(s[0])||fold(P[b].nick||"").startsWith(s[0]))-(fold(P[a].n).startsWith(s[0])||fold(P[a].nick||"").startsWith(s[0])));
  list.innerHTML=m.length?`<ul>${m.map(i=>item(i,s)).join("")}</ul>`:`<p class="none">${t("none")}</p>`}
q.addEventListener("input",fill);
q.addEventListener("keydown",e=>{if(e.key==="Enter"){const b=$("button[data-id]",list);if(b){e.preventDefault();b.click()}}});
let fback=null;
function openFinder(){fback=document.activeElement;finder.hidden=false;q.value="";fill();layers();requestAnimationFrame(()=>{finder.classList.add("on");list.scrollTop=0;q.focus()})}
function closeFinder(re=true){if(finder.hidden)return;finder.classList.remove("on");finder.hidden=true;layers();if(re&&fback)fback.focus({preventScroll:true})}

/* ---------- one notebook page, large ---------- */
const viewer=$("#viewer");let vpage=0,vback=null;const PAGES=Object.keys(IMG.pages).map(Number).sort((a,b)=>a-b);
const onPage=n=>Object.values(P).filter(p=>p.major&&p.pg.includes(n)).map(p=>p.id);
function openPage(n){if(!IMG.pages[n])return;if(viewer.hidden)vback=document.activeElement;vpage=n;const i=PAGES.indexOf(n),m=IMG.pages[n];
  const ch=D.CH.find(c=>c.pg.includes(n)),who=onPage(n);
  $("#vbody").innerHTML=`<div class="vimg"><img src="${PAGESRC(n)}" width="${m[0]}" height="${m[1]}" alt="${L?"Handwritten page":"Rukopis, strana"} ${n}"></div>`;
  $("#vcap").innerHTML=`<h2>${t("page")} ${n}</h2>${who.length?`<p>${nb(who.map(x=>link(x)).join(", "))}</p>`:ch?`<p><button type="button" class="lk" data-chap="${ch.id}">${esc(ch.n[L])}</button></p>`:""}`;
  $("#vprev").disabled=i<=0;$("#vnext").disabled=i>=PAGES.length-1;viewer.hidden=false;layers();$("#vbody").classList.remove("big");$("#vbody").scrollTop=0;requestAnimationFrame(()=>viewer.classList.add("on"));if(!viewer.contains(document.activeElement))$("#vclose").focus({preventScroll:true})}
function closePage(){if(viewer.hidden)return;viewer.classList.remove("on");viewer.hidden=true;layers();if(vback&&vback.isConnected)vback.focus({preventScroll:true})}
$("#vprev").onclick=()=>openPage(PAGES[PAGES.indexOf(vpage)-1]);$("#vnext").onclick=()=>openPage(PAGES[PAGES.indexOf(vpage)+1]);$("#vclose").onclick=closePage;
$("#vbody").addEventListener("click",e=>{if(e.target.tagName==="IMG")$("#vbody").classList.toggle("big")});

/* ---------- the story ---------- */
const story=$("#story"),sbody=$("#sbody");let sback=null;
const about=()=>{const main=D.FIX.map(f=>`<li><h4>${esc(f.t[L])}</h4><p class="vs"><span>${L?"Notebook":"Sveska"}</span> <b>${esc(f.a)}</b><br><span>${L?"Typed copy":"Prepis"}</span> <s>${esc(f.b)}</s></p>${f.fig.map(strip).join("")}</li>`).join("");
  const sm=D.SMALL.map(r=>`<tr><td>${r[0]}</td><td>${esc(r[1])}</td><td>${esc(r[2])}</td></tr>`).join("");
  return L?`<p>Milorad, son of Obrad Paraušić (1925–2010), wrote this family history in the mid-1990s, in a day planner. His nephew found the notebook in Skok in 2023 and typed it out in Word. For this site the typed copy was compared, page by page, with the scan of the notebook.</p>
   <p>The typed copy is largely faithful. Where the two differ, this site follows the notebook.</p>
   <h3>What matters</h3><ul class="fix">${main}</ul>
   <h3>Small differences in wording</h3><div class="tw"><table><thead><tr><th>Page</th><th>Notebook</th><th>Typed copy</th></tr></thead><tbody>${sm}</tbody></table></div>
   <h3>What could not be checked</h3><p>Page 1 and pages 34–37 (Marko, Zelen and Mina) are missing from the scan. ${UI.blank[1]}</p><p> The scan stops at page 57, in the middle of a sentence about Savić. Everything after that, down to Rašo, exists only in the typed copy. The author’s own chart of the family tree and the short film he mentions are not included either.</p>
   <h3>Where the text disagrees with itself</h3><ul class="plain"><li>On page 19 Manja is called Lazar’s aunt. As Zelen’s daughter she would have been his first cousin.</li><li>The field “Jaukuša” was bought from Manja by Lazar (p. 19), or by Mina (his biography).</li><li>Rašo was killed in “February 1945” and in “mid-1945”.</li><li>Branko worked for the army “from 1945 to 1991”, but he was arrested at the end of 1951. It was probably meant to say 1951.</li><li>Savić’s year of death is blank on page 23, and 1952 in the typed copy.</li></ul>
   <h3>What was added</h3><p>Zorka, Željka and Lazar Popadić are not in the notebook. They were added from what the family says. The author describes six trunks and six houses, but not which trunk belonged to which house, so their arrangement in the drawing of the walnut is free. The translation into English is new.</p><p>Records found outside the notebook are kept apart, in the chapter <button type="button" class="lk" data-chap="izvori">Other sources</button> and below the text about the people they concern.</p>
   <h3>The handwriting on the tree</h3><p>The names in Cyrillic are cut from the notebook, just as the author wrote them. The names in Latin letters are not his writing. They were put together for this site after his hand: a, b, c, e, g, i, j, k, o, p and u are letters from his Cyrillic, and those that Cyrillic does not have, such as l, r, s, t, v and z, were drawn to match them.</p>`
  :`<p>Milorad Obradov Paraušić (1925–2010) pisao je ovaj rodoslov sredinom devedesetih, u rokovniku. Njegov sestrić našao je svesku u Skoku 2023. i prekucao je u Word. Za ovaj sajt prepis je upoređen sa skenom sveske, stranu po stranu.</p>
   <p>Prepis je uglavnom vjeran. Gdje se razlikuju, ovdje stoji ono što piše u svesci.</p>
   <h3>Ono što je važno</h3><ul class="fix">${main}</ul>
   <h3>Sitne razlike u riječima</h3><div class="tw"><table><thead><tr><th>Strana</th><th>Sveska</th><th>Prepis</th></tr></thead><tbody>${sm}</tbody></table></div>
   <h3>Šta se nije moglo provjeriti</h3><p>U skenu nedostaju strana 1 i strane 34–37 (Marko, Zelen i Mina). ${UI.blank[0]}</p><p> Sken prestaje na strani 57, usred rečenice o Saviću. Sve poslije toga, do Raša, postoji samo u prepisu. Nema ni autorove šeme porodičnog stabla, ni kratkog filma koji pominje.</p>
   <h3>Gdje se tekst sam sa sobom ne slaže</h3><ul class="plain"><li>Na strani 19 Manja je Lazareva rođena tetka. Kao Zelenova ćerka bila bi mu sestra od strica.</li><li>Njivu „Jaukuša“ od Manje je otkupio Lazar (str. 19), ili Mina (njegova biografija).</li><li>Rašo je poginuo „februara 1945“ i „sredinom 1945“.</li><li>Branko je radio kao vojni službenik „od 1945. do 1991“, a uhapšen je krajem 1951. Vjerovatno je trebalo da piše 1951.</li><li>Savićeva godina smrti na strani 23 je prazna, a u prepisu je 1952.</li></ul>
   <h3>Šta je dodato</h3><p>Zorka, Željka i Lazar Popadić nijesu u svesci. Upisani su po kazivanju porodice. Autor opisuje šest stubova i šest kuća, ali ne i koji je stub bio čiji, pa je njihov raspored na crtežu oraha slobodan. Prevod na engleski je nov.</p><p>Zapisi nađeni izvan sveske stoje odvojeno, u poglavlju <button type="button" class="lk" data-chap="izvori">Drugi izvori</button> i ispod teksta o ljudima na koje se odnose.</p>
   <h3>Rukopis na stablu</h3><p>Imena ispisana ćirilicom izrezana su iz sveske, onako kako ih je autor napisao. Imena ispisana latinicom nijesu njegov rukopis. Sastavljena su za ovaj sajt po njegovoj ruci: a, b, c, e, g, i, j, k, o, p i u slova su iz njegove ćirilice, a ona kojih u ćirilici nema, kao l, r, s, t, v i z, docrtana su prema njima.</p>`};
const other=()=>D.XC.map(b=>b.k==="h"?`<h3>${esc(b.t[L])}</h3>`
  :b.k==="l"?`<ul class="plain">${b.t[L].map(x=>`<li>${rich(x)}</li>`).join("")}</ul>`
  :b.k==="t"?`<div class="tw yrs"><table><thead><tr>${b.head[L].map(x=>`<th>${esc(x)}</th>`).join("")}</tr></thead><tbody>${b.rows.map(r=>`<tr><td>${rich(`[${r[0]}|${r[1]}]`)}</td>${r.slice(2).map(c=>`<td>${esc(Array.isArray(c)?c[L]:c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`
  :b.k==="s"?`<ul class="srcs">${b.rows.map(r=>`<li><h4>${esc(r.n[L])}</h4><p>${esc(r.t[L])}</p><p>${r.l.map(([u,x])=>out(u,esc(x[L]))).join("")}</p></li>`).join("")}</ul>`
  :`<p>${rich(b.t[L])}</p>`).join("");
const lead=id=>id==="prezime"?`<div class="spell">${[["t_pareusic","Pareušić","1875"],["t_parusic","Parušić","1897"],["t_parausic","Paraušić",L?"c. 1920":"oko 1920"]].map(a=>`<figure>${hw(a[0])}<figcaption>${a[1]}, ${a[2]}</figcaption></figure>`).join("")}</div>`:id==="skok"?`<div class="spell one">${hw("t_skok")}</div>`:"";
const CHN=()=>[...D.CH.map(c=>[c.id,c.n[L]]),["izvori",t("izvori")],["osvesci",t("osvesci")]];
const wars=()=>L?"Dates added by the transcriber: Candian War 1645–1669, Morean War 1684–1699, First Serbian Uprising 1804–1813, siege of Skadar 1912–1913, battle of Bregalnica 1913, battle of Mojkovac 1916.":"Godine koje je dodao prepisivač: Kandijski rat 1645–1669, Morejski rat 1684–1699, Prvi srpski ustanak 1804–1813, opsada Skadra 1912–1913, bitka na Bregalnici 1913, Mojkovačka bitka 1916.";
function fillStory(){const c=CHN();$("#snav").innerHTML=c.map(x=>`<li><a href="#p-${x[0]}" data-chap="${x[0]}">${esc(x[1])}</a></li>`).join("");
  sbody.innerHTML=D.CH.map(x=>`<section id="ch-${x.id}"><h2>${esc(x.n[L])}</h2>${lead(x.id)}${x.t[L].map(p=>`<p>${esc(p)}</p>`).join("")}${x.id==="porijeklo"?`<p class="src">${wars()}</p>`:""}
   <p class="src">${L?"Notebook, pages ":"Sveska, strane "}${nb(x.pg.map(n=>`<button type="button" class="lk pgb" data-page="${n}">${n}</button>`).join(", ")+".")}${x.id==="uvod"?(L?" Page 1 is missing from the scan.":" Strana 1 nedostaje u skenu."):""}</p></section>`).join("")+`<section id="ch-izvori"><h2>${t("izvori")}</h2>${other()}</section><section id="ch-osvesci"><h2>${t("osvesci")}</h2>${about()}</section>`}
function openStory(ch,{hash=true}={}){if(story.hidden){sback=document.activeElement;fillStory();story.hidden=false;layers();story.scrollTop=0;requestAnimationFrame(()=>story.classList.add("on"))}
  const s=ch&&$("#ch-"+ch);if(s){story.scrollTop=0;requestAnimationFrame(()=>{story.scrollTop=s.getBoundingClientRect().top-story.getBoundingClientRect().top+story.scrollTop-(small()?70:40)})}
  if(hash)setHash("p-"+(ch||"skok"));$("#sclose").focus({preventScroll:true})}
function closeStory({hash=true}={}){if(story.hidden)return;story.classList.remove("on");story.hidden=true;layers();if(hash)setHash(S.sel||"");if(sback&&sback.isConnected)sback.focus({preventScroll:true})}
story.addEventListener("scroll",()=>{let cur="";for(const [i] of CHN()){const s=$("#ch-"+i);if(s&&s.getBoundingClientRect().top<innerHeight*.4)cur=i}$$("#snav a").forEach(a=>a.classList.toggle("on",a.dataset.chap===cur))},{passive:true});

/* ---------- looks, language, address ---------- */
let quiet=false;
function setHash(h){const w="#"+(h||S.look);if(location.hash===w)return;quiet=true;try{location.hash=w}catch(e){}setTimeout(()=>quiet=false,60)}
function setLook(k,{hash=true}={}){if(!VIEWS[k])return;const old=S.look;S.look=k;root.dataset.look=k;store.set("look",k);
  $$(".view").forEach(v=>v.hidden=v.id!=="v-"+k);$$("[data-look-btn]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.lookBtn===k));
  if(old!==k&&VIEWS[old].hide)VIEWS[old].hide();
  scanOn(k==="sveska"&&!!S.sel&&P[S.sel].pg.length>0);if(k==="sveska"&&S.sel)scanSide(S.sel);
  VIEWS[k].show(old!==k);if(hash)setHash(S.sel||"")}
const scriptText=()=>{const b=$("#bscript"),k=S.lat?"cyr":"lat";b.innerHTML=`<span class="lg">${t(k)}</span><span class="sm">${t(k+"S")}</span>`;b.setAttribute("aria-label",t(k)+", "+t("names"))};
function setScript(v,first){S.lat=v;store.set("lat",v?1:0);root.dataset.script=v?"lat":"cyr";scriptText();if(first)return;
  for(const k in VIEWS)VIEWS[k].script&&VIEWS[k].script();const e=S.sel&&$(".hw.big",pbody);if(e)e.outerHTML=hw(ink(S.sel),"hw big")}
function setLang(n,first){L=n;store.set("lang",n);root.lang=n?"en":"cnr";document.title=t("title");
  $$("[data-t]").forEach(e=>e.textContent=t(e.dataset.t));$$("[data-tl]").forEach(e=>e.setAttribute("aria-label",t(e.dataset.tl)));q.placeholder=t("ph");scriptText();
  $$("[data-lang]").forEach(b=>b.setAttribute("aria-pressed",+b.dataset.lang===n));
  if(first)return;for(const k in VIEWS)VIEWS[k].lang&&VIEWS[k].lang();
  if(S.sel){const y=pbody.scrollTop;pbody.innerHTML=card(S.sel);pbody.scrollTop=y}
  if(!story.hidden){const y=story.scrollTop/story.scrollHeight;fillStory();story.scrollTop=y*story.scrollHeight}
  if(!finder.hidden)fill();if(!viewer.hidden)openPage(vpage)}
function route(){const h=decodeURIComponent(location.hash.slice(1));
  if(VIEWS[h]){closeStory({hash:false});closePerson({hash:false});if(S.look!==h)setLook(h,{hash:false});return}
  if(h.startsWith("p-")){openStory(h.slice(2),{hash:false});return}
  if(P[h]){closeStory({hash:false});if(S.sel!==h)openPerson(h,{hash:false})}}
addEventListener("hashchange",()=>{if(!quiet)route()});

document.addEventListener("click",e=>{const b=e.target.closest("button,a");if(!b)return;
  if(b.dataset.id){e.preventDefault();const id=b.dataset.id;closePage();if(!story.hidden)closeStory({hash:false});closeFinder(false);openPerson(id)}
  else if(b.dataset.page)openPage(+b.dataset.page);
  else if(b.dataset.chap){e.preventDefault();closePage();openStory(b.dataset.chap)}
  else if(b.dataset.lookBtn){e.preventDefault();setLook(b.dataset.lookBtn)}
  else if(b.dataset.lang)setLang(+b.dataset.lang)});
$("#bsearch").onclick=openFinder;$("#bstory").onclick=()=>openStory("skok");$("#pclose").onclick=()=>closePerson();$("#fclose").onclick=()=>closeFinder();$("#sclose").onclick=()=>closeStory();
document.addEventListener("keydown",e=>{
  if(e.key==="Escape"){if(!viewer.hidden)closePage();else if(!finder.hidden)closeFinder();else if(!story.hidden)closeStory();else if(S.sel)closePerson();return}
  if(!viewer.hidden){if(e.key==="ArrowRight")$("#vnext").click();if(e.key==="ArrowLeft")$("#vprev").click();return}
  if(e.target.matches("input"))return;if(e.key==="/"){e.preventDefault();openFinder();return}
  if(S.sel&&story.hidden&&finder.hidden&&(e.key==="ArrowLeft"||e.key==="ArrowRight")){const s=seq(S.sel),i=s?s.indexOf(S.sel)+(e.key==="ArrowRight"?1:-1):-1;if(s&&s[i]){e.preventDefault();openPerson(s[i])}}});
/* a printed name next to the pointer, for anyone who does not read the handwriting */
const tip=$("#tip");addEventListener("pointermove",e=>{if(e.pointerType!=="mouse")return;const n=e.target.closest&&e.target.closest(".port [data-id],.port [data-of],#v-godovi .rn");if(!n||e.buttons){tip.hidden=true;return}
  const id=n.dataset.id,p=P[id||n.dataset.of];if(tip.dataset.k!==(id||"u"+p.id)+L){tip.dataset.k=(id||"u"+p.id)+L;const u=!id&&n.dataset.w;tip.textContent=id?full(p)+(p.y[L]&&!p.y[L].startsWith(L?"died":"umrla")?", "+p.y[L]:""):u}
  tip.hidden=!tip.textContent;const w=tip.offsetWidth;tip.style.transform=`translate(${Math.min(e.clientX+16,innerWidth-w-8)}px,${e.clientY+20>innerHeight-50?e.clientY-46:e.clientY+20}px)`},{passive:true});
addEventListener("pointerleave",()=>tip.hidden=true);
let rs=0;addEventListener("resize",()=>{clearTimeout(rs);rs=setTimeout(()=>{VIEWS[S.look].resize&&VIEWS[S.look].resize()},120)});
