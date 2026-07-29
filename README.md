# 📖 biblia-rv1960

Biblia Reina-Valera 1960 para terminal. Offline, rápida, con marcador de lectura y menú interactivo.

## Instalación

```bash
git clone https://github.com/gabrielgc/biblia-rv1960.git
cd biblia-rv1960
uv pip install -e .
```

Crear el comando global:

```bash
echo '#!/bin/bash' > ~/.local/bin/biblia
echo "exec uv --quiet run --project $(pwd) biblia \"\$@\"" >> ~/.local/bin/biblia
chmod +x ~/.local/bin/biblia
```

## Uso

```bash
biblia                       # Menú interactivo
biblia "Juan 3:16"           # Versículo
biblia "Salmos 23"           # Capítulo completo
biblia "Génesis 1:1-10"      # Rango
biblia libros                # Ver los 66 libros
biblia continuar             # Reanudar última lectura
```

## Menú interactivo

Sin parámetros abre un menú paso a paso:

```
  📖  Biblia Reina-Valera 1960
  ──────────────────────────────

    1 │ Antiguo Testamento (39 libros)
    2 │ Nuevo Testamento (27 libros)
    3 │ Continuar leyendo (Juan 3)

  ▸
```

Elegís el testamento → el libro → el capítulo → se muestra el texto.

Los libros con muchos capítulos se muestran en columnas:

```
  📖  Salmos (150 capítulos)
  ──────────────────────────────

    1 (6v)      2 (12v)     3 (8v)      4 (8v)
    5 (12v)     6 (10v)     7 (17v)     8 (9v)
    ...
```

Dentro de un capítulo:
- `Enter` / `s` → capítulo siguiente
- `a` → capítulo anterior
- `0` → volver al menú
- Un número → saltar a ese capítulo

## Marcador de lectura

Guarda automáticamente dónde te quedaste:

```bash
biblia continuar             # Continúa donde te quedaste
```

El marcador se guarda en `~/.config/biblia-rv1960/bookmark.json`.

## Abreviaturas

```
gen exo lev num dt jos sal prov isa jer lam dan hos amos jon mic
hab zep zec mal mat mar luc jn rom 1co 2co gal ef fil col heb rev
```

## Estructura

```
biblia-rv1960/
├── README.md
├── pyproject.toml
└── src/biblia_rv1960/
    ├── __init__.py
    └── data/         # 66 archivos .js (uno por libro)
```

## Fuente

Datos: [josevladimir/bible-json](https://github.com/josevladimir/bible-json)
