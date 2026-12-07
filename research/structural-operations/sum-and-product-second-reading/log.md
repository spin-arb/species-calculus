# Investigation log: second reading of the sum-and-product record

Investigation `structural-operations--sum-and-product-second-reading`. Append-only.

## 2026-12-07 — frozen rule, before reading

**Question.** Does library/laws/sum-and-product.md (merged 7 December 2026, master e14c616) hold, assertion by assertion, against `bll-2013` §2.1 (pp. 27–36), Theorem 1.13 (p. 18) and Exercises 2.1–2.13 (pp. 60–63)? Then its one open item (§6): is the cycle index of an infinite multiplicable product the infinite product of the cycle indices, and in what sense does that product converge?

**How chosen.** Launch preference of this run: second readings of the records merged on 7 December, then the open questions they leave. The record's standing line says it has had no second reader; it refutes part of a source exercise (Ex. 2.9 b, c) and claims a located erratum (p. 35), both of which downstream records may treat as fact. This reader did not write the record or its witness.

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and verified 2026-12-07 22:10 UTC), extracted text for pp. 27–36 and 60–63, page images at 110 dpi for pp. 30, 35 and 62 (leaves 34, 39, 66; leaf = page + 4). `bll-1998` is not freely available and is not consulted.

**Reading rule (frozen).** Full re-read, not a sample: every locator in the record's sources line is checked against the page; every *source-stated* assertion is compared with the printed statement; every *independently proved* argument is read step by step for gaps (forward and inverse maps, naturality, empty-set boundary, both directions of each characterisation); every counterexample is re-derived without the record's witness; every *computational evidence* claim is re-run. Agreement and every disagreement are recorded below; a disagreement is fixed in the record, never silently.

**Rule for the open item.** A result enters the record only with a complete hand proof (finite checks illustrate, they do not prove); otherwise it stays *open* or *conjecture*.

**Budget.** One working session (about three hours), one PR.
