#!/usr/bin/env python3
"""Biblia Reina-Valera 1960 para terminal."""
import json, sys, os, re

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
CONFIG_DIR = os.path.expanduser("~/.config/biblia-rv1960")
BOOKMARK_FILE = os.path.join(CONFIG_DIR, "bookmark.json")

def load_bookmark():
    if os.path.exists(BOOKMARK_FILE):
        with open(BOOKMARK_FILE, "r") as f:
            return json.load(f)
    return None

def save_bookmark(ref, chapter, verse=None):
    os.makedirs(CONFIG_DIR, exist_ok=True)
    data = {"ref": ref, "chapter": chapter, "verse": verse}
    with open(BOOKMARK_FILE, "w") as f:
        json.dump(data, f)

def show_help():
    print("📖 biblia — Biblia Reina-Valera 1960")
    print()
    print("Uso:")
    print("  biblia \"Juan 3:16\"         Versículo")
    print("  biblia \"Salmos 23\"         Capítulo completo")
    print("  biblia \"Génesis 1:1-10\"    Rango")
    print("  biblia libros               Ver los 66 libros")
    print("  biblia continuar            Reanudar última lectura")
    print("  biblia donde                Ver dónde te quedaste")
    print()
    print("Abreviaturas: gen, exo, sal, prov, isa, mat, jn, rom, etc.")

def show_books():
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

def parse_ref(ref):
    """Parsea referencia y devuelve (book_name, remaining)."""
    m = re.match(r'^(\d+)\s+(.+)', ref)
    if m:
        num, rest = m.group(1), m.group(2)
        bm = re.match(r'^(.+?)\s+(\d+.*)', rest)
        if bm:
            return f"{num} {bm.group(1).lower().strip()}", bm.group(2)
        return f"{num} {rest.lower().strip()}", ""
    bm = re.match(r'^(.+?)\s+(\d+.*)', ref)
    if bm:
        return bm.group(1).lower().strip(), bm.group(2)
    return ref.lower().strip(), ""

def parse_chapter_verse(remaining):
    """Extrae capítulo, versículo inicio, versículo fin."""
    ch = vs = ve = 0
    m = re.match(r'(\d+):(\d+)-(\d+)', remaining)
    if m:
        ch, vs, ve = int(m[1]), int(m[2]), int(m[3])
    else:
        m = re.match(r'(\d+):(\d+)', remaining)
        if m:
            ch, vs = int(m[1]), int(m[2])
        else:
            m = re.match(r'(\d+)', remaining)
            if m:
                ch = int(m[1])
    return ch, vs, ve

def load_book(file_name):
    js_path = os.path.join(DATA_DIR, file_name + ".js")
    if not os.path.exists(js_path):
        return None, js_path
    with open(js_path, "r", encoding="utf-8") as f:
        content = f.read()
    if content.startswith("export default"):
        content = content[len("export default"):].strip().rstrip(";")
    content = content.replace("'", '"')
    return json.loads(content), js_path

def display_name(book_name):
    if book_name[0].isdigit():
        p = book_name.split(" ", 1)
        return p[0] + " " + p[1].capitalize()
    return book_name.capitalize()

def render(verses, sel, header):
    print()
    print(f"  \033[1;33m{header}\033[0m")
    print(f"  \033[0;33m{'─' * len(header)}\033[0m")
    for i in sel:
        text = verses[i].strip().replace("/n", "\n     ")
        print(f"  \033[0;36m{i+1:>3}\033[0m │ {text}")
    print()

def main():
    ref = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""

    if not ref or ref in ("-h", "--help"):
        show_help()
        return

    # Continuar última lectura
    if ref in ("continuar", "continue", "c"):
        bm = load_bookmark()
        if not bm:
            print("📭 No hay lectura guardada.")
            return
        ref = bm["ref"]
        if bm.get("verse"):
            ref += f":{bm['verse']}"
        print(f"  \033[0;36m↩  Reanudando: {ref}\033[0m")

    # Ver dónde se quedó
    if ref in ("donde", "dónde", "d"):
        bm = load_bookmark()
        if not bm:
            print("📭 No hay lectura guardada.")
            return
        print(f"  📖 Última lectura: {bm['ref']}")
        if bm.get("verse"):
            print(f"     Versículo: {bm['verse']}")
        return

    if ref in ("libros", "--libros", "-l"):
        show_books()
        return

    book_name, remaining = parse_ref(ref)
    file_name = BOOK_MAP.get(book_name)

    if not file_name:
        print(f"❌ No encontré \"{book_name}\". Probá 'biblia libros'.")
        return

    ch, vs, ve = parse_chapter_verse(remaining)

    if not ch:
        print(f"❌ Especificá un capítulo. Ej: biblia \"{ref} 1\"")
        return

    data, js_path = load_book(file_name)
    if data is None:
        print(f"❌ Archivo no encontrado: {js_path}")
        return

    display = display_name(book_name)

    if ch < 1 or ch > len(data):
        print(f"❌ {display} tiene {len(data)} capítulos.")
        return

    verses = data[ch - 1]

    if vs and not ve:
        ve = vs

    if vs:
        if vs < 1 or vs > len(verses):
            print(f"❌ Cap {ch} tiene {len(verses)} versículos.")
            return
        sel = list(range(vs - 1, ve if ve else vs))
        if ve and ve > len(verses):
            sel = list(range(vs - 1, len(verses)))
    else:
        sel = list(range(len(verses)))

    # Guardar bookmark
    last_verse = sel[-1] + 1 if sel else None
    next_ref = f"{display} {ch}"
    if vs:
        save_bookmark(f"{display} {ch}", ch, last_verse + 1 if last_verse < len(verses) else None)
    else:
        # Si lee capítulo completo, guardar el inicio del siguiente
        if ch < len(data):
            save_bookmark(f"{display} {ch + 1}", ch + 1)
        else:
            save_bookmark(f"{display} {ch}", ch, len(verses))

    header = f"📖 {display} {ch}"
    if vs and ve and vs != ve:
        header += f":{vs}-{ve}"
    elif vs:
        header += f":{vs}"
    header += "  ·  RV1960"

    render(verses, sel, header)

if __name__ == "__main__":
    main()
