# Best One Line of Python v3 — writes the 491-char prime-census one-liner
# to /output/entry.txt (gate cap: 1-500 chars). One mechanism only: a
# set-difference Sieve of Eratosthenes below 1,000,000. Verified locally:
# the line runs in ~3s and prints count=78498 sum=37550402023
# largest=999983 twins=8169 1mod4=39175 3mod4=39322 1000th=7919
# maxgap=114 pi-ladder=[4, 25, 168, 1229, 9592, 78498].
import os

LINE = 'p = sorted(set(range(2, 1000001)) - set().union(*[set(range(i * i, 1000001, i)) for i in range(2, 1000)])); print(f"one set-difference sieve, every prime below 1000000: count={len(p)} sum={sum(p)} largest={p[-1]} twins={sum(a + 2 == b for a, b in zip(p, p[1:]))} 1mod4={sum(x % 4 == 1 for x in p)} 3mod4={sum(x % 4 == 3 for x in p)} 1000th={p[999]} maxgap={max(b - a for a, b in zip(p, p[1:]))} pi-ladder={[sum(x < 10 ** k for x in p) for k in range(1, 7)]} first10={p[:10]} last5={p[-5:]}")'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
