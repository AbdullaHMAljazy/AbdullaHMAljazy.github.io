(function () {
  "use strict";
  document.querySelectorAll(".leanbtn").forEach(function (b) {
    b.addEventListener("click", function () {
      var p = b.closest(".thm").querySelector(".leanpanel");
      if (!p) return;
      p.hidden = !p.hidden; b.setAttribute("aria-expanded", String(!p.hidden));
    });
  });
  var svg = document.getElementById("depgraph");
  if (!svg) return;
  var modal = document.getElementById("modal"), body = modal.querySelector(".modal-body"), go = modal.querySelector(".go");
  var data = {};
  document.querySelectorAll("#gnodes .gnode").forEach(function (d) { data[d.dataset.id] = d; });
  var edges = [];
  svg.querySelectorAll("g.edge").forEach(function (e) {
    var t = e.querySelector("title").textContent.split("->");
    edges.push({ el: e, a: t[0].trim(), b: t[1].trim() });
  });
  var nodes = {};
  svg.querySelectorAll("g.node").forEach(function (g) {
    var id = g.querySelector("title").textContent.trim(); nodes[id] = g;
    g.addEventListener("click", function () {
      var d = data[id]; if (!d) return;
      body.innerHTML = d.innerHTML; go.href = d.dataset.href; modal.hidden = false;
    });
    g.addEventListener("mouseenter", function () {
      var keep = {}; keep[id] = 1;
      edges.forEach(function (e) { if (e.a === id || e.b === id) { keep[e.a] = 1; keep[e.b] = 1; } });
      Object.keys(nodes).forEach(function (k) { nodes[k].classList.toggle("dim", !keep[k]); });
      edges.forEach(function (e) { e.el.classList.toggle("dim", !(e.a === id || e.b === id)); });
    });
    g.addEventListener("mouseleave", function () {
      Object.keys(nodes).forEach(function (k) { nodes[k].classList.remove("dim"); });
      edges.forEach(function (e) { e.el.classList.remove("dim"); });
    });
  });
  function close() { modal.hidden = true; }
  modal.querySelector(".close").addEventListener("click", close);
  modal.addEventListener("click", function (e) { if (e.target === modal) close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
})();
