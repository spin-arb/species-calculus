# coverage-denominators (species-foundations)

Question: what are the denominators of the rows of frontier/surface.tsv, and which rows are thinnest?

Method (frozen before counting): count only items that carry an explicit numbered heading at line start in the pinned bll-2013 text (`pdftotext -layout`), plus chapter page ranges for bll-1998 from the publisher page. Citation in library/ = the string `Exercise N.M` (or Ex.) appears in a library record next to bll-2013. This measures documented locators only; it does not measure verified arguments.

Result (denominators.tsv): bll-2013 ch1 1/22 exercises cited, ch2 13/59, ch3 8/32. Thinnest by exercise citation: ch1 (4.5%), then ch2 (22%), then ch3 (25%). bll-1998 has no section-level denominator available; all five chapters and both appendices are below any measurable level (library has no record attributed to ch5, app1 or app2 tables beyond "not read" notes). Next lever: someone with access to the 1998 printing records its section/exercise counts (locators only).

Limits: heading scan is a lower bound for definitions/examples; exercise 2.2 not matched by the scan. Cache PDF is under ignored sources/cache/ and not redistributed.
