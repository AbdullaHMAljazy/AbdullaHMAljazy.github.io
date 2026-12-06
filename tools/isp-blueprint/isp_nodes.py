"""Blueprint nodes for: A counterexample to the invariant subspace problem on ℓ² (Claude, Anthropic, 2 Dec 2026).
Text is an independent restatement of the paper, cut into blueprint nodes. $...$ is rendered with KaTeX."""

REPO = "https://github.com/anthropics/formal-math/blob/HEAD/isp-hilbert-spaces/"

CHAPTERS = [
    ("1-introduction", "1", "The problem and the result"),
    ("2-blocks", "2", "Blocks and slots"),
    ("3-step", "3", "The inductive step"),
    ("4-construction", "4", "The construction of T"),
    ("5-proof", "5", "Proof of the theorem"),
    ("6-lean", "6", "The Lean formalization"),
]

# each node: id, chapter, kind, title, paper ref, statement, proof, uses_stmt, uses_proof, lean decls, lean file, note
NODES = [
# ------------------------------------------------------------------ chapter 1
dict(id="def:isp", ch="1-introduction", kind="Definition", title="The invariant subspace problem", paper="§1",
 stmt=r"""<p>Let $H$ be a separable, infinite-dimensional complex Hilbert space and $T\in B(H)$ a bounded operator. A closed subspace $M\subseteq H$ is <em>invariant</em> under $T$ if $TM\subseteq M$, and <em>non-trivial</em> if $M\neq\{0\}$ and $M\neq H$. The <strong>invariant subspace problem</strong> asks: does every $T\in B(H)$ have a non-trivial closed invariant subspace?</p>""",
 proof="", us=[], up=[], lean=["Statement.ISP"], file="Statement.lean",
 note=r"""The two excluded cases are easy: in finite dimension $\geq 2$ an eigenvector spans an invariant line, and in a non-separable space the closed span of an orbit $\{T^nx\}$ is a non-trivial invariant subspace."""),

# ------------------------------------------------------------------ chapter 2
dict(id="def:block", ch="2-blocks", kind="Definition", title="Block", paper="§2",
 stmt=r"""<p>A <em>block</em> $(K,t)$ is a complex Hilbert space $K$ of finite dimension $d\geq1$ together with $t\in B(K)$ such that $t^d=0$ and $t$ has a <em>cyclic vector</em> $e$: the vectors $e,te,\dots,t^{d-1}e$ form a basis of $K$ (not necessarily orthogonal).</p>""",
 proof="", us=[], up=[], lean=["IsBlock"], file="Minimal/Blocks.lean",
 note=r"""In Lean a block is phrased as “$t$ has a cyclic vector whose annihilator is $(z^d)$”; $\dim K=d$ and $t^d=0$ are then theorems."""),

dict(id="lem:ranges", ch="2-blocks", kind="Lemma", title="Ranges in a block, fact (B)", paper="§2, (B)",
 stmt=r"""<p>Let $(K,t)$ be a block of dimension $d$ with cyclic vector $e$. For $0\le k\le d$,
$$\operatorname{ran}t^k=\operatorname{span}\{t^je: j\geq k\}=\ker t^{d-k},$$
of dimension $d-k$. Every $v\neq0$ can be written $v=t^kp(t)e$ with $p(0)\neq0$, where $k$ is the index of its first non-zero coordinate; then $v\in\operatorname{ran}t^m$ if and only if $m\le k$, and $\mathbb C[t]\,v=\operatorname{ran}t^k$.</p>""",
 proof=r"""<p>$\operatorname{ran}t^k$ is spanned by the $t^je$ with $j\geq k$ and lies in $\ker t^{d-k}$; both have dimension $d-k$. Write $p(t)=p(0)(1-Y)$ with $Y\in t\,\mathbb C[t]$ nilpotent; then $p(t)$ is invertible in $\mathbb C[t]$, with inverse $p(0)^{-1}\sum_jY^j$. Hence $\mathbb C[t]v=\mathbb C[t]\,t^ke=\operatorname{ran}t^k$.</p>""",
 us=["def:block"], up=[], lean=["IsBlock.reach", "IsBlock.finrank_eq"], file="Minimal/Blocks.lean",
 note=r"""Lean states only the form the proof consumes: if $\xi\notin\operatorname{ran}t^k$, $t^kv=0$ and $2k+1\le\dim K$, then some $A\in t^2\mathbb C[t]$ has $A\xi=v$."""),

dict(id="def:I1", ch="2-blocks", kind="Definition", title="The ideal I(t) and its unit ball", paper="§2",
 stmt=r"""<p>For a block $(K,t)$ of dimension $d$ let $I(t)=t^2\,\mathbb C[t]$ and $I_1(t)=\{A\in I(t):\|A\|\le1\}$. Since $t^2,\dots,t^{d-1}$ are linearly independent, each $A\in I(t)$ is uniquely $A=p_A(t)\,t^2$ with $p_A=\sum_{i<d-2}c_iz^i$.</p>""",
 proof="", us=["def:block"], up=[], lean=["Alg2", "I1"], file="Minimal/Blocks.lean", note=""),

dict(id="def:L", ch="2-blocks", kind="Definition", title="The constant L(t)", paper="§2",
 stmt=r"""<p>On the finite-dimensional space $I(t)$, $A\mapsto\sum_i(i+1)|c_i|$ is a norm. Let $L(t)$ be the larger of $1$ and its maximum on the compact set $I_1(t)$.</p>""",
 proof="", us=["def:I1"], up=[], lean=["CoeffBound", "Lconst"], file="Minimal/Blocks.lean",
 note=r"""In Lean, <code>Lconst t</code> is some bound $\geq1$ (in fact $\geq$ the paper's $L(t)$), obtained from coordinates on a basis rather than by compactness."""),

dict(id="lem:est", ch="2-blocks", kind="Lemma", title="Polynomial estimates (1)", paper="§2, (1)",
 stmt=r"""<p>Let $A\in I_1(t)$, $L=L(t)$, and let $X,Y$ be contractions on the same space. Then
$$\|p_A(X)\|\le L,\qquad \|p_A(X)-p_A(Y)\|\le L\|X-Y\|,\qquad \|p_A(X)X^2-p_A(Y)Y^2\|\le 2L\|X-Y\|.$$</p>""",
 proof=r"""<p>From $X^k-Y^k=\sum_{i<k}X^i(X-Y)Y^{k-1-i}$ we get $\|X^k-Y^k\|\le k\|X-Y\|$. Summing over the terms of $p_A$ (and of $p_A(z)z^2$, using $i+2\le2(i+1)$) gives the three bounds.</p>""",
 us=["def:L"], up=[], lean=["norm_aeval_le_of_coeff", "norm_aeval_sub_le_of_coeff", "norm_aeval_X2_sub_le_of_coeff"], file="Minimal/Blocks.lean", note=""),

dict(id="def:slots", ch="2-blocks", kind="Definition", title="Slots", paper="§2",
 stmt=r"""<p>For $D\geq3$ let $K^D$ be the orthogonal sum of $D$ copies of $K$, with vectors $v=(v_0,\dots,v_{D-1})$. Write $[b]_j$ for $b$ placed in slot $j$; $A\otimes1$ for $A$ acting in every slot; $V^-v=\sqrt2\,v_0$ and $V^+v=\sqrt2\,v_{D-1}$; $E_-$, $E_+$ for the projections onto slot $0$ and slot $D-1$; and
$$A_-\oplus0\oplus\cdots\oplus0\oplus A_+:\ v\mapsto[A_-v_0]_0+[A_+v_{D-1}]_{D-1},$$
whose norm is $\max\|A_\pm\|$.</p>""",
 proof="", us=[], up=[], lean=["Pw", "sing", "lift", "Vminus", "Vplus", "Eminus", "Eplus", "sepOp"], file="Minimal/Slots.lean", note=""),

# ------------------------------------------------------------------ chapter 3
dict(id="lem:mult", ch="3-step", kind="Lemma", title="Multipliers", paper="Lemma 3.1",
 stmt=r"""<p>For $d\geq1$ and $\tau\in(0,1]$ there are $D\geq2d+1$ and complex numbers $u_0=-1$, $u_{D-1}=1$, $|u_j|\le\tau$ for $0<j<D-1$, such that
$$\prod_{j}(1-u_jz)\equiv1\pmod{z^d}.$$</p>""",
 proof=r"""<p>Fix an integer $\nu\geq d\tau^{-d}$. The binomial series $(1-w)^{-1/\nu}=\sum_kh_kw^k$ satisfies $(1-w)\big(\sum_kh_kw^k\big)^\nu=1$, with $h_0=1$ and $0<h_k\le1/\nu$ for $k\geq1$. Let $g=\sum_{m<d}c_mz^m$ be the truncation of $\sum_kh_kz^{2k}$: then $c_0=1$, $|c_m|\le1/\nu$, and $(1-z^2)g^\nu\equiv1\pmod{z^d}$.</p>
<p>Factor $g=\prod_{i=1}^{d-1}(1-\lambda_iz)$. If $|\lambda_i|&gt;\tau$, then $g(1/\lambda_i)=0$ gives $1\le\sum_{1\le m&lt;d}|c_m||\lambda_i|^{-m}&lt;d\tau^{-d}/\nu\le1$, a contradiction; so all $|\lambda_i|\le\tau$. Take $u_0=-1$, then $\nu$ copies of each $\lambda_i$, then $2d-1$ zeros, then $u_{D-1}=1$: the product is $(1+z)(1-z)g^\nu=(1-z^2)g^\nu$.</p>""",
 us=[], up=[], lean=["exists_multipliers"], file="Minimal/Lemma1.lean",
 note=r"""Lean follows this route with a slightly different threshold for $\nu$ (using only the even powers in $g$); the resulting $D$ differs from the paper's, which does not affect the statement."""),

dict(id="lem:setup", ch="3-step", kind="Lemma", title="The commuting pair x, y", paper="Proof of Lemma 3.2",
 stmt=r"""<p>Let $(K,t)$ be a block of dimension $d$, $\tau&gt;0$, $\|t\|+\tau\le1$, and take $D$, $u_j$ from Lemma 3.1. On $K^D$ put $x=t\otimes1$ and
$$(yv)_j=u_j\,t\,v_j+\tau\,v_{j-1}\qquad(v_{-1}=0).$$
Then $xy=yx$, $x^d=0$, $\|x\|\le1$, $\|y\|\le2$ and $y^D=0$.</p>""",
 proof=r"""<p>Both $xy$ and $yx$ send $v$ to $(u_jt^2v_j+\tau tv_{j-1})_j$. Slot $j$ of $(y-u_ix)v$ is $(u_j-u_i)tv_j+\tau v_{j-1}$, so $y-u_ix$ maps $F_i=\{v:v_j=0\text{ for }j&lt;i\}$ into $F_{i+1}$; the factors commute, hence $\prod_i(y-u_ix)=0$. Expanding, this product is $\sum_kf_kx^ky^{D-k}$ with $\sum_kf_kz^k=\prod_j(1-u_jz)\equiv1\pmod{z^d}$; since $x^d=0$ it equals $y^D$.</p>""",
 us=["def:slots", "def:block"], up=["lem:mult"], lean=["yOp", "yOp_commute", "homogenise", "yOp_pow_eq_zero"], file="Minimal/Lemma2Setup.lean", note=""),

dict(id="lem:S", ch="3-step", kind="Lemma", title="The operator S", paper="Proof of Lemma 3.2",
 stmt=r"""<p>The $Q=dD$ vectors $g_{ij}=x^iy^j[e]_0$ ($0\le i&lt;d$, $0\le j&lt;D$) form a basis of $K^D$. Define $R$ by $Rg_{d-1,j}=g_{0,j+1}$ (with $g_{0,D}=0$) and $Rg_{ij}=0$ for $i&lt;d-1$; choose $\varepsilon&gt;0$ with $\varepsilon\|R\|\le\tau$ and put $S=x+\varepsilon R$. Then $(K^D,S)$ is a block of dimension $Q$ with cyclic vector $[e]_0$, and $S^d=\varepsilon y$.</p>""",
 proof=r"""<p>The span of the $g_{ij}$ is invariant under $x$ and $y$, contains slot $0$ (the $[t^ie]_0$), and, with slot $j&lt;D-1$, contains $(y-u_jx)[b]_j=\tau[b]_{j+1}$; so it is all of $K^D$, and the $Q$ vectors are a basis. Now $Sg_{ij}=g_{i+1,j}$ for $i&lt;d-1$ and $Sg_{d-1,j}=\varepsilon g_{0,j+1}$, so by induction $S^{i+dj}[e]_0=\varepsilon^jg_{ij}$. Hence $S^Q=0$ and $[e]_0$ is cyclic; and $S^dg_{ij}=\varepsilon g_{i,j+1}=\varepsilon yg_{ij}$.</p>""",
 us=["def:block"], up=["lem:setup"], lean=["span_lift_yOp", "exists_chain", "exists_S"], file="Minimal/Lemma2Setup.lean", note=""),

dict(id="lem:a", ch="3-step", kind="Lemma", title="Closeness, part (a)", paper="Lemma 3.2(a)",
 stmt=r"""<p>$\|S-t\otimes1\|\le\tau$, hence $\|S\|\le1$.</p>""",
 proof=r"""<p>$\|S-x\|=\varepsilon\|R\|\le\tau$ and $\|S\|\le\|t\|+\tau\le1$.</p>""",
 us=["lem:S"], up=["lem:S"], lean=["lemma2"], file="Minimal/Lemma2.lean", note=""),

dict(id="lem:reach", ch="3-step", kind="Lemma", title="Reach, part (b)", paper="Lemma 3.2(b)",
 stmt=r"""<p>There is $\mu&gt;0$ such that: if $\|v\|,\|w\|\le2$ and $\|V^-v\|,\|V^+w\|\geq\tfrac12$, then some $A\in I_1(S)$ has $\operatorname{Re}\langle Av,w\rangle\geq\mu$.</p>""",
 proof=r"""<p>$S^{d^2}=\varepsilon^dy^d$. As $(y\eta)_0=-t\eta_0$ and $t^d=0$, vectors in $\operatorname{ran}S^{d^2}$ vanish in slot $0$; as $y[b]_{D-1}=[tb]_{D-1}$, slot $D-1$ lies in $\ker S^{d^2}=\operatorname{ran}S^{Q-d^2}$. For $v,w$ as in the statement, $v_0\neq0$ and $w_{D-1}\neq0$. By fact (B) for the block $(K^D,S)$, since $v\notin\operatorname{ran}S^{d^2}$, $I(S)v=\operatorname{ran}S^{k+2}$ with $k&lt;d^2$, which contains $\operatorname{ran}S^{Q-d^2}$ because $Q-d^2\geq d^2+d$. So some $A_0\in I(S)$ has $A_0v=[w_{D-1}]_{D-1}$, and $\langle A_0v,w\rangle=\|w_{D-1}\|^2&gt;0$.</p>
<p>Thus $\varphi(v,w)=\max_{A\in I_1(S)}\operatorname{Re}\langle Av,w\rangle$ is positive on the set of admissible pairs; it is continuous, and that set is compact and non-empty. Let $\mu$ be its minimum.</p>""",
 us=["lem:S", "def:I1", "def:slots"], up=["lem:ranges"], lean=["qual_reach", "reach_of_qual"], file="Minimal/Lemma2Reach.lean",
 note=r"""Lean obtains $\mu$ from a finite subcover of the compact set by the open sets $\{\exists A\in I_1(S):\operatorname{Re}\langle Av,w\rangle&gt;1/(n+1)\}$ instead of minimising $\varphi$; the conclusion is the same."""),

dict(id="lem:split", ch="3-step", kind="Lemma", title="Split, part (c)", paper="Lemma 3.2(c)",
 stmt=r"""<p>For $A_\pm\in I_1(t)$ there is $G\in I_1(S)$ with
$$\|G-A_-\oplus0\oplus\cdots\oplus0\oplus A_+\|\le24L\tau,\qquad L=L(t).$$</p>""",
 proof=r"""<p>Let $\sigma=E_+-E_-$ and $Z=x\sigma$. As $\sigma$ commutes with $x$ and $\sigma^2\pm\sigma=2E_\pm$, we get $Z^2\pm xZ=2x^2E_\pm$. Since $\|y-Z\|\le2\tau$, $\|y^2-Z^2\|\le6\tau$ and $\|Sy-xZ\|\le3\tau$, so $W_\pm=\tfrac12(y^2\pm Sy)$ satisfies $\|W_\pm-x^2E_\pm\|\le\tfrac92\tau$; and $W_\pm=\tfrac12(\varepsilon^{-2}S^{2d}\pm\varepsilon^{-1}S^{d+1})\in I(S)$ because $S^d=\varepsilon y$.</p>
<p>Put $G_0=\sum_\pm p_\pm(S)W_\pm\in I(S)$ and $C=\sum_\pm p_\pm(x)x^2E_\pm=A_-\oplus0\oplus\cdots\oplus0\oplus A_+$. The estimates (1) for the contractions $S$, $x$ give $\|G_0-C\|\le2(\tfrac92+1)L\tau\le\beta=12L\tau$. Then $G=G_0/(1+\beta)\in I_1(S)$ and $\|G-C\|\le24L\tau$.</p>""",
 us=["lem:S", "def:I1", "def:L", "def:slots"], up=["lem:est", "lem:a"], lean=["Zop", "Wop", "Z_sq_add_smul_xZ", "Wop_mem", "norm_W_sub_le", "split"], file="Minimal/Lemma2Split.lean", note=""),

dict(id="lem:step", ch="3-step", kind="Lemma", title="The step", paper="Lemma 3.2",
 stmt=r"""<p>Let $(K,t)$ be a block of dimension $d$, $L=L(t)$, $\tau&gt;0$ with $\|t\|+\tau\le1$. There are $D\geq3$, a block $(K^D,S)$ and $\mu&gt;0$ satisfying (a) closeness, (b) Reach and (c) Split.</p>""",
 proof=r"""<p>Combine the three parts above.</p>""",
 us=["def:block", "def:L"], up=["lem:a", "lem:reach", "lem:split"], lean=["lemma2"], file="Minimal/Lemma2.lean", note=""),

# ------------------------------------------------------------------ chapter 4
dict(id="def:tower", ch="4-construction", kind="Definition", title="The tower", paper="§4, (2)",
 stmt=r"""<p>Let $K_0=\mathbb C$, $T_0=0$, $\tau_0=\mu_0=1$. Given the block $(K_n,T_n)$ and $\mu_0,\dots,\mu_n&gt;0$, choose in this order: $L_n=L(T_n)$; then $0&lt;\tau_{n+1}\le\tau_n/2$ with
$$\gamma_{n+1}:=24L_n\tau_{n+1}\le2^{-n-3}\min(\mu_0,\dots,\mu_n);$$
then apply Lemma 3.2 to $(K_n,T_n)$ with $\tau=\tau_{n+1}$ and put $K_{n+1}=K_n^{D}$, $T_{n+1}=S$, $\mu_{n+1}=\mu$. This yields
$$\sum_{m&gt;n}\gamma_m\le\mu_n/4.\tag{2}$$</p>""",
 proof=r"""<p>The hypothesis of Lemma 3.2 holds at each step by induction: $\tau_m\le2^{-m}$ and (a) give $\|T_n\|+\tau_{n+1}\le\sum_{1\le m\le n+1}\tau_m&lt;1$. For $m&gt;n$, $\gamma_m\le2^{-m-2}\mu_n$, which sums to (2).</p>""",
 us=["lem:step"], up=["lem:step"], lean=["baseLevel", "Level.exists_next", "levelSeq", "tower", "Tower.sum_gam_le"], file="Minimal/Construction.lean",
 note=r"""The rest of the proof is written in Lean against an abstract record <code>Tower</code> of exactly what the construction delivers; <code>Minimal/Construction.lean</code> proves all its fields for this construction."""),

dict(id="lem:embed", ch="4-construction", kind="Lemma", title="Embeddings and identity (3)", paper="§4, (3)",
 stmt=r"""<p>Embed $K_{m-1}\subset K_m$ isometrically by $b\mapsto([b]_0+[b]_{D-1})/\sqrt2$. With $V_m^\pm:K_m\to K_{m-1}$ the maps $V^\pm$ of the step to level $m$,
$$V_m^\pm b=b\ \ (b\in K_{m-1}),\qquad \tfrac12\sum_\pm\|V_m^\pm v\|^2=\|v_0\|^2+\|v_{D-1}\|^2\le\|v\|^2\ \ (v\in K_m).\tag{3}$$</p>""",
 proof=r"""<p>Direct computation from the definitions of $V^\pm$.</p>""",
 us=["def:tower", "def:slots"], up=[], lean=["Vmap", "Vminus_Vmap", "pyth_V"], file="Minimal/Slots.lean", note=""),

dict(id="lem:l2", ch="4-construction", kind="Lemma", title="The tower inside ℓ²", paper="§4",
 stmt=r"""<p>The completion of $\bigcup_mK_m$ is separable and infinite-dimensional, hence unitarily equivalent to $\ell^2$; regard $K_0\subset K_1\subset\cdots$ as subspaces of $\ell^2$. With $P_m$ the orthogonal projection onto $K_m$, $P_m\xi\to\xi$ for every $\xi\in\ell^2$.</p>""",
 proof=r"""<p>$\dim K_{m+1}\geq3\dim K_m$, the $K_m$ increase, and their union is dense.</p>""",
 us=["def:tower"], up=["lem:embed"], lean=["exists_embed", "proj"], file="Minimal/Limit.lean",
 note=r"""Lean builds the embeddings $K_n\to\ell^2$ directly from nested orthonormal bases, with no completion or unitary-equivalence step."""),

dict(id="def:T", ch="4-construction", kind="Definition", title="The operator T and estimate (4)", paper="§4, (4)",
 stmt=r"""<p>For $A\in B(K_n)$, $A\otimes1$ extends $A$ with the same norm; iterating gives $\widehat A\in B(\ell^2)$, and $A\mapsto\widehat A$ is an isometric unital homomorphism. By (a), $\|\widehat T_{n+1}-\widehat T_n\|\le\tau_{n+1}$, so
$$T=\lim_n\widehat T_n\ \text{ exists in norm},\qquad\|T\|\le1,\qquad\|T-\widehat T_n\|\le2\tau_{n+1}.\tag{4}$$</p>""",
 proof="", us=["def:tower", "lem:l2", "lem:a"], up=[], lean=["Tower.exists_limit_op"], file="Minimal/Limit.lean",
 note=r"""<strong>Main deviation.</strong> Lean does not build $\widehat A$: it takes $T$ as the strong limit of the operators $T_nP_n$ ($T_n$ extended by zero), proves $\|T\|\le1$, and proves the estimate (4) only on $K_n$."""),

# ------------------------------------------------------------------ chapter 5
dict(id="lem:fibers", ch="5-proof", kind="Lemma", title="Fibers", paper="§5",
 stmt=r"""<p>Suppose $M$ is a non-trivial closed invariant subspace of $T$; take unit vectors $\xi\in M$, $\zeta\perp M$, so $\langle q(T)\xi,\zeta\rangle=0$ for all polynomials $q$. Fix $n\geq1$ with $a=P_{n-1}\xi$, $b=P_{n-1}\zeta$ within $\tfrac18$ of $\xi,\zeta$; put $\mu=\mu_n$, and for $N\geq n$ let $v=P_N\xi$, $w=P_N\zeta$. For sign strings $s\in\{\pm\}^{N-n}$ let $V^s=V^{s_{n+1}}_{n+1}\cdots V^{s_N}_N:K_N\to K_n$, and $\mathbb E_s$ the mean over $s$. Then there are $A_s\in I_1(T_n)$ such that $C=\mathbb E_s(V^s)^*A_sV^s$ has $\operatorname{Re}\langle Cv,w\rangle\geq\mu/2$.</p>""",
 proof=r"""<p>By (3) level by level, $\mathbb E_s\|V^su\|^2\le\|u\|^2$, and $V^sa=a$; so $\mathbb E_s\|V^sv-a\|^2\le\tfrac1{64}$. By Chebyshev, $\|V^sv-a\|\geq\tfrac14$ for at most a quarter of the $s$, and likewise for $w,b$. For the remaining $s$ (at least half), $\|V^sv\|\le\tfrac54$ and $\|V_n^-V^sv\|\geq\tfrac78-\tfrac{\sqrt2}4&gt;\tfrac12$, likewise for $w$ with $V_n^+$. Reach for the step to level $n$ gives $A_s$ with $\operatorname{Re}\langle A_sV^sv,V^sw\rangle\geq\mu$; put $A_s=0$ for the other $s$ and average.</p>""",
 us=["def:T", "lem:l2"], up=["lem:embed", "lem:reach"], lean=["Tower.Vs", "Tower.fibers"], file="Minimal/Tower.lean",
 note=r"""Lean folds the Chebyshev count into one pointwise inequality, $\operatorname{Re}\langle A_sV^sv,V^sw\rangle\geq\mu(1-16\|V^sv-a\|^2-16\|V^sw-b\|^2)$, then averages; same constants."""),

dict(id="lem:splitting", ch="5-proof", kind="Lemma", title="Splitting", paper="§5",
 stmt=r"""<p>For any family $A_s\in I_1(T_n)$, with $C=\mathbb E_s(V^s)^*A_sV^s$, there is $A\in I_1(T_N)$ with
$$\|A-C\|\le\rho_N:=\sum_{n&lt;m\le N}\gamma_m .$$</p>""",
 proof=r"""<p>Induction on $N$; for $N=n$ take $A=C$. For $N&gt;n$ sort by $s_N$: since $\tfrac12(V^-)^*BV^-v=[Bv_0]_0$ and $\tfrac12(V^+)^*BV^+v=[Bv_{D-1}]_{D-1}$, $C=C_-\oplus0\oplus\cdots\oplus0\oplus C_+$ with $C_\pm$ of the same form one level down. Replacing $C_\pm$ by the $A_\pm\in I_1(T_{N-1})$ from the induction hypothesis costs $\rho_{N-1}$, and Split (with $L=L_{N-1}$, $\tau=\tau_N$) gives $A=G$ at a further cost $\gamma_N$.</p>""",
 us=["def:tower"], up=["lem:split"], lean=["Tower.Cop", "Tower.splitting"], file="Minimal/Tower.lean", note=""),

dict(id="lem:limit", ch="5-proof", kind="Lemma", title="Limit", paper="§5",
 stmt=r"""<p>In the situation of Fibers, with $\delta_N=\|\xi-v\|+\|\zeta-w\|\to0$, for large $N$ there is a polynomial $q$ with
$$\operatorname{Re}\langle q(T)\xi,\zeta\rangle\ \geq\ \mu/2-\rho_N-\gamma_{N+1}-\delta_N\ \geq\ \mu/4-\delta_N\ &gt;\ 0 .$$</p>""",
 proof=r"""<p>Take $A$ from Splitting for the family of Fibers; as $\|v\|,\|w\|\le1$, $\operatorname{Re}\langle Av,w\rangle\geq\mu/2-\rho_N$. Write $A=p_A(T_N)T_N^2$ and $q=z^2p_A$; then $\widehat A=q(\widehat T_N)$, and (1), (4) give $\|q(T)-\widehat A\|\le4L_N\tau_{N+1}\le\gamma_{N+1}$. Comparing $\langle\widehat A\xi,\zeta\rangle$ with $\langle Av,w\rangle$ costs $\delta_N$, and (2) gives $\rho_N+\gamma_{N+1}\le\mu/4$.</p>""",
 us=["lem:fibers"], up=["lem:fibers", "lem:splitting", "def:T", "lem:est"], lean=["Tower.limit_step"], file="Minimal/Limit.lean",
 note=r"""Lean proves this in contrapositive form and with $2\delta_N$ in place of $\delta_N$, because $\widehat A$ is not built and $\|q(T)\|\le2$ is used instead of $\|\widehat A\|\le1$. Harmless, since $\delta_N\to0$."""),

dict(id="thm:main", ch="5-proof", kind="Theorem", title="No non-trivial invariant subspace", paper="Theorem 1.1",
 stmt=r"""<p>There is a bounded operator $T$ on $\ell^2=\ell^2(\mathbb N,\mathbb C)$, with $\|T\|\le1$, whose only closed invariant subspaces are $\{0\}$ and $\ell^2$.</p>""",
 proof=r"""<p>Take the $T$ of the construction. If $M$ were a non-trivial closed invariant subspace, Limit would give a polynomial $q$ with $\operatorname{Re}\langle q(T)\xi,\zeta\rangle&gt;0$, although $q(T)\xi\in M$ and $\zeta\perp M$. Contradiction.</p>""",
 us=["def:T"], up=["lem:limit"], lean=["IspMinimal.exists_no_invariant_subspace", "Tower.no_invariant_subspace", "Solution.onL2"], file="Minimal/Main.lean", note=""),

dict(id="cor:isp", ch="5-proof", kind="Corollary", title="The invariant subspace problem has a negative answer", paper="§6",
 stmt=r"""<p>Not every bounded operator on a separable infinite-dimensional complex Hilbert space has a non-trivial closed invariant subspace.</p>""",
 proof=r"""<p>$\ell^2$ is separable and infinite-dimensional; apply Theorem 1.1.</p>""",
 us=["def:isp"], up=["thm:main"], lean=["Solution.not_ISP", "Solution.hilbert_space_form"], file="Solution.lean", note=""),
]
