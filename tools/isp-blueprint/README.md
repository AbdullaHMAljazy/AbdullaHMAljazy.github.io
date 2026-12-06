# ISP blueprint — page generator

The pages in `/isp-blueprint` are generated from `isp_nodes.py` (one entry per blueprint node:
statement, proof, dependencies, Lean declarations) by `build_isp.py`.

Requirements: Python 3, Graphviz (`dot`, for the dependency graph) and Node with the `katex` package
(`npm install katex` in this folder). Math is rendered at build time by `render.mjs`, which replaces `$…$`
and `$$…$$` outside `<pre>`/`<code>`.

```sh
python3 build_isp.py ../../isp-blueprint
```
