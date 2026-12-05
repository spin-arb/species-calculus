# Mathematical records

Use stable descriptive IDs and plain Markdown arguments, accompanied where useful by TOML records. This is a lightweight convention, not an exhaustive ontology. No mathematical records are established at bootstrap.

Start a record with `id`, `kind`, `notation`, `standing`, `statement`, `hypotheses`, `sources` and `dependencies`. Kind may be structure, operator, law, construction, derivation or realisation; extend it when mathematics requires. Standing distinguishes source-stated, independently-proved, computational-evidence, conjecture, provisional and unknown. Checked status additionally requires independent scrutiny under RULES; a proof claim is not a review receipt.

Source locators name registry ID and SHA-256, printed page, section and any equation, proposition, theorem, figure, example or exercise identifier. PDF leaf numbers are separate conveniences, never replacements. Record unknown locators explicitly. An exercise statement is source-stated; its solution and extensions have their own authorship and evidence standing.

A substantive record includes enough definitions, explicit notation and argument to work with it locally. Link stable IDs and specific files for dependencies; do not require loading the entire library. Structure records explain formation, constituents, transport, symmetries, isomorphism types, empty and boundary cases, decompositions and alternative descriptions. Operator records state domain, operands, construction, transport and existence conditions.

Relations are directed records with `from`, `to`, `relation`, `hypotheses`, `argument`, `consequences` and source evidence. Natural isomorphisms need forward and inverse constructions, inverse verification, naturality, boundaries and what information is preserved or forgotten. Distinguish these from equinumerosity and series equality. One relation may generate several further relations; retain the derivation links. Do not force all relations into isomorphisms.

Use library/structures/, library/operators/, library/laws/, library/constructions/, library/derivations/ and library/realisations/ as convenient record sets, not departments. A record can connect all of them. Declare exact shared paths in the investigation lease. Keep attempts, frozen rules and finite experiments in research/<programme>/<slug>/; mathematical records link the relevant evidence. Corrections preserve prior verdicts and identify what they supersede. Schema changes arise from actual records; migrate them or preserve readability, with independent review for invalidating changes.
