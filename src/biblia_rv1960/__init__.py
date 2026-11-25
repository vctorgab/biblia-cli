#!/usr/bin/env python3
"""Biblia Reina-Valera 1960 para terminal."""
import ast, json, sys, os, re, textwrap, unicodedata

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
CONFIG_DIR = os.path.expanduser("~/.config/biblia-rv1960")
BOOKMARK_FILE = os.path.join(CONFIG_DIR, "bookmark.json")

# ── Colores ANSI ──────────────────────────────────────────────
C_RESET  = "\033[0m"
C_BOLD   = "\033[1m"
C_CYAN   = "\033[0;36m"
C_YELLOW = "\033[1;33m"
C_GREEN  = "\033[0;32m"
C_WHITE  = "\033[0;37m"
C_GRAY   = "\033[0;90m"

def wrap_text(text, width):
    result = []
    for para in text.split("\n"):
        result.extend(textwrap.wrap(para, width) or [""])
    return result

# ── Libros ────────────────────────────────────────────────────
OT_BOOKS = [
    ("Génesis", "genesis"), ("Éxodo", "exodo"), ("Levítico", "levitico"),
    ("Números", "numeros"), ("Deuteronomio", "deuteronomio"), ("Josué", "josue"),
    ("Jueces", "jueces"), ("Rut", "rut"), ("1 Samuel", "1_samuel"),
    ("2 Samuel", "2_samuel"), ("1 Reyes", "1_reyes"), ("2 Reyes", "2_reyes"),
    ("1 Crónicas", "1_cronicas"), ("2 Crónicas", "2_cronicas"),
    ("Esdras", "esdras"), ("Nehemías", "nehemias"), ("Ester", "ester"),
    ("Job", "job"), ("Salmos", "salmos"), ("Proverbios", "proverbios"),
    ("Eclesiastés", "eclesiastes"), ("Cantares", "cantares"),
    ("Isaías", "isaias"), ("Jeremías", "jeremias"), ("Lamentaciones", "lamentaciones"),
    ("Ezequiel", "ezequiel"), ("Daniel", "daniel"), ("Oseas", "oseas"),
    ("Joel", "joel"), ("Amós", "amos"), ("Abdías", "abdias"),
    ("Jonás", "jonas"), ("Miqueas", "miqueas"), ("Nahúm", "nahum"),
    ("Habacuc", "habacuc"), ("Sofonías", "sofonias"), ("Hageo", "hageo"),
    ("Zacarías", "zacarias"), ("Malaquías", "malaquias"),
]

NT_BOOKS = [
    ("Mateo", "mateo"), ("Marcos", "marcos"), ("Lucas", "lucas"),
    ("Juan", "juan"), ("Hechos", "hechos"), ("Romanos", "romanos"),
    ("1 Corintios", "1_corintios"), ("2 Corintios", "2_corintios"),
    ("Gálatas", "galatas"), ("Efesios", "efesios"), ("Filipenses", "filipenses"),
    ("Colosenses", "colosenses"), ("1 Tesalonicenses", "1_tesalonicenses"),
    ("2 Tesalonicenses", "2_tesalonicenses"), ("1 Timoteo", "1_timoteo"),
    ("2 Timoteo", "2_timoteo"), ("Tito", "tito"), ("Filemón", "filemon"),
    ("Hebreos", "hebreos"), ("Santiago", "santiago"), ("1 Pedro", "1_pedro"),
    ("2 Pedro", "2_pedro"), ("1 Juan", "1_juan"), ("2 Juan", "2_juan"),
    ("3 Juan", "3_juan"), ("Judas", "judas"), ("Apocalipsis", "apocalipsis"),
]

# ── Bookmark ──────────────────────────────────────────────────
def load_bookmark():
    try:
        with open(BOOKMARK_FILE, "r") as f:
            bm = json.load(f)
    except (OSError, ValueError):
        return None
    if not isinstance(bm, dict) or not bm.get("file") or not bm.get("chapter"):
        return None
    return bm

def save_bookmark(book_display, file_name, chapter):
    os.makedirs(CONFIG_DIR, exist_ok=True)
    data = {"book": book_display, "file": file_name, "chapter": chapter}
    tmp = BOOKMARK_FILE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(data, f)
    os.replace(tmp, BOOKMARK_FILE)  # escritura atómica

# ── Book map (para búsquedas rápidas) ─────────────────────────
def norm_name(s):
    # minúsculas sin tildes, para que "genesis" encuentre "Génesis"
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

BOOK_MAP = {}
for name, fname in OT_BOOKS + NT_BOOKS:
    BOOK_MAP[norm_name(name)] = fname
    # Abreviaturas
ABBR = {
    "gen":"genesis","exo":"exodo","lev":"levitico","num":"numeros","dt":"deuteronomio",
    "jos":"josue","sal":"salmos","prov":"proverbios","ec":"eclesiastes","cant":"cantares",
    "isa":"isaias","jer":"jeremias","lam":"lamentaciones","eze":"ezequiel","dan":"daniel",
    "hos":"oseas","am":"amos","jon":"jonas","mic":"miqueas","nah":"nahum","hab":"habacuc",
    "zep":"sofonias","hag":"hageo","zec":"zacarias","mal":"malaquias",
    "mat":"mateo","mar":"marcos","luk":"lucas","lc":"lucas","jn":"juan","act":"hechos",
    "rom":"romanos","1co":"1_corintios","2co":"2_corintios","gal":"galatas","ef":"efesios",
    "fil":"filipenses","col":"colosenses","1te":"1_tesalonicenses","2te":"2_tesalonicenses",
    "1ti":"1_timoteo","2ti":"2_timoteo","tit":"tito","flm":"filemon","heb":"hebreos",
    "stg":"santiago","1pe":"1_pedro","2pe":"2_pedro","1jn":"1_juan","2jn":"2_juan",
    "3jn":"3_juan","rev":"apocalipsis","apo":"apocalipsis",
    "1sa":"1_samuel","2sa":"2_samuel","1re":"1_reyes","2re":"2_reyes",
    "1cr":"1_cronicas","2cr":"2_cronicas","neh":"nehemias","est":"ester","ps":"salmos",
    "mt":"mateo", "luc":"lucas",
}
BOOK_MAP.update(ABBR)

# ── Helpers ───────────────────────────────────────────────────
def clear():
    os.system("clear" if os.name != "nt" else "cls")

def display_name(file_name):
    for name, fname in OT_BOOKS + NT_BOOKS:
        if fname == file_name:
            return name
    return file_name

def load_book_data(file_name):
    js_path = os.path.join(DATA_DIR, file_name + ".js")
    if not os.path.exists(js_path):
        return None
    with open(js_path, "r", encoding="utf-8") as f:
        content = f.read()
    content = re.sub(r'^(export\s+default|module\.exports)\s*=?', '', content).strip().rstrip(";")
    try:
        return ast.literal_eval(content)
    except (ValueError, SyntaxError):
        return None

def ask(options, show_back=True):
    """Menú interactivo numerado. Devuelve el índice seleccionado o -1 para volver."""
    print()
    for i, opt in enumerate(options):
        print(f"  {C_CYAN}{i+1:>3}{C_RESET} {opt}")
    if show_back:
        print(f"  {C_GRAY}  0 │ ← Volver{C_RESET}")
    print()
    while True:
        try:
            raw = input(f"  {C_YELLOW}▸{C_RESET} ").strip()
            if raw == "0" and show_back:
                return -1
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                return idx
            print(f"  {C_GRAY}Elegí un número del 1 al {len(options)}{C_RESET}")
        except (ValueError, EOFError, KeyboardInterrupt):
            print()
            return -1

def render_verses(verses, sel, header, has_prev=False, has_next=False):
    """Muestra versículos con scroll propio usando curses."""
    import curses, locale
    locale.setlocale(locale.LC_ALL, '')

    try:
        tw = os.get_terminal_size().columns
    except OSError:
        tw = 80
    text_w = min(tw - 8, 72)

    raw_lines = []
    raw_lines.append(header)
    raw_lines.append("─" * min(len(header), 74))
    for i in sel:
        text = verses[i].strip().replace("/n", "\n")
        wrapped = wrap_text(text, text_w)
        if wrapped:
            raw_lines.append(f"{i+1:>3}  {wrapped[0]}")
            for wline in wrapped[1:]:
                raw_lines.append(f"      {wline}")
        else:
            raw_lines.append(f"{i+1:>3}")

    def scroll_tui(stdscr):
        curses.start_color()
        curses.use_default_colors()
        curses.init_pair(1, curses.COLOR_YELLOW, -1)
        curses.init_pair(2, curses.COLOR_CYAN, -1)
        curses.init_pair(3, curses.COLOR_WHITE, -1)
        curses.init_pair(4, curses.COLOR_BLACK, curses.COLOR_WHITE)
        curses.curs_set(0)
        stdscr.keypad(True)
        pos = 0

        while True:
            stdscr.clear()
            rows, cols = stdscr.getmaxyx()
            view_rows = rows - 2

            for y in range(view_rows):
                idx = pos + y
                if idx >= len(raw_lines):
                    break
                line = raw_lines[idx][:cols-1]
                try:
                    if idx == 0:
                        stdscr.addstr(y, 0, line, curses.color_pair(1) | curses.A_BOLD)
                    elif idx == 1:
                        stdscr.addstr(y, 0, line, curses.color_pair(2))
                    else:
                        if len(line) > 3 and line[:3].strip().isdigit():
                            stdscr.addstr(y, 0, line[:3], curses.color_pair(2) | curses.A_BOLD)
                            stdscr.addstr(y, 3, line[3:], curses.color_pair(3))
                        else:
                            stdscr.addstr(y, 0, line, curses.color_pair(3))
                except curses.error:
                    pass

            nav = []
            if pos > 0:
                nav.append("k ↑")
            if pos + view_rows < len(raw_lines):
                nav.append("j ↓")
            if has_prev:
                nav.append("← h")
            if has_next:
                nav.append("l →")
            nav.append("/ buscar")
            nav.append("s biblia")
            nav.append("0 volver  q salir")
            bar = "  " + "  ".join(nav) + " "
            try:
                stdscr.addstr(rows-1, 0, bar[:cols-1], curses.color_pair(4))
            except curses.error:
                pass

            stdscr.refresh()
            key = stdscr.getch()

            if key in (ord("q"), ord("Q"), 3):
                return "exit"
            elif key == ord("0"):
                return "quit"
            elif key == ord("/"):
                return "search"
            elif key == ord("s") or key == ord("S"):
                return "search_all"
            elif key in (ord("h"), ord("H")) and has_prev:
                return "prev"
            elif key in (ord("l"), ord("L")) and has_next:
                return "next"
            elif key == curses.KEY_LEFT and has_prev:
                return "prev"
            elif key == curses.KEY_RIGHT and has_next:
                return "next"
            elif key in (curses.KEY_DOWN, ord("j")):
                if pos + view_rows < len(raw_lines):
                    pos += 1
            elif key in (curses.KEY_UP, ord("k")):
                if pos > 0:
                    pos -= 1
            elif key == curses.KEY_NPAGE:
                pos = min(pos + view_rows, max(0, len(raw_lines) - view_rows))
            elif key == curses.KEY_PPAGE:
                pos = max(pos - view_rows, 0)
            elif key == curses.KEY_HOME:
                pos = 0
            elif key == curses.KEY_END:
                pos = max(0, len(raw_lines) - view_rows)

    try:
        result = curses.wrapper(scroll_tui)
    except Exception:
        for line in raw_lines:
            print(line)
        result = "quit"
    sys.stdout.write("\033[?25h")  # restore cursor
    return result


def show_help():
    print(f"""{C_BOLD}📖 biblia{C_RESET} — Biblia Reina-Valera 1960

{C_WHITE}Uso:{C_RESET}
  biblia                    Menú interactivo
  biblia "Juan 3:16"        Versículo específico
  biblia "Salmos 23"        Capítulo completo
  biblia "Génesis 1:1-10"   Rango de versículos
  biblia libros             Ver los 66 libros
  biblia continuar          Reanudar última lectura
  biblia buscar "amor"      Buscar palabra(s) en toda la Biblia

{C_WHITE}Dentro de un capítulo:{C_RESET} / buscar en el capítulo · s buscar en toda la Biblia
{C_WHITE}Abreviaturas:{C_RESET} gen, exo, sal, prov, isa, mat, jn, rom, etc.""")

# ── Menú interactivo ──────────────────────────────────────────
def interactive_menu():
    while True:
        clear()
        bm = load_bookmark()
        print()
        print(f"  {C_WHITE}📖  Biblia Reina-Valera 1960{C_RESET}")
        print(f"  {C_WHITE}──────────────────────────────{C_RESET}")

        menu_items = [
            f"{C_WHITE}Antiguo Testamento (39 libros){C_RESET}",
            f"{C_WHITE}Nuevo Testamento (27 libros){C_RESET}",
        ]
        if bm:
            bk = bm.get("book", "?")
            ch = bm.get("chapter", "?")
            menu_items.append(f"{C_WHITE}Continuar leyendo ({bk} {ch}){C_RESET}")

        idx = ask(menu_items, show_back=False)
        if idx == -1:
            return

        if idx == 2 and bm:
            # Continuar
            file_name = bm["file"]
            chapter = bm["chapter"]
            book_data = load_book_data(file_name)
            if not book_data:
                print(f"  {C_GRAY}Error cargando datos.{C_RESET}")
                input("  Enter para continuar...")
                continue
            bname = display_name(file_name)
            read_chapter(book_data, bname, file_name, chapter)
            continue

        books = OT_BOOKS if idx == 0 else NT_BOOKS
        testament = "Antiguo Testamento" if idx == 0 else "Nuevo Testamento"
        select_book(books, testament)

def select_book(books, testament):
    while True:
        clear()
        try:
            tw = os.get_terminal_size().columns
        except OSError:
            tw = 80

        print()
        print(f"  {C_YELLOW}📖  {testament}{C_RESET}")
        print(f"  {C_GRAY}{'─' * min(len(testament) + 6, tw - 4)}{C_RESET}")
        print()

        # Calcular columnas según ancho
        names = [name for name, _ in books]
        max_name = max(len(n) for n in names)
        cell_w = max_name + 6  # "  12 │ nombre"
        cols = min(max(1, (tw - 2) // cell_w), 2)
        col_w = (tw - 2) // cols

        rows = (len(names) + cols - 1) // cols
        for r in range(rows):
            for c in range(cols):
                idx = c * rows + r
                if idx < len(names):
                    name = names[idx]
                    cell = f"{C_CYAN}{idx+1:>3}{C_RESET} {C_WHITE}{name}{C_RESET}"
                    raw = f"{idx+1:>3} │ {name}"
                    pad = col_w - len(raw)
                    if pad < 2: pad = 2
                    print("  " + cell + " " * pad, end="")
            print()

        print()
        print(f"  {C_GRAY}[0] Volver{C_RESET}")
        print()

        while True:
            try:
                raw = input(f"  {C_YELLOW}▸{C_RESET} ").strip()
            except (EOFError, KeyboardInterrupt):
                return
            if raw == "0":
                return
            try:
                idx = int(raw) - 1
                if 0 <= idx < len(books):
                    break
                print(f"  {C_GRAY}Elegí un número del 1 al {len(books)}{C_RESET}")
            except ValueError:
                print(f"  {C_GRAY}Escribí un número{C_RESET}")

        book_name, file_name = books[idx]
        book_data = load_book_data(file_name)
        if not book_data:
            print(f"  {C_GRAY}Error cargando datos.{C_RESET}")
            input("  Enter para continuar...")
            continue

        select_chapter(book_data, book_name, file_name)

def select_chapter(book_data, book_name, file_name):
    while True:
        total = len(book_data)
        clear()
        print()
        print(f"  {C_YELLOW}📖  {book_name}{C_RESET} {C_GRAY}({total} capítulos){C_RESET}")
        print(f"  {C_GRAY}──────────────────────────────{C_RESET}")
        print()

        # Ancho de cada celda: "  123 (45v)  " ≈ 14 chars
        # Usar columnas según el ancho de terminal
        try:
            term_w = os.get_terminal_size().columns
        except OSError:
            term_w = 80

        cell_w = 16  # ancho fijo por celda
        cols = max(1, (term_w - 4) // cell_w)
        col_w = (term_w - 4) // cols

        for i in range(total):
            n = len(book_data[i])
            cell = f"{C_CYAN}{i+1:>3}{C_RESET} {C_GRAY}({n}v){C_RESET}"
            # padding visual
            raw_len = len(f"{i+1:>3} ({n}v)")
            pad = col_w - raw_len
            if pad < 2:
                pad = 2
            print("  " + cell + " " * pad, end="")
            if (i + 1) % cols == 0 or i == total - 1:
                print()

        print()
        print(f"  {C_GRAY}[0] Volver{C_RESET}")
        print()

        while True:
            try:
                raw = input(f"  {C_YELLOW}▸{C_RESET} ").strip()
            except (EOFError, KeyboardInterrupt):
                return
            if raw == "0":
                return
            try:
                n = int(raw)
                if 1 <= n <= total:
                    read_chapter(book_data, book_name, file_name, n)
                    break
                print(f"  {C_GRAY}Elegí un número del 1 al {total}{C_RESET}")
            except ValueError:
                print(f"  {C_GRAY}Escribí un número del 1 al {total}{C_RESET}")

def read_chapter(book_data, book_name, file_name, chapter):
    """Muestra un capítulo y permite navegar al siguiente/anterior."""
    while True:
        if chapter < 1 or chapter > len(book_data):
            return

        verses = book_data[chapter - 1]
        sel = list(range(len(verses)))

        header = f"📖 {book_name} {chapter}  ·  RV1960"
        clear()
        has_prev = chapter > 1
        has_next = chapter < len(book_data)
        try:
            action = render_verses(verses, sel, header, has_prev, has_next)
        except KeyboardInterrupt:
            action = "quit"

        save_bookmark(book_name, file_name, chapter)

        if action == "exit":
            sys.exit(0)
        elif action == "next" and has_next:
            chapter += 1
        elif action == "prev" and has_prev:
            chapter -= 1
        elif action == "search":
            query = ask_query(f"{book_name} {chapter}")
            if query:
                items = [(file_name, chapter, i + 1, v) for i, v in enumerate(verses)]
                hits = search(query, items)
                if hits:
                    sel = [h[2] - 1 for h in hits]
                    header = f'📖 {book_name} {chapter} · "{query}" ({len(hits)} coincidencias)'
                    render_verses(verses, sel, header)
                else:
                    print(f'  {C_GRAY}Sin coincidencias de "{query}" en {book_name} {chapter}.{C_RESET}')
                    try:
                        input("  Enter para continuar...")
                    except (EOFError, KeyboardInterrupt):
                        pass
        elif action == "search_all":
            query = ask_query("toda la Biblia")
            if query:
                run_bible_search(query)
        else:
            return

# ── Parseo de referencia ─────────────────────────────────────
def parse_ref(ref):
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
    ch = vs = ve = 0
    remaining = remaining.strip()
    m = re.match(r'(\d+):(\d+)-(\d+)$', remaining)
    if m:
        ch, vs, ve = int(m[1]), int(m[2]), int(m[3])
    else:
        m = re.match(r'(\d+):(\d+)$', remaining)
        if m:
            ch, vs = int(m[1]), int(m[2])
        else:
            m = re.match(r'(\d+)$', remaining)
            if m:
                ch = int(m[1])
    return ch, vs, ve

# ── Búsqueda ──────────────────────────────────────────────────
def parse_query(query):
    """Términos normalizados. Entre comillas = frase exacta."""
    q = query.strip()
    if len(q) >= 2 and q[0] == q[-1] == '"':
        t = norm_name(q[1:-1])
        return [t] if t else []
    return [t for t in (norm_name(w) for w in q.split()) if t]

def search(query, verses):
    """Filtra tuplas (libro, cap, vers, texto): todas las palabras presentes (AND)."""
    terms = parse_query(query)
    if not terms:
        return []
    return [v for v in verses if all(t in norm_name(v[3]) for t in terms)]

def load_all_verses():
    verses = []
    for name, fname in OT_BOOKS + NT_BOOKS:
        data = load_book_data(fname)
        if not data:
            raise SystemExit(f"  ❌ Error cargando datos de {fname}.")
        for ci, ch in enumerate(data):
            for vi, v in enumerate(ch):
                verses.append((fname, ci + 1, vi + 1, v))
    return verses

def snippet(text, query, pad=40):
    """Recorte del versículo alrededor de la primera coincidencia."""
    text = text.replace("/n", " ")
    ntext = norm_name(text)
    # shortcut: asume 1:1 al normalizar texto precompuesto, revisar posiciones si aparecen ligaduras
    pos = len(ntext)
    for term in parse_query(query):
        i = ntext.find(term)
        if 0 <= i < pos:
            pos = i
    if pos == len(ntext) or len(ntext) != len(text):
        pos = 0
    start = max(0, pos - pad)
    end = min(len(text), pos + pad + 12)
    return ("…" if start > 0 else "") + text[start:end] + ("…" if end < len(text) else "")

def ask_query(scope):
    try:
        return input(f'  {C_YELLOW}🔍 Buscar en {scope}: {C_RESET}').strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return ""

def run_bible_search(query):
    print(f'  {C_GRAY}Buscando "{query}" en toda la Biblia...{C_RESET}')
    hits = search(query, load_all_verses())
    if not hits:
        print(f'  {C_GRAY}Sin coincidencias para "{query}".{C_RESET}')
        return
    show_results(hits, query)

def show_results(hits, query):
    """Menú paginado de resultados; el elegido abre su capítulo."""
    page = 0
    page_size = 20
    pages = (len(hits) + page_size - 1) // page_size
    while True:
        clear()
        start = page * page_size
        chunk = hits[start:start + page_size]
        print()
        print(f'  {C_YELLOW}🔍 "{query}"{C_RESET} {C_GRAY}— {len(hits)} coincidencias · {start + 1}-{start + len(chunk)}{C_RESET}')
        print(f'  {C_GRAY}──────────────────────────────{C_RESET}')
        print()
        for i, h in enumerate(chunk):
            ref = f"{display_name(h[0])} {h[1]}:{h[2]}"
            print(f'  {C_CYAN}{i+1:>3}{C_RESET} {C_WHITE}{ref}{C_RESET} {C_GRAY}— {snippet(h[3], query)}{C_RESET}')
        print()
        print(f"  {C_GRAY}[0] Volver  [Enter] siguientes {page_size}{C_RESET}")
        print()
        while True:
            try:
                raw = input(f"  {C_YELLOW}▸{C_RESET} ").strip()
            except (EOFError, KeyboardInterrupt):
                return
            if raw == "0":
                return
            if raw == "":
                page = (page + 1) % pages
                break
            try:
                n = int(raw)
            except ValueError:
                n = 0
            if 1 <= n <= len(chunk):
                fname, ch, _vs, _txt = chunk[n - 1]
                data = load_book_data(fname)
                if not data:
                    print(f"  {C_GRAY}Error cargando datos.{C_RESET}")
                    continue
                read_chapter(data, display_name(fname), fname, ch)
                break
            print(f"  {C_GRAY}Escribí un número del 1 al {len(chunk)}{C_RESET}")

# ── Main ──────────────────────────────────────────────────────
def main():
    ref = " ".join(sys.argv[1:]).strip()

    if not ref:
        interactive_menu()
        return

    if ref in ("-h", "--help"):
        show_help()
        return

    if ref in ("libros", "--libros", "-l"):
        print(f"\n  {C_YELLOW}📖 Libros{C_RESET}")
        print(f"  {C_GRAY}AT:{C_RESET}", ", ".join(n for n, _ in OT_BOOKS))
        print(f"  {C_GRAY}NT:{C_RESET}", ", ".join(n for n, _ in NT_BOOKS))
        return

    if ref in ("continuar", "continue", "c"):
        bm = load_bookmark()
        if not bm:
            print("  📭 No hay lectura guardada.")
            return
        file_name = bm["file"]
        chapter = bm["chapter"]
        book_data = load_book_data(file_name)
        if not book_data:
            print("  Error cargando datos.")
            return
        bname = display_name(file_name)
        print(f"  {C_CYAN}↩  Reanudando: {bname} {chapter}{C_RESET}")
        read_chapter(book_data, bname, file_name, chapter)
        return

    parts = ref.split()
    if parts[0].lower() == "buscar":
        if len(parts) > 1:
            run_bible_search(ref.split(None, 1)[1])
        else:
            print(f'  {C_GRAY}Uso: biblia buscar "amor"{C_RESET}')
        return

    # Referencia directa: "Juan 3:16"
    book_name, remaining = parse_ref(ref)
    file_name = BOOK_MAP.get(norm_name(book_name))

    if not file_name:
        print(f"  ❌ No encontré \"{book_name}\". Probá 'biblia libros'.")
        return

    ch, vs, ve = parse_chapter_verse(remaining)
    if not ch:
        print(f"  ❌ Especificá un capítulo. Ej: biblia \"{ref} 1\"")
        return

    book_data = load_book_data(file_name)
    if not book_data:
        print(f"  ❌ Error cargando datos.")
        return

    bname = display_name(file_name)

    if ch < 1 or ch > len(book_data):
        print(f"  ❌ {bname} tiene {len(book_data)} capítulos.")
        return

    verses = book_data[ch - 1]
    if vs and not ve:
        ve = vs
    if vs and ve and ve < vs:
        print(f"  ❌ Rango inválido: {vs}-{ve}.")
        return

    if vs:
        if vs < 1 or vs > len(verses):
            print(f"  ❌ Cap {ch} tiene {len(verses)} versículos.")
            return
        sel = list(range(vs - 1, ve if ve else vs))
        if ve and ve > len(verses):
            sel = list(range(vs - 1, len(verses)))
    else:
        sel = list(range(len(verses)))

    save_bookmark(bname, file_name, ch)

    if vs:
        # Si pidió versículos específicos, mostrar sin navegación
        header = f"📖 {bname} {ch}"
        if vs and ve and vs != ve:
            header += f":{vs}-{ve}"
        elif vs:
            header += f":{vs}"
        header += "  ·  RV1960"
        render_verses(verses, sel, header)
    else:
        # Si pidió capítulo completo, mostrar con navegación
        read_chapter(book_data, bname, file_name, ch)

if __name__ == "__main__":
    main()
