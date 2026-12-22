# -*- coding: utf-8 -*-
"""Records found outside the notebook. Only what was read in the source itself and matches the notebook on several points.
In the texts: [id|words] links to a person, [p19|words] to a page of the notebook, [#id|words] to a chapter, [@key|words] to a source."""

CG="http://publikacije.stat.gov.rs/G2009/pdf/G20096Crg.pdf#page=235"
KOS="http://publikacije.stat.gov.rs/G2009/pdf/G20096Kos.pdf#page=66"
Z="https://znaci.org/"
SSDI="https://socialsecuritydeathindexsearch.com/record/parusic-blazo-12047554"
TOM="https://www.zizic.me/Izvori-Istrazivanja/Svetozar_Tomic-Drobnjak_Piva_Banjani.pdf"

# ---- where a link leads, and how it is called above a record
SRC={
 "reg":dict(u=CG,n=["Popis žrtava rata, str. 211","War victims register, p. 211"]),
 "regk":dict(u=KOS,n=["Popis žrtava rata za Kosovo, str. 42","War victims register, Kosovo, p. 42"]),
 "spom":dict(u=Z+"00001/193_22.pdf#page=11",n=["Spomenica poginulim, str. 498","Memorial book, p. 498"]),
 "spom9":dict(u=Z+"00001/193_22.pdf#page=12",n=["Spomenica poginulim, str. 499","Memorial book, p. 499"]),
 "kuc":dict(u=Z+"00001/129_13.pdf#page=65",n=["Kučan, „Borci Sutjeske“, str. 425","Kučan, “Borci Sutjeske”, p. 425"]),
 "jan":dict(u=Z+"00001/148_13.pdf#page=44",n=["Janković, „Četvrta proleterska“, str. 546","Janković, “Četvrta proleterska”, p. 546"]),
 "goli":dict(u="https://www.noviplamen.net/wp-content/uploads/2020/05/00000017.jpg",n=["Spisak kažnjenih zbog Informbiroa, str. 17","List of those punished over the Cominform, p. 17"]),
 "kol":dict(u=Z+"00003/609.pdf#page=390",n=["„Kolašinski četnički zatvor“, str. 399","“Kolašinski četnički zatvor”, p. 399"]),
 "ssdi":dict(u=SSDI,n=["Američki indeks umrlih","US death index"]),
 "tom":dict(u=TOM+"#page=96",n=["Tomić, „Drobnjak“, str. 96","Tomić, “Drobnjak”, p. 96"]),
 "tom97":dict(u=TOM+"#page=97",n=["Tomić, „Drobnjak“, str. 97","Tomić, “Drobnjak”, p. 97"]),
 "tom131":dict(u=TOM+"#page=131",n=["Tomić, „Drobnjak“, str. 131","Tomić, “Drobnjak”, p. 131"]),
 "hron":dict(u=Z+"odrednica.php?slug=savnik",n=["Hronologija rata, Šavnik","War chronology, Šavnik"]),
}

# ---- beside each person: (source or None, [Montenegrin, English])
NODEATH=["Kako je umrla, u svesci ne piše.","The notebook does not say how she died."]
X={
 "nedjeljko":[
  ("reg",["Otac Miloš, rođen 1873, živio u Pridvorici. Njemci su ga ubili u Pridvorici u maju 1943, kao i ženu Stanicu. Istog dana u Skoku je ubijena Milica, Đurova udovica.",
          "Father Miloš, born 1873, lived in Pridvorica. Germans killed him in Pridvorica in May 1943, and his wife Stanica too. Milica, Đuro's widow, was killed in Skok the same day."]),
  ("spom",["Rođen 1875. u Pošćenju, stradao 1943. u Pridvorici.","Born 1875 in Pošćenje, died 1943 in Pridvorica."])],
 "stanica":[
  ("reg",["Otac Taško, rođena 1890. u opštini Žabljak. Njemci su je ubili u Pridvorici u maju 1943, istog dana kad i Neđeljka.",
          "Father Taško, born 1890 in the municipality of Žabljak. Germans killed her in Pridvorica in May 1943, the same day as Neđeljko."]),
  ("spom9",["Rođena 1886, stradala 1943. u Pridvorici.","Born 1886, died 1943 in Pridvorica."]),
  (None,NODEATH)],
 "milica_l":[
  ("reg",["Otac Mile, rođena 1887. u Grabovici. Njemci su je ubili u Skoku u maju 1943, istog dana kad i Neđeljka i Stanicu u Pridvorici.",
          "Father Mile, born 1887 in Grabovica. Germans killed her in Skok in May 1943, the same day as Neđeljko and Stanica in Pridvorica."]),
  ("spom",["Rođena 1880, stradala 1943. u Skoku.","Born 1880, died 1943 in Skok."]),
  (None,NODEATH)],
 "pava":[
  ("spom",["Upisana je kao „Paraušić R. Pava“, rođena 1882, stradala 1943. u Skoku. Slovo R. je Radosav: i uz Milicu i Stanicu ova knjiga piše početno slovo muževljevog imena.",
           "Entered as “Paraušić R. Pava”, born 1882, died 1943 in Skok. The R. is Radosav: beside Milica and Stanica, too, this book puts the first letter of the husband's name."]),
  (None,["Ta godina rođenja teško može biti tačna, jer joj je sin Savić rođen 1892. Kako je umrla, u svesci ne piše.",
         "That year of birth can hardly be right, because her son Savić was born in 1892. The notebook does not say how she died."])],
 "milic":[
  (None,["Autor ne kaže kako su se zvale tri Milićeve šćeri. Dvije su nađene u drugim izvorima.","The author does not say what Milić's three daughters were called. Two were found in other sources."]),
  ("reg",["Jovanka, otac Milić, rođena 1914. Nestala u njemačkom logoru Sachsenhausen u martu 1945.","Jovanka, father Milić, born 1914. Went missing in the German camp of Sachsenhausen in March 1945."]),
  ("kuc",["Anka, otac Milić, rođena 1927. u Skoku. Bila je bolničarka u intendanturi Četvrte proleterske crnogorske brigade, u partizanima od aprila 1943. Poginula je na Sutjesci u junu 1943.",
          "Anka, father Milić, born 1927 in Skok. She was a nurse in the supply unit of the Fourth Proletarian Montenegrin Brigade, with the Partisans from April 1943. She was killed at Sutjeska in June 1943."])],
 "blazo":[
  ("ssdi",["Upisan je kao „Blazo Parusic“: rođen 3. februara 1914, umro u januaru 1982. Posljednja adresa u indeksu bila je u Bronksu, Njujork, a to ne mora biti i mjesto smrti.",
           "Entered as “Blazo Parusic”: born 3 February 1914, died in January 1982. The last address in the index was in the Bronx, New York, which need not be where he died."]),
  (None,["Autor ima iste godine i piše da je Blažo umro u SAD. Na [p22|strani 22] objašnjava i oblik Parušić: Blažo nije mogao dobiti krštenicu na Paraušić.",
         "The author has the same years and writes that Blažo died in the USA. On [p22|page 22] he also explains the form Parušić: Blažo could not get a birth certificate in the name Paraušić."])],
 "raso":[
  ("regk",["Radomir, otac Đuro, rođen 1914. u opštini Šavnik. Živio je u Kosovskoj Mitrovici, a poginuo kao partizan kod Sarajeva u aprilu 1944.",
           "Radomir, father Đuro, born 1914 in the municipality of Šavnik. He lived in Kosovska Mitrovica and was killed as a Partisan near Sarajevo in April 1944."]),
  ("spom9",["Rašo, rođen 1914. u Skoku, poginuo 1945. u Bosni.","Rašo, born 1914 in Skok, killed 1945 in Bosnia."]),
  (None,["April 1944. ne može biti tačan ako je mobilisan tek u oktobru 1944, kako piše autor.","April 1944 cannot be right if he was only mobilised in October 1944, as the author writes."])],
 "novica":[
  ("regk",["Otac Savić, rođen 1922. u opštini Nikšić. Živio je u Kosovskoj Mitrovici, a poginuo kao partizan kod Zvornika 9. januara 1945.",
           "Father Savić, born 1922 in the municipality of Nikšić. He lived in Kosovska Mitrovica and was killed as a Partisan near Zvornik on 9 January 1945."]),
  (None,["Autor pominje samo njegovo ime. O Saviću piše da je službovao u Kosovskoj Mitrovici i tu penzionisan.","The author gives only his name. Of Savić he writes that he worked in Kosovska Mitrovica and retired there."])],
 "branko":[
  ("goli",["Parušić, otac Živko, rođen 5. marta 1914. Uhapšen 26. septembra 1951, kazna 72 mjeseca, pušten 29. novembra 1955. Autor piše da je osuđen na sedam godina i oslobođen poslije četiri.",
           "Parušić, father Živko, born 5 March 1914. Arrested 26 September 1951, sentence 72 months, released 29 November 1955. The author writes that he was given seven years and freed after four."]),
  ("kol",["Na spisku je zatvorenika iz opštine Šavnik koji su 1942. bili samo u četničkom zatvoru na Žabljaku. Autor pominje njihov zatvor u Kolašinu.",
          "He is on a list of prisoners from the municipality of Šavnik whom the Chetniks held only in Žabljak in 1942. The author mentions their prison in Kolašin."])],
 "mirko":[
  ("goli",["Paraušić, otac Nedeljko, rođen 27. jula 1925. Uhapšen 12. oktobra 1953, kazna 84 mjeseca, pušten 29. novembra 1956. Autor piše da je rođen jula 1924, a uhapšen 1952.",
           "Paraušić, father Nedeljko, born 27 July 1925. Arrested 12 October 1953, sentence 84 months, released 29 November 1956. The author writes that he was born in July 1924 and arrested in 1952."])],
}
# people without an entry of their own in the tree: a search for them leads to the person in whose text they stand
ALSO={"milic":["šćeri Jovanka i Anka","daughters Jovanka and Anka"]}

# ---- the chapter
h=lambda m,e:dict(k="h",t=[m,e]); p=lambda m,e:dict(k="p",t=[m,e])
XC=[
 p("Ovo poglavlje nije autorovo. Zapisi su nađeni na internetu krajem 2026: u popisu žrtava rata, u američkom indeksu umrlih, u knjigama i u jednom arhivskom spisku. Ušlo je samo ono što je pročitano u samom izvoru i što se sa sveskom slaže u više podataka, kao što su ime oca ili muža, mjesto i godina. Stablo i autorov tekst nijesu mijenjani.",
   "This chapter is not by the author. The records were found online at the end of 2026: in the register of war victims, in the US death index, in books and in one archive list. It holds only what was read in the source itself and agrees with the notebook on several points, such as the name of the father or husband, the place and the year. The tree and the author's text have not been changed."),
 h("Skok u knjizi iz 1902.","Skok in a book of 1902"),
 p("Svetozar Tomić u studiji „Drobnjak“ piše da je Skok zaselak Pridvorice, dvanaest minuta od sela, i da u njemu žive Parušići ([@tom|str. 96]). Slave Svetog Đorđija i Svetog Aranđela. Tomić misli da su vjerovatno od Jaukovića, a od Parušića iz Skoka izvodi Deliće u Komarnici ([@tom97|str. 97]). Sveska i Jaukoviće i Paraušiće izvodi od starih Mandića ([p12|str. 12]).",
   "In his study “Drobnjak” Svetozar Tomić writes that Skok is a hamlet of Pridvorica, twelve minutes from the village, and that the Parušići live in it ([@tom|p. 96]). They keep the feasts of St George and the Archangel. Tomić thinks they probably come from the Jaukovići, and he traces the Delići of Komarnica to the Parušići of Skok ([@tom97|p. 97]). The notebook traces both the Jaukovići and the Paraušići to the old Mandići ([p12|p. 12])."),
 p("Autor na [p19|strani 19] zamjera Tomiću što navodi devet kuća, kad ih je uvijek bilo samo šest. U štampanoj knjizi stoji osam, na strani 96 i opet na [@tom131|strani 131]. Tomić je brojeve kuća uzeo iz poreskih knjiga za 1901.",
   "On [p19|page 19] the author objects that Tomić gives nine houses, when there were only ever six. The printed book says eight, on page 96 and again on [@tom131|page 131]. Tomić took the numbers of houses from the tax books for 1901."),
 h("Maj 1943.","May 1943"),
 p("O [nedjeljko|Neđeljku] u svesci piše samo da je poginuo 1943. Po [@reg|popisu žrtava rata] ubili su ga Njemci u Pridvorici, u maju te godine, kao i njegovu ženu [stanica|Stanicu]. Istog dana u Skoku je ubijena [milica_l|Milica], Đurova udovica. Kako su njih dvije umrle, sveska ne kaže. Popis za isti dan navodi još dvoje iz Pridvorice, Joksima i Ružu Jauković.",
   "Of [nedjeljko|Neđeljko] the notebook says only that he was killed in 1943. According to the [@reg|register of war victims] Germans killed him in Pridvorica in May of that year, and his wife [stanica|Stanica] too. On the same day [milica_l|Milica], Đuro's widow, was killed in Skok. The notebook does not say how the two women died. For the same day the register lists two more people from Pridvorica, Joksim and Ruža Jauković."),
 p("U popisu stoji 20. maj. Taj dan je vjerovatno samo približan, jer su Njemci po [@hron|hronologiji rata] zauzeli Šavnik 29. maja.",
   "The register gives 20 May. That day is probably only approximate, because according to the [@hron|war chronology] the Germans took Šavnik on 29 May."),
 h("Milićeve šćeri","Milić's daughters"),
 p("Autor kaže da je [milic|Milić] imao tri šćeri, ali ne i kako su se zvale. Dvije su nađene. Jovanka, rođena 1914, u [@reg|popisu] stoji kao nestala u logoru Sachsenhausen u martu 1945. Anka, rođena 1927. u Skoku, bila je bolničarka u intendanturi Četvrte proleterske crnogorske brigade. U partizane je otišla u aprilu 1943, a poginula na Sutjesci u junu ([@kuc|Kučan, str. 425]). Navode je i [@jan|Janković], [@spom|Spomenica] i popis žrtava. I [blazo|Blažo] je rođen 1914, i po svesci i po američkom indeksu, pa Jovankina godina možda nije tačna. Ime treće šćeri nije nađeno.",
   "The author says that [milic|Milić] had three daughters, but not what they were called. Two have been found. Jovanka, born in 1914, is entered in the [@reg|register] as missing in the Sachsenhausen camp in March 1945. Anka, born in Skok in 1927, was a nurse in the supply unit of the Fourth Proletarian Montenegrin Brigade. She joined the Partisans in April 1943 and was killed at Sutjeska in June ([@kuc|Kučan, p. 425]). [@jan|Janković], the [@spom|memorial book] and the register list her too. [blazo|Blažo] was also born in 1914, according to both the notebook and the US index, so Jovanka's year may be wrong. The name of the third daughter has not been found."),
 h("Pava, Novica i Rašo","Pava, Novica and Rašo"),
 p("[pava|Pava], Radosavljeva žena, u [@spom|Spomenici] je upisana kao „Paraušić R. Pava“: stradala je 1943. u Skoku. Slovo R. je Radosav, jer ova knjiga i uz Milicu i Stanicu piše početno slovo muževljevog imena. U popisu žrtava rata dvije su Pave s ovim prezimenom, obje iz 1942. Nijednoj nije upisan muž, a podaci se razlikuju, pa ti zapisi ovdje nijesu uzeti.",
   "[pava|Pava], Radosav's wife, is in the [@spom|memorial book] as “Paraušić R. Pava”: she died in Skok in 1943. The R. is Radosav, because beside Milica and Stanica, too, the book puts the first letter of the husband's name. The register of war victims has two women called Pava with this surname, both from 1942. No husband is entered for either and the details differ, so those entries are not used here."),
 p("[novica|Novicu] autor samo pominje po imenu. U [@regk|popisu za Kosovo] stoji da je sin Savićev, rođen 1922, da je živio u Kosovskoj Mitrovici i da je poginuo kao partizan kod Zvornika 9. januara 1945.",
   "The author mentions [novica|Novica] by name only. The [@regk|register for Kosovo] says that he was Savić's son, born in 1922, that he lived in Kosovska Mitrovica and that he was killed as a Partisan near Zvornik on 9 January 1945."),
 p("[raso|Rašo] je u istom popisu: živio je u Kosovskoj Mitrovici i poginuo kod Sarajeva u aprilu 1944. Autor piše da je mobilisan tek u oktobru 1944. i da je poginuo 1945. Tu godinu ima i [@spom9|Spomenica].",
   "[raso|Rašo] is in the same register: he lived in Kosovska Mitrovica and was killed near Sarajevo in April 1944. The author writes that he was only mobilised in October 1944 and was killed in 1945. The [@spom9|memorial book] has that year too."),
 h("Branko i Mirko poslije rata","Branko and Mirko after the war"),
 p("Autor piše da su obojica uhapšena zbog Rezolucije Informbiroa. Njihova imena stoje u [@goli|spisku kažnjenih] koji je 1963. sastavila savezna Državna bezbjednost.",
   "The author writes that both were arrested over the Cominform Resolution. Their names are in the [@goli|list of those punished] that federal State Security put together in 1963."),
 dict(k="l",t=[["[branko|Branko], otac Živko, rođen 5. marta 1914, uhapšen 26. septembra 1951, kazna 72 mjeseca, pušten 29. novembra 1955. Autor piše: sedam godina, oslobođen poslije četiri.",
                "[mirko|Mirko], otac Nedeljko, rođen 27. jula 1925, uhapšen 12. oktobra 1953, kazna 84 mjeseca, pušten 29. novembra 1956. Autor piše: rođen jula 1924, uhapšen 1952."],
               ["[branko|Branko], father Živko, born 5 March 1914, arrested 26 September 1951, sentence 72 months, released 29 November 1955. The author writes: seven years, freed after four.",
                "[mirko|Mirko], father Nedeljko, born 27 July 1925, arrested 12 October 1953, sentence 84 months, released 29 November 1956. The author writes: born in July 1924, arrested in 1952."]]),
 p("Branko je tu upisan kao Parušić. I autor kaže da je zadržao taj oblik prezimena ([p22|str. 22]).",
   "Branko is entered there as Parušić. The author too says that he kept that form of the surname ([p22|p. 22])."),
 p("Branko je i na spisku zatvorenika iz opštine Šavnik koji su 1942. bili samo u četničkom zatvoru na Žabljaku ([@kol|str. 399]). Autor pominje njihov zatvor u Kolašinu.",
   "Branko is also on a list of prisoners from the municipality of Šavnik whom the Chetniks held only in Žabljak in 1942 ([@kol|p. 399]). The author mentions their prison in Kolašin."),
 h("Blažo u Americi","Blažo in America"),
 p("Autor piše da je [blazo|Blažo] poslije rata prešao u SAD i da je tamo umro 1982. U [@ssdi|američkom indeksu umrlih] upisan je kao „Blazo Parusic“, rođen 3. februara 1914, umro u januaru 1982. Broj socijalnog osiguranja izdat mu je u državi Njujork, a posljednja adresa u indeksu bila je u Bronksu. To ne mora biti i mjesto smrti.",
   "The author writes that [blazo|Blažo] moved to the USA after the war and died there in 1982. The [@ssdi|US death index] has him as “Blazo Parusic”, born 3 February 1914, died in January 1982. His Social Security number was issued in New York State, and the last address in the index was in the Bronx. That need not be where he died."),
 p("Oblik prezimena slaže se sa sveskom: Miljan, Branko i Blažo nijesu mogli dobiti krštenicu na Paraušić, pa su njihove porodice ostale Parušići ([p22|str. 22]).",
   "The form of the surname agrees with the notebook: Miljan, Branko and Blažo could not get a birth certificate in the name Paraušić, so their families stayed Parušić ([p22|p. 22])."),
 h("Koliko su zapisi tačni","How exact the records are"),
 p("Popis žrtava rata rađen je u novembru 1964, dvadesetak godina poslije događaja, i na svakoj strani piše da nije potpun. Godine rođenja u njemu i u Spomenici često se ne slažu.",
   "The register of war victims was compiled in November 1964, some twenty years after the events, and every page of it says that the list is not complete. The years of birth in it and in the memorial book often disagree."),
 dict(k="t",head=[["Godina rođenja","Sveska","Popis","Spomenica"],["Year of birth","Notebook","Register","Memorial book"]],
      rows=[["nedjeljko","Neđeljko",["18__","18__"],"1873","1875"],["stanica","Stanica",["–","–"],"1890","1886"],["milica_l","Milica",["–","–"],"1887","1880"],
            ["pava","Pava",["oko 1866","c. 1866"],"–","1882"],["raso","Rašo",["1914","1914"],"1914","1914"],["milic","Anka",["–","–"],"1928","1927"]]),
 p("Uz mnoge smrti u popisu stoji 15. dan u mjesecu. To je po svemu sudeći zamjena za nepoznat dan, pa je ovdje u takvim slučajevima naveden samo mjesec.",
   "Many deaths in the register are dated the 15th of the month. This seems to stand in for an unknown day, so in such cases only the month is given here."),
 h("Izvori","Sources"),
 dict(k="s",rows=[
  dict(n=["Popis „Žrtve rata 1941–1945“","The register “Žrtve rata 1941–1945”"],
       t=["Muzej žrtava genocida, Beograd. U pretrazi su i mjesec smrti i mjesto rođenja, kojih u štampanim tomovima nema. Treba tražiti i Paraušić i Parušić.",
          "Museum of Genocide Victims, Belgrade. The search also gives the month of death and the place of birth, which the printed volumes leave out. Look for both Paraušić and Parušić."],
       l=[("https://popis.muzejgenocida.rs/",["Pretraga popisa","Search the register"]),(CG,["Tom za Crnu Goru, str. 211","Volume for Montenegro, p. 211"]),(KOS,["Tom za Kosovo, str. 42","Volume for Kosovo, p. 42"]),
          ("https://www.muzejgenocida.rs/popis-zrtve-rata-1941-1945-iz-1964-godine/",["Kako je popis nastao","How the register was made"])]),
  dict(n=["Spomenica poginulim u borbama protiv fašističkih i nacističkih okupatora","Memorial book to those who fell fighting the fascist and Nazi occupiers"],
       t=["Obod, Cetinje. Šavnik, br. 432–437.","Obod, Cetinje. Šavnik, nos. 432–437."],
       l=[(Z+"00001/193_22.pdf#page=11",["Str. 498 i 499","Pp. 498 and 499"])]),
  dict(n=["Viktor Kučan, „Borci Sutjeske“","Viktor Kučan, “Borci Sutjeske”"],t=["Četvrta proleterska brigada.","The Fourth Proletarian Brigade."],l=[(Z+"00001/129_13.pdf#page=65",["Str. 425","P. 425"])]),
  dict(n=["Blažo Janković, „Četvrta proleterska crnogorska brigada“","Blažo Janković, “Četvrta proleterska crnogorska brigada”"],t=["Spisak poginulih, br. 596. Kao Ankino mjesto rođenja navodi Žabljak.","List of the dead, no. 596. It gives Žabljak as Anka's place of birth."],
       l=[(Z+"00001/148_13.pdf#page=44",["Str. 546","P. 546"])]),
  dict(n=["Spisak kažnjenih zbog Informbiroa","List of those punished over the Cominform"],
       t=["16.101 ime, sa propratnim dopisom od 2. jula 1963. Hrvatski državni arhiv, RSUP SRH, 011.10/1, kutija 19. Objavio „Novi plamen“.",
          "16,101 names, with a covering letter of 2 July 1963. Croatian State Archives, RSUP SRH, 011.10/1, box 19. Published by “Novi plamen”."],
       l=[("https://www.noviplamen.net/dosije-o-golom-otoku/",["Cio spisak","The whole list"]),("https://www.noviplamen.net/wp-content/uploads/2020/05/00000017.jpg",["Strana 17","Page 17"])]),
  dict(n=["„Kolašinski četnički zatvor 1942–1943“","“Kolašinski četnički zatvor 1942–1943”"],
       t=["Istorijski institut SR Crne Gore, Titograd 1987. Spisak u prilogu Milorada L. Jovovića.","Istorijski institut SR Crne Gore, Titograd 1987. The list is in the paper by Milorad L. Jovović."],
       l=[(Z+"00003/609.pdf#page=390",["Str. 399","P. 399"])]),
  dict(n=["Američki indeks umrlih (Social Security Death Index)","US Social Security Death Index"],
       t=["Smrti prijavljene američkoj Upravi za socijalno osiguranje, 1936–2011.","Deaths reported to the US Social Security Administration, 1936–2011."],
       l=[(SSDI,["Blažov zapis","Blažo's record"])]),
  dict(n=["Svetozar Tomić, „Drobnjak. Antropogeografska ispitivanja“","Svetozar Tomić, “Drobnjak. Antropogeografska ispitivanja”"],
       t=["Srpski etnografski zbornik IV, Beograd 1902. Strane su iz izdanja „Drobnjak, Piva, Banjani“, CID, Podgorica 2000.","Srpski etnografski zbornik IV, Belgrade 1902. The pages are those of the edition “Drobnjak, Piva, Banjani”, CID, Podgorica 2000."],
       l=[(TOM+"#page=96",["Str. 96","P. 96"]),(TOM+"#page=97",["Str. 97","P. 97"]),(TOM+"#page=131",["Str. 131 i 132","Pp. 131 and 132"])]),
  dict(n=["Hronologija „Šavnik u drugom svetskom ratu“","Chronology “Šavnik u drugom svetskom ratu”"],t=["znaci.org","znaci.org"],l=[(Z+"odrednica.php?slug=savnik",["29. maj 1943.","29 May 1943"])]),
 ]),
]

MON="januara|februara|marta|aprila|maja|maj|juna|jula|avgusta|septembra|oktobra|novembra|decembra|January|February|March|April|May|June|July|August|September|October|November|December"
def tie(o):
    """Dates and page numbers stay on one line."""
    import re
    if isinstance(o,str):
        if o.startswith("http"): return o
        o=re.sub(r"\b(\d{1,2}\.?) (?=(?:%s)\b)"%MON,"\\1\u00a0",o)
        return re.sub(r"\b([Ss]tr\.|[Pp]p?\.|[Ss]trani|[Ss]trana|[Pp]age|br\.|nos?\.) (?=\d)","\\1\u00a0",o)
    if isinstance(o,dict): return {k:tie(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return [tie(v) for v in o]
    return o
X,SRC,XC,ALSO=tie(X),tie(SRC),tie(XC),tie(ALSO)

def check(P,pages,chapters):
    """Every link in the texts leads somewhere, and both languages say the same thing in the same number of links."""
    import re
    tok=re.compile(r"\[([^|\]]+)\|([^\]]+)\]")
    def one(s):
        o=[]
        for k,_ in tok.findall(s):
            if k[0]=="@": assert k[1:] in SRC,("no such source",k)
            elif k[0]=="#": assert k[1:] in chapters,("no such chapter",k)
            elif re.fullmatch(r"p\d+",k): assert int(k[1:]) in pages,("no such page",k)
            else: assert k in P,("no such person",k)
            o.append(k)
        assert "[" not in tok.sub("",s) and "]" not in tok.sub("",s),s
        return sorted(o)
    for i,r in X.items():
        assert i in P,i
        for k,t in r:
            assert k is None or k in SRC,(i,k); assert len(t)==2 and one(t[0])==one(t[1]),(i,t)
    for i in ALSO: assert i in P
    for b in XC:
        if b["k"] in "hp": assert len(b["t"])==2 and one(b["t"][0])==one(b["t"][1]),b["t"][0][:60]
        if b["k"]=="l":
            assert len(b["t"][0])==len(b["t"][1])
            for a,c in zip(*b["t"]): assert one(a)==one(c),a
        if b["k"]=="t":
            for r in b["rows"]: assert r[0] in P and len(r)==len(b["head"][0])+1,r
