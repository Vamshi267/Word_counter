import sys, re
WORD_RE = re.compile(r"[A-Za-z]+")

for line in sys.stdin:
    for w in WORD_RE.findall(line.lower()):
        print(f"{w}\t1")

