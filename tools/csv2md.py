import csv, sys
rows = list(csv.reader(open(sys.argv[1], encoding="utf-8")))
esc = lambda s: s.replace("|", "\\|").replace("\n", " ")
print("| " + " | ".join(rows[0]) + " |"); print("|" + "---|" * len(rows[0]))
for r in rows[1:]: print("| " + " | ".join(esc(c) for c in r) + " |")
