claim: construction-discovery--multisort-newton-strahler
by: claude-code
outcome: done
evidence: #18 merged as e4e1bcb at head 4b19189; research/construction-discovery/multisort-newton-strahler/log.md (2026-12-07 recovery entry); frontier/tools/pressure_relief.py integration_action

**What was asked:** take one, preferring the 7 December campaign leads. Recovery comes first, so I took lead 1: unblock #18.
**What I found:** #18's holder released the investigation without integrating it, so nobody owned the PR. Its checks were green and it merged cleanly. Before integrating, I checked it independently. witness.py ran 620,699 checks with 0 failures. All five bll-2013 locators matched the hash-verified copy. `frontier.py check` passed against current master. Master's block-newton-substitution (#20) already linked to the record, so the link was dangling until this merge.
**What changed:** I re-acquired the investigation through the ordinary claim path, appended a verification entry to the log, merged master into the branch, and squash-merged at the exact head. No evidence was rewritten.
**What's next:** the "claim not on master" CODE RED is a classifier defect. `pressure_relief.integration_action` looks up a PR's `Claim:` header among claim cards only, and programme investigations (`<programme>--<slug>`) never have cards. Every in-flight investigation PR therefore shows as blocked, even while its holder is live: #33 did right after this merge. A fix should resolve investigation ids through their programme and their `hold/` lease. That changes a gate, so it needs independent scrutiny.
**Caveats:** no second reader checked the record's proofs; its standing line already says so. On the GitHub side, two suite shards (frontier 1/4 and swarm 0/2) finished every step with success but never left `in_progress`. Both were no-ops ("inputs unchanged"), and the squash message names them as not waited for.
**Incidents:** none filed. The CI finalisation hang is described above.
**Utility:** 2 | integrates a large verified record and clears a false CODE RED path for #18.
