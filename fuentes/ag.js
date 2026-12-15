// Mock-up: views are routed on the hash so each one behaves like its own page.
const PAGES = [...document.querySelectorAll(".page")].map(p => p.id.slice(2));
function show(){
  let name = location.hash.slice(1); if(!PAGES.includes(name)) name = "inicio";
  PAGES.forEach(n => document.getElementById("p-" + n).hidden = n !== name);
  document.querySelectorAll("[data-nav]").forEach(a => a.toggleAttribute("aria-current", a.dataset.nav === name));
  document.getElementById("menu").classList.remove("open"); document.getElementById("burger").setAttribute("aria-expanded", "false");
  document.getElementById("promo").hidden = name === "oferta";
  window.scrollTo(0, 0);
}
window.addEventListener("hashchange", show); show();
const burger = document.getElementById("burger");
burger.addEventListener("click", () => { const o = document.getElementById("menu").classList.toggle("open"); burger.setAttribute("aria-expanded", o); });
// Forms show a confirmation line and send nothing.
document.querySelectorAll("form[data-mock]").forEach(f => f.addEventListener("submit", e => {
  e.preventDefault(); const d = f.querySelector(".done"); d.hidden = false; d.scrollIntoView({block: "nearest"});
}));
const stars = [...document.querySelectorAll("#rate button")];
stars.forEach((b, i) => b.addEventListener("click", () => stars.forEach((s, j) => { s.classList.toggle("on", j <= i); s.setAttribute("aria-pressed", j <= i); })));
// Language switch: dummy, it only marks the chosen language.
const langs = [...document.querySelectorAll(".langs button")];
langs.forEach(b => b.addEventListener("click", () => langs.forEach(x => x.setAttribute("aria-pressed", x === b))));
