# 📖 biblia-rv1960

Biblia Reina-Valera 1960 para terminal. Offline, rápida y con colores.

## Instalación

```bash
# Crear el comando global
echo '#!/bin/bash' > ~/.local/bin/biblia
echo 'exec python3 ~/Projects/biblia-rv1960/biblia.py "$@"' >> ~/.local/bin/biblia
chmod +x ~/.local/bin/biblia
```

## Uso

```bash
biblia "Juan 3:16"           # Versículo específico
biblia "Salmos 23"           # Capítulo completo
biblia "Génesis 1:1-10"      # Rango de versículos
biblia "1 Juan 4:8"          # Libros con número
biblia libros                # Ver los 66 libros
```

## Ejemplo

```
  📖 Juan 3:16  ·  RV1960
  ────────────────────────
   16 │ Porque de tal manera amó Dios al mundo, que ha dado a su
      │ Hijo unigénito, para que todo aquel que en él cree, no se
      │ pierda, mas tenga vida eterna.
```

## Abreviaturas

```
gen exo sal prov isa jer mat mar luc jn rom 1co 2co gal ef fil col heb rev
```

## Estructura

```
biblia-rv1960/
├── README.md
├── biblia.py        # Script principal
└── data/            # 66 libros (.js)
    ├── genesis.js
    ├── exodo.js
    ├── ...
    └── apocalipsis.js
```

## Fuente

Datos: [josevladimir/bible-json](https://github.com/josevladimir/bible-json)
