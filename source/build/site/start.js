/* ---------- start ---------- */
$("#zwhole").onclick=()=>{if(S.sel)closePerson();VIEWS[S.look].whole&&VIEWS[S.look].whole()};
$("#zin").onclick=()=>VIEWS[S.look].zoom&&VIEWS[S.look].zoom(1.5);
$("#zout").onclick=()=>VIEWS[S.look].zoom&&VIEWS[S.look].zoom(1/1.5);
$("[data-look-home]").addEventListener("click",e=>{e.preventDefault();e.stopPropagation();closePage();closeFinder(false);closeStory({hash:false});if(S.sel)closePerson();VIEWS[S.look].home&&VIEWS[S.look].home()});
$("#bscript").onclick=()=>setScript(!S.lat);
setScript(store.get("lat")==="1",true);
setLang(+(store.get("lang")||0)?1:0,true);
{const h=location.hash.slice(1),k=store.get("look");setLook(VIEWS[h]?h:k&&VIEWS[k]?k:"orah",{hash:false});if(h&&!VIEWS[h])route()}
