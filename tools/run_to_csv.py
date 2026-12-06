"""Builds docs/tests.csv from a real run of tests/site_check.py (output file) plus manual/deployed rows in docs/tests_manual.csv."""
import csv, sys, pathlib
run = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
date = sys.argv[2]
META = {
 "T-01": ("AC-01","language","Open home in EN; click KK","All data-i18n texts and title change to Kazakh; html lang=kk","docs/evidence/t01_kk_desktop.png"),
 "T-02": ("AC-01","language","Click RU","Texts and title in Russian; html lang=ru","docs/evidence/t02_ru_desktop.png"),
 "T-03": ("AC-02","language","Click EN, KK, RU in turn","html lang follows en/kk/ru; aria-pressed true on active button",""),
 "T-04": ("AC-03","content","Read Education section","KBTU, major and previous school shown, no placeholders",""),
 "T-05": ("AC-04","content","Count subject cards with h3 and description","At least 4 subjects with name and description",""),
 "T-06": ("AC-05","links","Inspect all external links","All https://, target=_blank, rel=noopener",""),
 "T-07": ("AC-06","responsive","Open page at 375x740 (mobile)","No horizontal scroll; menu button and KK/RU/EN visible","docs/evidence/t07_mobile_ru.png"),
 "T-08": ("AC-07","navigation","At 375 px open menu, tap Projects","Menu closes (aria-expanded=false); Projects section at top","docs/evidence/t08_mobile_menu_open.png"),
 "T-09": ("AC-08","privacy","Read Contact section","mailto link present; no phone number pattern on page",""),
 "T-10": ("AC-09","language","Choose RU and reload","Page reopens in Russian",""),
 "T-11": ("AC-10","accessibility","Reload, press Tab once","Skip link focused with visible outline","docs/evidence/focus_lang_button.png"),
 "T-12": ("AC-10","accessibility","Inspect DOM","No img without alt, labelled SVG, one h1, main and nav, named buttons",""),
 "T-13": ("AC-01","language","Compare I18N.kk/ru/en keys","Identical keys, no empty values or placeholders",""),
 "T-14": ("","structure","List data-section blocks","intro, education, subjects, activities, projects, plans, contact, privacy",""),
 "T-15": ("","structure","Inspect head","meta charset utf-8, viewport width=device-width, meaningful title",""),
 "T-16": ("","security","Scan src for on*= handlers and http:// refs; check CSP meta","0 inline handlers, 0 http:// refs, CSP present",""),
 "T-17": ("","error handling","Open /404.html","Status 200 and link back home",""),
 "T-18": ("AC-06","responsive","At 375 px switch to KK then EN","No horizontal scroll in any language","docs/evidence/mobile_kk_full.png"),
 "T-19": ("","responsive","Open at 320/768/1920 px in kk/ru/en","No horizontal scroll",""),
 "T-20": ("","performance","Sum file sizes; record network requests","< 200 KB; no external requests",""),
 "T-21": ("","error handling","Collect console errors during run","No console errors","docs/evidence/desktop_en_full.png"),
}
w = csv.writer(open("docs/tests.csv", "w", encoding="utf-8", newline=""))
w.writerow(["test_id","ac_id","category","steps","expected","actual","result","date","evidence","fix"])
FIX = {"T-05":"exchange-04: test selector article -> .card","T-11":"exchange-04: reload before Tab check",
       "T-04":"placeholders [[MAJOR]]/[[SCHOOL]] replaced with real data","T-09":"[[EMAIL]]/[[GITHUB]] replaced","T-13":"placeholders replaced","T-01":"placeholders replaced"}
for line in run:
    parts = line.split(",", 2)
    if len(parts) < 3 or parts[0] not in META: continue
    tid, res, actual = parts
    ac, cat, steps, exp, ev = META[tid]
    w.writerow([tid, ac, cat + " (automated, Chrome)", steps, exp, actual, res, date, ev or "docs/evidence/test_run_final.txt", FIX.get(tid, "")])
man = pathlib.Path("docs/tests_manual.csv")
if man.exists():
    for r in list(csv.reader(open(man, encoding="utf-8")))[1:]: w.writerow(r)
