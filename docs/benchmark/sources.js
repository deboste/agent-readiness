"use strict";
// Link only file references verified at the pinned revision.
(async function () {
  const report = JSON.parse(document.getElementById("data").textContent);
  const link = (label, url) => {
    const a = document.createElement("a");
    a.textContent = label;
    a.href = url;
    return a;
  };
  const links = document.querySelector(".hero-links");
  const all = link("All 50 reports", "../../../en/#reports");
  all.className = "text-link";
  links.prepend(all);
  const install = link("Install the skill", "https://github.com/deboste/agent-readiness#install");
  install.className = "text-link";
  links.append(install);

  const response = await fetch("../../../data.json");
  if (!response.ok) return;
  const source = (await response.json()).find(x =>
    x.repo === report.repo.name && x.revision.startsWith(report.repo.commit));
  if (!source) return;
  const base = "https://github.com/" + source.repo;
  const revision = link(report.repo.commit, base + "/tree/" + source.revision);
  revision.className = "text-link";
  document.querySelector("#method h2").after(revision);
  const refs = new Set(report.refs);
  for (const p of document.querySelectorAll(".proof-line p")) {
    const text = p.textContent;
    const parts = [];
    let offset = 0;
    for (const match of text.matchAll(/([\w.@()+$\[\]-]+(?:\/[\w.@()+$\[\]-]+)*):(\d+)\b/g)) {
      if (!refs.has(match[0])) continue;
      const path = match[1].split("/").map(encodeURIComponent).join("/");
      const a = link(match[0], base + "/blob/" + source.revision + "/" + path + "#L" + match[2]);
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.className = "linkbtn";
      parts.push(text.slice(offset, match.index), a);
      offset = match.index + match[0].length;
    }
    if (offset) p.replaceChildren(...parts, text.slice(offset));
  }
})().catch(() => { /* The report remains readable without the revision index. */ });
