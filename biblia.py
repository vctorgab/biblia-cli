import json, sys, os, re

data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
ref = " ".join(sys.argv[1:])

if not ref or ref in ("-h", "--help"):
    print("📖 biblia — Biblia Reina-Valera 1960 (offline)")
    print()
    print("Uso: biblia \"Juan 3:16\" | biblia \"Salmos 23\" | biblia \"Génesis 1:1-10\"")
    print("     biblia libros")
    sys.exit(0)

if ref in ("libros", "--libros", "-l"):
    ot = ["Génesis","Éxodo","Levítico","Números","Deuteronomio","Josué","Jueces","Rut",
          "1 Samuel","2 Samuel","1 Reyes","2 Reyes","1 Crónicas","2 Crónicas",
          "Esdras","Nehemías","Ester","Job","Salmos","Proverbios","Eclesiastés",
          "Cantares","Isaías","Jeremías","Lamentaciones","Ezequiel","Daniel",
          "Oseas","Joel","Amós","Abdías","Jonás","Miqueas","Nahúm","Habacuc",
          "Sofonías","Hageo","Zacarías","Malaquías"]
    nt = ["Mateo","Marcos","Lucas","Juan","Hechos","Romanos",
          "1 Corintios","2 Corintios","Gálatas","Efesios","Filipenses","Colosenses",
          "1 Tesalonicenses","2 Tesalonicenses","1 Timoteo","2 Timoteo",
          "Tito","Filemón","Hebreos","Santiago","1 Pedro","2 Pedro",
          "1 Juan","2 Juan","3 Juan","Judas","Apocalipsis"]
    print("📖 AT:", ", ".join(ot))
    print("📖 NT:", ", ".join(nt))
    sys.exit(0)

BOOK_MAP = {
    "génesis":"genesis","genesis":"genesis","gen":"genesis",
    "éxodo":"exodo","exodo":"exodo","exo":"exodo",
    "levítico":"levitico","levitico":"levitico","lev":"levitico",
    "números":"numeros","numeros":"numeros","num":"numeros",
    "deuteronomio":"deuteronomio","deu":"deuteronomio","dt":"deuteronomio",
    "josué":"josue","josue":"josue","jos":"josue",
    "jueces":"jueces","rut":"rut",
    "1 samuel":"1_samuel","1sa":"1_samuel",
    "2 samuel":"2_samuel","2sa":"2_samuel",
    "1 reyes":"1_reyes","1re":"1_reyes",
    "2 reyes":"2_reyes","2re":"2_reyes",
    "1 crónicas":"1_cronicas","1 cronicas":"1_cronicas","1cr":"1_cronicas",
    "2 crónicas":"2_cronicas","2 cronicas":"2_cronicas","2cr":"2_cronicas",
    "esdras":"esdras","nehemías":"nehemias","nehemias":"nehemias","neh":"nehemias",
    "ester":"ester","est":"ester","job":"job",
    "salmos":"salmos","salmo":"salmos","sal":"salmos","ps":"salmos",
    "proverbios":"proverbios","prov":"proverbios",
    "eclesiastes":"eclesiastes","ec":"eclesiastes",
    "cantares":"cantares","cant":"cantares",
    "isaías":"isaias","isaias":"isaias","isa":"isaias",
    "jeremías":"jeremias","jeremias":"jeremias","jer":"jeremias",
    "lamentaciones":"lamentaciones","lam":"lamentaciones",
    "ezequiel":"ezequiel","eze":"ezequiel",
    "daniel":"daniel","dan":"daniel",
    "oseas":"oseas","hos":"oseas","joel":"joel",
    "amós":"amos","amos":"amos","am":"amos",
    "abdías":"abdias","abdias":"abdias",
    "jonás":"jonas","jonas":"jonas","jon":"jonas",
    "miqueas":"miqueas","mic":"miqueas","nahum":"nahum",
    "habacuc":"habacuc","hab":"habacuc",
    "sofonías":"sofonias","sofonias":"sofonias",
    "hageo":"hageo","zacarias":"zacarias","zec":"zacarias",
    "malaquías":"malaquias","malaquias":"malaquias","mal":"malaquias",
    "mateo":"mateo","mat":"mateo","mt":"mateo",
    "marcos":"marcos","mar":"marcos",
    "lucas":"lucas","luk":"lucas","lc":"lucas",
    "juan":"juan","jn":"juan","hechos":"hechos",
    "romanos":"romanos","rom":"romanos",
    "1 corintios":"1_corintios","1co":"1_corintios",
    "2 corintios":"2_corintios","2co":"2_corintios",
    "gálatas":"galatas","galatas":"galatas","gal":"galatas",
    "efesios":"efesios","ef":"efesios",
    "filipenses":"filipenses","fil":"filipenses",
    "colosenses":"colosenses","col":"colosenses",
    "1 tesalonicenses":"1_tesalonicenses","1te":"1_tesalonicenses",
    "2 tesalonicenses":"2_tesalonicenses","2te":"2_tesalonicenses",
    "1 timoteo":"1_timoteo","1ti":"1_timoteo",
    "2 timoteo":"2_timoteo","2ti":"2_timoteo",
    "tito":"tito","tit":"tito",
    "filemón":"filemon","filemon":"filemon","flm":"filemon",
    "hebreos":"hebreos","heb":"hebreos",
    "santiago":"santiago","stg":"santiago",
    "1 pedro":"1_pedro","1pe":"1_pedro",
    "2 pedro":"2_pedro","2pe":"2_pedro",
    "1 juan":"1_juan","1jn":"1_juan",
    "2 juan":"2_juan","2jn":"2_juan",
    "3 juan":"3_juan","3jn":"3_juan",
    "judas":"judas",
    "apocalipsis":"apocalipsis","apo":"apocalipsis","rev":"apocalipsis",
}

# Parse reference
m = re.match(r'^(\d+)\s+(.+)', ref)
if m:
    num, rest = m.group(1), m.group(2)
    bm = re.match(r'^(.+?)\s+(\d+.*)', rest)
    if bm:
        book_name = f"{num} {bm.group(1).lower().strip()}"
        remaining = bm.group(2)
    else:
        book_name = f"{num} {rest.lower().strip()}"
        remaining = ""
else:
    bm = re.match(r'^(.+?)\s+(\d+.*)', ref)
    if bm:
        book_name = bm.group(1).lower().strip()
        remaining = bm.group(2)
    else:
        print(f"❌ Referencia no válida: \"{ref}\"")
        sys.exit(1)

file_name = BOOK_MAP.get(book_name)
if not file_name:
    print(f"❌ No encontré \"{book_name}\". Probá 'biblia libros'.")
    sys.exit(1)

js_path = os.path.join(data_dir, file_name + ".js")

# Parse chapter:verse
ch = vs = ve = 0
m = re.match(r'(\d+):(\d+)-(\d+)', remaining)
if m: ch, vs, ve = int(m[1]), int(m[2]), int(m[3])
else:
    m = re.match(r'(\d+):(\d+)', remaining)
    if m: ch, vs = int(m[1]), int(m[2])
    else:
        m = re.match(r'(\d+)', remaining)
        if m: ch = int(m[1])

if not ch:
    print(f"❌ Especificá un capítulo. Ej: biblia \"{ref} 1\"")
    sys.exit(1)

# Load
with open(js_path, 'r', encoding='utf-8') as f:
    content = f.read()
if content.startswith('export default'):
    content = content[len('export default'):].strip().rstrip(';')
# Convert JS single-quoted strings to JSON double-quoted
    content = content.replace("'", '"')
    data = json.loads(content)

# Display name
if book_name[0].isdigit():
    p = book_name.split(' ', 1)
    display = p[0] + ' ' + p[1].capitalize()
else:
    display = book_name.capitalize()

if ch < 1 or ch > len(data):
    print(f"❌ {display} tiene {len(data)} capítulos."); sys.exit(1)

verses = data[ch - 1]
if vs and not ve: ve = vs
if vs:
    if vs < 1 or vs > len(verses):
        print(f"❌ Cap {ch} tiene {len(verses)} versículos."); sys.exit(1)
    sel = list(range(vs-1, ve if ve else vs))
    if ve and ve > len(verses): sel = list(range(vs-1, len(verses)))
else:
    sel = list(range(len(verses)))

header = f"📖 {display} {ch}"
if vs and ve and vs != ve: header += f":{vs}-{ve}"
elif vs: header += f":{vs}"
header += "  ·  RV1960"

print()
print(f"  \033[1;33m{header}\033[0m")
print(f"  \033[0;33m{'─' * len(header)}\033[0m")
for i in sel:
    text = verses[i].strip().replace("/n", "\n     ")
    print(f"  \033[0;36m{i+1:>3}\033[0m │ {text}")
print()
