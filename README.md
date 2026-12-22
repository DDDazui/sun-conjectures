# Sun's conjectures: two proofs and five counterexamples

> ### 在线阅读（渲染好的网页，点开即看）
> **https://dddazui.github.io/sun-conjectures/**
> · [猜想 11.26 的证明](https://dddazui.github.io/sun-conjectures/proof_11_26.html)
> · [五个猜想的反例](https://dddazui.github.io/sun-conjectures/counterexamples.html)
> · [猜想 11.24 的证明（余切行列式）](https://dddazui.github.io/sun-conjectures/proof_11_24.html)
>
> 网页版是 `docs/` 下的自包含 HTML（Unicode 排版，不依赖 MathJax）。
> GitHub 的内嵌 PDF 预览在这些文件上不工作；PDF 也可在 `papers/` 下下载。

Three notes on conjectures from Z.-W. Sun's book
*New Conjectures in Number Theory and Combinatorics*
(Harbin Institute of Technology Press, 2021):

1. **A proof of Conjecture 11.26** — `papers/proof-11.26/`
2. **Counterexamples to five conjectures: 12.16 (first part), 12.18(i),
   12.18(ii), 12.19, 12.20** — `papers/counterexamples/`
3. **A proof of Conjecture 11.24 (cotangent determinant)** — `docs/proof_11_24.html`

All assertions are backed by exact integer/rational computations
(five Python 3 scripts, standard library only).

---

## 1. Proved: Conjecture 11.26

**Statement** (Sun, 2018; book p. 254).
Let $p \equiv 3 \pmod 4$ be a prime, $m = (p-1)/2$, let $\chi = (\frac{\cdot}{p})$
be the Legendre symbol, $M = (\chi(i-j))_{1\le i,j\le m}$ and $J$ the all-ones
$m\times m$ matrix. Then for every $x$

$$\det(xJ + M) = x.$$

**Proof chain.** $\det(xJ+M) = x\det(J+M)$ (rank-one perturbation, $m$ odd) →
Jacobi complementary minor identity applied to $C = J_p + L_p$ → matrix
determinant lemma (the relevant block is skew-symmetric of even order) →
the classical evaluation

$$\det\big(\chi(i-j)\big)_{0\le i,j\le (p-1)/2} = 1 \qquad (p\equiv 3\pmod 4),$$

due to Carlitz (1959), see also Chapman (2004). The reduction itself is
elementary and self-contained.

**Files.** `papers/proof-11.26/proof_11_26.pdf` (4 pp.),
`papers/proof-11.26/proof_11_26.tex`.
**MSC:** Primary 11A15; Secondary 11C20, 15A15.

---

## 1b. Proved: Conjecture 11.24 (cotangent determinant)

**Statement** (Sun, 2019; book Conjecture 11.24). For every odd $n>1$ and every
primitive $n$-th root of unity $\zeta$,
$$\sum_{\tau\in D(n-1)}\operatorname{sgn}(\tau)\prod_{j=1}^{n-1}\frac{1+\zeta^{j-\tau(j)}}{1-\zeta^{j-\tau(j)}}=(-1)^{(n-1)/2}\frac{((n-2)!!)^2}{n},$$
where $D(n-1)$ is the set of derangements of $\{1,\dots,n-1\}$.  For
$\zeta=e^{2\pi i/n}$ this is equivalent to the cotangent determinant identity
$$\det\Big[\cot\frac{\pi(j-k)}{n}\Big]_{1\le j,k\le n-1}=\frac{((n-2)!!)^2}{n}\qquad(\text{zero diagonal}).$$

**Proof idea.** The matrix $A$ is the $(0,0)$-cofactor of the circulant
$C=(c_{(j-k)\bmod n})$ with $c_0=0$, $c_t=\cot(\pi t/n)$; its eigenvalues are
$\lambda_0=0$ and $\lambda_r=i(2r-n)$ ($1\le r\le n-1$), so the cofactor
formula $(1/n)\sum_r\prod_{s\ne r}\lambda_s$ collapses to
$(1/n)\prod_{r=1}^{n-1}i(2r-n)=((n-2)!!)^2$. A readable proof (in Chinese) is
at `docs/proof_11_24.html`; numerics at `scripts/verify_11_24.py`.

---

## 2. Disproved: five conjectures

| Conjecture | Counterexample | Key numbers |
|---|---|---|
| **12.20** | infinite family for every prime $q\equiv 5\ (6)$: $L=6q$, $k=q+3$; smallest $q=5$: $\{0(2),0(3),1(3),0(5),1(5),2(5),3(5),29(30)\}$ | $\sum 1/n_s = \frac{13q-5}{6q}$; no subset sums to $1$ |
| **12.18(i)** | $A=\{0(3),1(3),2(4),0(5),3(5),1(5),2(5),9(10),8(12)\}$ | $L=60$, $k=9$, $\sum n_s=52<|S(A)|=60$ |
| **12.18(ii)** | $A=\{0(4),1(5),2(4),3(5),0(5),7(10),9(10)\}$ | $L=20$, $k=7$: $1/20\in S(A)$ but $3/20\notin S(A)$ |
| **12.19** | $A=\{0(3),1(6),2(9),4(6),5(9),8(9)\}$ — an exact (disjoint) covering system | $L=18$, $k=6$: $|S(m)|\in\{16,17,18\}$ |
| **12.16** (first part) | $p=2^{89}-1$ (and all Mersenne primes $p=2^q-1$) | $|N(p)-(1-1/e)p|/\sqrt p \approx 3.2\times 10^{12}$ |

Here $a(n)$ denotes the class $a \bmod n$, and
$S(A)=\{\{\sum_{s\in I}1/n_s\}:I\subseteq\{1,\dots,k\}\}$.

Details, proofs and tables: `papers/counterexamples/counterexamples.pdf` (5 pp.).

---

## 3. Repository layout

~~~
.
├── papers/
│   ├── proof-11.26/
│   │   ├── proof_11_26.tex
│   │   └── proof_11_26.pdf
│   └── counterexamples/
│       ├── counterexamples.tex
│       └── counterexamples.pdf
├── scripts/
│   ├── verify_11_26.py
│   ├── verify_12_20.py
│   ├── verify_12_18_19.py
│   └── verify_12_16.py
├── docs/                          # GitHub Pages (在线可读的 HTML)
│   ├── index.html
│   ├── proof_11_26.html
│   └── counterexamples.html
├── .github/workflows/verify.yml
├── CITATION.cff
├── LICENSE
└── README.md
~~~

## 4. Reproduce the verification

Requires Python 3.8+ (standard library only; no third-party packages).

~~~bash
python3 scripts/verify_11_26.py     # det(J+M)=1 and det(xJ+M)=x for p <= 139
python3 scripts/verify_12_20.py     # the infinite family + smallest counterexample
python3 scripts/verify_12_18_19.py  # the three covering-system counterexamples
python3 scripts/verify_12_16.py     # the Mersenne-prime computation, Table 2
~~~

Each script prints its checks and ends with `ALL CHECKS PASSED`.
A GitHub Actions workflow (`.github/workflows/verify.yml`) runs all four on
every push.

## 5. Rebuild the PDFs

~~~bash
cd papers/proof-11.26 && pdflatex proof_11_26.tex && pdflatex proof_11_26.tex
cd ../counterexamples && pdflatex counterexamples.tex && pdflatex counterexamples.tex
~~~

Standard LaTeX (amsart / amsmath / amssymb / amsthm / geometry).
The PDFs in the repository were compiled with Tectonic 0.17.

## 6. Citation

See `CITATION.cff`. If you use this work, please cite:

> Jiaming Song. *Sun's conjectures: a proof and five counterexamples.*
> GitHub repository, 2026.

and the two notes separately:

- J. Song, *A proof of Sun's conjecture on the determinant of
  $x+(\frac{i-j}{p})$* (2026).
- J. Song, *Counterexamples to five conjectures of Sun* (2026).

## 7. License

Text and code: CC BY 4.0 (see `LICENSE`).

---

## 中文摘要

本仓库收录关于孙智伟《数论与组合中的新猜想》(2021) 的三篇短文：

1. **证明猜想 11.26**（p ≡ 3 (mod 4)）：det(xJ + M) = x。证明链：秩一扰动 → Jacobi 互补子式 → 行列式引理 → 经典 Legendre 符号行列式（Carlitz 1959；Chapman 2004）。→ `docs/proof_11_26.html`
2. **否证五条猜想**：12.16（第一式）、12.18(i)、12.18(ii)、12.19、12.20。其中 12.20 对每个素数 q ≡ 5 (mod 6) 有无穷多反例；12.19 的反例是一个 L = 18 的完全覆盖系。→ `docs/counterexamples.html`
3. **证明猜想 11.24**（余切行列式）：对奇数 n > 1 与任一本原 n 次单位根 ζ，
   Σ_{τ∈D(n−1)} sgn(τ) ∏_{j=1}^{n−1} (1+ζ^{j−τ(j)})/(1−ζ^{j−τ(j)}) = (−1)^{(n−1)/2} ((n−2)!!)² / n，
   等价于 det[cot(π(j−k)/n)]_{1≤j,k≤n−1} = ((n−2)!!)²/n（对角 0）。→ `docs/proof_11_24.html`

所有断言均可用 `scripts/` 下的脚本复算：verify_11_26.py、verify_12_20.py、verify_12_18_19.py、verify_12_16.py、verify_11_24.py。
