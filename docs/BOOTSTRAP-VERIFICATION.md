# Bootstrap verification — 2026-12-05

Infrastructure source is pinned in frontier/TRANSFER.md. docs/history/infrastructure-manifest.tsv records donor and destination SHA-256 for 28 executable infrastructure/test/workflow files; 21 are byte-identical. Adapted files change domain names, canonical record paths, advisory surface fields and destination-specific regression cases. Core admission, custody, ownership, convergence and integration algorithms are preserved.

## Checks

- `python3 tests/test_transfer.py`: 8 tests pass, using disposable bare remotes seeded with this repository’s actual state. Covers fresh-clone check/brief, atomic same-investigation race (one winner), distinct investigations in one programme, path collision refusal, correct and incorrect session verification, release and reacquisition, conservative swarm settings, 16-hold configuration, clean departure, missing queue, no software release pressure, complementary coverage, unknown coverage and bootstrap versus broken-master configuration.
- `python3 -m unittest discover -s .github/coordination`: 5 tests pass.
- `python3 .github/test_strip_ai_footer.py`: 6/6 pass.
- `python3 frontier/tools/frontier.py check`: zero errors. During installation the expected warnings identify absent master infrastructure and protected paths. The owner explicitly commissioned this transfer and its mathematical adaptations. No substantive safety, authority or gate semantics were changed, no pre-existing records invalidated and no independent-review claim made.
- `python3 -m unittest discover -s tests`: 528 tests run, OK, 11 expected skips. All installed mechanism tests pass. The initial run exposed stale fixture surface headers; both generic frontier/swarm fixture headers were adapted to documented/verified. Destination-specific tests also corrected their expected entry-loop text.
- Actual-origin `brief --rules --can shell,web,long-context`, with presence disabled: no owner questions, holds, presence or eligible recovery remedies; workstation not configured, no release due, no result-to-release pressure. Programmes and advisory research conditions visible.
- Origin resolves exclusively to https://github.com/spin-arb/species-calculus.git; initial remote contained only its own master commit `86580ea0ec91a995b08606964e20e4d847e7afeb`. No donor ancestry or operational refs copied. The donor was accessed read-only.
- Source registry digests verified against fetched PDF and author page; manuscript title/date checked. Cached PDF/HTML and extracted text excluded from tracked files. No other source admitted.

## Scope and limits

Tests use local disposable remotes and do not launch research peers. GitHub observations are unavailable on local bare remotes and correctly remain unknown there; the actual-origin observations above cover that distinction. Live recruitment and harness retirement have not been exercised in this session, by explicit instruction. Historical fixture skips cover absent workstation scripts/workflow and absent pre-commit infrastructure, not failures in installed mechanisms. Source availability is a dated observation, not a promise of future availability. The mathematical examples in the remit are commissioning leads, not extracted or verified library results.

GitHub Actions executed all seven regression shards successfully at bootstrap head 75717aa917e616189eef4d332f9840a4f0c6ff0c (run 47456939727); the attribution workflow passed. The initial frontier PR check rejected Claim: none below the first line; moving it to the required first line fixed the local PR-event check without changing any gate. Final exact-head checks are required again before merge. The permissions-inspection endpoint returned HTTP 403, but actual workflow execution confirms Actions availability.

## Integration record

Bootstrap PR: https://github.com/spin-arb/species-calculus/pull/3. The final fixture polish replaces synthetic donor section labels and mechanism names with species terminology; the eight destination-specific tests pass again. Runtime and workflow inputs remain unchanged from 75717aa917e616189eef4d332f9840a4f0c6ff0c. Final merge must enforce the exact PR head and verify it afterward. The GitHub PR and check runs preserve those immutable integration facts. Status mirrors are published from integrated master, and departure is checked after preservation.
