[English](README.md) · **Español**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Las tres matrices récord, 81 por 81, 109 por 109 y 117 por 117, cuadrados rellenos para +1 y tenues para -1.">
</picture>

# Tres récords de determinante de Hadamard en un día

[![verify](https://github.com/jowigutierrez/hadamard-records/actions/workflows/verify.yml/badge.svg)](https://github.com/jowigutierrez/hadamard-records/actions/workflows/verify.yml)
[![leaps-in-bounds](https://img.shields.io/github/pulls/detail/state/daniel-munro/leaps-in-bounds/1089?label=leaps-in-bounds%20%231089)](https://github.com/daniel-munro/leaps-in-bounds/pull/1089)
[![leaps-in-bounds](https://img.shields.io/github/pulls/detail/state/daniel-munro/leaps-in-bounds/1072?label=leaps-in-bounds%20%231072)](https://github.com/daniel-munro/leaps-in-bounds/pull/1072)
[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Code: MIT](https://img.shields.io/badge/code-MIT-yellow.svg)](LICENSE)

Rellena una cuadrícula con +1 y −1. ¿Cuánto puede llegar a valer su determinante? La pregunta viene de
Jacques Hadamard (1893) y para casi todos los tamaños sigue sin respuesta. El 30 de diciembre de 2026, tres de
los mejores ejemplos conocidos mejoraron en un solo día:

| Orden | \|det\| | Sobre el récord anterior |
| --- | --- | --- |
| 81 × 81 | $236 \cdot 20^{39} \cdot 2^{80} \approx 1{,}57 \times 10^{77}$ | +13,46 % (era 208) |
| 109 × 109 | $387 \cdot 27^{53} \cdot 2^{108} \approx 9{,}15 \times 10^{110}$ | +2,38 % (era 378) |
| 117 × 117 | $341 \cdot 29^{57} \cdot 2^{116} \approx 6{,}44 \times 10^{120}$ | +0,59 % (era 339) |

[Leaps in Bounds](http://leapsinbounds.org/families/hadamard-maxdet/), la lista pública de estos récords, los
aceptó los tres como récords vigentes el 30 de diciembre de 2026, tras verificación exacta y revisión
([pull request #1089](https://github.com/daniel-munro/leaps-in-bounds/pull/1089) para el 81 y el 109,
[pull request #1072](https://github.com/daniel-munro/leaps-in-bounds/pull/1072) para el 117).

## Compruébalos en segundos

```bash
git clone https://github.com/jowigutierrez/hadamard-records
cd hadamard-records
python verify.py
```

No hay que instalar nada. El programa lee las tres matrices de sus
[certificados](certificates/hadamard-maxdet/) y calcula cada determinante con enteros exactos por dos caminos
que no tienen nada que ver — eliminación de Bareiss y eliminación modular con resto chino — y los dos tienen
que coincidir, entre sí, con las fórmulas de arriba y con los valores de los certificados.

GitHub repite la misma comprobación con cada cambio. La insignia de arriba enseña el resultado.

## Cómo se encontró cada uno

**81 × 81.** Las primeras 80 filas $M$ cumplen $MM^{T} = 80I + J$ exactamente, y la última fila es el vector
de signos del núcleo de $M$. Las sumas por columna fijan entonces el determinante: 64 columnas de suma 10,
16 de suma 16 y una de suma 48 dan $|\det| = \tfrac{59}{5} \cdot 80^{40} = 236 \cdot 20^{39} \cdot 2^{80}$.
La búsqueda tuvo dos pasos. Primero se encontró una matriz invariante bajo $\mathbb{Z}_8 \times \mathbb{Z}_2$
listando las tablas compatibles de sumas por órbita y rellenando cada una con búsqueda tabú; cumplía la
condición salvo en los caracteres de orden 8. Partirla por una involución aísla la mitad defectuosa como una
matriz de $32 \times 32$, y una segunda búsqueda tabú, conservando sus ceros, encontró signos que hacen sus
filas ortogonales: una matriz de pesaje $W(32, 20)$.

**109 × 109.** La misma forma un tamaño más arriba: las primeras 108 filas cumplen $MM^{T} = 108I + J$, la
última es el vector de signos del núcleo, y sumas por columna de 18, 12 y 36 dan
$|\det| = \tfrac{43}{3} \cdot 108^{54} = 387 \cdot 27^{53} \cdot 2^{108}$. Esta se construyó, no se buscó
entera. El grupo $Q_8 \times \mathbb{Z}_3^2$ permuta casi todas las filas y columnas regularmente; una
involución parte la matriz en dos mitades independientes, una hecha de matrices de Hadamard regulares de
conjuntos de diferencias de Menon y una matriz de pesaje $W(36, 9)$, la otra una matriz de pesaje
$W(36, 27)$ cuyos $2^{27}$ patrones de signos se recorren en un segundo.

**117 × 117.** La construcción de Orrick y Solomon (2003) convierte una matriz de Hadamard de orden 116 y
tres de sus filas en una matriz de orden 117. Aquí la matriz de Hadamard es un arreglo de Goethals–Seidel de
cuatro circulantes de orden 29, con exceso 1132 donde el récord anterior usaba 1124 y 1180 es lo máximo que
da la construcción. Emparejando parejas de secuencias con una tabla hash de sus autocorrelaciones salieron
unas 200.000 cuádruplas con autocorrelación periódica total nula, y se probaron todos los tríos de filas
salvo simetría cíclica. Este récord tiene además
[su propio repositorio](https://github.com/jowigutierrez/hadamard-d117-record), con el programa de búsqueda.

Son ejemplos mejores, no pruebas de que no exista otro mayor. Los máximos en los órdenes 81, 109 y 117
siguen abiertos.

## Créditos

Dirigido por Jowi Gutierrez. El análisis, los programas, los dibujos y este texto los hizo un agente de IA
(Claude Opus 5.6).

La idea de intentarlo viene del [récord de JaviCKP en el orden 49](https://github.com/JaviCKP/hadamard-d49-record).
