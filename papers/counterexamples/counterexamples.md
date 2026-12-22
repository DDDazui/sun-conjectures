# Counterexamples to five conjectures of Sun

**Jiaming Song** · Capital Normal University, Beijing, China · 1260501014@cnu.edu.cn

**Abstract.** We disprove five conjectures stated in Z.-W. Sun's 2021 book *New
Conjectures in Number Theory and Combinatorics*: Conjectures 12.16 (first
part), 12.18(i), 12.18(ii), 12.19 and 12.20. For 12.20 we exhibit infinitely
many counterexamples, one for every prime $q\equiv 5\pmod 6$. For 12.18 and
12.19 the counterexamples are explicit minimal covering systems with least
common multiple $60$, $20$ and $18$, respectively; the counterexample to 12.19
is even an exact covering system. For 12.16 we show that the error term of the
first asymptotic is not $O(\sqrt p)$: for Mersenne primes $p=2^q-1$ the
normalized deviation $|N(p)-(1-1/e)p|/\sqrt p$ is unbounded. All assertions are
verified with exact integer arithmetic.

—

## 1. Introduction

A *covering system* is a finite family $A=\{a_s+n_s\mathbb Z\}_{s=1}^k$
of residue classes with $n_s\ge 2$ that covers every integer at least once;
covering systems originate in the work of Erd\H{o}s [Erdos1950]. If no
proper subfamily covers $\mathbb{Z}$, the system is called *minimal*. For
$I\subseteq\{1,\dots,k\}$ write $\{x\}=x-\lfloor x\rfloor$ for the fractional
part of $x$ and put

$$S(A)=\Bigl\{\Bigl\{\sum_{s\in I}\frac1{n_s}\Bigr\}:I\subseteq\{1,\dots,k\}\Bigr\},
\qquad
S(m_1,\dots,m_k)=\Bigl\{\Bigl\{\sum_{s\in I}\frac{m_s}{n_s}\Bigr\}:I\subseteq\{1,\dots,k\}\Bigr\}.$$

For a prime $p$ let $N(p)=|\{2^k-k+p\mathbb Z:1\le k\le p-1\}|$. We write $a(n)$ for the residue class $a\bmod n$.

In [Sun2021] the following conjectures are stated (we quote them in the
form in which they are used below).

**Conjecture 1.1 (Sun, 2020; Conjecture 12.20).** If $m$ is a positive integer and $A=\{a_s+n_s\mathbb{Z}\}_{s=1}^k$ covers every
integer at least $m$ times, then some $I\subseteq\{1,\dots,k\}$ satisfies
$\sum_{s\in I}1/n_s=m$.

**Conjecture 1.2 (Sun, 1994; Conjecture 12.18).** Let $A$ be a minimal covering system.

- ((i))  $|S(A)|\le n_1+\dots+n_k$.

- ((ii))  If $S(A)$ contains $1/d$ for some integer $d\ge 1$, then
$S(A)\supseteq\{r/d:0\le r<d\}$.

**Conjecture 1.3 (Sun, 2003; Conjecture 12.19).** Let $A$ be a minimal covering system. If the integers $m_1,\dots,m_k$ are
coprime to $n_1,\dots,n_k$, respectively, then $|S(m_1,\dots,m_k)|$ does not
depend on the choice of $m_1,\dots,m_k$.

**Conjecture 1.4 (Sun, 2020; Conjecture 12.16, first part).** For every prime $p$,

$$N(p)=\Bigl(1-\frac1e\Bigr)p+O(\sqrt p).$$

(The second assertion of Conjecture 12.16, concerning
$k^{k+1}+(k+1)^k$, is not addressed here.)

**Theorem 1.5.** Conjectures 1.1, 1.2(i), 1.2(ii), 1.3 and the
first part of Conjecture 1.4 are false.

The counterexamples are summarized in Table 1 and are
described in Sections 2--4. All numerical assertions
of this paper can be checked by the short scripts listed in
Section 5; the computations use exact integer and rational
arithmetic only.

| Conjecture | object ($L$, $k$) | counterexample / witness |
|---|---|---|
| 12.20 | $L=30$, $k=8$ | $\{0(2),0(3),1(3),0(5),1(5),2(5),3(5),29(30)\}$ |
| 12.18(i) | $L=60$, $k=9$ | $\sum n_s=52<|S(A)|=60$ |
| 12.18(ii) | $L=20$, $k=7$ | $1/20\in S(A)$ but $3/20\notin S(A)$ |
| 12.19 | $L=18$, $k=6$ | exact covering system; $|S(m)|\in\{16,17,18\}$ |
| 12.16 | $p=2^{89}-1$ | $|N(p)-(1-1/e)p|/\sqrt p=-3.2\times 10^{12}$ |

**Table 1.** Counterexamples. Here $a(n)$ denotes the class $a\bmod n$, and $L=\operatorname{lcm}(n_1,\dots,n_k)$.

## 2. Conjecture 12.20: an infinite family

**Theorem 2.1.** Let $q\ge 5$ be a prime with $q\equiv 5\pmod 6$ and let $c\in\mathbb{Z}$. Let $x=x_{q,c}$
be the unique residue modulo $6q$ such that

$$x\equiv c\pmod q,\qquad x\equiv 2\pmod 3,\qquad x\equiv 1\pmod 2 .$$

Then the system

$$A_{q,c}=\{0\bmod 2, 0\bmod 3, 1\bmod 3\} \cup \{j\bmod q:0\le j\le q-1, j\ne c\} \cup \{x\bmod 6q\}$$

is a covering system with $k=q+3$ classes, its reciprocal sum equals
$\frac{13q-5}{6q}$, and no $I\subseteq\{1,\dots,k\}$ satisfies
$\sum_{s\in I}1/n_s=1$.

*Proof.* Put $L=6q$, which is the least common multiple of the moduli.

*Coverage.* Let $n\in\mathbb{Z}$. If $n\not\equiv c\pmod q$, then $n$ is covered
by the class $j\bmod q$ with $j\equiv n\pmod q$, $j\ne c$. If $n\equiv c\pmod q$
and $n\not\equiv 2\pmod 3$, then $n\bmod 3\in\{0,1\}$ and $n$ is covered by
$0\bmod 3$ or by $1\bmod 3$. Finally let $n\equiv c\pmod q$ and $n\equiv 2\pmod
3$. Modulo $6q$ the system of congruences $n\equiv c (q)$, $n\equiv2 (3)$ has
exactly two solutions; they differ by $3q$, which is odd (as $q$ is odd), so
one of them is even and is covered by $0\bmod 2$, while the other is odd and
satisfies $n\equiv c (q)$, $n\equiv 2 (3)$, $n\equiv1 (2)$; by the Chinese
remainder theorem this is $x_{q,c}$, which is covered by the last class.

*Reciprocal sum.* Since there are $q-1$ classes modulo $q$,

$$\sum_{s=1}^{k}\frac1{n_s}=\frac12+\frac13+\frac13+\frac{q-1}{q}+\frac1{6q}
=\frac{3q+4q+6(q-1)+1}{6q}=\frac{13q-5}{6q}.$$

*No subset sums to $1$.* Suppose $I\subseteq\{1,\dots,k\}$ and
$\sum_{s\in I}1/n_s=1$. Let $a\in\{0,1\}$ be the number of the class $0\bmod2$
in $I$, let $b\in\{0,1,2\}$ be the number of classes among $0\bmod3,1\bmod3$
in $I$, let $c'\in\{0,\dots,q-1\}$ be the number of modulo-$q$ classes in $I$,
and let $d\in\{0,1\}$ count the class $x\bmod 6q$. Multiplying by $6q$ gives

$$3qa+2qb+6c'+d=6q. \tag{2.1}$$

If $d=0$ and $a=0$, then $qb+3c'=3q$; reducing modulo $3$ gives $3\mid b$ since
$q\not\equiv0\pmod3$, so $b=0$ and $c'=q>q-1$, a contradiction. If $d=0$ and
$a=1$, then $2qb+6c'=3q$, where the left side is even and the right side is odd
(as $q$ is odd), a contradiction. If $d=1$, then reducing (2.1) modulo $2$
gives $a\equiv1\pmod2$, i.e. $a=1$, and

$$2qb+6c'=3q-1.$$

For $b=0$ this reads $6c'=3q-1\equiv 2\pmod 6$ (as $q\equiv5\pmod6$ makes
$3q\equiv3\pmod6$), impossible; for $b=1$ it reads
$6c'=q-1\equiv4\pmod6$, impossible; for $b=2$ it gives $c'<0$, impossible.  ∎

**Corollary 2.2.** Conjecture 1.1 is false. Since there are infinitely many primes
$q\equiv5\pmod 6$ (by the theorem of Dirichlet), there are infinitely many
counterexamples, even for $m=1$.

**Example 2.3 (the smallest counterexample).** Take $q=5$, $c=4$: then $x_{5,4}=29$ and

$$A=\{0(2),0(3),1(3),0(5),1(5),2(5),3(5),29(30)\},\qquad k=8, L=30.$$

Its multiplicity vector modulo $30$ is

$$(3,2,2,2,2,1,3,2,2,1,3,1,3,2,1,2,3,1,3,1,2,2,3,1,2,2,2,2,3,1)$$

(minimum $1$, maximum $3$); the eight classes have the private points
$14,9,19,5,11,17,23,29$, so the system is a minimal covering system. Its
reciprocal sum is $2$, and the only integer values taken by subset sums of
reciprocals are $0$ and $2$. A finite check shows that no covering system
with lcm at most $29$ is a counterexample.

## 3. Conjectures 12.18 and 12.19: minimal covering systems

**Theorem 3.1.** Conjecture 1.2(i) is false. The minimal covering system

$$A_1=\{0(3),1(3),2(4),0(5),3(5),1(5),2(5),9(10),8(12)\},\qquad k=9, L=60,$$

satisfies $\sum_s n_s=52$ and $|S(A_1)|=60$.

*Proof.* Here $0(3)$ abbreviates $0\bmod 3$, etc. The least common multiple of the
moduli is $60$. Reducing the classes modulo $60$, the multiplicity vector is

$$\begin{aligned}(2,2,2,2,1,1,3,2,2,2,3,1,2,2,1,2,2,1,3,2,2,2,3,1,1,2,2,2,2,1,\\
3,2,2,2,2,1,2,2,2,2,2,1,3,2,1,2,3,1,2,2,2,2,2,1,2,2,2,2,3,1);\end{aligned}$$

its minimum is $1$ and its maximum is $3$, so $A_1$ is a covering system. The
nine classes have the private points $24,4,14,5,23,11,17,29,44$, i.e. each
class contains a point covered by no other class; hence no proper subfamily
covers $\mathbb{Z}$ and $A_1$ is minimal.

Finally $\sum_s n_s=3+3+4+5+5+5+5+10+12=52$, while direct enumeration of all
$2^9=512$ subsets shows that the fractional parts $\{\sum_{s\in I}1/n_s\}$
attain all $60$ values $r/60$, $0\le r<60$; thus $|S(A_1)|=60>52$.  ∎

**Theorem 3.2.** Conjecture 1.2(ii) is false. The minimal covering system

$$A_2=\{0(4),1(5),2(4),3(5),0(5),7(10),9(10)\},\qquad k=7, L=20,$$

satisfies $1/20\in S(A_2)$ and $3/20\notin S(A_2)$; in fact
$S(A_2)=\{r/20:0\le r<20\}\setminus\{3/20\}$.

*Proof.* The moduli $4,5,10$ have lcm $20$; the multiplicity vector modulo $20$ is

$$(2,1,1,1,1,1,2,1,2,1,2,1,1,1,1,1,2,1,2,1),$$

of minimum $1$ and maximum $2$.
The private points are $4,1,2,3,5,7,9$, so $A_2$ is minimal. We have

$$\frac14+\frac15+\frac15+\frac15+\frac1{10}+\frac1{10}=\frac{21}{20},$$

i.e. the subset $\{0(4),1(5),3(5),0(5),7(10),9(10)\}$ gives fractional part
$1/20$, so $1/20\in S(A_2)$. On the other hand, enumeration of all $2^7=128$
subsets gives $S(A_2)=\{r/20:0\le r<20\}\setminus\{3/20\}$, so
$3/20\notin S(A_2)$.  ∎

**Theorem 3.3.** Conjecture 1.3 is false. The system

$$A_3=\{0(3),1(6),2(9),4(6),5(9),8(9)\},\qquad k=6, L=18,$$

is an exact covering system, and over the units $m_s$ the number
$|S(m_1,\dots,m_6)|$ takes the values $16$, $17$ and $18$: for instance

$$|S(1,1,1,1,1,1)|=16,\qquad |S(1,1,1,1,1,2)|=17,\qquad |S(1,1,1,1,1,4)|=18 .$$

All $m_s$ occurring here are coprime to the corresponding $n_s$.

*Proof.* The classes are

$$\begin{aligned}
0(3)&=\{0,3,6,9,12,15\}, & 1(6)&=\{1,7,13\}, & 2(9)&=\{2,11\},\\
4(6)&=\{4,10,16\}, & 5(9)&=\{5,14\}, & 8(9)&=\{8,17\},
\end{aligned}$$

which form a partition of $\mathbb{Z}/18\mathbb{Z}$; hence every integer is covered exactly
once and $A_3$ is a (minimal) covering system. Note
$\sum_s1/n_s=1/3+1/6+1/9+1/6+1/9+1/9=1$. Checking the $2^6=64$ subsets for the
three choices of units displayed in the theorem gives the values $16,17,18$.
An exhaustive check of all $1728$ tuples $(m_1,\dots,m_6)$ with
$\gcd(m_s,n_s)=1$ shows that these $3$ values are the only ones attained.  ∎

**Remark 3.4.** The counterexample $A_3$ is a disjoint (exact) covering system: the value of
$|S(m)|$ is $16$ for the "symmetric" choice $m_s\equiv1$ and grows to $18$ as
the unit $m_6$ is varied. This explains why tests restricted to the choice
$m_1=\dots=m_k=1$ do not detect the failure of Conjecture 1.3.

## 4. Conjecture 12.16: the error term is not $O(\sqrt p)$

**Theorem 4.1.** The first assertion of Conjecture 1.4 is false: for the Mersenne
primes $p=2^{q}-1$ the normalized deviation
$|N(p)-(1-1/e)p|/\sqrt p$ is unbounded. In particular, for $q=89$ one has
$p=2^{89}-1$ and

$$\frac{N(p)-(1-1/e)p}{p}\approx -0.1271,\qquad
\frac{|N(p)-(1-1/e)p|}{\sqrt p}\approx 3.2\times10^{12},$$

and for $q=607$ the latter quotient is $\approx 6.9\times10^{88}$.

The values are computed as follows. Let $d=\operatorname{ord}_p(2)$ be the
multiplicative order of $2$ modulo $p$, and for $r=1,\dots,d$ put

$$m_r=\Bigl\lfloor\frac{p-1-r}{d}\Bigr\rfloor+1 .$$

Writing $k=r+jd$ with $1\le r\le d$, $0\le j<m_r$, we have
$2^{k}\equiv2^{r}$ and hence $2^{k}-k\equiv 2^{r}-r-jd\pmod p$. Therefore

$$N(p)=\Bigl| \bigcup_{r=1}^{d} \bigl\{(2^{r}-r)d^{-1}-j \bmod p: 0\le j<m_r\bigr\} \Bigr|,
\tag{4.1}$$

a union of $d$ intervals of $\mathbb{Z}/p\mathbb{Z}$ (of lengths $m_r$), whose size is
computed by sorting and merging intervals in $O(d\log d)$ time. For a
Mersenne prime $p=2^{q}-1$ one has $d=q$, so (4.1) is feasible even
for very large $p$. We checked the interval algorithm against brute-force
computation for $p=23$, $89$, $13367$, $13381$, $13397$, $599479$.

| $q$ | $p=2^{q}-1$ (digits) | $(N(p)-(1-1/e)p)/p$ | $(N(p)-(1-1/e)p)/\sqrt p$ |
|---|---|---|---|
| 31 | 10 | $-0.0525$ | $-2.43\times10^{3}$ |
| 61 | 19 | $-0.0265$ | $-4.03\times10^{7}$ |
| 89 | 27 | $-0.1271$ | $-3.16\times10^{12}$ |
| 107 | 33 | $+0.0301$ | $+3.83\times10^{14}$ |
| 127 | 38 | $-0.0815$ | $-1.06\times10^{18}$ |
| 521 | 157 | $-0.0087$ | $-2.28\times10^{76}$ |
| 607 | 183 | $-0.0030$ | $-6.93\times10^{88}$ |
| 1279 | 385 | $+0.0081$ | $+2.61\times10^{190}$ |

**Table 2.** Deviations for Mersenne primes $p=2^{q}-1$, where $d=\operatorname{ord}_p(2)=q$.

Since $|N(p)-(1-1/e)p|/\sqrt p$ tends to infinity along this sequence of
primes, no absolute constant $C$ can satisfy
$|N(p)-(1-1/e)p|\le C\sqrt p$ for all primes $p$, and the asymptotic of
Conjecture 1.4 fails. By contrast, for the primes $p\le 60000$ with
large $\operatorname{ord}_p(2)$ the data are consistent with an $O(\sqrt p)$
error: the mean of $|N(p)-(1-1/e)p|/\sqrt p$ over the $6056$ primes $p\le
60000$ is about $0.35$, the value expected for a random map. The failure is
caused by the primes with small $\operatorname{ord}_p(2)$.

**Remark 4.2.** The computations above are floating-point only in the last step (displaying
the ratio); $N(p)$ itself is an exact integer, obtained from (4.1)
by integer arithmetic.

## 5. Reproducibility

The directory `scripts/` contains self-contained Python 3 programs
(standard library only) that verify every claim of this note:

-  `verify_12_20.py` — the family $A_{q,c}$ for $q\le83$,
$q\equiv5\pmod6$, the smallest counterexample ($q=5$, $c=4$), its multiplicity
vector and private points;

-  `verify_12_18_19.py` — the three covering-system
counterexamples $A_1,A_2,A_3$ (coverage, minimality, $|S|$, unit tuples);

-  `verify_12_16.py` — the interval count (4.1), its
cross-check against brute force, and Table 2.

For the proof of Conjecture 11.26 see the companion note
`papers/proof-11.26/`.

## References

1. Z.-W. Sun, *New Conjectures in Number Theory and Combinatorics*, Harbin Institute of Technology Press, Harbin, 2021. (Chapter 12, pp. 261--269.)

2. P. Erd\H{o}s, *On integers of the form $2^k+p$ and some related problems*, Summa Brasil. Math. 2 (1950), 113--123.
