# -*- coding: utf-8 -*-
"""Put the site together. offline: one file with everything inside. web: index.html with the page images beside it."""
import json, io, os, sys, base64, shutil
DEV="dev" in sys.argv; S="build/site/"; rd=lambda p:io.open(p,encoding="utf8").read()
hw=json.loads(rd("build/hw.json")); lt=json.loads(rd("build/lat.json")); D=rd("build/data.json"); img=rd("build/img.json")
J=lambda s:s.replace("</","<\\/")
def svg(k,h): return f'<svg viewBox="0 0 {hw[k]["w"]} {hw[k]["h"]}" aria-hidden="true"><path fill-rule="evenodd" d="{hw[k]["d"]}"/></svg>'
# the same name in Latin letters, on the same writing line and at the same size
LA=f'<svg class="la" viewBox="0 {round(lt["t_parausic"]["b"]-hw["t_parausic"]["b"],1)} {hw["t_parausic"]["w"]} {hw["t_parausic"]["h"]}" aria-hidden="true"><path fill-rule="evenodd" d="{lt["t_parausic"]["d"]}"/></svg>'
BRAND=(f'<span class="b-orah">{svg("t_parausic",72).replace("<svg ",'<svg class="cy" ')}{LA}<i data-t="tag">Rodoslov bratstva iz Skoka, od 1735. godine</i></span>'
 '<span class="b-godovi"><b>Paraušići</b><i data-t="gtag">Jedan god za svaku godinu od 1735.</i></span>'
 '<span class="b-sveska"><b>1735</b><i>ПАРАУШИЋИ<br>PARAUŠIĆI<br>СКОК<br>DROBNJAK</i></span>')
def make(offline):
    b64=lambda p:"data:image/webp;base64,"+base64.b64encode(open(p,"rb").read()).decode()
    data=f"const D={J(D)};\nconst HW={J(json.dumps(hw,separators=(',',':')))};\nconst LT={J(json.dumps({k:v for k,v in lt.items() if k!="t_parausic"},separators=(',',':')))};\nconst IMG={img};\n"
    if offline:
        pg={x[:-5]:b64("build/p/"+x) for x in os.listdir("build/p")}; fg={x[:-5]:b64("build/f/"+x) for x in os.listdir("build/f")}
        data+="const EXT=' target=\"_blank\" rel=\"noopener\"';\nconst PG="+json.dumps(pg)+",FG="+json.dumps(fg)+";\nconst PAGESRC=n=>PG[n],FIGSRC=k=>FG[k];\n"
    else: data+='const EXT=" rel=noopener";\nconst PAGESRC=n=>"p/"+n+".webp",FIGSRC=k=>"f/"+k+".webp";\n'
    views="\n".join(rd(S+f) for f in ("orah.js","godovi.js","sveska.js") if os.path.exists(S+f))
    h=rd(S+"index.tpl.html")
    views=views.replace("/*POS*/{lab:{},nut:{}}/*END*/",rd("build/pos.json").strip() if os.path.exists("build/pos.json") else "{lab:{},nut:{}}")
    views=views.replace("/*DEV*/","" if not DEV else "window.__orah={T,LB,ROOTS,units,size,bunch,GY,WW,POS,draw,cam,light:()=>light(hiId,false)};window.__P=P;window.__HW=HW;window.__LT=LT;window.__plain=plain;")
    for k,v in (("/*CSS*/",rd(S+"style.css")),("/*BRAND*/",BRAND),("/*DATA*/",data),("/*CORE*/",rd(S+"core.js")),("/*VIEWS*/",views),("/*START*/",rd(S+"start.js"))): h=h.replace(k,v,1)
    return h
os.makedirs("build/out/web/p",exist_ok=True); os.makedirs("build/out/web/f",exist_ok=True)
w=make(False); assert w.count('<html ')==1; w=w.replace('<html ','<html data-web ',1); io.open("build/out/web/index.html","w",encoding="utf8",newline="\n").write(w)
for a in "pf":
    for x in os.listdir("build/"+a): shutil.copyfile(f"build/{a}/{x}",f"build/out/web/{a}/{x}")
o=make(True); io.open("build/out/parausici.html","w",encoding="utf8",newline="\n").write(o)
print("web",len(w.encode())//1024,"KB  offline",len(o.encode())//1024,"KB")
