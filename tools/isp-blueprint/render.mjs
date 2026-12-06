import katex from "katex";
import fs from "fs";
const src = fs.readFileSync(0, "utf8");
const parts = src.split(/(<pre[\s\S]*?<\/pre>|<code[\s\S]*?<\/code>|<script[\s\S]*?<\/script>)/);
const unesc = (t) => t.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
const out = parts.map((p, i) => {
  if (i % 2 === 1) return p;
  p = p.replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => `<span class="display-math">${katex.renderToString(unesc(t), { displayMode: true, throwOnError: true })}</span>`);
  p = p.replace(/\$([^$]+?)\$/g, (_, t) => katex.renderToString(unesc(t), { throwOnError: true }));
  return p;
});
process.stdout.write(out.join(""));
