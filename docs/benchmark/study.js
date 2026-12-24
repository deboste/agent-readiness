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
const labels = {
  ci: t("Tests sur PR", "PR tests"),
  focus: t("Test ciblé documenté", "Targeted test documented"),
  env: t("Version précise", "Specific build")
};
function project(repo) {
  const base = "https://github.com/" + repo.repo;
  const source = (path, line) => base + "/blob/" + repo.revision + "/" + path.split("/").map(encodeURIComponent).join("/") + (line ? "#L" + line : "");
  const card = element(list, "article");
  const title = element(card, "h3");
  element(title, "a", repo.repo, base + "/tree/" + repo.revision);
  element(title, "small", repo.revision.slice(0, 8));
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
function render(data) {
  const needle = search.value.trim().toLowerCase();
  const visible = data.filter(r => r.repo.toLowerCase().includes(needle) && (
    filter.value === "all" || (filter.value === "gap" ? r.ci.value && !r.focus.value : r[filter.value].value)
  ));
  list.replaceChildren();
  visible.forEach(project);
  get("output").textContent = visible.length + " / " + data.length;
  if (!visible.length) element(list, "p", t("Aucun projet trouvé.", "No matching projects."));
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
fetch("../data.json").then(res => res.json()).then(data => {
  search.oninput = filter.onchange = () => render(data);
  get(".hero a").onclick = () => {
    filter.value = "gap";
    search.value = "";
    render(data);
  };
  render(data);
}).catch(() => element(list, "a", t("Consulter les données", "Read the data"), "../data.json"));
