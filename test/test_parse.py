#!/usr/bin/env python3
"""Tests del parser de referencias y carga de datos. Ejecutar: uv run python test/test_parse.py"""
import os, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import biblia_rv1960 as b

# Referencias: libro + resto
assert b.parse_ref("Juan 3:16") == ("juan", "3:16")
assert b.parse_ref("1 Juan 3:16-18") == ("1 juan", "3:16-18")
assert b.parse_ref("Génesis 1") == ("génesis", "1")
assert b.parse_ref("salmos") == ("salmos", "")

# Capítulo y versículos
assert b.parse_chapter_verse("3:16") == (3, 16, 0)
assert b.parse_chapter_verse("3:16-18") == (3, 16, 18)
assert b.parse_chapter_verse("3") == (3, 0, 0)
assert b.parse_chapter_verse("3:16-10x") == (0, 0, 0)  # basura pegada no se acepta
assert b.parse_chapter_verse("3x") == (0, 0, 0)

# Búsqueda sin tildes y abreviaturas del README
assert b.BOOK_MAP.get(b.norm_name("genesis")) == "genesis"
assert b.BOOK_MAP.get(b.norm_name("Génesis")) == "genesis"
assert b.BOOK_MAP.get(b.norm_name("amos")) == "amos"
assert b.BOOK_MAP.get(b.norm_name("luc")) == "lucas"

# Los 66 libros cargan (cubría el bug de Eclesiastés)
for name, fname in b.OT_BOOKS + b.NT_BOOKS:
    data = b.load_book_data(fname)
    assert data, f"{fname} no cargó"

# Bookmark: corrupto, incompleto y válido
tmp = tempfile.mktemp(suffix=".json")
b.BOOKMARK_FILE = tmp
open(tmp, "w").write("{cortado")
assert b.load_bookmark() is None
open(tmp, "w").write('["Juan", "juan", 3]')
assert b.load_bookmark() is None
open(tmp, "w").write('{"book":"Juan"}')
assert b.load_bookmark() is None
b.save_bookmark("Juan", "juan", 3)
assert b.load_bookmark() == {"book": "Juan", "file": "juan", "chapter": 3}
os.remove(tmp)

print("ok")
