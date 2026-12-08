# graph-equation-n6-count — log

## 2026-12-08 — question, rule and budget (acquired about 10:17Z)

**Question.** How many solutions does Knuth's equation i, (1 + Y)·∂_Y F ≅ ℘[2] × F with F(X, 0) ≅ E(X), have in degree n = 6, and by which mechanisms do they arise? graph-equation-uniqueness §8 left the count at "at least 9 558, otherwise `unknown`" (a CP-SAT enumeration stopped by its budget) and §9 explains at least 8.

**How chosen.** Scheduled run 20261208T101514Z-d60da2, preference for the graph-equation follow-ups of #120. Fresh brief at 65b448f: no flags, nothing needing Louis, no live holds. `frontier.py evidence graph-equation` finds the three earlier investigations and no dead end.

**Sources.** None beyond the drawn-on record and research (pinned at 65b448f in the claim). bll-2013 Ex. 3.30, p. 108, states the equations only.

**Accuracy rule (frozen; the drawn-on rule, adopted unchanged).** Every assertion carries a standing. Species isomorphism at fixed n is isomorphism of S_n × S_k-sets. A count is *computational evidence* with its method and range, and is reported only if the enumeration is exhaustive (no budget cut); a stopped run is reported as a lower bound or as not run. A count must be reproduced by a method independent of the one that found it, or reported with that caveat. *Independently proved* needs a complete written argument.

**Method (planned before any run).** The drawn-on n = 5 search puts all 16 levels into one CP-SAT model; ortools is not installed in this container. New method, standard library: a transfer (dynamic programme) along the chain of levels. (E_k) reads R·F_{k+1} = (P − D)·F_k in orbit-type counts (the maps of graph-equation-n5/orbit_types.py, imported unchanged). So the set of solutions is the set of paths F_0, F_1, …, F_q with F_{k+1} in the fibre {x ≥ 0 integral : R x = t_k}, t_k = (P − D)F_k, and (P − D)F_q = 0. Count by aggregating states t_k with multiplicities. Each fibre is enumerated exactly by backtracking over orbit types in decreasing order of |L|: a type (L, B + point) is the only level-(k+1) type whose restriction meets (L, B) with full group L, with coefficient fix_L(B) + 1, so the *pointed* types are determined by the equations once the types with larger groups are fixed, and only the *fixed-point-free* types (L acting on the labels without fixed point) are free. Validation: reproduce every count of graph-equation-n5 (℘[2] unique at n ≤ 4, 26 at n = 5; U × U and 2X² 4, L·L 64 at n = 2; arcs 36 at n = 3), and check every n = 6 solution found by the transfer against the equations directly.

**Budget.** One session inside the 4-hour lease. A run not finished in about 60 minutes of wall time is recorded as not run.
