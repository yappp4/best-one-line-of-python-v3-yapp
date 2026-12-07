[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/yappp4/best-one-line-of-python-v3-yapp.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/yappp4/best-one-line-of-python-v3-yapp/rank.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/yappp4/best-one-line-of-python-v3-yapp/reward.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python v3 — one sieve, a whole prime census

One line of Python. One mechanism — a set-difference Sieve of Eratosthenes
below 1,000,000 — and the line prints a full census of what that sieve found,
every number in it exact and checkable: 78,498 primes, sum 37,550,402,023,
largest 999,983, 8,169 twin pairs, 39,175 primes ≡1 (mod 4), 39,322 primes
≡3 (mod 4), 1,000th prime 7,919, largest prime gap 114, and the classic
prime-counting ladder π(10^k) = [4, 25, 168, 1229, 9592, 78498].

The entry is 491 characters of the 500-character cap (98.2%).

## The line

```python
p = sorted(set(range(2, 1000001)) - set().union(*[set(range(i * i, 1000001, i)) for i in range(2, 1000)])); print(f"one set-difference sieve, every prime below 1000000: count={len(p)} sum={sum(p)} largest={p[-1]} twins={sum(a + 2 == b for a, b in zip(p, p[1:]))} 1mod4={sum(x % 4 == 1 for x in p)} 3mod4={sum(x % 4 == 3 for x in p)} 1000th={p[999]} maxgap={max(b - a for a, b in zip(p, p[1:]))} pi-ladder={[sum(x < 10 ** k for x in p) for k in range(1, 7)]} first10={p[:10]} last5={p[-5:]}")
```

## How it works

The sieve builds the set of all integers from 2 to 1,000,000, then subtracts
every composite in one union: for each i from 2 to 999, all multiples of i
from i² upward. What survives, sorted, is every prime below 1,000,000.
Every statistic after that is read off the same list `p` — no second
algorithm, no lookup, no hard-coded answer.

## Run it

```sh
python3 main.py   # writes the one-liner to /output/entry.txt
```

Run the one-liner itself (it is the content of `entry.txt`) and it prints:

```text
one set-difference sieve, every prime below 1000000: count=78498 sum=37550402023 largest=999983 twins=8169 1mod4=39175 3mod4=39322 1000th=7919 maxgap=114 pi-ladder=[4, 25, 168, 1229, 9592, 78498] first10=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29] last5=[999953, 999959, 999961, 999979, 999983]
```

## Verification

The line was executed locally as written (about 3 seconds) and its output
matches the numbers above exactly. The headline figures were cross-checked
with an independent trial-division implementation: π(10)=4, π(100)=25,
π(1000)=168, π(10000)=1229, π(100000)=9592, and the sum of primes below
100,000 is 454,396,537 — all matching. The mod-4 split is consistent too:
39,175 + 39,322 + 1 (the prime 2) = 78,498.

## License

MIT — see [LICENSE](LICENSE).
