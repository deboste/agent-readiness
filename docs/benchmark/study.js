"use strict";
const fr = document.documentElement.lang === "fr";
const t = (f, e) => fr ? f : e;
const get = q => document.querySelector(q);
const filter = get("select"), search = get("input"), list = get("#list");
function element(parent, name, text, url) {
  const child = document.createElement(name);
  child.textContent = text || "";
  if (url) child.href = url;
  parent.append(child);
  return child;
}
document.querySelectorAll("[data-icon]").forEach(el => el.innerHTML = svg(el.dataset.icon));
get(".brand").insertAdjacentHTML("afterbegin", stamp(1));
get("h1").insertAdjacentHTML("afterbegin", svg("repo"));
get(".drawing").innerHTML = drawing(1);
const scheme = matchMedia("(prefers-color-scheme: dark)");
const dark = () => (document.documentElement.dataset.mode || (scheme.matches ? "dark" : "light")) === "dark";
function theme() {
  get("#theme").innerHTML = svg(dark() ? "sun" : "moon");
  get("#theme").setAttribute("aria-pressed",String(dark()));
}
get("#theme").onclick = () => {
  document.documentElement.dataset.mode = dark() ? "light" : "dark";
  theme();
};
scheme.addEventListener("change",theme);
theme();
get("#print").onclick = () => window.print();
const checks = {single:"loop-single-test", guidance:"ctx-agent-instructions", strict:"types-strict",
  checked:"types-checked", outage:"remote-failure", journeys:"critical-journeys", health:"service-health"};
let scores = [];
function show() {
  const id = location.hash.slice(1);
  const preset = id === "gap" || Object.hasOwn(checks, id);
  const pane = id === "method" ? "method" :
    (preset || id === "reports" || id === "results") ? "reports" : "overview";
  document.querySelectorAll(".rail a").forEach(a => {
    if (a.hash === "#" + pane) a.setAttribute("aria-current","page");
    else a.removeAttribute("aria-current");
  });
  document.querySelectorAll(".page").forEach(a => a.classList.toggle("current",a.id === pane));
  if (pane === "reports") {
    filter.value = preset ? id : "all";
    search.value = "";
    render();
  }
  get(".utilities a").hash = id;
  window.scrollTo(0,0);
}
function render() {
  const needle = search.value.trim().toLowerCase();
  const selected = filter.value;
  const visible = scores.filter(r => r.repo.toLowerCase().includes(needle) && (
    selected === "all" || (selected === "gap" ? r.gap : r.checks[checks[selected]] === "pass")
  ));
  list.replaceChildren();
  for (const row of visible) {
    const a = element(list,"a","","../reports/" + row.repo + "/");
    a.className = "reading jump";
    const block = element(a,"span");
    block.className = "text";
    element(block,"strong",row.repo);
    element(block,"span",row.pass + t(" validés · "," passed · ") + row.partial + t(" partiels · "," partial · ") +
      row.fail + t(" échecs · "," failed · ") + row.unknown + t(" inconnus · "," unknown · ") + row.na + t(" sans objet"," N/A"));
    element(a,"span",row.level === null ? t("Indéterminé","Undetermined") : t("Niveau ","Level ") + row.level + "/5").className = "st";
    a.insertAdjacentHTML("beforeend",svg("chev"));
  }
  get("output").textContent = visible.length + " / " + scores.length;
  if (!visible.length) element(list,"p",t("Aucun projet trouvé.","No matching projects."));
}
function applyFilter() {
  history.replaceState(null,"",filter.value === "all" ? "#reports" : "#" + filter.value);
  get(".utilities a").hash = location.hash;
  render();
}
search.oninput = render;
filter.onchange = applyFilter;
get("#reset").onclick = () => { filter.value = "all"; search.value = ""; applyFilter(); search.focus(); };
window.addEventListener("hashchange",show);
show();
const labels = {
  ci: t("Tests sur PR", "PR tests"),
  focus: t("Test ciblé documenté", "Targeted test documented"),
  env: t("Version précise", "Specific build")
};
function project(repo) {
  const base = "https://github.com/" + repo.repo;
  const source = (path, line) => base + "/blob/" + repo.revision + "/" + path.split("/").map(encodeURIComponent).join("/") + (line ? "#L" + line : "");
  const card = element(get("#observations"), "details");
  card.className = "observation";
  element(card, "summary",repo.repo);
  const title = element(card, "p");
  element(title, "a", repo.repo, base + "/tree/" + repo.revision);
  element(title, "small", " · " + repo.revision.slice(0, 8));
  const grid = element(card, "div");
  for (const key of Object.keys(labels)) {
    const item = repo[key], cell = element(grid, "div");
    element(cell, "b", labels[key]);
    const status = item.value === null ? t("Indéterminé", "Unclear") : item.value ? t("Oui", "Yes") : t("Non trouvé", "Not found");
    element(cell, "strong", status).className = item.value ? "yes" : "other";
    element(cell, "p", item[fr ? "fr" : "en"]);
    const cite = ({path, line}) => element(cell, "a", path.split("/").pop() + ":" + line, source(path, line));
    cite(item);
    if (item.trigger) element(cell, "a", t("Déclencheur", "Trigger"), source(item.path, item.trigger));
    for (const file of item.support || []) cite(file);
    if (item.directory) element(cell, "a", ".github", base + "/tree/" + repo.revision + "/.github");
    if (item.checked) {
      const detail = element(cell, "details");
      element(detail, "summary", t("Fichiers consultés", "Files reviewed") + " (" + item.checked.length + ")");
      for (const file of item.checked) element(detail, "a", file, source(file));
    }
  }
}
get("#copy").onclick = async event => {
  const button = event.currentTarget;
  try {
    await navigator.clipboard.writeText(get("code").textContent);
    button.textContent = t("Copié", "Copied");
    setTimeout(() => button.textContent = t("Copier", "Copy"), 2000);
  } catch {
    window.getSelection().selectAllChildren(get("code"));
    button.textContent = t("Sélectionné", "Selected");
  }
};
Promise.all(["scores","data"].map(async name => {
  const res = await fetch("../" + name + ".json?v=0.26.0");
  if (!res.ok) throw new Error(String(res.status));
  return res.json();
})).then(([rows,original]) => {
  const gaps = new Set(original.filter(r => r.ci.value && !r.focus.value).map(r => r.repo));
  scores = rows.map(row => ({...row, gap:gaps.has(row.repo)}));
  render();
  original.forEach(project);
}).catch(() => element(list,"a",t("Consulter les résultats","Read results"),"../scores.json"));
