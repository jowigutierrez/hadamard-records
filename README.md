**English** · [Español](README.es.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="The three record matrices, 81 by 81, 109 by 109 and 117 by 117, filled squares for +1 and faint squares for -1.">
</picture>

# Three Hadamard determinant records in one day

[![verify](https://github.com/jowigutierrez/hadamard-records/actions/workflows/verify.yml/badge.svg)](https://github.com/jowigutierrez/hadamard-records/actions/workflows/verify.yml)
[![leaps-in-bounds](https://img.shields.io/github/pulls/detail/state/daniel-munro/leaps-in-bounds/1089?label=leaps-in-bounds%20%231089)](https://github.com/daniel-munro/leaps-in-bounds/pull/1089)
[![leaps-in-bounds](https://img.shields.io/github/pulls/detail/state/daniel-munro/leaps-in-bounds/1072?label=leaps-in-bounds%20%231072)](https://github.com/daniel-munro/leaps-in-bounds/pull/1072)
[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Code: MIT](https://img.shields.io/badge/code-MIT-yellow.svg)](LICENSE)

Fill a grid with +1 and −1. How large can its determinant be? The question goes back to Jacques Hadamard
(1893), and at most sizes the answer is still unknown. On 30 December 2026, three of the best known examples
improved in one day:

| Order | \|det\| | Above the previous record |
| --- | --- | --- |
| 81 × 81 | $236 \cdot 20^{39} \cdot 2^{80} \approx 1.57 \times 10^{77}$ | +13.46% (was 208) |
| 109 × 109 | $387 \cdot 27^{53} \cdot 2^{108} \approx 9.15 \times 10^{110}$ | +2.38% (was 378) |
| 117 × 117 | $341 \cdot 29^{57} \cdot 2^{116} \approx 6.44 \times 10^{120}$ | +0.59% (was 339) |

[Leaps in Bounds](http://leapsinbounds.org/families/hadamard-maxdet/), the public list of these bounds,
accepted all three as the current records on 30 December 2026, after exact verification and review
([pull request #1089](https://github.com/daniel-munro/leaps-in-bounds/pull/1089) for 81 and 109,
[pull request #1072](https://github.com/daniel-munro/leaps-in-bounds/pull/1072) for 117).

## Check them in seconds

```bash
git clone https://github.com/jowigutierrez/hadamard-records
cd hadamard-records
python verify.py
```

Nothing to install. The program reads the three matrices from their
[certificates](certificates/hadamard-maxdet/) and computes each determinant with exact integers in two
unrelated ways — Bareiss elimination and modular elimination with Chinese remaindering — and they have to
agree, with each other, with the formulas above and with the values in the certificates.

GitHub runs the same check after every change. The badge at the top shows the result.

## How each was found

**81 × 81.** The first 80 rows $M$ satisfy $MM^{T} = 80I + J$ exactly, and the last row is the sign vector of
the kernel of $M$. The column sums then fix the determinant: 64 columns of sum 10, 16 of sum 16 and one of
sum 48 give $|\det| = \tfrac{59}{5} \cdot 80^{40} = 236 \cdot 20^{39} \cdot 2^{80}$. The search had two steps.
First, a matrix invariant under $\mathbb{Z}_8 \times \mathbb{Z}_2$ was found by listing the compatible tables
of orbit sums and filling each one by tabu search; it met the condition except on the characters of order 8.
Splitting it by an involution isolates the faulty half as a $32 \times 32$ matrix, and a second tabu search,
keeping its zeros, found signs that make its rows orthogonal: a weighing matrix $W(32, 20)$.

**109 × 109.** The same shape one size up: the first 108 rows satisfy $MM^{T} = 108I + J$, the last row is
the kernel sign vector, and column sums of 18, 12 and 36 give
$|\det| = \tfrac{43}{3} \cdot 108^{54} = 387 \cdot 27^{53} \cdot 2^{108}$. This one was built, not searched
for as a whole. The group $Q_8 \times \mathbb{Z}_3^2$ permutes most rows and columns regularly; an involution
splits the matrix into two independent parts, one made of regular Hadamard matrices from Menon difference
sets and a weighing matrix $W(36, 9)$, the other a weighing matrix $W(36, 27)$ whose $2^{27}$ sign patterns
take about a second to run through.

**117 × 117.** Orrick and Solomon's construction (2003) turns a Hadamard matrix of order 116 and three of
its rows into a matrix of order 117. Here the Hadamard matrix is a Goethals–Seidel array of four circulants
of order 29, with excess 1132 where the previous record used 1124 and 1180 is the most the construction
allows. About 200,000 quadruples of sequences with vanishing summed periodic autocorrelation were found by
matching pairs of sequences on a hash of their autocorrelations, and every triple of rows was tried up to
cyclic symmetry. This record also has
[its own repository](https://github.com/jowigutierrez/hadamard-d117-record), with the search program.

These are better examples, not proofs that nothing larger exists. The maxima at orders 81, 109 and 117 are
still open.

## Credits

Directed by Jowi Gutierrez. The analysis, the programs, the pictures and this text were made by an AI agent
(Claude Opus 5.6).

The idea of trying came from [JaviCKP's record at order 49](https://github.com/JaviCKP/hadamard-d49-record).
