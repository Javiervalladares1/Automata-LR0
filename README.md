# Cerradura LR(0)

Este proyecto implementa la **CERRADURA**, o **closure**, de un conjunto de ítems LR(0) en Python 3.

No implementa la función GOTO. El objetivo es mostrar paso a paso qué ítems se agregan al calcular la cerradura.

## ¿Qué es la cerradura LR(0)?

Un ítem LR(0) es una producción con un punto que marca cuánto se ha reconocido.

Ejemplos:

```text
S -> · S S +
S -> S · S +
S -> S S + ·
```

La cerradura se calcula con esta regla:

Si existe un item:

```text
A -> alpha · B beta
```

y `B` es un no-terminal, entonces se agregan todos los ítems:

```text
B -> · gamma
```

para cada producción `B -> gamma`.

El proceso se repite hasta que ya no se puedan agregar más ítems.

## Estructura

```text
src/
  main.py
  grammar.py
  item.py
  closure.py

README.md
```

## Cómo ejecutar el programa

Desde la carpeta del proyecto:

```bash
python3 src/main.py
```

El programa muestra un menú:

```text
1. Ingresar gramática manualmente
2. Usar ejemplo: Gramática 1
3. Usar ejemplo: Gramática 2
4. Usar ejemplo: Gramática 3
```

## Cómo ingresar una gramática

Cada producción se escribe con `->`.

Las alternativas se separan con `|`.

Los símbolos del lado derecho deben ir separados por espacios.

Ejemplo:

```text
S -> S S + | S S * | a
```

También se puede usar una gramática aumentada:

```text
S' -> S
S -> S S + | S S * | a
```

Para epsilon se acepta `ε` o `epsilon`.

Ejemplo:

```text
S -> ( S ) | ε
```

## Cómo ingresar ítems iniciales

El punto se puede escribir como `·` o como `.`.

Ejemplos:

```text
S' -> · S
S -> S · S +
L -> a · L
```

Si una producción tiene epsilon, el ítem se representa sin epsilon, porque epsilon no consume símbolos:

```text
S -> ·
```

## Ejemplo 1

Gramática:

```text
S' -> S
S -> S S + | S S * | a
```

Item inicial:

```text
S' -> · S
```

Salida esperada:

```text
Conjunto de ítems inicial:
S' -> · S

Calculando cerradura...

Se agregó:
S -> · S S +
S -> · S S *
S -> · a

Cerradura final:
S' -> · S
S -> · S S +
S -> · S S *
S -> · a
```

## Ejemplo 2

Gramática:

```text
S' -> S
S -> ( S ) | ε
```

Item inicial:

```text
S' -> · S
```

Salida esperada:

```text
Conjunto de ítems inicial:
S' -> · S

Calculando cerradura...

Se agregó:
S -> · ( S )
S -> ·

Cerradura final:
S' -> · S
S -> · ( S )
S -> ·
```

## Ejemplo 3

Gramática:

```text
S' -> S
S -> L
L -> a L | a
```

Item inicial:

```text
S' -> · S
```

Salida esperada:

```text
Conjunto de ítems inicial:
S' -> · S

Calculando cerradura...

Se agregó:
S -> · L
L -> · a L
L -> · a

Cerradura final:
S' -> · S
S -> · L
L -> · a L
L -> · a
```

También se puede probar el ítem:

```text
L -> a · L
```

Con ese item, la cerradura agrega:

```text
L -> · a L
L -> · a
```
