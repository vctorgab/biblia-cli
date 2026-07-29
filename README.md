# 📖 biblia-rv1960

Biblia Reina-Valera 1960 para terminal. Offline, rápida, con colores, marcador de lectura y menú interactivo.

## Instalación

```bash
cd ~/Projects/biblia-rv1960
uv pip install -e .

# Wrapper global
cat > ~/.local/bin/biblia << 'BASH'
#!/bin/bash
exec uv --quiet run --project ~/Projects/biblia-rv1960 biblia "\$@"
BASH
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
biblia donde                 # Ver dónde te quedaste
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

Después de elegir el testamento → se muestran los libros → al elegir un libro se muestran los capítulos → y se lee el texto.

Dentro de un capítulo:
- `Enter` / `s` → capítulo siguiente
- `a` → capítulo anterior
- `0` → volver al menú
- Un número → saltar a ese capítulo

## Marcador de lectura

Guarda automáticamente dónde te quedaste:

```bash
biblia donde                 # → Última lectura: Salmos 23
biblia continuar             # → Continúa donde te quedaste
```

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
    ├── __init__.py
    └── data/         # 66 archivos .js (uno por libro)
```

## Fuente

Datos: [josevladimir/bible-json](https://github.com/josevladimir/bible-json)
