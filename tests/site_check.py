"""Automated checks for the TSIS #01 website (Playwright, Chromium).
Usage:  python3 tests/site_check.py [BASE_URL]
Default BASE_URL serves ./src with python http.server on port 8765.
Writes results to stdout as CSV-like lines and screenshots to docs/evidence/."""
import json, re, subprocess, sys, time, os, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
EV = ROOT / "docs" / "evidence"
EV.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1] if len(sys.argv) > 1 else None
server = None
if not BASE:
    server = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "-d", str(ROOT / "src")],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    BASE = "http://127.0.0.1:8765/"
results = []

def rec(tid, ok, actual):
    results.append((tid, "PASS" if ok else "FAIL", actual))
    print(f"{tid},{'PASS' if ok else 'FAIL'},{actual}")

def hscroll(page):
    return page.evaluate("document.documentElement.scrollWidth > window.innerWidth")

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 1280, "height": 800}, locale="en-US")
    page = ctx.new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(BASE); page.wait_for_load_state("networkidle")

    # T-01 / T-02 / T-03 language switching
    title_en = page.title(); h_en = page.inner_text("h1")
    snap = "()=>[...document.querySelectorAll('[data-i18n]')].map(e=>e.textContent.trim())"
    en_texts = page.evaluate(snap)
    page.click('[data-testid="lang-kk"]')
    kk_texts = page.evaluate(snap)
    same = [a for a, b in zip(en_texts, kk_texts) if a == b and re.search('[A-Za-z]{4,}', a) and not re.search('KBTU|GitHub|NEURIX|Fenix|Smart Campus|@|Data Mining|vibe', a)]
    lang = page.get_attribute("html", "lang"); title_kk = page.title()
    nav_kk = page.inner_text("nav")
    rec("T-01", not same and lang == "kk" and title_kk != title_en and re.search("[әғқңөұүһі]", page.inner_text("body")) is not None,
        f"html lang={lang}; title='{title_kk}'; {len(kk_texts)} texts, unchanged English: {same[:3]}")
    page.screenshot(path=str(EV / "t01_kk_desktop.png"))
    page.click('[data-testid="lang-ru"]')
    lang = page.get_attribute("html", "lang"); title_ru = page.title()
    rec("T-02", lang == "ru" and title_ru not in (title_en, title_kk) and re.search("[а-я]", page.inner_text("main")) is not None,
        f"html lang={lang}; title='{title_ru}'")
    page.screenshot(path=str(EV / "t02_ru_desktop.png"))
    langs = []; pressed = "true"
    for l in ["en", "kk", "ru"]:
        page.click(f'[data-testid="lang-{l}"]'); langs.append(page.get_attribute("html", "lang"))
        pressed = "true" if page.get_attribute(f'[data-testid="lang-{l}"]', "aria-pressed") == "true" and pressed == "true" else "false"
    rec("T-03", langs == ["en", "kk", "ru"] and pressed == "true", f"lang sequence {langs}; aria-pressed={pressed}")

    # T-04 education
    page.click('[data-testid="lang-en"]')
    edu = page.inner_text('[data-section="education"]')
    rec("T-04", "KBTU" in edu and "[[" not in edu, edu.replace("\n", " ")[:90])
    # T-05 subjects
    n = page.evaluate("""()=>[...document.querySelectorAll('[data-section="subjects"] .card')].filter(a=>a.querySelector('h3')&&a.querySelector('p')&&a.querySelector('p').textContent.trim().length>20).length""")
    rec("T-05", n >= 4, f"{n} subject cards with name and description")
    # T-06 external links
    bad = page.evaluate("""()=>[...document.querySelectorAll('a[href^="http"]')].filter(a=>!a.href.startsWith('https://')||a.target!=='_blank'||!(a.rel||'').includes('noopener')).map(a=>a.href)""")
    cnt = page.evaluate("document.querySelectorAll('a[href^=\"http\"]').length")
    rec("T-06", not bad and cnt > 0, f"{cnt} external links, non-compliant: {bad}")
    # T-14 sections
    secs = page.evaluate("[...document.querySelectorAll('[data-section]')].map(s=>s.dataset.section)")
    need = ["intro","education","subjects","activities","projects","plans","contact","privacy"]
    rec("T-14", all(s in secs for s in need), f"sections: {secs}")
    # T-15 meta
    meta = page.evaluate("""()=>({cs:!!document.querySelector('meta[charset]')&&document.querySelector('meta[charset]').getAttribute('charset').toLowerCase(),vp:(document.querySelector('meta[name=viewport]')||{content:''}).content.includes('width=device-width'),t:document.title})""")
    rec("T-15", meta["cs"] == "utf-8" and meta["vp"] and len(meta["t"]) > 5, json.dumps(meta, ensure_ascii=False))
    # T-09 contact
    con = page.inner_html('[data-section="contact"]')
    phone = re.search(r"\+?\d[\d\s\-()]{8,}\d", page.inner_text("body"))
    rec("T-09", "mailto:" in con and phone is None and "[[" not in con, f"mailto present={'mailto:' in con}; phone-like pattern found={bool(phone)}")
    # T-12 accessibility basics
    a11y = page.evaluate("""()=>({imgNoAlt:[...document.querySelectorAll('img')].filter(i=>!i.hasAttribute('alt')).length,
      svgNoLabel:[...document.querySelectorAll('svg')].filter(s=>!s.getAttribute('aria-label')&&s.getAttribute('aria-hidden')!=='true'&&!s.closest('[aria-label]')&&!s.querySelector('title')).length,
      h1:document.querySelectorAll('h1').length, main:!!document.querySelector('main'), nav:!!document.querySelector('nav'),
      btnNoName:[...document.querySelectorAll('button')].filter(b=>!(b.textContent.trim()||b.getAttribute('aria-label'))).length})""")
    rec("T-12", a11y["imgNoAlt"] == 0 and a11y["svgNoLabel"] == 0 and a11y["h1"] == 1 and a11y["main"] and a11y["nav"] and a11y["btnNoName"] == 0, json.dumps(a11y))
    # T-11 keyboard
    page.reload(); page.wait_for_load_state("networkidle")
    page.keyboard.press("Tab")
    first = page.evaluate("document.activeElement.className + '|' + document.activeElement.getAttribute('href')")
    outline = page.evaluate("getComputedStyle(document.activeElement).outlineStyle + ' ' + getComputedStyle(document.activeElement).outlineWidth")
    rec("T-11", "#" in first and outline.split()[0] != "none", f"first focus: {first}; outline: {outline}")
    # T-16 security markers
    html = page.content()
    srcs = "".join(open(f, encoding="utf-8").read() for f in (ROOT/"src").rglob("*") if f.suffix in (".html",".css",".js"))
    inline = re.findall(r"\son[a-z]+\s*=", srcs)
    httpref = re.findall(r"http://(?!www\.w3\.org)", srcs)
    csp = page.evaluate("!!document.querySelector('meta[http-equiv=\"Content-Security-Policy\"]')")
    rec("T-16", not inline and not httpref and csp, f"inline handlers={len(inline)}; http:// refs={len(httpref)}; CSP meta={csp}")
    # T-20 weight
    size = sum(f.stat().st_size for f in (ROOT/"src").rglob("*") if f.is_file())
    reqs = []
    page2 = ctx.new_page(); page2.on("request", lambda r: reqs.append(r.url)); page2.goto(BASE); page2.wait_for_load_state("networkidle")
    ext = [u for u in reqs if not u.startswith(BASE)]
    rec("T-20", size < 200_000 and not ext, f"total {size} bytes; external requests: {len(ext)}")
    page2.close()
    # T-13 dictionary consistency
    d = page.evaluate("window.I18N")
    keys = {l: set(d[l]) for l in ("kk","ru","en")}
    empty = [f"{l}.{k}" for l in d for k,v in d[l].items() if not str(v).strip() or "[[" in str(v)]
    rec("T-13", keys["kk"] == keys["ru"] == keys["en"] and not empty, f"{len(keys['en'])} keys per language; missing kk={len(keys['en']-keys['kk'])} ru={len(keys['en']-keys['ru'])}; empty/placeholder={empty[:5]}")
    # T-10 remember language
    page.click('[data-testid="lang-ru"]'); page.reload(); page.wait_for_load_state("networkidle")
    rec("T-10", page.get_attribute("html","lang") == "ru", f"after reload html lang={page.get_attribute('html','lang')}")
    # T-17 404
    r = page.goto(BASE + "404.html"); ok404 = page.locator('a[href="./"], a[href="/"], a[href="index.html"], a[href="./index.html"]').count() > 0
    rec("T-17", r.status == 200 and ok404, f"404.html status {r.status}; link home={ok404}")
    # T-21 console errors
    rec("T-21", not errors, f"console errors: {errors[:3]}")
    page.goto(BASE); page.click('[data-testid="lang-en"]'); page.screenshot(path=str(EV / "desktop_en_full.png"), full_page=True)
    ctx.close()

    # mobile
    m = b.new_context(viewport={"width": 375, "height": 740}, is_mobile=True, has_touch=True, locale="ru-RU")
    mp = m.new_page(); mp.goto(BASE); mp.wait_for_load_state("networkidle")
    menu_vis = mp.is_visible('[data-testid="menu"]')
    langs_vis = all(mp.is_visible(f'[data-testid="lang-{l}"]') for l in ("kk","ru","en"))
    rec("T-07", not hscroll(mp) and menu_vis and langs_vis, f"375px: horizontal scroll={hscroll(mp)}; menu visible={menu_vis}; lang buttons visible={langs_vis}")
    mp.screenshot(path=str(EV / "t07_mobile_ru.png"))
    mp.click('[data-testid="menu"]'); exp_open = mp.get_attribute('[data-testid="menu"]', "aria-expanded")
    mp.screenshot(path=str(EV / "t08_mobile_menu_open.png"))
    mp.locator('nav a[href="#projects"]').first.click(); mp.wait_for_timeout(900)
    exp_closed = mp.get_attribute('[data-testid="menu"]', "aria-expanded")
    top = mp.evaluate("Math.round(document.querySelector('[data-section=\"projects\"]').getBoundingClientRect().top)")
    rec("T-08", exp_open == "true" and exp_closed == "false" and -5 < top < 200, f"aria-expanded open={exp_open} after click={exp_closed}; projects top={top}px")
    hs = {}
    for l in ("kk","en"):
        mp.click(f'[data-testid="lang-{l}"]'); hs[l] = hscroll(mp)
    rec("T-18", mp.get_attribute("html","lang")=="en" and not any(hs.values()), f"375px horizontal scroll per language: {hs}")
    mp.click('[data-testid="lang-kk"]'); mp.screenshot(path=str(EV / "mobile_kk_full.png"), full_page=True)
    m.close()
    w = []
    for vw in (320, 768, 1920):
        c = b.new_context(viewport={"width": vw, "height": 900}); pg = c.new_page(); pg.goto(BASE); pg.wait_for_load_state("networkidle")
        for l in ("kk","ru","en"):
            pg.click(f'[data-testid="lang-{l}"]'); w.append((vw, l, hscroll(pg)))
        c.close()
    rec("T-19", not any(x[2] for x in w), f"320/768/1920 px x kk/ru/en horizontal scroll: {[x for x in w if x[2]] or 'none'}")
    b.close()
    # browser compatibility: firefox/webkit if installed
    for name in ("firefox", "webkit"):
        try:
            bb = getattr(p, name).launch(); pg = bb.new_page(); pg.goto(BASE); pg.click('[data-testid="lang-kk"]')
            rec(f"T-22-{name}", pg.get_attribute("html","lang")=="kk", f"{name}: switching works"); bb.close()
        except Exception as e:
            print(f"T-22-{name},SKIP,{str(e).splitlines()[0][:80]}")
if server: server.terminate()
