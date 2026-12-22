# -*- coding: utf-8 -*-
"""Everyone in the family, how they are related, and where each fact comes from."""
import json, io
import izvori as IZ
me=json.load(io.open("build/me.json",encoding="utf8")); en=json.load(io.open("build/en.json",encoding="utf8"))
P={}
def major(id,g,father,name,of,of_en,b,d,y,life,src,pages=(),kids=(),wives=(),nick=None,sur=None,mother=None,ye=None,house=None,notes=(),wn=None,fig=()):
    P[id]=dict(id=id,g=g,f=father,m=mother,sex="m",n=name,of=[of,of_en],nick=nick,b=b,d=d,y=[y,ye or y.replace("oko ","c. ")],life=life,src=src,pg=list(pages),kids=list(kids),w=list(wives),
               wn=wn,sur=sur,house=house,notes=list(notes),fig=list(fig),bio=[me["T"][id],en["T"][id]],major=1)
def minor(id,g,name,role,text,y="",ye=None,b=None,d=None,sex="f",f=None,m=None,h=None,kids=(),w=(),src="ms",pg=(),nick=None,nameless=0,notes=(),en_name=None,sur=None):
    P[id]=dict(id=id,g=g,f=f,m=m,h=h,sex=sex,n=name,ne=en_name,of=role,nick=nick,b=b,d=d,y=[y,ye if ye is not None else y.replace("oko ","c. ")],life=None,src=src,pg=list(pg),kids=list(kids),w=list(w),
               notes=list(notes),bio=[[text[0]],[text[1]]] if text else [[],[]],nameless=nameless,sur=sur)
U=lambda n,s,**k:dict(u=n,s=s,**k)

# ---- I - III
major("milovan1",1,None,"Milovan","rodonačelnik","the forefather",1735,None,"oko 1735",["Rođen oko 1735.","Born around 1735"],"ms",[26,27],["sava2","radovan2"])
major("sava2",2,"milovan1","Sava","Milovanov","son of Milovan",1763,None,"1762–65",["Rođen između 1762. i 1765.","Born between 1762 and 1765"],"ms",[28],["stanko","stankov_brat"],nick="Gaga")
major("radovan2",2,"milovan1","Radovan","Milovanov","son of Milovan",1768,None,"oko 1768",["Rođen oko 1768.","Born around 1768"],"ms",[28,29],["lazar3","simeun3","milan"],["sestra_k"],nick="Ado")
major("stanko",3,"sava2","Stanko","Savin","son of Sava",1800,None,"oko 1800",["Rođen oko 1800.","Born around 1800"],"ms",[30],["jovan","milos4","sava4"])
major("lazar3",3,"radovan2","Lazar","Radovanov","son of Radovan",1806,None,"1805–07",["Rođen oko 1805–1807, ubijen iz puške","Born around 1805–1807, shot dead"],"ms",[30,31],["marko","zelen","toma","mina"],mother="sestra_k")
major("simeun3",3,"radovan2","Simeun","Radovanov","son of Radovan",1810,None,"oko 1810",["Rođen oko 1810.","Born around 1810"],"ms",[31],["pujo"],mother="sestra_k",fig=["simeun31"],
  notes=[["Riječ poslije „u Dolu iz“ u prepisu je ostavljena prazna. U svesci (str. 31) najviše liči na „vala“.","The word after “at Do, from” is left blank in the typed copy. In the notebook (p. 31) it looks most like “vala”."]])
major("milan",3,"radovan2","Milan","Radovanov","son of Radovan",1813,None,"oko 1813",["Rođen oko 1813.","Born around 1813"],"ms",[31],["jako"],mother="sestra_k")
# ---- IV
major("jovan",4,"stanko","Jovan","Stankov","son of Stanko",1827,1904,"oko 1827 – 1904",["Rođen između 1826. i 1828, umro 1904.","Born between 1826 and 1828, died 1904"],"ms",[32],["zivko",U(3,"f")],house=1)
major("milos4",4,"stanko","Miloš","Stankov","son of Stanko",1835,None,"oko 1835",["Rođen oko 1835.","Born around 1835"],"ms",[33],["nedjeljko",U(3,"f")],house=2)
major("sava4",4,"stanko","Sava","Stankov","son of Stanko",1838,1920,"oko 1838 – 1920",["Oko 1838 – 1920.","Around 1838 – 1920"],"ms",[33],["djuro","drago",U(2,"f")],house=3)
major("marko",4,"lazar3","Marko","Lazarev","son of Lazar",1837,1890,"1837 – 1890",["1837 – 1890.","1837 – 1890"],"ws")
major("zelen",4,"lazar3","Zelen","Lazarev","son of Lazar",1840,None,"1840",["Rođen 1840, trag mu se gubi u Bosni poslije 1879.","Born 1840, trace of him lost in Bosnia after 1879"],"ws",[],["manja"],wn=["ime nije zapisano","name not recorded"])
major("toma",4,"lazar3","Toma","Lazarev","son of Lazar",1844,1883,"1844 – 1883",["1844 – 1883.","1844 – 1883"],"ms",[39],["luka","lazar5"],["tomina_zena"],
  notes=[["U prepisu piše da se Luka „utopio“ u vodi. U svesci (str. 39) piše „uguši se“.","The typed copy says that Luka “drowned”. The notebook (p. 39) says that he “suffocated” in the water."]])
major("mina",4,"lazar3","Mina","Lazarev","son of Lazar",1849,1897,"1849 – 1897",["1849 – 1897, ubijen","1849 – 1897, murdered"],"ws",nick="Minja",sur=["Pareušić u dokumentima iz 1875, Parušić na mramoru iz 1897.","Pareušić in the documents of 1875, Parušić on the marble stone of 1897"],
  notes=[["Ovdje piše da je njivu „Jaukuša“ od Manje otkupio Mina, a na str. 19 da ju je otkupio Lazar.","Here it says that Mina bought the field “Jaukuša” from Manja. Page 19 says that Lazar bought it."]])
major("pujo",4,"simeun3","Pujo","Simeunov","son of Simeun",1845,1877,"oko 1845 – 1877",["Oko 1845 – 1877, poginuo na oslobođenju Nikšića","Around 1845 – 1877, killed in the liberation of Nikšić"],"ms",[38],[U(2,"f"),"radosav"],house=5)
major("jako",4,"milan","Radovan","Milanov","son of Milan",1848,1918,"oko 1848 – 1918/19",["Oko 1848 – 1918. ili 1919.","Around 1848 – 1918 or 1919"],"ms",[38],["milic",U(2,"f")],nick="Jako",house=6,wn=["ime nije zapisano","name not recorded"],
  notes=[["U svesci (str. 38) doslovno piše „umro je 1918 i 1919“. U prepisu je „1918. ili 1919“.","The notebook (p. 38) literally says “he died in 1918 and 1919”. The typed copy has “1918 or 1919”."]])
# ---- V
major("zivko",5,"jovan","Živko","Jovanov","son of Jovan",1865,1952,"186_ – 1952",["Rođen 186_, umro 1952.","Born 186_, died 1952"],"ms",[40,41],["veljko","rajko_z","branko",U(3,"f")],["bozana"],sur=["Parušić","Parušić"],
  notes=[["Posljednja cifra godine rođenja ostavljena je prazna i u svesci.","The last digit of the year of birth is left blank in the notebook too."]])
major("nedjeljko",5,"milos4","Neđeljko","Milošev","son of Miloš",1873,1943,"18__ – 1943",["Rođen 18__, poginuo 1943.","Born 18__, killed 1943"],"ms",[41,42],["mile","mirko","rajko_n",U(8,"f")],["nedj_prva","stanica"],sur=["Parušić","Parušić"],
  notes=[["Godina rođenja nije upisana ni u svesci. Na godovima stoji oko 1873, jer autor (str. 22) kaže da je rođen između 1870. i 1880.","The year of birth is not given in the notebook either. The rings place it around 1873, because the author (p. 22) says he was born between 1870 and 1880."]])
major("djuro",5,"sava4","Đuro","Savin","son of Sava",1881,None,"1881",["Rođen 1881, umro prije oca, od rana sa Bregalnice","Born 1881, died before his father of wounds from Bregalnica"],"ms",[42,43],["uros","vojo","raso","djordjije",U(1,"f")],["milica_l"],
  notes=[["Posljednja cifra godine rođenja u svesci je prepravljana. Čita se 1881.","The last digit of the year of birth has been written over in the notebook. It reads 1881."]])
major("drago",5,"sava4","Drago","Savin","son of Sava",1884,1919,"1884 – 1919",["1884 – 1919. (u tekstu sveske i 1918)","1884 – 1919 (the notebook also says 1918)"],"ms",[43],fig=["drago43a","drago43b"],
  notes=[["U svesci (str. 43) stoje dvije godine smrti: 1919. u zaglavlju i „sredinom 1918“ u tekstu. Prepis na oba mjesta ima 1918.","The notebook (p. 43) gives two years of death: 1919 in the heading and “mid-1918” in the text. The typed copy has 1918 in both places."]])
major("lazar5",5,"toma","Lazar","Tomin","son of Toma",1874,1941,"1874 – 1941",["1874 – Aranđelovdan 1941.","1874 – 21 November 1941"],"ms",[44,45,46,47],["obrad","milka","krstinja","mirko_l","vule"],["zlatana_b"],mother="tomina_zena",house=4,sur=["Parušić","Parušić"])
major("radosav",5,"pujo","Radosav","Pujov","son of Pujo",1874,1956,"1874 – 1956",["1874 – 1956.","1874 – 1956"],"ms",[47,48],["savic","milovan6","milun","milisav","simeun6","miljan"],["pava"],sur=["Parušić","Parušić"])
major("milic",5,"jako","Milić","Radovanov","son of Radovan-Jako",1884,1946,"1884 – 1946",["1884 – 1946.","1884 – 1946"],"ms",[48,49],["blazo",U(2,"m",d=1922),U(3,"f")],["petrusa"],sur=["Parušić","Parušić"],fig=["milic48","milic49"],
  notes=[["U prepisu u zaglavlju stoji da je umro 1964. U svesci na str. 48 i 49 piše 1946.","The heading in the typed copy says he died in 1964. The notebook says 1946, on both p. 48 and p. 49."]])
# ---- VI
major("obrad",6,"lazar5","Obrad","Lazarev","son of Lazar",1899,1970,"1899 – 1970",["14. februar 1899 – 23. mart 1970.","14 February 1899 – 23 March 1970"],"ms",[50,51,52,53,54,55,56],["milorad","zorka","zlatana_o",U(3,"m"),U(3,"f")],["danica"],mother="zlatana_b",sur=["Paraušić","Paraušić"],fig=["obrad52","obrad54a","obrad54b","obrad55"],
  notes=[["U prepisu mu se sestra zove „Mileva“. U svesci (str. 52) piše Milka.","The typed copy calls his sister “Mileva”. The notebook (p. 52) says Milka."],
         ["Uroš je u svesci (str. 54) doslovno rekao „apozicija“. Prepis je to ispravio u „opozicija“, pa se šala izgubila.","In the notebook (p. 54) Uroš literally says “apozicija” when he means “opozicija”, the opposition. The typed copy corrected him, and the joke was lost."],
         ["U prepisu su ispuštene riječi „odvažnošću“ (str. 54) i „skoro“ ispred „isključivo članovi KPJ“ (str. 55).","The typed copy leaves out the words “boldness” (p. 54) and “almost” before “exclusively members of the KPJ” (p. 55)."]])
major("vule",6,"lazar5","Vule","Lazarev","son of Lazar",1907,None,"1907",["Rođen krajem marta 1907.","Born at the end of March 1907"],"ms",[56,57],["milos_v",U(2,"f")],["draginja"],mother="zlatana_b",sur=["Paraušić","Paraušić"])
major("savic",6,"radosav","Savić","Radosavljev","son of Radosav",1892,1952,"1892 – 1952",["1892 – 1952.","1892 – 1952"],"savic",[57],["novica","dragan","darinka","dragica_s","mira"],["vukosava"],mother="pava",sur=["Paraušić, oblik koji je on uveo oko 1920.","Paraušić, the spelling he introduced around 1920"],
  notes=[["U poglavlju o prezimenu (str. 23) godina njegove smrti ostavljena je prazna. Godina 1952. je samo u prepisu.","In the chapter on the surname (p. 23) the year of his death is left blank. The year 1952 is only in the typed copy."]])
major("milovan6",6,"radosav","Milovan","Radosavljev","son of Radosav",1894,1944,"1894 – 1944",["1894 – 1944, poginuo od bombe","1894 – 1944, killed by a bomb"],"we",[],["dragica_m","milusa"],mother="pava",sur=["Parušić","Parušić"],wn=["ime nije zapisano","name not recorded"])
major("milun",6,"radosav","Milun","Radosavljev","son of Radosav",1896,1945,"1896 – 1945",["1896 – 1945.","1896 – 1945"],"we",[],[],["vidna"],mother="pava",sur=["Parušić","Parušić"])
major("milisav",6,"radosav","Milisav","Radosavljev","son of Radosav",1899,None,"1899 – ____",["Rođen 1899, godina smrti nije upisana","Born 1899, year of death not given"],"we",[],["radosav7"],["natalija"],mother="pava",sur=["Paraušić","Paraušić"],
  notes=[["Godina smrti ostavljena je prazna i u prepisu.","The year of death is left blank in the typed copy too."]])
major("simeun6",6,"radosav","Simeun","Radosavljev","son of Radosav",1903,1942,"1903 – 1942",["1903 – 1942, strijeljan","1903 – 1942, shot"],"we",[],[U(1,"m"),U(1,"f")],["popovic"],mother="pava",sur=["Paraušić","Paraušić"])
major("miljan",6,"radosav","Miljan","Radosavljev","son of Radosav",1906,1991,"1906 – 1991",["1906 – 1991.","1906 – 1991"],"we",[],[U(2,"m")],["mariola"],mother="pava",sur=["Parušić","Parušić"])
major("blazo",6,"milic","Blažo","Milićev","son of Milić",1914,1982,"1914 – 1982",["1914 – 1982.","1914 – 1982"],"we",[],[],["melanija"],mother="petrusa",nick="Mujo",sur=["Parušić","Parušić"])
major("branko",6,"zivko","Branko","Živkov","son of Živko",1914,1991,"1914 – 1991",["1914 – 1991.","1914 – 1991"],"we",[],["rados"],["milka_v"],mother="bozana",sur=["Parušić","Parušić"],
  notes=[["„Od 1945. do 1991.“ je vjerovatno greška u kucanju: uhapšen je krajem 1951.","“From 1945 to 1991” is probably a typing error: he was arrested at the end of 1951."]])
major("mile",6,"nedjeljko","Miloš","Neđeljkov","son of Neđeljko",1908,1992,"1908 – 1992",["1908 – 1992.","1908 – 1992"],"we",[],[U(2,"m"),U(2,"f")],["mitra"],mother="nedj_prva",nick="Mile")
major("mirko",6,"nedjeljko","Mirko","Neđeljkov","son of Neđeljko",1924,None,"1924",["Rođen jula 1924.","Born July 1924"],"we",[],[U(2,"f")],mother="stanica",wn=["dva braka, imena nisu zapisana","two marriages, names not recorded"],
  notes=[["Bilješka „P.S.“ na kraju ostala je nedovršena i u prepisu.","The “P.S.” at the end is unfinished in the typed copy too."]])
major("uros",6,"djuro","Uroš","Đurov","son of Đuro",1906,1988,"1906 – 1988",["1906 – 1988.","1906 – 1988"],"we",[],[U(2,"m"),U(1,"f")],["jela"],mother="milica_l")
major("vojo",6,"djuro","Vojislav","Đurov","son of Đuro",1910,1991,"1910 – 1991",["1910 – 1991.","1910 – 1991"],"we",[],[U(3,"m"),U(2,"f")],["draga"],mother="milica_l",nick="Vojo")
major("raso",6,"djuro","Radomir","Đurov","son of Đuro",1914,1945,"1914 – 1945",["1914 – 1945, poginuo kod Sarajeva","1914 – 1945, killed near Sarajevo"],"we",[],[],mother="milica_l",nick="Rašo",
  notes=[["U istom tekstu stoje dva datuma smrti: „februara 1945“ i „sredinom 1945“.","The same text gives two dates of death: “February 1945” and “mid-1945”."]])
major("milorad",7,"obrad","Milorad","Obradov","son of Obrad",1925,2010,"1925 – 2010",["Skok 1925 – Beograd 2010, autor sveske","Skok 1925 – Belgrade 2010, author of the notebook"],"we",[],[],mother="danica",sur=["Paraušić","Paraušić"])

# ---- the line down to today, from the family
minor("zorka",7,"Zorka",["Obradova","daughter of Obrad"],["Obrad je imao pet šćeri, a sveska imenom pominje samo Zlatanu. Zorka je upisana po kazivanju Lazara Popadića, njenog unuka: Lazar Tomin bio je Zorkin djed po ocu i Željkin pradjed.",
  "Obrad had five daughters, but the notebook gives the name of only one, Zlatana. Zorka is entered on the word of Lazar Popadić, her grandson: Lazar, son of Toma, was Zorka's grandfather on her father's side and Željka's great-grandfather."],f="obrad",m="danica",kids=["zeljka"],src="fam")
minor("zeljka",8,"Željka Popadić",["Zorkina, rođena Ceranić","daughter of Zorka, née Ceranić"],["Majka Lazara Popadića. Udata za Slavoljuba Popadića. Djevojačko prezime Ceranić upisano je po sjećanju.","Mother of Lazar Popadić. Married to Slavoljub Popadić. Her maiden name, Ceranić, is entered from memory."],f=None,m="zorka",h="slavoljub",kids=["lazar9"],src="fam")
minor("slavoljub",8,"Slavoljub Popadić",["Željkin muž","husband of Željka"],["Otac Lazara Popadića. Njegova strana porodice nije dio ovog rodoslova.","Father of Lazar Popadić. His side of the family is not part of this tree."],sex="m",w=["zeljka"],kids=["lazar9"],src="fam")
minor("lazar9",9,"Lazar Popadić",["Željkin","son of Željka"],["Deveta generacija od Milovana. Autor je u šemi i predvidio devet generacija.","The ninth generation from Milovan. The author planned his chart for exactly nine generations."],sex="m",f="slavoljub",m="zeljka",src="fam")

# ---- wives and children who have no chapter of their own
minor("sestra_k",2,"Sestra Vasilja Karadžića",["žena Radovana Milovanovog","wife of Radovan, son of Milovan"],["Kandina ćerka sa Tušine. Pobjegla je i udala se za Radovana dok je Vasilj bio na vojevanju. Kad je Vasilj došao po nju, izašla je pred njega i uhvatila mu konja za uzdu. Ime joj nije zapamćeno.","Kanda's daughter, from Tušina. She ran away and married Radovan while Vasilj was at war. When Vasilj came for her, she went out to meet him and took his horse by the bridle. Her name has been forgotten."],h="radovan2",pg=[28,29],nameless=1,en_name="The sister of Vasilj Karadžić")
minor("stankov_brat",3,"Stankov brat",["Savin sin","son of Sava"],["Odselio je za Bosnu i o njemu se dalje ništa ne zna. Autor misli da bi on mogao biti onaj koji je ranio Đoka Malovića.","He moved away to Bosnia and nothing more is known about him. The author thinks he may be the one who wounded Đoko Malović."],sex="m",f="sava2",pg=[28,30],nameless=1,en_name="Stanko's brother")
minor("tomina_zena",4,"Tomina žena",["žena Tome Lazarevog","wife of Toma, son of Lazar"],["Otišla je sa Tomom u Bosnu i ostala udovica 1883. Preudala se za nekog Erdeljevića i u drugom braku imala dvije šćeri. „Udajem se zbog velike sirotinje“, rekla je sama.","She went to Bosnia with Toma and was widowed in 1883. She remarried, to a man named Erdeljević, and had two daughters in her second marriage. “I am marrying because of great poverty,” she said herself."],h="toma",pg=[39,44],nameless=1,en_name="Toma's wife")
minor("manja",5,"Manja",["Zelenova","daughter of Zelen"],["Imala je desetak godina kad je otac 1879. otišao u Bosnu i ostavio je kod strica Marka. Poslije Markove smrti bila je vlasnik imanja. Na str. 19 autor je zove Lazarevom rođenom tetkom, ali kao Zelenova ćerka bila bi mu sestra od strica.","She was about ten when her father left for Bosnia in 1879 and left her with her uncle Marko. After Marko's death she owned the property. On p. 19 the author calls her Lazar's aunt, but as Zelen's daughter she would have been his first cousin."],y="oko 1869",b=1869,f="zelen",src="mix",pg=[19])
minor("luka",5,"Luka",["Tomin","son of Toma"],["Bolovao je od epilepsije. Sjedio je pored potoka, glava mu je klonula i ugušio se u vodi. Imao je oko 12 godina.","He suffered from epilepsy. He was sitting beside a stream when his head dropped and he suffocated in the water. He was about 12."],y="oko 1871 – oko 1883",b=1871,d=1883,sex="m",f="toma",m="tomina_zena",pg=[39])
minor("bozana",5,"Božana Radulović",["žena Živka Jovanovog","wife of Živko, son of Jovan"],["Iz Pošćenja. Njen brat Rade vratio se 1929. iz Amerike i udružio domaćinstvo sa Živkovim.","From Pošćenje. Her brother Rade came back from America in 1929 and joined his household to Živko's."],h="zivko",pg=[40,41])
minor("nedj_prva",5,"Prva žena Neđeljkova",["žena Neđeljka Miloševog","wife of Neđeljko, son of Miloš"],["Umrla je 1908, odmah kad je rodila sina Mila. Ime joj nije zapisano.","She died in 1908, straight after giving birth to her son Mile. Her name was not recorded."],y="umrla 1908",ye="died 1908",d=1908,h="nedjeljko",pg=[41],nameless=1,en_name="Neđeljko's first wife")
minor("stanica",5,"Stanica Stanić",["druga žena Neđeljka Miloševog","second wife of Neđeljko, son of Miloš"],["Iz sela Javorje u Jezerima.","From the village of Javorje in Jezera."],h="nedjeljko",pg=[41])
minor("milica_l",5,"Milica Lasica",["žena Đura Savinog","wife of Đuro, son of Sava"],["Iz Grabovice.","From Grabovica."],h="djuro",pg=[43])
minor("zlatana_b",5,"Zlatana Bošković",["žena Lazara Tominog","wife of Lazar, son of Toma"],["Iz Župe Nikšićke. „Kažu da je u svemu bila rijetko dobra žena i čovjek.“ Umrla je od španjolice, dok je Lazar još bio u Americi.","From Župa Nikšićka. “They say that in everything she was a rarely good woman and human being.” She died of the Spanish flu while Lazar was still in America."],y="umrla 1918",ye="died 1918",d=1918,h="lazar5",pg=[47,52,53])
minor("pava",5,"Pava Peković",["žena Radosava Pujovog","wife of Radosav, son of Pujo"],["Iz Župe Nikšićke, oko osam godina starija od Radosava. U tekstu o Milunu autor piše da je bila „dosta surova i arogantna“.","From Župa Nikšićka, about eight years older than Radosav. In the chapter on Milun the author writes that she was “rather harsh and arrogant”."],y="oko 1866",b=1866,h="radosav",src="mix",pg=[47])
minor("petrusa",5,"Petruša Karadžić",["žena Milića Radovanovog","wife of Milić, son of Radovan-Jako"],["Njen miraz Milić je davao na zajam da bi mogao napraviti kuću. Poslije njene smrti živio je izrazito teško.","Milić lent out her dowry so that he could build a house. After her death he lived in real hardship."],y="umrla 1934",ye="died 1934",d=1934,h="milic",pg=[38,48,49])
minor("veljko",6,"Veljko",["Živkov","son of Živko"],["Umro je 1914. kao dijete od pet godina, u ista dva dana kad i brat Rajko.","He died in 1914 as a child of five, within the same two days as his brother Rajko."],y="oko 1909 – 1914",b=1909,d=1914,sex="m",f="zivko",m="bozana",pg=[40])
minor("rajko_z",6,"Rajko",["Živkov","son of Živko"],["Umro je 1914. kao dijete od tri godine, u ista dva dana kad i brat Veljko.","He died in 1914 as a child of three, within the same two days as his brother Veljko."],y="oko 1911 – 1914",b=1911,d=1914,sex="m",f="zivko",m="bozana",pg=[40])
minor("rajko_n",6,"Rajko",["Neđeljkov","son of Neđeljko"],["Umro je kao dijete od dvije godine.","He died as a child of two."],y="oko 1931 – 1933",b=1931,d=1933,sex="m",f="nedjeljko",m="stanica",pg=[41])
minor("djordjije",6,"Đorđije",["Đurov","son of Đuro"],["Umro je kao dijete.","He died as a child."],sex="m",f="djuro",m="milica_l",pg=[42])
minor("milka",6,"Milka",["Lazareva","daughter of Lazar"],["Obradova mlađa sestra. U prepisu je greškom upisana kao Mileva.","Obrad's younger sister. In the typed copy she is wrongly entered as Mileva."],f="lazar5",m="zlatana_b",pg=[52])
minor("krstinja",6,"Krstinja",["Lazareva","daughter of Lazar"],["Obradova mlađa sestra.","Obrad's younger sister."],f="lazar5",m="zlatana_b",pg=[52])
minor("mirko_l",6,"Mirko",["Lazarev","son of Lazar"],["Umro je 1904, kad je imao samo godinu.","He died in 1904, when he was only a year old."],y="oko 1903 – 1904",b=1903,d=1904,sex="m",f="lazar5",m="zlatana_b",pg=[45])
minor("danica",6,"Danica Durutović",["žena Obrada Lazarevog","wife of Obrad, son of Lazar"],["Iz jedne od najuglednijih porodica u Pivi. Obrad je imao četiri sina i pet šćeri.","From one of the most respected families in Piva. Obrad had four sons and five daughters."],h="obrad",pg=[56])
minor("draginja",6,"Draginja",["žena Vula Lazarevog","wife of Vule, son of Lazar"],["Rano je umrla.","She died early."],h="vule",pg=[57])
minor("vukosava",6,"Vukosava Abazović",["žena Savića Radosavljevog","wife of Savić, son of Radosav"],["Sa Pošćenja.","From Pošćenje."],h="savic",src="we")
minor("vidna",6,"Vidna",["žena Miluna Radosavljevog","wife of Milun, son of Radosav"],["Udala se za Miluna 1933. Objesila se nakon nekoliko mjeseci braka, piše autor, zbog nesloge sa svekrvom.","She married Milun in 1933. She hanged herself after a few months of marriage, the author writes, because of discord with her mother-in-law."],h="milun",src="we")
minor("natalija",6,"Natalija",["žena Milisava Radosavljevog","wife of Milisav, son of Radosav"],["Sina Radosava dobili su nakon 19 godina braka.","Their son Radosav was born after 19 years of marriage."],h="milisav",src="we")
minor("popovic",6,"Popović iz Struga",["žena Simeuna Radosavljevog","wife of Simeun, son of Radosav"],["Iz porodice Popović iz sela Strug kod Boana. Ime joj nije zapisano.","Of the Popović family from the village of Strug, near Boan. Her name was not recorded."],h="simeun6",src="we",nameless=1,en_name="Popović from Strug")
minor("mariola",6,"Mariola",["žena Miljana Radosavljevog","wife of Miljan, son of Radosav"],["Imali su dva sina.","They had two sons."],h="miljan",src="we")
minor("melanija",6,"Melanija Milosavljević",["žena Blaža Milićevog","wife of Blažo, son of Milić"],["Iz Beograda. Blažo se oženio kasno i nije imao djece.","From Belgrade. Blažo married late and had no children."],h="blazo",src="we")
minor("milka_v",6,"Milka Vujinović",["žena Branka Živkovog","wife of Branko, son of Živko"],["Iz Nikšića.","From Nikšić."],h="branko",src="we")
minor("mitra",6,"Mitra",["žena Mila Neđeljkovog","wife of Mile, son of Neđeljko"],["Imali su dva sina i dvije šćeri.","They had two sons and two daughters."],h="mile",src="we")
minor("jela",6,"Jela Šćepanović",["žena Uroša Đurovog","wife of Uroš, son of Đuro"],["Imali su dva sina i jednu šćer.","They had two sons and a daughter."],h="uros",src="we")
minor("draga",6,"Draga Jauković",["žena Voja Đurovog","wife of Vojo, son of Đuro"],["Udala se za Voja krajem 1946. To je jedini brak između Paraušića i Jaukovića, dva nekad zavađena bratstva, u njihovoj istoriji.","She married Vojo at the end of 1946. It is the only marriage between the Paraušići and the Jaukovići, two clans once in a feud, in their history."],h="vojo",src="we")
minor("zlatana_o",7,"Zlatana",["Obradova","daughter of Obrad"],["Umrla je 1937. kao dijete od osam mjeseci. Isto ime nosila je i baba Zlatana.","She died in 1937 as a child of eight months. Her grandmother was called Zlatana too."],y="oko 1936 – 1937",b=1936,d=1937,f="obrad",m="danica",pg=[51])
minor("milos_v",7,"Miloš",["Vulov","son of Vule"],["Umro je kad je imao godinu.","He died at the age of one."],sex="m",f="vule",m="draginja",pg=[57])
for i,n in (("novica","Novica"),("dragan","Dragan")): minor(i,7,n,["Savićev","son of Savić"],None,sex="m",f="savic",m="vukosava",src="we")
minor("darinka",7,"Darinka",["Savićeva","daughter of Savić"],None,f="savic",m="vukosava",src="we",nick="Kosa")
for i,n in (("dragica_s","Dragica"),("mira","Mira")): minor(i,7,n,["Savićeva","daughter of Savić"],None,f="savic",m="vukosava",src="we")
for i,n in (("dragica_m","Dragica"),("milusa","Miluša")): minor(i,7,n,["Milovanova","daughter of Milovan"],None,f="milovan6",src="we")
minor("radosav7",7,"Radosav",["Milisavljev","son of Milisav"],["Rođen je nakon 19 godina braka svojih roditelja. Poginuo je u saobraćajnoj nesreći u dvadesetoj godini.","He was born after his parents had been married for 19 years. He was killed in a road accident at the age of 20."],sex="m",f="milisav",m="natalija",src="we")
minor("rados",7,"Radoš",["Brankov","son of Branko"],["Brankovo jedino dijete.","Branko's only child."],sex="m",f="branko",m="milka_v",src="we")

HOUSES=[dict(root="jovan",n=["Jovanova kuća","Jovan's house"],t=["Na Turiji, u Delića dolu","On Turija, in Delića Do"]),
 dict(root="milos4",n=["Miloševa kuća","Miloš's house"],t=["Pod samim orahom","Right under the walnut"]),
 dict(root="sava4",n=["Savina kuća","Sava's house"],t=["„Kula“ na dva boja","The two-storey “Kula”"]),
 dict(root="lazar3",n=["Lazareva kuća","Lazar's house"],t=["Kuća iz koje je autor sveske","The house the author came from"]),
 dict(root="simeun3",n=["Simeunova kuća","Simeun's house"],t=["Kod samog potoka","Right by the stream"]),
 dict(root="milan",n=["Milanova kuća","Milan's house"],t=["Najslabija kuća u selu","The poorest house in the village"])]
LINE=["milovan1","radovan2","lazar3","toma","lazar5","obrad","zorka","zeljka","lazar9"]

E=[]
def ev(y,m,e,who,lab=None): E.append(dict(y=y,t=[m,e],who=who,lab=lab))
ev(1735,"Oko ove godine rođen je Milovan, prvi predak o kome ima podataka. Skok je tada zaselak Pridvorice.","Around this year Milovan is born, the first ancestor on record. Skok is then a hamlet of Pridvorica.",["milovan1"])
ev(1768,"Oko ove godine rođen je Radovan-Ado, od koga su Adovići. Od njegovog starijeg brata Save-Gage su Gagići.","Around this year Radovan-Ado is born, and the Adovići descend from him. The Gagići descend from his elder brother, Sava-Gaga.",["radovan2","sava2"])
ev(1812,"Radovan brani kulu Šuja Karadžića od Turaka paše Miljevine.","Radovan defends the tower of Šujo Karadžić against the Turks of Pasha Miljevina.",["radovan2"])
ev(1830,"Između dvadesetih i tridesetih godina dolazi do međusobnih ubistava Paraušića i Jaukovića, pa se Skok izdvaja u selo.","Between the 1820s and the 1830s there are killings between the Paraušići and the Jaukovići, and Skok becomes a village of its own.",[],["oko 1830","c. 1830"])
ev(1875,"Mina se žali Senatu na Cetinju što mu u Šavniku ne daju plac za kuću. To je najstariji pisani trag prezimena: Pareušić.","Mina complains to the Senate in Cetinje that Šavnik will not give him a plot for a house. It is the oldest written trace of the surname: Pareušić.",["mina"])
ev(1877,"Pujo gine na oslobođenju Nikšića. Sinu Radosavu su tri godine.","Pujo is killed in the liberation of Nikšić. His son Radosav is three.",["pujo","radosav"])
ev(1879,"Toma, Zelen i Mina rasprodaju imanje i sele za Bosnu. Zelenova Manja ostaje kod strica Marka.","Toma, Zelen and Mina sell off their land and move to Bosnia. Zelen's daughter Manja stays with her uncle Marko.",["toma","zelen","mina","marko"])
ev(1897,"Braća Karadžić, zvani Ogrebine, ubijaju Minu na pola puta od Šavnika do Skoka. Sinovac Lazar u jesen se vraća iz Bosne na njegovo imanje.","The Karadžić brothers, known as the Ogrebine, murder Mina halfway between Šavnik and Skok. In the autumn his nephew Lazar comes back from Bosnia to his property.",["mina","lazar5"])
ev(1907,"Lazar 27. januara odlazi u Ameriku, a sa njim i Radosav. Dva mjeseca kasnije rađa se Lazarev sin Vule.","On 27 January Lazar leaves for America, and Radosav with him. Two months later Lazar's son Vule is born.",["lazar5","radosav","vule"])
ev(1913,"Živko, Neđeljko i Đuro učestvuju u borbi za Skadar. Đuro se javlja i u rat protiv Bugarske i biva teško ranjen na Bregalnici.","Živko, Neđeljko and Đuro take part in the battle for Skadar. Đuro also volunteers for the war against Bulgaria and is badly wounded at Bregalnica.",["zivko","nedjeljko","djuro"])
ev(1914,"Živku i Božani u dva dana umiru sinovi Veljko i Rajko.","Živko and Božana lose their sons Veljko and Rajko within two days.",["zivko","veljko","rajko_z"])
ev(1916,"Drago i Milun odvedeni su u zarobljeništvo u Mađarsku, a Milić je tamo interniran.","Drago and Milun are taken into captivity in Hungary, and Milić is interned there.",["drago","milun","milic"])
ev(1918,"Od španjolice umire Zlatana, Lazareva žena. Sav teret porodice pada na Obrada, kome je 19 godina.","Zlatana, Lazar's wife, dies of the Spanish flu. The whole burden of the family falls on Obrad, who is 19.",["obrad","lazar5"])
ev(1920,"Savić, pisar u opštini Šavnik, uvodi novi oblik prezimena: Paraušić.","Savić, a clerk in the municipality of Šavnik, introduces a new form of the surname: Paraušić.",["savic"],["oko 1920","c. 1920"])
ev(1922,"Lazar i Radosav vraćaju se iz Amerike nakon 15 godina. U jesen komiti Muja Bašovića pale Lazarevu kuću. Miliću u dva dana umiru dva sina.","Lazar and Radosav come back from America after 15 years. In the autumn Mujo Bašović's outlaws burn down Lazar's house. Milić loses two sons, two days apart.",["lazar5","radosav","obrad","milic"])
ev(1936,"Obrad je zatvoren sa uglednijim plemenicima, uglavnom komunistima. U zatvoru provodi 75 dana.","Obrad is jailed with other respected men of the tribe, mostly communists. He spends 75 days in prison.",["obrad"])
ev(1941,"U ustanku su Obrad, Vojo, Mirko i Branko. Na Aranđelovdan umire Lazar.","Obrad, Vojo, Mirko and Branko take part in the uprising. On 21 November Lazar dies.",["obrad","vojo","mirko","branko","lazar5"])
ev(1942,"Partizani strijeljaju učitelja Simeuna, po svim saznanjima bez krivice. Mile je kao partizan ranjen kod Mojkovca.","The Partisans shoot the teacher Simeun, by all accounts without guilt. Mile, a Partisan, is wounded at Mojkovac.",["simeun6","mile"])
ev(1943,"Gine Neđeljko.","Neđeljko is killed.",["nedjeljko"])
ev(1944,"Milovan u Nikšiću gine od savezničke bombe. Obrad je delegat Antifašističke skupštine u Kolašinu.","Milovan is killed by an Allied bomb in Nikšić. Obrad is a delegate to the Anti-Fascist Assembly in Kolašin.",["milovan6","obrad"])
ev(1945,"Rašo gine blizu Sarajeva. Umire Milun.","Rašo is killed near Sarajevo. Milun dies.",["raso","milun"])
ev(1946,"Vojo se ženi Dragom Jauković. To je jedini brak između dva nekad zavađena bratstva. U selu Mokro umire Milić.","Vojo marries Draga Jauković. It is the only marriage between the two clans once in a feud. Milić dies in the village of Mokro.",["vojo","milic"])
ev(1951,"Zbog Rezolucije Informbiroa uhapšen je Branko, a naredne godine i Mirko, koji je bio na Golom Otoku.","Branko is arrested over the Cominform Resolution, and the next year Mirko too, who was held on Goli Otok.",["branko","mirko"])
ev(1970,"Umire Obrad.","Obrad dies.",["obrad"])
ev(1985,"Osamdesetih godina Skok je administrativno ukinut i pripojen Pošćenju.","In the 1980s Skok is administratively abolished and joined to Pošćenje.",[],["1980-te","1980s"])
ev(1995,"Sredinom devedesetih Milorad, Obradov sin, piše ovaj rodoslov u rokovnik.","In the mid-1990s Milorad, Obrad's son, writes this family history in a day planner.",["milorad"],["oko 1995","c. 1995"])
ev(2010,"Milorad umire u Beogradu.","Milorad dies in Belgrade.",["milorad"])
ev(2023,"Autorov sestrić nalazi svesku u Skoku i prekucava je.","The author's nephew finds the notebook in Skok and types it out.",[])

FIX=[ # page, notebook, typed copy, evidence, who, comment
 dict(p=[48,49],a="1946",b="1964",fig=["milic48","milic49"],id="milic",t=["Godina Milićeve smrti","The year Milić died"]),
 dict(p=[52],a="Milka",b="Mileva",fig=["obrad52"],id="milka",t=["Ime Obradove sestre","The name of Obrad's sister"]),
 dict(p=[43],a="1919 i sredinom 1918",b="1918 i sredinom 1918",fig=["drago43a","drago43b"],id="drago",t=["Godina Dragove smrti: sveska daje dvije","The year Drago died: the notebook gives two"]),
 dict(p=[54],a="Za nekakvu apoziciju",b="Za nekakvu opoziciju",fig=["obrad54a"],id="obrad",t=["Urošev odgovor na izborima, njegovim riječima","Uroš's answer at election time, in his own words"]),
 dict(p=[54],a="sigurnošću, odvažnošću i ponosom",b="sigurnošću i ponosom",fig=["obrad54b"],id="obrad",t=["Ispuštena riječ","A word left out"]),
 dict(p=[55],a="skoro isključivo članovi KPJ",b="isključivo članovi KPJ",fig=["obrad55"],id="obrad",t=["Ispušteno „skoro“, pa se smisao mijenja","“Almost” left out, which changes the meaning"]),
 dict(p=[31],a="u Dolu iz [vala?]",b="u Dolu iz _______",fig=["simeun31"],id="simeun3",t=["Riječ koju prepisivač nije pročitao","A word the transcriber could not read"]),
 dict(p=[26],a="usklađeno sa šemom",b="usklađeno sa temom",fig=["pregled26"],id=None,t=["Pogrešno pročitana riječ","A misread word"]),
 dict(p=[8,9],a="u boju na Kosovu",b="u boju na Kosovu 1389. godine",fig=["kosovo8"],id=None,t=["Godine ratova i pet fusnota dodao je prepisivač","The dates of the wars and five footnotes were added by the transcriber"]),
]
SMALL=[(2,"sve više željeti","željeti"),(7,"Pleme Drobnjaci","Pleme Drobnjak"),(8,"doselili u sastavu, kao dio","doselili kao dio"),(8,"docnije","kasnije"),(9,"traje isto krvavo","traje istro krvavo"),(15,"baš ovako ime","baš ovo ime"),
 (16,"šuma zajednička sa","šuma zajedno sa"),(17,"gomila kamenja","gomila kamena"),(22,"već spomenutog","već pomenutog"),(23,"i sam Savić","čak i Savić"),(23,"ovo prezime Paraušić","novo prezime Paraušić"),(30,"povećim kamenom","povećim kamenjem"),
 (38,"1918 i 1919","1918. ili 1919."),(39,"uguši se u vodi","utopio se u vodi"),(42,"izrazito kvalitetno","izuzetno kvalitetno"),(42,"Neosporna","Nesporna"),(47,"u 18 godina","od 18 godina"),(49,"uredba","naredba"),
 (50,"Po redosledu koji je","Po pravilima koja su"),(51,"iz razloga","iz dva razloga"),(53,"12 uglednijih","12 uglednih"),(54,"doslovce kaže","doslovce odgovori"),(56,"načela iz ovog rada","načela")]

CH=[("uvod",["Uvod","Introduction"],[2,3,4]),("porijeklo",["Porijeklo i pripadnost bratstva","Where the clan comes from"],[7,8,9]),("pridvorica",["Pridvorica: Mandići i Mileševići","Pridvorica: the Mandići and Mileševići"],[11,12]),
    ("skok",["Skok","Skok"],[15,16,17,18,19,20]),("prezime",["Prezime","The surname"],[21,22,23,24]),("pregled",["Pregled po generacijama","The overview by generation"],[26,27])]
CHAP=[dict(id=i,n=n,pg=p,t=[me["CH"][i],en["CH"][i]]) for i,n,p in CH]

# ---- checks
ids=set(P)
for p in P.values():
    for k in ("f","m","h"):
        if p.get(k): assert p[k] in ids,(p["id"],k,p[k])
    for c in p["kids"]:
        if isinstance(c,str): assert c in ids,(p["id"],c)
    for w in p["w"]: assert w in ids,(p["id"],w)
for p in P.values():
    if p["f"]: assert p["id"] in P[p["f"]]["kids"],("missing in father's list",p["id"],p["f"])
    for c in p["kids"]:
        if isinstance(c,str): assert p["id"] in (P[c]["f"],P[c]["m"]),("child does not point back",p["id"],c)
    if p.get("h"): assert p["id"] in P[p["h"]]["w"],("wife not listed",p["id"])
    if p["b"] and p["d"]: assert p["b"]<=p["d"],p["id"]
    if p["f"] and p["b"] and P[p["f"]]["b"]: assert 14<p["b"]-P[p["f"]]["b"]<75,("age gap",p["id"],p["b"]-P[p["f"]]["b"])
for e in E:
    for w in e["who"]:
        assert w in ids,w
        q=P[w]; assert (not q["b"] or q["b"]<=e["y"]) and (not q["d"] or q["d"]>=e["y"]),("event outside life",e["y"],w)
for a,b in zip(LINE,LINE[1:]): assert a in (P[b]["f"],P[b]["m"]),(a,b)
um=sum(c["u"] for p in P.values() for c in p["kids"] if isinstance(c,dict) and c["s"]=="m"); uf=sum(c["u"] for p in P.values() for c in p["kids"] if isinstance(c,dict) and c["s"]=="f")
IZ.check(P,{int(k) for k in json.load(io.open("build/img.json",encoding="utf8"))["pages"]},{c["id"] for c in CHAP}|{"izvori","osvesci"})
stats=dict(people=len(P)+um+uf,named=sum(1 for p in P.values() if not p.get("nameless")),um=um,uf=uf)
io.open("build/data.json","w",encoding="utf8",newline="\n").write(json.dumps(dict(P=P,HOUSES=HOUSES,LINE=LINE,E=E,FIX=FIX,SMALL=SMALL,CH=CHAP,stats=stats,X=IZ.X,SRC=IZ.SRC,XC=IZ.XC,ALSO=IZ.ALSO),ensure_ascii=False,separators=(",",":")).replace("'","’"))
print(stats,"majors",sum(1 for p in P.values() if p.get("major")),"events",len(E))
