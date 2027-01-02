// The skin of the site, kept in the browser.
(() => {
  const root = document.documentElement;
  const key = "skin";
  const read = () => { try { return localStorage.getItem(key); } catch { return null; } };
  const keep = (skin) => { try { localStorage.setItem(key, skin); } catch { /* Only for this page. */ } };
  const isLlamelody = () => root.dataset.skin === "llamelody";
  if (read() === "llamelody") root.dataset.skin = "llamelody";

  // Which view the home page shows, kept too.
  const viewKey = "view";
  const showView = (view) => {
    root.dataset.view = view;
    document.querySelectorAll(".view-switch button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.view === view));
  };
  const readView = () => { try { return localStorage.getItem(viewKey) === "modern" ? "modern" : "classic"; } catch { return "classic"; } };
  showView(readView());

  const show = () => {
    const on = isLlamelody();
    document.querySelectorAll(".skin-switch").forEach((b) => b.setAttribute("aria-checked", on));
    document.querySelectorAll(".skin-toggle").forEach((b) => { b.textContent = on ? b.dataset.off : b.dataset.on; });
  };
  document.addEventListener("DOMContentLoaded", () => {
    show();
    showView(root.dataset.view);
    document.querySelectorAll(".view-switch button").forEach((b) => b.addEventListener("click", () => {
      showView(b.dataset.view);
      try { localStorage.setItem(viewKey, b.dataset.view); } catch { /* Only for this page. */ }
    }));
    document.querySelectorAll(".skin-switch, .skin-toggle").forEach((b) => b.addEventListener("click", () => {
      root.dataset.skin = isLlamelody() ? "default" : "llamelody";
      keep(root.dataset.skin);
      show();
    }));
  });
  // The list of the languages closes as a menu does.
  const close = (event) => document.querySelectorAll(".languages[open]").forEach((d) => {
    if (event.key === "Escape" || (event.type === "click" && !d.contains(event.target))) d.open = false;
  });
  addEventListener("click", close);
  addEventListener("keydown", close);
  // Another tab changed it.
  addEventListener("storage", (event) => {
    if (event.key === key) { root.dataset.skin = event.newValue === "llamelody" ? "llamelody" : "default"; show(); }
  });
})();
