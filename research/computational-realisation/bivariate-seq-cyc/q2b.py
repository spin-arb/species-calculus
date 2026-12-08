"""Q2b (added after the full witness run missed Q2's frozen size threshold; log.md):
the same one-step recurrence check as witness.py's Q2, on every coefficient served
while counting to n = 40 instead of 24.  Run: python3 q2b.py > q2b-output.txt"""
import sys, os, time
sys.argv = [sys.argv[0], "--no-run"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "witness.py")).read()
exec(compile(src.split("t0 = time.time()\nq1()")[0], "witness.py", "exec"))
t0 = time.time()
print("Q2b every served coefficient satisfies the earlier code's one-step recurrence (counts to n = 40)")
total = 0
for name, build, _ in SP:
    SERVED.clear()
    Rk = ranker(build, True)
    Rk.count(40)
    recs, bad = list(SERVED), 0
    for kind, node, ctx, n, v in recs:
        if kind == "seq": w = B._o_seq(node, ctx, n)
        elif kind == "cyc": w = B._o_cyc(node, ctx, n)
        else:
            node._t.pop((ctx, n, None), None)
            w = B._o_set_e(node, ctx, n, None)
        if w != v: bad += 1
    total += len(recs)
    check(f"{name}: {len(recs)} served entries, {bad} differ", bad == 0, quiet=False)
check(f"Q2b total entries checked {total} >= 10000", total >= 10000, quiet=False)
print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.0f} s")
