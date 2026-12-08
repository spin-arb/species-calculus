"""Why the row recurrence is not replaced by Newton or relaxed inversion here
(one machine, observation).  Python's int multiplies by Karatsuba, so one product
of h*N bits costs about h^1.585 times one of N bits, more than the h products of N
bits that the row recurrence performs; decimal (libmpdec, number-theoretic
transform) only overtakes int at millions of bits.  The rows met at C_odd o A,
n <= 240 are below 10^5 bits.  Run: python3 mulbench.py > mulbench-output.txt"""
import time, random, decimal
rng = random.Random(1)
def t(f, reps):
    t0 = time.perf_counter()
    for _ in range(reps): f()
    return (time.perf_counter() - t0) / reps
ctx = decimal.Context(prec=decimal.MAX_PREC, Emax=decimal.MAX_EMAX)
print("bits       int product   decimal product")
for bits in (10_000, 30_000, 100_000, 300_000, 1_000_000, 3_000_000):
    a, b = rng.getrandbits(bits), rng.getrandbits(bits)
    da, db = decimal.Decimal(a), decimal.Decimal(b)
    reps = max(1, 200_000 // bits * 10)
    print(f"{bits:9d}  {t(lambda: a * b, reps) * 1e3:10.3f} ms  {t(lambda: ctx.multiply(da, db), reps) * 1e3:10.3f} ms")
print("\nh products of N = 30 000 bits against one product of h*N bits (int)")
N = 30_000
for h in (2, 4, 8, 16, 32):
    xs = [(rng.getrandbits(N), rng.getrandbits(N)) for _ in range(h)]
    a, b = rng.getrandbits(h * N), rng.getrandbits(h * N)
    sep = t(lambda: [x * y for x, y in xs], 5)
    one = t(lambda: a * b, 5)
    print(f"h={h:3d}  separate {sep * 1e3:9.3f} ms   batched {one * 1e3:9.3f} ms   ratio {one / sep:5.2f}")
