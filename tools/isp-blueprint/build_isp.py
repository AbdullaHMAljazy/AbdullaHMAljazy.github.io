#!/usr/bin/env python3
"""Builds the standalone blueprint site isp-blueprint/ (leanblueprint-style) for the website."""
import html, json, pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from isp_nodes import NODES, CHAPTERS, REPO

OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
RENDER = str(pathlib.Path(__file__).with_name("render.mjs"))
PAPER = REPO + "paper.pdf"
ALPHAXIV = "https://www.alphaxiv.org/abs/2612.invariant-subspace-problem-counterexample"
REPO_DIR = "https://github.com/anthropics/formal-math/tree/HEAD/isp-hilbert-spaces"

def esc(s): return html.escape(s, quote=True)
def katex(s): return subprocess.run(["node", RENDER], input=s, capture_output=True, text=True, check=True).stdout

# ---- numbering
byid = {n["id"]: n for n in NODES}
chap_num = {c[0]: c[1] for c in CHAPTERS}
counters = {}
for n in NODES:
    counters[n["ch"]] = counters.get(n["ch"], 0) + 1
    n["num"] = f'{chap_num[n["ch"]]}.{counters[n["ch"]]}'
    n["is_def"] = n["kind"] == "Definition"

def ref(i):
    n = byid[i]
    return f'<a class="ref" href="{n["ch"]}.html#{esc(i)}" title="{esc(n["title"])}">{n["kind"]} {n["num"]}</a>'

# ---- dependency graph with graphviz
def build_graph():
    lines = ['digraph G {', 'rankdir=TB; bgcolor="transparent"; nodesep=0.35; ranksep=0.55;',
             'node [fontname="Helvetica", fontsize=11, penwidth=1.8, style=filled];', 'edge [color="#6b7280", arrowsize=0.7];']
    for n in NODES:
        if n["is_def"]:
            lines.append(f'"{n["id"]}" [shape=box, color="green", fillcolor="#B0ECA3", fontcolor="#14171d"];')
        else:
            pw = ', penwidth=3' if n["id"] == "thm:main" else ''
            lines.append(f'"{n["id"]}" [shape=ellipse, color="green", fillcolor="#1CAC78", fontcolor="white"{pw}];')
    edges = {}
    for n in NODES:
        for u in n["us"]:
            edges.setdefault((u, n["id"]), "dashed")
        for u in n["up"]:
            edges[(u, n["id"])] = "solid"
    for (a, b), st in edges.items():
        lines.append(f'"{a}" -> "{b}" [style={st}];')
    lines.append("}")
    svg = subprocess.run(["dot", "-Tsvg"], input="\n".join(lines), capture_output=True, text=True, check=True).stdout
    svg = svg[svg.index("<svg"):]
    svg = re.sub(r'<svg width="[^"]*" height="[^"]*"', '<svg id="depgraph" width="100%"', svg, count=1)
    return svg, len(edges)

# ---- page shell
def shell(title, body, active="", depth_prefix=""):
    toc = []
    for slug, num, name in CHAPTERS:
        cls = ' class="active"' if slug == active else ""
        items = "".join(f'<li><a href="{slug}.html#{esc(n["id"])}">{n["num"]} {esc(n["title"])}</a></li>'
                        for n in NODES if n["ch"] == slug)
        sub = f'<ul>{items}</ul>' if (slug == active and items) else ""
        toc.append(f'<li{cls}><a href="{slug}.html"><span>{num}</span> {esc(name)}</a>{sub}</li>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)} | ISP Blueprint</title>
<meta name="description" content="An unofficial Lean blueprint for the counterexample to the invariant subspace problem on ℓ² (Claude, Anthropic, December 2026).">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../courses55/katex/katex.min.css">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="bar"><div class="in">
  <a class="brand" href="index.html">ISP Blueprint</a>
  <nav><a href="index.html">Home</a><a href="dep_graph.html">Dependency graph</a><a href="{PAPER}" target="_blank" rel="noopener">Paper</a><a href="{REPO_DIR}" target="_blank" rel="noopener">Lean code</a><a class="home" href="../index.html">Abdullah M. Al-jazy</a></nav>
</div></header>
<div class="layout">
<aside class="toc"><p class="toc-h">Contents</p><ol>{"".join(toc)}</ol>
<p class="toc-h">Graph</p><ol><li><a href="dep_graph.html">Dependency graph</a></li></ol></aside>
<main>{body}</main>
</div>
<footer>Unofficial blueprint prepared by Abdullah M. Al-jazy from the paper and the Lean code released by Anthropic (Apache 2.0). Not affiliated with Anthropic. The mathematics is the paper's; any error in this restatement is mine.</footer>
<script src="blueprint.js"></script>
</body></html>"""

def node_html(n):
    status = "✓"
    lean_links = "".join(f'<li><code>{esc(d)}</code></li>' for d in n["lean"])
    file_url = REPO + n["file"]
    uses_all = list(dict.fromkeys(n["us"] + n["up"]))
    uses = ("<div class=\"uses\"><b>Uses:</b> " + ", ".join(ref(u) for u in uses_all) + "</div>") if uses_all else ""
    used_by = [m for m in NODES if n["id"] in m["us"] + m["up"]]
    usedby = ("<div class=\"uses\"><b>Used by:</b> " + ", ".join(ref(m["id"]) for m in used_by) + "</div>") if used_by else ""
    kindcls = n["kind"].lower()
    head = (f'<div class="thm-head"><span class="cap">{n["kind"]} {n["num"]}</span> <span class="ttl">({esc(n["title"])})</span>'
            f'<span class="ok" title="{"Defined in Lean" if n["is_def"] else "Statement formalized"}">{status}</span>'
            f'<button class="leanbtn" type="button" aria-expanded="false">L∃∀N</button>'
            f'<span class="paper">paper: {esc(n["paper"])}</span></div>')
    lean_panel = (f'<div class="leanpanel" hidden><p>Lean declarations in <a href="{file_url}" target="_blank" rel="noopener"><code>{esc(n["file"])}</code></a>:</p><ul>{lean_links}</ul></div>')
    note = f'<div class="dev"><b>Lean note.</b> {n["note"]}</div>' if n["note"] else ""
    proof = (f'<details class="proof" open><summary>Proof <span class="ok" title="Proof formalized">✓</span></summary>{n["proof"]}</details>'
             if n["proof"] else "")
    return (f'<div class="thm {kindcls}" id="{esc(n["id"])}">{head}{lean_panel}<div class="stmt">{n["stmt"]}</div>'
            f'{uses}{proof}{note}{usedby}</div>')

def chapter_page(slug, num, name, intro, outro=""):
    nodes = "".join(node_html(n) for n in NODES if n["ch"] == slug)
    idx = [c[0] for c in CHAPTERS].index(slug)
    prev = f'<a href="{CHAPTERS[idx-1][0]}.html">&larr; {CHAPTERS[idx-1][1]}. {esc(CHAPTERS[idx-1][2])}</a>' if idx > 0 else '<a href="index.html">&larr; Home</a>'
    nxt = f'<a href="{CHAPTERS[idx+1][0]}.html">{CHAPTERS[idx+1][1]}. {esc(CHAPTERS[idx+1][2])} &rarr;</a>' if idx + 1 < len(CHAPTERS) else '<a href="dep_graph.html">Dependency graph &rarr;</a>'
    body = f'<h1><span class="chn">{num}</span> {esc(name)}</h1>{intro}{nodes}{outro}<nav class="pn">{prev}{nxt}</nav>'
    (OUT / f"{slug}.html").write_text(shell(f"{num}. {name}", katex(body), active=slug))

STATUS_BOX = f"""<div class="status-box"><p><b>Status (December 2026).</b> The paper <em>A counterexample to the invariant subspace problem on ℓ²</em>, credited to Claude (Anthropic), was posted on 2 December 2026 with a complete Lean 4 formalization. According to the paper, the proof was produced on 14 November 2026 by an internal Claude research model, and Anthropic researchers read and confirmed the argument. It has <strong>not been peer reviewed</strong>, and it reaches the opposite conclusion to the 2023 preprints of Enflo and of Neville, which announced a positive solution. The Lean proof checks that the theorems in <code>Statement.lean</code> are proved from Mathlib's axioms; whether that file says what the paper says, and whether the paper is right in the eyes of the community, is for human readers to judge.</p></div>"""

def main():
    # ---------------- index
    n_def = sum(1 for n in NODES if n["is_def"]); n_res = len(NODES) - n_def
    chap_list = "".join(f'<li><a href="{s}.html"><span>{num}</span><b>{esc(name)}</b><em>{sum(1 for n in NODES if n["ch"]==s)} nodes</em></a></li>' for s, num, name in CHAPTERS)
    index_body = f"""
<section class="hero">
<p class="eyebrow">Lean blueprint</p>
<h1>A counterexample to the invariant subspace problem on $\\ell^2$</h1>
<p class="sub">An unofficial blueprint of the paper by Claude (Anthropic), 2 December 2026, and its Lean 4 formalization</p>
<div class="thm theorem big"><div class="thm-head"><span class="cap">Theorem</span> <span class="ttl">(paper, Theorem 1.1)</span><span class="ok">✓</span></div>
<div class="stmt"><p>There is a bounded operator $T$ on $\\ell^2=\\ell^2(\\mathbb N,\\mathbb C)$ whose only closed invariant subspaces are $\\{{0\\}}$ and $\\ell^2$. Consequently the invariant subspace problem on Hilbert space has a negative answer.</p></div></div>
<div class="cta"><a class="btn primary" href="1-introduction.html">Read the blueprint &rarr;</a><a class="btn" href="dep_graph.html">Dependency graph</a><a class="btn" href="{PAPER}" target="_blank" rel="noopener">Paper (PDF)</a><a class="btn" href="{ALPHAXIV}" target="_blank" rel="noopener">alphaXiv</a><a class="btn" href="{REPO_DIR}" target="_blank" rel="noopener">Lean code</a></div>
</section>
<div class="progress"><div><b>{n_def}</b> definitions</div><div><b>{n_res}</b> results</div><div><b>{len(NODES)}/{len(NODES)}</b> formalized</div><div class="bar100"><span style="width:100%"></span></div></div>
{STATUS_BOX}
<h2>What is a blueprint?</h2>
<p>A blueprint cuts a proof into small definitions and lemmas, records for each one what it depends on and which Lean declaration formalizes it, and draws the resulting dependency graph. This site follows the format of <a href="https://github.com/PatrickMassot/leanblueprint" target="_blank" rel="noopener">leanblueprint</a>, used for example by the PFR and FLT projects. Here the formalization is already complete, so every node is green: the blueprint is a map from the paper to the 3,600 lines of Lean that check it.</p>
<h2>Contents</h2>
<ol class="chapters">{chap_list}</ol>
<h2>Reading the colours</h2>
<div class="legend">
<div><span class="lg box" style="background:#B0ECA3;border-color:green"></span>Box with light green fill: a definition, formalized</div>
<div><span class="lg" style="background:#1CAC78;border-color:green"></span>Ellipse with dark green fill: a result whose proof, and the proofs of everything it uses, are formalized</div>
<div><span class="lg line dashed"></span>Dashed arrow: used in the statement</div>
<div><span class="lg line"></span>Solid arrow: used in the proof</div>
</div>
<p class="small">Each statement block shows ✓ when it is formalized; the <b>L∃∀N</b> button lists the corresponding Lean declarations, with a link to the file in Anthropic's repository. Blocks marked <b>Lean note</b> record where the Lean proof differs from the paper, following the repository's <code>DEVIATIONS.md</code>.</p>
"""
    (OUT / "index.html").write_text(shell("Home", katex(index_body)))

    # ---------------- chapters
    ch1_intro = f"""
{STATUS_BOX}
<p>For a bounded operator on a complex vector space of finite dimension $\\geq2$, an eigenvector spans an invariant line. In infinite dimensions eigenvectors may not exist, and the question of whether every bounded operator still has a non-trivial closed invariant subspace goes back at least to von Neumann.</p>
<h2>History in one paragraph</h2>
<p>On Banach spaces the answer is negative: Enflo and Read constructed bounded operators with no non-trivial closed invariant subspace, Read's examples including one on $\\ell^1$. On the space of Argyros and Haydon every bounded operator has one. Lomonosov's theorem gives an invariant (indeed hyperinvariant) subspace for every non-scalar operator commuting with a non-zero compact operator. On Hilbert space the problem stayed open. In October 2026 OpenAI released a negative answer to the related <em>hyperinvariant</em> subspace problem; the paper acknowledges that construction as its starting inspiration.</p>
"""
    ch1_outro = r"""
<h2>The result</h2>
<p>The main theorem is """ + ref("thm:main") + r""", and """ + ref("cor:isp") + r""" turns it into a negative answer to the problem above.</p>
<h2>The idea of the proof</h2>
<ol class="outline">
<li><b>Blocks.</b> The building bricks are finite-dimensional nilpotent operators with a cyclic vector (Chapter 2). Their invariant subspaces form a chain, and polynomials in the operator reach far inside the space (fact (B)).</li>
<li><b>The step.</b> From a block $(K,t)$, build a block $(K^D,S)$ on $D$ orthogonal copies of $K$, with $S$ a small perturbation of $t$ acting in every copy (Chapter 3). Two properties matter: <em>Reach</em>, polynomials in $S$ connect the first copy to the last; and <em>Split</em>, polynomials in $S$ can act almost independently on the first and the last copy.</li>
<li><b>The tower.</b> Iterate the step with rapidly shrinking perturbations to get $K_0\subset K_1\subset\cdots$ inside $\ell^2$ and operators converging in norm to a contraction $T$ (Chapter 4).</li>
<li><b>The contradiction.</b> If $M$ were a non-trivial closed invariant subspace, with $\xi\in M$ and $\zeta\perp M$, Reach on many “fibres” and Split level by level produce a polynomial $q$ with $\operatorname{Re}\langle q(T)\xi,\zeta\rangle&gt;0$, impossible since $q(T)\xi\in M$ (Chapter 5).</li>
</ol>
<p>The difference with the hyperinvariant construction, in the paper's words reduced to one line: that construction separates the blocks with projections commuting with the operator, which an operator without invariant subspaces cannot have; here the copies are coupled by small perturbations instead.</p>
"""
    ch2 = r"""<p>Notation used throughout. Spaces are complex, $B(K)$ is the algebra of bounded operators on $K$, $\langle\cdot,\cdot\rangle$ is linear in the first variable, and $\mathbb C[t]$ is the algebra of polynomials in an operator $t$.</p>"""
    ch3 = r"""<p>This chapter proves Lemma 3.2 of the paper, the heart of the construction: from one block it builds a bigger block close to $t\otimes1$, whose polynomials both <em>reach</em> from the first copy to the last and <em>split</em> between them. The proof first constructs a commuting pair $x,y$ using the multipliers of Lemma 3.1, then perturbs $x$ to a block $S$ with $S^d=\varepsilon y$.</p>"""
    ch4 = r"""<p>The tower of blocks, its embedding in $\ell^2$, and the operator $T$. The constants are chosen so that all later errors add up to at most a quarter of the gain $\mu_n$ given by Reach, which is identity (2).</p>"""
    ch5 = r"""<p>Assume, for a contradiction, that $T$ has a non-trivial closed invariant subspace. The argument has three steps: <em>Fibers</em> uses Reach on most of the $2^{N-n}$ paths down the tower; <em>Splitting</em> assembles the resulting operators into one polynomial in $T_N$ using Split level by level; <em>Limit</em> passes from $T_N$ to $T$.</p>"""

    statement_lean = """abbrev L2 : Type := ↥(lp (fun _ : ℕ => ℂ) 2)

def OnL2 : Prop := ∃ T : L2 →L[ℂ] L2, ∀ M : Submodule ℂ L2,
    IsClosed (M : Set L2) → (∀ x ∈ M, T x ∈ M) → M = ⊥ ∨ M = ⊤

def ISP : Prop := ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [TopologicalSpace.SeparableSpace H], ¬ FiniteDimensional ℂ H → ∀ T : H →L[ℂ] H,
  ∃ M : Submodule ℂ H, IsClosed (M : Set H) ∧ M ≠ ⊥ ∧ M ≠ ⊤ ∧ ∀ x ∈ M, T x ∈ M

theorem onL2 : OnL2          -- in Solution.lean
theorem not_ISP : ¬ ISP      -- in Solution.lean"""
    check_cmds = """lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean   # expect only propext, Classical.choice, Quot.sound"""
    files = [("§2 blocks, I₁(t), L(t), (1), (B)", "Minimal/Blocks.lean"), ("§2 slots; §4 embedding, (3)", "Minimal/Slots.lean"),
             ("Lemma 3.1", "Minimal/Lemma1.lean"), ("Lemma 3.2 up to (a)", "Minimal/Lemma2Setup.lean"),
             ("Lemma 3.2(b) Reach", "Minimal/Lemma2Reach.lean"), ("Lemma 3.2(c) Split", "Minimal/Lemma2Split.lean"),
             ("Lemma 3.2 assembled", "Minimal/Lemma2.lean"), ("§4 the record Tower, (2); §5 Fibers, Splitting", "Minimal/Tower.lean"),
             ("§4 the construction", "Minimal/Construction.lean"), ("§4 ℓ², P_m, T, (4); §5 Limit", "Minimal/Limit.lean"),
             ("Theorem 1.1", "Minimal/Main.lean")]
    file_rows = "".join(f'<tr><td>{esc(a)}</td><td><a href="{REPO}{b}" target="_blank" rel="noopener"><code>{b}</code></a></td></tr>' for a, b in files)
    ch6 = f"""
<p>The whole argument is formalized in Lean 4 on top of Mathlib: about 3,600 lines in 11 files, with no <code>sorry</code> and no added axioms. The repository pins Lean 4.34.1 and the Mathlib release of the same version.</p>
<h2>What is claimed, in Lean</h2>
<p>The statements live in a short file, <code>Statement.lean</code>, which imports only Mathlib. It is kept short on purpose: Lean checks the proofs, but only a human can check that this file says what the paper says.</p>
<pre class="lean"><code>{esc(statement_lean)}</code></pre>
<p class="small">Excerpt of <a href="{REPO}Statement.lean" target="_blank" rel="noopener"><code>Statement.lean</code></a> (Apache 2.0, © Anthropic); the third statement, <code>HilbertSpaceForm</code>, is the existential form over an arbitrary separable infinite-dimensional Hilbert space.</p>
<h2>How it is checked</h2>
<pre class="sh"><code>{esc(check_cmds)}</code></pre>
<p>Besides Lean's own kernel, the repository's continuous integration runs <em>Comparator</em>, which checks that the proved theorems match a separate statement file, and re-checks the proof with an independently written kernel. The paper also mentions two external checkers of Lean kernel exports that accepted the main theorems.</p>
<h2>Where Lean and the paper differ</h2>
<p>The repository lists every difference in <a href="{REPO}DEVIATIONS.md" target="_blank" rel="noopener"><code>DEVIATIONS.md</code></a>. The ones that matter for a reader of this blueprint are attached to the nodes as <b>Lean notes</b>; in summary:</p>
<ul>
<li><b>The operators $\\widehat A$ are not built.</b> $T$ is the strong limit of $T_nP_n$, and (4) is proved on $K_n$ only (see {ref("def:T")}).</li>
<li><b>$\\mu$ in Reach</b> comes from a finite subcover rather than as a minimum (see {ref("lem:reach")}).</li>
<li><b>Fibers</b> folds the Chebyshev count into one pointwise inequality (see {ref("lem:fibers")}).</li>
<li><b>Limit</b> ends with $2\\delta_N$ instead of $\\delta_N$ (see {ref("lem:limit")}).</li>
<li><b>The proof of the theorem</b> is written against an abstract record <code>Tower</code> of what the construction delivers; a separate file proves all its fields (see {ref("def:tower")}).</li>
</ul>
<h2>Paper → Lean files</h2>
<table class="map"><thead><tr><th>Paper</th><th>Lean file</th></tr></thead><tbody>{file_rows}</tbody></table>
"""
    intros = {"1-introduction": (ch1_intro, ch1_outro), "2-blocks": (ch2, ""), "3-step": (ch3, ""),
              "4-construction": (ch4, ""), "5-proof": (ch5, ""), "6-lean": (ch6, "")}
    for slug, num, name in CHAPTERS:
        a, b = intros[slug]
        chapter_page(slug, num, name, a, b)

    # ---------------- dependency graph
    svg, ne = build_graph()
    hidden = "".join(f'<div class="gnode" data-id="{esc(n["id"])}" data-href="{n["ch"]}.html#{esc(n["id"])}">'
                     f'<p class="cap">{n["kind"]} {n["num"]} <span class="ttl">({esc(n["title"])})</span></p>{n["stmt"]}'
                     f'<p class="small"><b>Lean:</b> ' + ", ".join(f"<code>{esc(d)}</code>" for d in n["lean"]) + '</p></div>' for n in NODES)
    graph_body = f"""<h1>Dependency graph</h1>
<p>{len(NODES)} nodes and {ne} edges. Click a node to read its statement; from there you can jump to its place in the blueprint. Everything is green because the formalization is complete.</p>
<div class="legend compact">
<div><span class="lg box" style="background:#B0ECA3;border-color:green"></span>definition</div>
<div><span class="lg" style="background:#1CAC78;border-color:green"></span>result, fully formalized</div>
<div><span class="lg line dashed"></span>used in statement</div>
<div><span class="lg line"></span>used in proof</div>
</div>
<div class="graphwrap">{svg}</div>
<div id="modal" class="modal" hidden><div class="modal-card"><button class="close" type="button" aria-label="Close">&times;</button><div class="modal-body"></div><a class="btn primary go" href="#">Open in the blueprint &rarr;</a></div></div>
<div hidden id="gnodes">{hidden}</div>"""
    (OUT / "dep_graph.html").write_text(shell("Dependency graph", katex(graph_body)))

    (OUT / "style.css").write_text(pathlib.Path(__file__).with_name("style.css").read_text())
    (OUT / "blueprint.js").write_text(pathlib.Path(__file__).with_name("blueprint.js").read_text())
    print("built", len(NODES), "nodes")

main()
