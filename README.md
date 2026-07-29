# 📖 Biblia RV1960 — Terminal

Lee la **Biblia Reina-Valera 1960** directamente desde tu terminal. Offline, rápido y con colores.

## Instalación

```bash
# El wrapper ya está en ~/.local/bin/biblia
# Si no está, crearlo:
echo '#!/bin/bash' > ~/.local/bin/biblia
echo 'exec python3 ~/Projects/biblia-rv1960/biblia.py "$@"' >> ~/.local/bin/biblia
chmod +x ~/.local/bin/biblia
```

## Uso

```bash
# Versículo específico
biblia "Juan 3:16"

# Capítulo completo
biblia "Salmos 23"

# Rango de versículos
biblia "Génesis 1:1-10"

# Con libro que empieza con número
biblia "1 Juan 4:8"
biblia "2 Corintios 5:17"

# Ver los 66 libros disponibles
biblia libros
```

## Ejemplo de salida

```
  📖 Juan 3:16  ·  RV1960
  ────────────────────────
   16 │ Porque de tal manera amó Dios al mundo, que ha dado a su
      │ Hijo unigénito, para que todo aquel que en él cree, no se
      │ pierda, mas tenga vida eterna.
```

## Abreviaturas soportadas

| Abreviatura | Libro        | Abreviatura | Libro         |
|-------------|--------------|-------------|---------------|
| `gen`       | Génesis      | `jn`        | Juan          |
| `exo`       | Éxodo        | `rom`       | Romanos       |
| `sal`       | Salmos       | `1co`       | 1 Corintios   |
| `prov`      | Proverbios   | `gal`       | Gálatas       |
| `isa`       | Isaías       | `ef`        | Efesios       |
| `mat`       | Mateo        | `fil`       | Filipenses    |
| `mar`       | Marcos       | `heb`       | Hebreos       |
| `luc`       | Lucas        | `rev`       | Apocalipsis   |

Y muchas más. Probá `biblia libros` para ver todas.

## Datos

Los archivos `.js` contienen los 66 libros de la Biblia RV1960 en formato JSON (arrays de capítulos, cada capítulo es un array de versículos).

Fuente: [josevladimir/bible-json](https://github.com/josevladimir/bible-json)

## Archivos

```
~/Projects/biblia-rv1960/
├── README.md
├── biblia.py          # Script principal
├── genesis.js         # 66 archivos .js (uno por libro)
├── exodo.js
├── ...
└── apocalipsis.js
```
