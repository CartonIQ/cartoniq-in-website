(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const ico = (n, c = "") => `<svg class="${c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${(window.ICONS || {})[n] || ""}</svg>`;
const get = u => fetch(u).then(r => { if (!r.ok) throw new Error(u); return r.json(); });
const page = document.body.dataset.page;
let SITE = {}, APPS = [], UPDATES = [];

const PEEK = `<svg class="peek" viewBox="0 0 320 120" aria-hidden="true"><g fill="#0E0E0E"><path d="M96 70 78 14l44 26zM224 70l18-56-44 26z"/></g><path d="M80 120V86c0-26 36-40 80-40s80 14 80 40v34z" fill="#F4EEDF" stroke="#0E0E0E" stroke-width="5"/><g fill="#0E0E0E"><ellipse cx="128" cy="86" rx="15" ry="17"/><ellipse cx="192" cy="86" rx="15" ry="17"/></g><g fill="#F4EEDF"><circle cx="133" cy="80" r="5"/><circle cx="197" cy="80" r="5"/></g><path d="M156 100l4 4 4-4" stroke="#0E0E0E" stroke-width="3" fill="none" stroke-linecap="round"/><g fill="#F4EEDF" stroke="#0E0E0E" stroke-width="5"><ellipse cx="108" cy="116" rx="26" ry="14"/><ellipse cx="212" cy="116" rx="26" ry="14"/></g></svg>`;
const BLOB = `<svg class="blob" viewBox="0 0 400 400" aria-hidden="true"><path d="M70 120C100 40 220 10 300 50s100 140 70 220-130 130-210 100S40 200 70 120z"/></svg>`;

function chrome() {
  if ($(".hdr")) { bindMenu(); const y = $("[data-year]"); if (y) y.textContent = new Date().getFullYear(); return; }
  const links = [["index.html", "Home", "home"], ["apps.html", "Our Apps", "apps"], ["about.html", "About", "about"], ["updates.html", "Updates", "updates"], ["contact.html", "Contact", "contact"]];
  const cur = page === "app" ? "apps" : page === "enquiry" ? "contact" : page;
  document.body.insertAdjacentHTML("afterbegin", `<a class="skip" href="#main">Skip to content</a><header class="hdr"><div class="wrap"><a class="logo" href="index.html" aria-label="CartonIQ home"><img src="assets/brand/cartoniq-logo-160.webp" width="46" height="46" alt="CartonIQ cat-C logo"><span>Carton<b>IQ</b></span></a><button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span></button><nav class="nav" id="nav" aria-label="Main">${links.map(([h, t, k]) => `<a href="${h}"${k === cur ? ' aria-current="page"' : ""}>${t}</a>`).join("")}<a class="cta" href="enquiry.html">Hire me</a></nav></div></header>`);
  bindMenu();
  document.body.insertAdjacentHTML("beforeend", `<footer class="ftr"><div class="wrap"><div class="big" aria-hidden="true">CartonIQ</div><div class="cols"><div><h4 aria-level="2">CartonIQ</h4><p>${esc(SITE.tagline)}</p><p style="opacity:.7">${esc(SITE.location)}</p></div><div><h4 aria-level="2">Explore</h4>${links.map(([h, t]) => `<a href="${h}">${t}</a>`).join("")}<a href="enquiry.html">Project enquiry</a></div><div><h4 aria-level="2">Apps</h4>${APPS.filter(a => a.status !== "hidden").map(a => `<a href="apps/${esc(a.slug)}/">${esc(a.name)}</a>`).join("")}</div><div><h4 aria-level="2">Connect</h4><a href="mailto:${esc(SITE.email)}">${esc(SITE.email)}</a><a href="${esc(SITE.github)}" rel="noopener" target="_blank">GitHub</a>${(SITE.social || []).map(s => `<a href="${esc(s.url)}" rel="noopener" target="_blank">${esc(s.name)}</a>`).join("")}</div></div><small>&copy; ${new Date().getFullYear()} CartonIQ. All rights reserved. Google Play is a trademark of Google LLC.</small></div></footer>`);
}

function bindMenu() {
  const b = $(".burger"), n = $("#nav");
  b.onclick = () => { const o = n.classList.toggle("open"); b.setAttribute("aria-expanded", o); };
  n.onclick = e => { if (e.target.tagName === "A") n.classList.remove("open"); };
}

function loader() {
  if (sessionStorage.getItem("cq-loaded") || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const l = document.createElement("div"); l.className = "loader"; l.setAttribute("aria-hidden", "true");
  l.innerHTML = `<div style="text-align:center"><img src="assets/brand/cartoniq-logo-160.webp" alt=""><svg viewBox="0 0 200 20"><path d="M6 12C40 4 70 16 100 10s60-8 94-2"/></svg></div>`;
  document.body.append(l);
  const go = () => { l.classList.add("done"); sessionStorage.setItem("cq-loaded", 1); setTimeout(() => l.remove(), 800); };
  addEventListener("load", () => setTimeout(go, 900)); setTimeout(go, 2500);
}

function reveal() {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: .12 });
  $$(".rv").forEach(el => io.observe(el));
}

const playBtn = (a, cls = "") => a.status === "published" && a.playUrl ? `<a class="btn ${cls}" href="${esc(a.playUrl)}" target="_blank" rel="noopener">${ico("play")} Get it on Google Play</a>` : a.status === "upcoming" ? `<span class="chip">Coming soon</span>` : "";
const statusChip = a => ({ published: '<span class="chip live">On Google Play</span>', upcoming: '<span class="chip">Coming soon</span>', announcement: '<span class="chip">Announcement</span>' }[a.status] || "");

function appCard(a) {
  const dark = a.theme !== "light";
  return `<article class="app-card rv" style="--app-bg:${dark ? "#0E0E0E" : a.accent};--app-fg:#fff"><div class="hero-img" style="aspect-ratio:${esc(a.heroRatio || "1024/500")}"><img src="${esc(a.hero || a.icon)}" alt="${esc(a.name)} app banner" loading="lazy"></div><div class="body"><div class="app-head"><img src="${esc(a.icon)}" alt="${esc(a.name)} icon" width="72" height="72"><div><h3>${esc(a.name)}</h3>${statusChip(a)}${a.price ? ` <span class="chip">${esc(a.price)}</span>` : ""}</div></div><div style="display:grid;gap:1rem;align-content:start"><p style="font-size:1.25rem;font-weight:700">${esc(a.tagline)}</p><p style="opacity:.95">${esc(a.short)}</p><div class="row"><a class="btn light" href="apps/${esc(a.slug)}/">View details ${ico("arrow-right")}</a>${playBtn(a, "ghost")}</div></div><div style="display:grid;gap:1rem;align-content:start"><ul class="row" style="list-style:none;padding:0;gap:.5rem">${(a.benefits || []).slice(0, 3).map(b => `<li class="chip" style="text-transform:none;letter-spacing:0;font-family:var(--body)">${esc(b)}</li>`).join("")}</ul><div class="thumbs" aria-hidden="true">${(a.screenshots || []).slice(0, 4).map(s => `<img src="${esc(s.src.replace("/gallery/", "/gallery/thumbs/"))}" alt="" loading="lazy" width="84" height="150">`).join("")}</div></div></div></article>`;
}
const visible = () => APPS.filter(a => a.status !== "hidden");

function setMeta(title, desc, img) {
  document.title = title;
  const set = (sel, attr, v) => { let m = $(sel); if (!m) { m = document.createElement("meta"); const [k, n] = sel.match(/\[(.+?)="(.+?)"\]/).slice(1); m.setAttribute(k, n); document.head.append(m); } m.setAttribute(attr, v); };
  set('meta[name="description"]', "content", desc); set('meta[property="og:title"]', "content", title); set('meta[property="og:description"]', "content", desc);
  if (img) set('meta[property="og:image"]', "content", SITE.domain + "/" + img);
}

function renderHomeApps() { const t = $("#home-apps"); if (t && !t.children.length) t.innerHTML = `<div class="showcase">${visible().map(appCard).join("")}</div>`; }
function renderAppsPage() {
  const t = $("#apps-list"); if (!t || t.children.length) return;
  const groups = [["published", "On Google Play"], ["upcoming", "Coming soon"], ["announcement", "Announcements"]];
  t.innerHTML = groups.map(([s, label]) => { const l = visible().filter(a => a.status === s); return l.length ? `<h2 class="rv" style="font-size:clamp(1.6rem,4vw,2.4rem);margin:2rem 0 1.5rem">${label}</h2><div class="showcase">${l.map(appCard).join("")}</div>` : ""; }).join("") || `<p class="empty">No apps to show yet.</p>`;
}
function renderUpdates(limit) {
  const t = $("#updates-list"); if (!t || t.children.length) return;
  const l = [...UPDATES].sort((a, b) => b.date.localeCompare(a.date)).slice(0, limit || 99);
  t.innerHTML = l.length ? `<div class="acc">${l.map((u, i) => { const ap = APPS.find(a => a.slug === u.app); return `<details class="rv"${i === 0 ? " open" : ""}><summary><span><span class="d">${esc(u.date)}${ap ? " · " + esc(ap.name) : ""}</span>${esc(u.title)}</span></summary><div class="in"><p>${esc(u.body)}</p></div></details>`; }).join("")}</div>` : `<p class="empty">No updates yet.</p>`;
}

function renderAppDetail() {
  const t = $("#app-root"); if (!t) return;
  const slug = document.body.dataset.app || new URLSearchParams(location.search).get("app"), a = APPS.find(x => x.slug === slug && x.status !== "hidden");
  if (!a) { t.innerHTML = `<section><div class="wrap"><h1 style="font-size:clamp(2.5rem,9vw,5rem)">App not found</h1><p class="lead" style="margin:1rem 0 2rem">That app does not exist or has been removed.</p><a class="btn primary" href="apps.html">See all apps</a></div></section>`; return; }
  setMeta(`${a.name} for Android | CartonIQ`, a.short, a.hero);
  const shots = a.screenshots || [];
  const html = `<section class="apphero"><div class="wrap grid"><div><span class="eyebrow">${esc(a.category)}</span><div class="row" style="margin-top:1.2rem"><img class="ico" src="${esc(a.icon)}" alt="${esc(a.name)} icon" width="96" height="96">${statusChip(a)}${a.price ? `<span class="chip">${esc(a.price)}</span>` : ""}</div><h1>${esc(a.name)}</h1><p class="lead" style="font-weight:600;color:var(--ink)">${esc(a.tagline)}</p><p class="lead" style="margin:1rem 0 1.8rem">${esc(a.description)}</p><div class="row">${playBtn(a, "primary") || ""}<a class="btn" href="#features">All features</a></div></div><div class="frame rv" style="aspect-ratio:${esc(a.heroRatio || "1024/500")}"><img src="${esc(a.hero)}" alt="${esc(a.name)} app banner" style="width:100%;height:100%;object-fit:cover"></div></div></section>
<section style="background:var(--cream2)"><div class="wrap"><div class="cards c4">${(a.benefits || []).map((b, i) => `<div class="card light-card rv"><span class="num">0${i + 1}</span><h3 aria-level="2">${esc(b)}</h3></div>`).join("")}</div></div></section>
<section id="features"><div class="wrap"><div class="sechead"><span class="eyebrow">Features</span><h2>What <span class="brush">${esc(a.name)}</span> does</h2></div><ul class="feat">${(a.features || []).map(f => `<li>${esc(f)}</li>`).join("")}</ul></div></section>
<section style="background:var(--cream2)"><div class="wrap"><div class="sechead"><span class="eyebrow">How it works</span><h2>Four <span class="brush">steps</span></h2></div><ol class="steps" style="padding:0">${(a.howItWorks || []).map(s => `<li class="rv"><h3>${esc(s.title)}</h3><p style="margin-top:.4rem">${esc(s.text)}</p></li>`).join("")}</ol>${(a.notes || []).map(n => `<p class="note">${esc(n)}</p>`).join("")}</div></section>
${shots.length ? `<section><div class="wrap"><div class="sechead"><span class="eyebrow">Gallery</span><h2>See it in <span class="brush">action</span></h2></div></div><div class="wrap"><div class="gallery" tabindex="0" aria-label="${esc(a.name)} screenshots">${shots.map((s, i) => `<button data-i="${i}" aria-label="Open image ${i + 1}: ${esc(s.alt)}"><img src="${esc(s.src.replace("/gallery/", "/gallery/mid/"))}" alt="${esc(s.alt)}" loading="lazy" width="560" height="996"></button>`).join("")}</div></div></section>` : ""}
<section style="background:var(--cream2)"><div class="wrap"><div class="sechead"><span class="eyebrow">Technical</span><h2>The <span class="brush">details</span></h2></div><dl class="tech">${Object.entries(a.technical || {}).map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl><div class="row" style="margin-top:2rem">${playBtn(a, "primary")}${(a.links || []).map(l => `<a class="btn" href="${esc(l.url)}" target="_blank" rel="noopener">${esc(l.label)}</a>`).join("")}<a class="btn" href="apps.html">All apps</a></div></div></section>
<div class="lb" role="dialog" aria-modal="true" aria-label="Screenshot viewer"><button aria-label="Close">&times;</button></div>`;
  if (!t.dataset.static) t.innerHTML = html;
  const lb = $(".lb"); let cur = 0, opener = null;
  const show = i => { cur = (i + shots.length) % shots.length; const s = shots[cur]; $("img", lb)?.remove(); const im = new Image(); im.src = s.src; im.alt = s.alt; lb.append(im); lb.classList.add("on"); $("button", lb).focus(); };
  const close = () => { lb.classList.remove("on"); opener?.focus(); };
  $$(".gallery button").forEach(b => b.onclick = () => { opener = b; show(+b.dataset.i); });
  lb.onclick = e => { if (e.target === lb || e.target.tagName === "BUTTON") close(); };
  addEventListener("keydown", e => { if (!lb.classList.contains("on")) return; if (e.key === "Escape") close(); if (e.key === "ArrowRight") show(cur + 1); if (e.key === "ArrowLeft") show(cur - 1); });
}

function enquiry() {
  const f = $("#enq"); if (!f) return;
  const st = $("#enq-status");
  f.onsubmit = e => {
    e.preventDefault();
    const d = Object.fromEntries(new FormData(f)); const body = `Name: ${d.name}\nEmail: ${d.email}\nProject type: ${d.type}\nPlatform: ${d.platform}\nBudget: ${d.budget || "-"}\nTimeline: ${d.timeline || "-"}\n\nRequirements:\n${d.req}\n\nExpected features:\n${d.features || "-"}\n\nReference files: ${d.files || "(I will attach them to this email)"}`;
    const subject = `Project enquiry: ${d.type} (${d.name})`;
    $("#enq-copy").dataset.t = `To: ${SITE.email}\nSubject: ${subject}\n\n${body}`;
    st.className = "status on"; st.innerHTML = `<b>Nothing has been sent yet.</b> This site has no form server, so your email app will open with the enquiry filled in. Press send there. Or <button type="button" class="btn" id="enq-copy2" style="padding:.5rem 1rem;box-shadow:none">copy the text</button> and email it yourself to <b>${esc(SITE.email)}</b>.`;
    $("#enq-copy2").onclick = () => navigator.clipboard?.writeText($("#enq-copy").dataset.t).then(() => $("#enq-copy2").textContent = "Copied");
    location.href = `mailto:${SITE.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  };
}

(async () => {
  try { [SITE, { apps: APPS }, { updates: UPDATES }] = await Promise.all([get("data/site.json"), get("data/apps.json"), get("data/updates.json")]); }
  catch (e) { if ($(".hdr")) { bindMenu(); reveal(); return; } document.body.innerHTML = `<p style="padding:2rem;font-family:sans-serif">Could not load site data. Open the site through a local web server (see README), not by double-clicking the file.</p>`; return; }
  loader(); chrome();
  $$("[data-email]").forEach(el => { el.textContent = SITE.email; if (el.tagName === "A") el.href = "mailto:" + SITE.email; });
  $$("[data-github]").forEach(el => el.href = SITE.github);
  document.documentElement.style.setProperty("--n", visible().length);
  renderHomeApps(); renderAppsPage(); renderUpdates(page === "home" ? 3 : 0); renderAppDetail(); enquiry();
  const cnt = $("#app-count"); if (cnt) cnt.textContent = visible().length;
  $$(".peek-slot").forEach(s => s.innerHTML = PEEK); $$(".blob-slot").forEach(s => s.innerHTML = BLOB);
  reveal();
})();
})();
