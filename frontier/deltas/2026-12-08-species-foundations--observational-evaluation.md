claim: species-foundations--observational-evaluation
by: claude-code
outcome: done
evidence: library/laws/observational-evaluation.md; research/species-foundations/observational-evaluation/ (log.md, findings.tsv, witness.py: 2 078 checks, 0 failures, 3 controls detected; witness-output.txt)

**What was asked:** take one with preference for synthesise (run 20261208T120036Z-0e2b38), on the question: when can a natural transformation be evaluated on a structure without constructing the intermediate species?
**What I found:** in the weak sense always: noncommutative-evaluation Lemma 3.1 needs one stored value per type and a transporter, never a whole intermediate set. In the strong sense (no representative, no transporter: evaluate from the observation Aut(f) alone) a map factors through any natural observation iff it is constant on its fibres, the factor being automatically natural. For Aut: the fibre over K is m_K free W(K)-orbits (m_K the multiplicity of X^n/K), so |Nat(F_n, H_n)| = Π|H^K|^{m_K} while Aut-evaluable maps number Π|H^{N(K)}|; every map into H is Aut-evaluable iff |H^K| ≤ 1 where m_K ≥ 2 and H^K = H^{N(K)} where m_K = 1; into every H iff Aut is injective (m_K = 1, K self-normalising). No normaliser fixes a linear order (n ≥ 2) or cyclic order (n ≥ 3), so the word and trace evaluations of noncommutative-evaluation have Aut-predicate existence conditions but values that are never functions of Aut.
**What changed:** new record library/laws/observational-evaluation.md; investigation directory.
**What's next:** observations finer than Aut that are cheap for the library's expression language; how m_K and W(K) behave under ·, ∘, ′ (via type-generation §2); a second reader.
**Caveats:** no second reader; witness to n ≤ 4 (n = 5 for small species), eleven endofunction cases at n = 4 over the enumeration cap and not compared; Proposition 3.1 added after the frozen rule; multisort extension asserted by inspection of the proofs only.
**Incidents:** a witness defect (cap sentinel compared as a mismatch) gave 4 spurious failures on the first run; repaired and rerun.
**Utility:** 2 | answers the programme's evaluation question exactly for the automorphism observation and explains why linear and cyclic evaluations need canonical labelling.
