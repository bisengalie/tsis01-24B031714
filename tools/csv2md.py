import csv, sys
rows = list(csv.reader(open(sys.argv[1], encoding="utf-8")))
esc = lambda s: s.replace("|", "\\|").replace("\n", " ")
n = len(rows[0])
avg = [max(4, min(60, sum(len(r[i]) for r in rows if i < len(r)) // len(rows))) for i in range(n)]
print("| " + " | ".join(rows[0]) + " |"); print("|" + "|".join("-" * a for a in avg) + "|")
for r in rows[1:]: print("| " + " | ".join(esc(c) for c in r) + " |")
