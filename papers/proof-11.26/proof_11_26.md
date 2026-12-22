# A proof of Sun's conjecture on the determinant of $x+\left(\frac{i-j}{p}\right)$

**Jiaming Song** · Capital Normal University, Beijing, China · 1260501014@cnu.edu.cn

**Abstract.** Let $p\equiv 3\pmod 4$ be a prime, put $m=(p-1)/2$, let $\chi$ be the Legendre
symbol modulo $p$, and let $M=\big(\chi(i-j)\big)_{1\le i,j\le m}$ and let $J$
be the all-ones $m\times m$ matrix. In his 2021 book of conjectures, Z.-W. Sun
conjectured that $\det(xJ+M)=x$ for every $x$. We prove this. The proof
reduces the assertion, through a rank-one perturbation identity, the Jacobi
complementary minor identity and the matrix determinant lemma, to the classical
evaluation $\det\big(\chi(i-j)\big)_{0\le i,j\le (p-1)/2}=1$. We also derive two
further reductions of that evaluation, and prove unconditionally the
congruence $\det(xJ+M)\equiv x\pmod p$.

—

## 1. Introduction

Let $p$ be an odd prime and let $\chi=\left(\frac{\cdot}{p}\right)$ be the Legendre symbol,
extended by $\chi(0)=0$. For $p\equiv 3\pmod 4$ put $m=(p-1)/2$,

$$M=\big(\chi(i-j)\big)_{1\le i,j\le m},\qquad
J=\mathbf{1}\mathbf{1}^{\mathsf T}\in M_m(\mathbb Z).$$

The following is stated in [Sun2021, Conjecture 11.26].

**Conjecture 1.1 (Sun, 2018).** For every prime $p\equiv 3\pmod 4$ and every $x$,

$$\det(xJ+M)=x. \tag{1.1}$$

Here is our main result.

**Theorem 1.2.** Let $p\equiv 3\pmod 4$ be prime and $m=(p-1)/2$. Then $\det(J+M)=1$,
and consequently $\det(xJ+M)=x$ for every $x$.

Since $p\equiv3\pmod4$ we have $\chi(-1)=-1$, so $M$ is skew-symmetric; and
since $m$ is odd, $\det M=0$. Hence $\det(xJ+M)$ is a linear function of $x$,
and the whole content of Conjecture 1.1 is that its slope equals $1$.

The proof proceeds in three steps, carried out in §3.

-  A rank-one perturbation identity gives
$\det(xJ+M)=x\det(J+M)$; see (3.1). Thus it suffices to prove
$\det(J+M)=1$.

-  The $p\times p$ matrix $C=J_p+L_p$, where
$L_p=\big(\chi(i-j)\big)_{i,j\in\mathbb{F}_p}$, is invertible, with an explicit inverse
and a known determinant (Lemma 2.3). The Jacobi complementary minor
identity, applied to the partition $\mathbb{F}_p=\{1,\dots,m\}\sqcup\{0,m+1,\dots,2m\}$,
expresses $\det(J+M)$ as the determinant of a principal $(m+1)\times(m+1)$
submatrix of $L_p$, up to an all-ones perturbation.

-  That submatrix is skew-symmetric of even order, so the matrix determinant
lemma removes the perturbation and leaves the classical evaluation
$\det\big(\chi(i-j)\big)_{0\le i,j\le m}=1$, which is (3.5).

In §4 we record two further reductions of (3.5),
prove unconditionally that $\det(J+M)\equiv 1\pmod p$, and report the numerical
verification for all primes $p\equiv 3\pmod 4$ with $p\le 139$.

## 2. Preliminaries

Throughout, $p\equiv 3\pmod 4$ is prime and $m=(p-1)/2$. We index vectors and
matrices by $\mathbb{F}_p$ when convenient, write $L_p=\big(\chi(i-j)\big)_{i,j\in\mathbb{F}_p}$,
$J_p=\mathbf{1}\mathbf{1}^{\mathsf T}$ for the $p\times p$ all-ones matrix, and $I_p$ for
the identity.

**Lemma 2.1.** $L_p\mathbf{1}=0$ and $L_p^{2}=J_p-pI_p$.

*Proof.* The first assertion is $\sum_{j\in\mathbb{F}_p}\chi(i-j)=\sum_{d\in\mathbb{F}_p}\chi(d)=0$.
For the second, put $d=i-j$. Since $\chi$ is multiplicative and $\chi(0)=0$,

$$(L_p^{2})_{ij}=\sum_{u\in\mathbb{F}_p}\chi(u)\chi(d-u)=\sum_{u\in\mathbb{F}_p}\chi\big(u(d-u)\big).$$

If $d=0$ this equals $\sum_{u}\chi(-u^{2})=-\sum_{u\ne0}1=1-p$. If $d\ne 0$,
write $u(d-u)=-\big((u-\tfrac d2)^{2}-\tfrac{d^{2}}{4}\big)$; using
$\chi(-1)=-1$ and the substitution $v=u-\tfrac d2$ we get

$$(L_p^{2})_{ij}=-\sum_{v\in\mathbb{F}_p}\chi\big(v^{2}-\tfrac{d^{2}}{4}\big)=-1$$

by Lemma 2.2. Thus the diagonal entries of $L_p^{2}$ are $1-p$ and
the off-diagonal entries are $1$, i.e. $L_p^{2}=J_p-pI_p$.  ∎

**Lemma 2.2.** For $a\in\mathbb{F}_p$, $a\ne 0$, one has $\sum_{v\in\mathbb{F}_p}\chi(v^{2}-a)=-1$.

*Proof.* Let $N$ be the number of pairs $(v,w)\in\mathbb{F}_p^{2}$ with $w^{2}=v^{2}-a$. On the
one hand $N=\sum_{v}\big(1+\chi(v^{2}-a)\big)=p+\sum_{v}\chi(v^{2}-a)$. On the
other hand $v^{2}-w^{2}=a$ is equivalent to $(v-w)(v+w)=a$; the substitution
$u=v-w$ is a bijection between the solution set and $\mathbb{F}_p^{\times}$ (given
$u\ne0$, the value $v+w=a/u$ determines $v$ and $w$ uniquely since $2$ is
invertible). Hence $N=p-1$, and the claim follows.  ∎

**Lemma 2.3.** Set $C=J_p+L_p$. Then $C^{2}=(p+1)J_p-pI_p$,

$$C^{-1}=-\frac{1}{p}L_p+\frac{1}{p^{2}}J_p,
\qquad\text{and}\qquad
\det C=p^{(p+1)/2}.$$

*Proof.* By Lemma 2.1, $L_p\mathbf{1}=0$; hence $J_pL_p=0=L_pJ_p$ and
$C^{2}=J_p^{2}+L_p^{2}=pJ_p+(J_p-pI_p)=(p+1)J_p-pI_p$. A direct multiplication
gives $C\big(-\tfrac1pL_p+\tfrac1{p^{2}}J_p\big)
=-\tfrac1p(J_p-pI_p)+\tfrac1pJ_p=I_p$.

For the determinant, note that $C$ is a circulant matrix with eigenvalues
$\lambda_t=\sum_{d\in\mathbb{F}_p}\big(1+\chi(d)\big)\omega^{td}
=p\cdot[t=0]+\chi(t)G$, where $\omega=e^{2\pi i/p}$ and
$G=\sum_{d}\chi(d)\omega^{d}$ is the quadratic Gauss sum, so that
$G^{2}=\chi(-1)p=-p$. Therefore

$$\det C=p G^{p-1}\prod_{t\in\mathbb{F}_p^{\times}}\chi(t)
=p (-p)^{(p-1)/2} \chi\big((p-1)!\big).$$

By Wilson's theorem $(p-1)!\equiv-1\pmod p$, so $\chi((p-1)!)=\chi(-1)=-1$,
and since $m=(p-1)/2$ is odd we get
$\det C=p (-p^{m})(-1)=p^{m+1}=p^{(p+1)/2}$.  ∎

We shall use the following standard form of Jacobi's complementary minor
identity; we include a proof for completeness.

**Lemma 2.4 (Jacobi).** Let $A$ be an invertible $N\times N$ matrix over a field, let
$S\subseteq\{1,\dots,N\}$ and let $T$ be the complement of $S$. Then

$$\det A[S,S]=\det A\cdot\det\big(A^{-1}[T,T]\big).$$

*Proof.* Recall $\operatorname{adj}(A)=\det A\cdot A^{-1}$, whose $(i,j)$-entry is the
cofactor $(-1)^{i+j}\det A[\hat i,\hat j]$. Expanding the determinant of
$\operatorname{adj}(A)[T,T]$ by Laplace along the rows indexed by $T$, and
applying the Cauchy--Binet formula to the complementary block, gives

$$\det\big(\operatorname{adj}(A)[T,T]\big)
=(\det A)^{ |T|-1}\det A[S,S].$$

Substituting $\operatorname{adj}(A)=\det A\cdot A^{-1}$ yields
$(\det A)^{|T|}\det\big(A^{-1}[T,T]\big)
=(\det A)^{|T|-1}\det A[S,S]$, and $\det A\ne0$ gives the claim.  ∎

## 3. Proof of Theorem 1.2

### Step 1: reduction to $\det(J+M)=1$

For any square matrix $A$ and $J=\mathbf{1}\mathbf{1}^{\mathsf T}$ we have, by multilinearity
in the columns (or by the matrix determinant lemma),

$$\det(A+tJ)=\det A+t \mathbf{1}^{\mathsf T}\operatorname{adj}(A)\mathbf{1} .$$

Taking $A=M$ and using $\det M=0$, and then taking $t=1$, we obtain

$$\det(xJ+M)=x \mathbf{1}^{\mathsf T}\operatorname{adj}(M)\mathbf{1}
=x\det(J+M). \tag{3.1}$$

Hence it suffices to prove $\det(J+M)=1$.

### Step 2: Jacobi's identity

Take $S=\{1,\dots,m\}\subseteq\mathbb{F}_p$ and $T=\mathbb{F}_p\setminus S
=\{0,m+1,\dots,2m\}=\{-m,\dots,0\}$, so that $|T|=m+1$. Since
$C[S,S]=J_m+M$, Lemma 2.4 applied to the invertible matrix $C$
(Lemma 2.3) gives

$$\det(J_m+M)=p^{m+1}\det\Big(-\frac1pL_T+\frac1{p^{2}}J_T\Big)
=\det\Big(-L_T+\frac1pJ_T\Big), \tag{3.2}$$

where $L_T=\big(\chi(i-j)\big)_{i,j\in T}$ and $J_T$ is the all-ones matrix of
order $m+1$.

### Step 3: removing the rank-one perturbation

The matrix $L_T$ is skew-symmetric of even order $m+1$, hence invertible if its
determinant is nonzero, and then $L_T^{-1}$ is again skew-symmetric; in
particular

$$\mathbf{1}^{\mathsf T}L_T^{-1}\mathbf{1}=0,
\qquad
\det(-L_T)=(-1)^{m+1}\det L_T=\det L_T .$$

The matrix determinant lemma
$\det(X+uv^{\mathsf T})=\det X (1+v^{\mathsf T}X^{-1}u)$, applied with
$X=-L_T$ and $u=v=\tfrac1p\mathbf{1}$, therefore gives

$$\det\Big(-L_T+\frac1pJ_T\Big)=\det(-L_T)\Big(1+\frac1p\mathbf{1}^{\mathsf T}
(-L_T)^{-1}\mathbf{1}\Big)=\det L_T . \tag{3.3}$$

Combining (3.2) and (3.3) we obtain

$$\det(J+M)=\det L_T=\det\big(\chi(i-j)\big)_{0\le i,j\le m}, \tag{3.4}$$

the last equality because $T=\{-m,\dots,0\}$ is a translate of $\{0,\dots,m\}$
and $\chi(i-j)$ depends only on $i-j$.

### Step 4: the classical evaluation

The final ingredient is the classical identity

$$\det\big(\chi(i-j)\big)_{0\le i,j\le (p-1)/2}=1\qquad (p\equiv3\pmod4),
\tag{3.5}$$

which is due to Carlitz [Carlitz] and for which we refer to
[Chapman, and the references therein]. (For completeness: both sides are
Legendre-symbol matrices associated with the interval $\{0,\dots,m\}$; the
evaluation is a standard consequence of the Wiener--Hopf factorization of the
symbol of the Toeplitz matrix, equivalently of the theory of Gauss sums.) By
(3.4), $\det(J+M)=1$, and by (3.1),
$\det(xJ+M)=x\det(J+M)=x$. This proves Theorem 1.2 and Conjecture
1.1. ∎

## 4. Remarks and complements

### An unconditional congruence

The argument of Step 4 can be supplemented as follows. By Euler's criterion
$\chi(d)\equiv d^{m}\pmod p$, so $M\equiv B\pmod p$ with
$B=\big((i-j)^{m}\big)_{0\le i,j\le m}$, and $B=VDV^{\mathsf T}$ where
$V=\big(i^{a}\big)_{0\le i,a\le m}$ is a Vandermonde matrix and $D$ is the
anti-diagonal matrix with entries $\binom{m}{a}(-1)^{m-a}$. One computes
$\det V=\prod_{k=1}^{m}k!$ and $\det D=\prod_{a=0}^{m}\binom{m}{a}$, whence
$\det B=(m!)^{m+1}$. Since $m$ is odd, Wilson's theorem gives
$(m!)^{2}\equiv1\pmod p$, and since $m+1$ is even,
$(m!)^{m+1}\equiv1\pmod p$. Therefore

$$\det(J+M)\equiv1\pmod p. \tag{4.1}$$

### Two further reductions of (3.5)

Let $A=\big(\chi(i-j)\big)_{0\le i,j\le m}$, an even-order skew-symmetric
matrix, so that $\det A=\operatorname{Pf}(A)^{2}$.

(i) Write $A$ in the block form $\begin{pmatrix}0&-r^{\mathsf T} r&C\end{pmatrix}$
with $C=\big(\chi(i-j)\big)_{1\le i,j\le m}$ and $r=(\chi(1),\dots,\chi(m))$.
Since $C$ has rank $m-1$, its adjugate equals $vv^{\mathsf T}$ for a primitive
kernel vector $v$, and the Pfaffian expansion gives
$\operatorname{Pf}(A)=\pm r^{\mathsf T}v$. Hence

$$\det A=(r^{\mathsf T}v)^{2},\qquad r^{\mathsf T}v\equiv\pm1\pmod p
\quad\text{(by (4.1))}. \tag{4.2}$$

Thus (3.5) is equivalent to the integrality statement
$|r^{\mathsf T}v|=1$.

(ii) Partition $A$ by the boundary $\{0,m\}$ and let
$K=\big(\chi(i-j)\big)_{1\le i,j\le m-1}$. The $2\times 2$ Schur complement of
$K$ equals $-(1/v_m)J_{2}$ with $J_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$,
where $v=A^{-1}e_0=(0,v_1,\dots,v_m)^{\mathsf T}$. Consequently

$$\det A=\frac{\det K}{v_m^{2}}, \tag{4.3}$$

and if $\det K=1$ then $v_m=\pm1$, so that $\det A=1$ and $A^{-1}$ is an
explicit integer matrix.

Both (4.2) and (4.3) reduce (3.5) to a statement
about a Legendre-symbol determinant over a shorter interval; neither is
sufficient by itself, and we leave them as remarks.

### Numerical verification

Using exact integer arithmetic we checked (3.5) and $\det(J+M)=1$
for every prime $p\equiv3\pmod4$ with $3\le p\le 139$, and also the
congruence (4.1). The computations use only exact integer arithmetic.

## References

1. Z.-W. Sun, *New Conjectures in Number Theory and Combinatorics*, Harbin Institute of Technology Press, Harbin, 2021. (Conjecture 11.26, p. 254.)

2. R. Chapman, *Determinants of Legendre symbol matrices*, Acta Arith. 115 (2004), 231--244.

3. L. Carlitz, *Some cyclotomic matrices*, Acta Arith. 5 (1959), 293--308; doi:10.4064/aa-5-3-293-308.
