Paraušići iz Skoka: the files the site is built from.

Needs Python 3 only. From this folder:
  python build/data.py     checks the texts and writes build/data.json
  python build/build.py    writes build/out/parausici.html (one file, works offline)
                           and build/out/web/ (the same page with its pictures beside it)

build/data.py, me.json, en.json   people, families and the author's texts in both languages
build/izvori.py                   records from outside the notebook, with their sources
build/site/                       the three looks, the style and the page itself
build/hw.json, lat.json           names cut from the author's handwriting, and the Latin letters modelled on it
build/p, build/f                  the notebook pages and the strips shown beside the text
hand/                             how the Latin letters were put together
