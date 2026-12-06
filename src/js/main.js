/* Language switching, mobile menu and scroll reveal. No inline scripts (CSP). */
(function () {
  "use strict";

  var LANGS = ["kk", "ru", "en"];
  var STORAGE_KEY = "lang";
  var dict = window.I18N || {};
  var currentLang = "en";
  var doc = document.documentElement;

  doc.classList.add("js");

  function readSaved() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function save(lang) {
    try {
      window.localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) {
      /* storage unavailable (private mode etc.) - ignore */
    }
  }

  function detectInitial() {
    var saved = readSaved();
    if (saved && LANGS.indexOf(saved) !== -1 && dict[saved]) return saved;
    var nav = (navigator.language || "").toLowerCase().slice(0, 2);
    if ((nav === "kk" || nav === "ru") && dict[nav]) return nav;
    return "en";
  }

  function t(key) {
    var table = dict[currentLang] || {};
    return Object.prototype.hasOwnProperty.call(table, key) ? table[key] : null;
  }

  var SAFE_ATTRS = ["aria-label", "content", "title", "alt"];
  var menuBtn = document.querySelector('[data-testid="menu"]');
  var header = document.querySelector(".site-header");

  function isMenuOpen() { return !!menuBtn && menuBtn.getAttribute("aria-expanded") === "true"; }

  function updateMenuLabel() {
    if (!menuBtn) return;
    var open = isMenuOpen();
    var label = t(open ? "menu_aria_close" : "menu_aria");
    if (label) menuBtn.setAttribute("aria-label", label);
  }

  function applyLanguage(lang, persist) {
    if (!dict[lang]) return;
    currentLang = lang;
    doc.setAttribute("lang", lang);

    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var value = t(nodes[i].getAttribute("data-i18n"));
      if (value !== null) nodes[i].textContent = value;
    }

    var attrNodes = document.querySelectorAll("[data-i18n-attr]");
    for (var j = 0; j < attrNodes.length; j++) {
      var pairs = attrNodes[j].getAttribute("data-i18n-attr").split(";");
      for (var k = 0; k < pairs.length; k++) {
        var parts = pairs[k].split(":");
        if (parts.length !== 2) continue;
        // R-09: only harmless attributes may be set from the dictionary
        if (SAFE_ATTRS.indexOf(parts[0].trim()) === -1) continue;
        var v = t(parts[1].trim());
        if (v !== null) attrNodes[j].setAttribute(parts[0].trim(), v);
      }
    }

    var titleKey = (document.body && document.body.getAttribute("data-title-key")) || "meta_title";
    var title = t(titleKey);
    if (title) document.title = title;

    var buttons = document.querySelectorAll("[data-lang]");
    for (var b = 0; b < buttons.length; b++) {
      buttons[b].setAttribute("aria-pressed", buttons[b].getAttribute("data-lang") === lang ? "true" : "false");
    }

    updateMenuLabel();
    if (persist) save(lang);
  }

  /* Language buttons */
  var langButtons = document.querySelectorAll("[data-lang]");
  for (var n = 0; n < langButtons.length; n++) {
    langButtons[n].addEventListener("click", function () {
      applyLanguage(this.getAttribute("data-lang"), true);
    });
  }

  applyLanguage(detectInitial(), false);

  /* Mobile menu */
  function setMenu(open) {
    if (!menuBtn || !header) return;
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    header.classList.toggle("menu-open", open);
    updateMenuLabel();
  }

  if (menuBtn && header) {
    menuBtn.addEventListener("click", function () {
      setMenu(!isMenuOpen());
    });

    var navLinks = document.querySelectorAll(".site-nav a");
    for (var m = 0; m < navLinks.length; m++) {
      navLinks[m].addEventListener("click", function () {
        setMenu(false);
      });
    }

    document.addEventListener("keydown", function (e) {
      if ((e.key === "Escape" || e.key === "Esc") && isMenuOpen()) {
        setMenu(false);
        menuBtn.focus();
      }
    });

    var mq = window.matchMedia ? window.matchMedia("(min-width: 761px)") : null;
    if (mq) {
      var onChange = function (ev) { if (ev.matches) setMenu(false); };
      if (mq.addEventListener) mq.addEventListener("change", onChange);
      else if (mq.addListener) mq.addListener(onChange);
    }
  }

  /* Fade-in on scroll */
  var revealEls = document.querySelectorAll(".reveal");
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!("IntersectionObserver" in window) || reduced) {
    for (var r = 0; r < revealEls.length; r++) revealEls[r].classList.add("is-visible");
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    for (var s = 0; s < revealEls.length; s++) io.observe(revealEls[s]);
  }
})();
