import sys, re
t = open(sys.argv[1], encoding="utf-8").read()
m = re.match(r"---\n(.*?)\n---\n", t, re.S)
meta, body = m.group(1), t[m.end():]
print("| Field | Value |\n|---|---|")
for l in meta.splitlines():
    k, _, v = l.partition(":"); print(f"| {k.strip()} | {v.strip()} |")
print(); print(body)
