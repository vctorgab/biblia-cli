#!/usr/bin/env python3
"""Tests de búsqueda. Ejecutar: uv run python test/test_search.py"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import biblia_rv1960 as b

# Consultas: palabras sueltas (AND) y frase exacta entre comillas
assert b.parse_query("Amor") == ["amor"]
assert b.parse_query("amor de Dios") == ["amor", "de", "dios"]
assert b.parse_query('"amor de Dios"') == ["amor de dios"]
assert b.parse_query("  ") == []

verses = [
    ("juan", 3, 16, "Porque de tal manera amó Dios al mundo."),
    ("1_juan", 4, 8, "El que no ama, no ha conocido a Dios; porque Dios es amor."),
    ("salmos", 23, 1, "Jehová es mi pastor; nada me faltará."),
]

# AND de palabras: "dios amor" solo toca 1 Juan 4:8
hits = b.search("dios", verses)
assert [h[:3] for h in hits] == [("juan", 3, 16), ("1_juan", 4, 8)]
hits = b.search("dios amor", verses)
assert [h[:3] for h in hits] == [("1_juan", 4, 8)]

# Frase exacta
assert b.search('"amor de dios"', verses) == []
assert [h[:3] for h in b.search('"amó Dios"', verses)] == [("juan", 3, 16)]

# Sin tildes ni mayúsculas (coincidencia por subcadena: "amo" también toca "amor")
assert ("juan", 3, 16) in [h[:3] for h in b.search("AMÓ", verses)]
assert len(b.search("amo", verses)) == 2
assert b.search("salmos", verses) == []  # "salmos" no está en el texto

# Consulta vacía no revienta
assert b.search("", verses) == []
assert b.search('""', verses) == []

# Snippet: recorta alrededor de la coincidencia
text = "Palabra " * 20 + "tesoro escondido" + " más texto " * 20
s = b.snippet(text, "tesoro")
assert "tesoro" in s and s.startswith("…") and s.endswith("…")
assert b.snippet("Corto", "corto") == "Corto"

# Toda la Biblia carga y encuentra algo conocido
all_v = b.load_all_verses()
assert len(all_v) > 31000
hits = b.search('"porque de tal manera amó"', all_v)
assert hits and hits[0][:3] == ("juan", 3, 16)

print("ok")
