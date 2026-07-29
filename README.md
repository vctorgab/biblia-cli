# 📖 biblia-rv1960

Biblia Reina-Valera 1960 para terminal. Offline, rápida, con colores y marcador de lectura.

## Instalación

```bash
cd ~/Projects/biblia-rv1960
uv pip install -e .

# Wrapper global (opcional)
echo '#!/bin/bash' > ~/.local/bin/biblia
echo 'exec uv --quiet run --project ~/Projects/biblia-rv1960 biblia "$@"' >> ~/.local/bin/biblia
chmod +x ~/.local/bin/biblia
```

## Uso

```bash
biblia "Juan 3:16"           # Versículo
biblia "Salmos 23"           # Capítulo completo
biblia "Génesis 1:1-10"      # Rango
biblia "1 Juan 4:8"          # Libros con número
biblia libros                # Ver los 66 libros
biblia continuar             # Reanudar última lectura
biblia donde                 # Ver dónde te quedaste
```

También con `uv` directo:

```bash
uv run biblia "Juan 3:16"
```

## Ejemplo

```
  📖 Juan 3:16  ·  RV1960
  ────────────────────────
   16 │ Porque de tal manera amó Dios al mundo, que ha dado a su
      │ Hijo unigénito, para que todo aquel que en él cree, no se
      │ pierda, mas tenga vida eterna.
```

## Marcador de lectura

El comando guarda automáticamente dónde te quedaste:

```bash
biblia "Salmos 23"       # Lee el capítulo
biblia donde             # → Última lectura: Salmos 24
biblia continuar         # → Continúa en Salmos 24
```

El marcador se guarda en `~/.config/biblia-rv1960/bookmark.json`.

## Abreviaturas

```
gen exo sal prov isa jer mat mar luc jn rom 1co 2co gal ef fil col heb rev
```

## Estructura

```
biblia-rv1960/
├── README.md
├── pyproject.toml
└── src/biblia_rv1960/
    ├── __init__.py        # Script principal
    └── data/              # 66 libros (.js)
        ├── genesis.js
        ├── ...
        └── apocalipsis.js
```

## Fuente

Datos: [josevladimir/bible-json](https://github.com/josevladimir/bible-json)
