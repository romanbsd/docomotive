# Conversion research and per-book findings

## Accessibility and final packaging regression

The accessibility changes were compared with clean builds of HEAD `1bf9758` using the same cached inputs. *The Natural Mind* changed eleven EPUB members. The stylesheet underlines links, navigation identifies the table of contents, the package identifies its language, access modes, features, and pagination source, and eight chapters add semantics and source-page names to their notes landmarks. *For the Letter Kills* changed three members, its stylesheet, navigation and package metadata, for the same reasons. Removing those markup and styling additions reproduces the baseline EPUB member contents byte for byte. The full plain-text exports, source coverage, note links, backlinks, and figure inventories match HEAD in both cases. The previously saved regression hashes show other differences on HEAD itself and were kept as historical baselines.

*The Invisible Landscape* opts into lossless line-art PNG repacking before the EPUB is hashed and validated. Its cached acceptance case verifies exact figure destinations, both reported block quotations, all three footnote calls and backlinks, the part divider, and the ten appendix facsimiles.

## Current result

Input: 242 scanned PDF pages, SHA-256 `8d5a7f67e67a73c39d0d0b0cb8be42c3eb6a6304b07239122760e31bd757c0f2`. The filename's 2012 refers to the scan/catalog record; the source copyright page gives 1972. The EPUB metadata follows the printed book.

The profile retains 14 sections: nine chapters, acknowledgments, afterword, works cited, suggested reading, index. There are 225 original-page anchors. Blank/duplicate/divider pages are accounted for in `config/book.json`; printed contents are replaced by linked navigation. All-page contact sheets were inspected for layout roles. The book contains no interior diagrams or photographs; its original cover, back cover and publisher emblem are retained rather than adding invented illustrations.

The pipeline detects recurring headers statistically, then uses limited profile fallbacks for remaining short margin artifacts. On this book it found 12 recurring header groups and 215 consistent numbered footers. Header variant clustering is seeded by frequent text, with no transitive fuzzy chaining; robust median/MAD limits vertical outliers. Odd/even concentration selects recurrence opportunities. Beta(1,1) posterior intervals describe recurrence within an observed span; they are **not calibrated probabilities of header correctness**. Unique titles and short chapter-opening text still require separate treatment.

Detected engine disagreements were inspected in cropped scan montages. The current overlay contains 75 source-checked replacement rules, including several whole-line repairs and accented names. Two damaged glyph cases required contextual inference and are marked in their reasons. Automatic multiple-witness changes and dehyphenation have separate audit event types. Printed typos have a separate seven-item editorial overlay (six spelling repairs and one line-wrap punctuation repair). These counts are rules/events, not a character error rate or proofreading completeness score.

## Citation typography follow-up

PDF 35 (printed 27) contains superscript citations 2 and 3 after “about” and the Huxley quotation. Both digits survived OCR, but the original profile did not enable PDF typography transfer. Its hidden OCR layer also falsely flags ordinary words as superscripts, so wholesale style transfer would be unsafe. The shared opt-in `recover_pdf_numeric_superscripts` requires aligned text, a smaller source glyph and a raised baseline. Exact digits receive superscript styling; ambiguous OCR glyphs require agreement from repeated local Tesseract crop readings with no competing numeric reading. Small crop retries reduce interference from adjacent punctuation. Evidence and engine fingerprints are cached for reproducibility.

Source inspection confirms 21 recovered superscripts, including 4 on PDF 43 and 5 and 6 on PDF 44. Nine required glyph repairs; these and one duplicated footer-marker prefix repair are the only corrected-row text changes against the previous accepted edition. Other repairs, prose and source-row counts are unchanged. This does not establish complete citation recovery, and the initial typography pass did not link numeric bibliography citations to Works Cited.

The shared opt-in `link_symbol_footnotes` links a unique body symbol to a unique same-page footnote symbol and returns to that exact marker. Seventeen asterisk notes now have these links, including PDF 42, 55 and 56. PDF 56's extra OCR `°` before `*` is removed only because two aligned witnesses agree on a single asterisk. Six ambiguous or unrecognized page groups (PDF 67, 107, 112, 152, 201 and 206) retain the existing page-group navigation and are recorded in `apparatus-analysis.json`. No page, phrase or coordinate override was added for these fixes.

Both EPUB editions were rebuilt. Rendered excerpts confirm raised numeric markers, asterisk links and note backlinks at every reported location. Validation passes 176 unit tests, Black, whitespace checks and EPUBCheck for both editions with zero errors or warnings. All nine other book cases match unchanged baselines. Independent builds match both published Natural Mind editions; only their two reviewed baselines were updated. Regression paths now follow the PDFs moved to `input/`.

### Chapter-grouped Works Cited links

The reported PDF 53 citation after “normal” persons was styled but had no hyperlink: the profile had not declared Works Cited as numbered apparatus. Source pages 223–226 show nine chapter groups with respectively 2, 6, 6, 8, 4, 6, 9, 3 and 1 entries (45 total). Those source-specific facts now configure the existing shared endnote linker; no new page-specific linking code or text override is needed. All 21 recovered numeric superscripts link to the correct chapter-qualified entry, with backlinks to their exact body markers. Reused numbers in different chapters remain distinct. A generic regression covers that separation, repeated citations and unrecovered-marker chapter fallbacks.

The 24 remaining bibliography entries have chapter-level access and return links, not invented inline references. Missing recovered body markers by chapter are:

| Chapter | Numbers lacking recovered inline markers |
| --- | --- |
| 1 | 1 |
| 2 | 1 |
| 3 | 2, 4, 6 |
| 4 | 4, 5, 6, 7 |
| 5 | 1, 3, 4 |
| 6 | 1, 4, 5, 6 |
| 7 | 4, 6, 7, 8, 9 |
| 8 | 1, 2, 3 |

The apparatus report distinguishes 21 `superscript_links` from 24 `chapter_links`; `unlinked_endnotes: []` means all targets have navigation, not that every printed body marker has been recovered. Both editions preserve the corrected source rows, canonical block text and coverage counts from the previous build. Package inspection verifies PDF 53's marker targets the Cohen, Hirshhorn and Frosch chromosomal-damage entry and returns to the exact citation. EPUBCheck is clean for both; chapter-qualified links and exact backlink destinations were inspected.

### Machine research for missing inline markers

The user identified chapter 1 note 1 after “both heterosexual and homosexual”, chapter 2 note 1 after “repertory”, and chapter 3 note 2 after 1969. In this file the first passage is on PDF 18 (printed 10), despite the reported page 17. The hidden PDF layer contains the first and third digits but does not flag them as raised; line OCR retained them without typography. The “repertory” glyph is in the PDF layer but absent from the selected line OCR. These examples require looking at pixels rather than trusting source-font flags alone.

The existing variable-width pixel detector's fixed threshold of 200 converted this scan's beige paper into nearly solid black. Local experiments confirmed no components or baseline were recoverable. A separate opt-in research stage now normalizes scan contrast before reusing the shared glyph geometry, local Tesseract and source-text placement helpers. It inventories missing chapter-local labels and scans only rows between known neighboring citations. Thin serif 1s receive additional unwhitelisted tight single-character readings. Repeated modes are correlated observations, not independent engines. Consistent readings, unique placement and increasing chapter order are all required; a missing number alone is never sufficient. Source punctuation is retained, so the curly closing quote on PDF 18 is not flattened by the line witness.

The initial pass recovered 19 of the 24 missing markers without remote models. All 19 were checked against scan crops. Three already had the right digit in OCR and only gained superscript/link handling; 16 rows received marker-only character repairs or insertions. No ordinary wording or punctuation changed. At that checkpoint, both editions had 40 numeric citation links and five chapter-level fallbacks among 45 Works Cited entries, plus the existing 17 linked asterisk notes. At that checkpoint, missing inline markers were chapter 3 note 4, chapter 4 notes 5 and 7, chapter 5 note 3, and chapter 8 note 3. That initial chapter 8 search encountered both a plausible numeric glyph and a true footnote asterisk with misleading OCR readings; neither was automatically accepted. `missing-endnote-review.html` shows candidate crops and readings, including rejected observations.

Validation passes 187 tests, including synthetic beige-paper/narrow-glyph geometry, exact year anchoring, punctuation preservation, chapter resets, cache replay, missing/contradictory readings, duplicate placements, existing-link protection and detached-fragment accounting. The canonical-text rendering check now excludes generated backlink labels while still comparing source text. Both EPUBs pass EPUBCheck without errors or warnings; exact marker positions and backlink targets for the three reported examples pass package inspection. Independent cached builds match both published editions, only their baselines change, and all nine earlier book cases remain unchanged.

The five user-located remaining markers are PDF 70→4 (after “Natural History”), 101→5, 103→7, 115→3 and 201→3. Cached PP-OCRv4 correctly retained all five digits; cached Apple Vision omitted four or read symbols, so this is evidence about these frozen runs rather than an engine-wide accuracy claim. Contrast normalization closed the openings in tiny 3/5 glyphs, while a title followed by a parenthesis failed the punctuation guard. PDF 103's 7 was a closing quote in selected OCR.

Shared recovery now corroborates the exact word gap against existing extraction caches and retries the original grayscale glyph. Two agreeing raw reads suffice; one raw read additionally requires two normalized reads and an independent engine. Conflicting raw numeric reads still abstain. The title-parenthesis path masks the observed glyph and reinserts it at its measured position before matching the cached witness. A closing quote can become a digit only with this source/cross-engine evidence. Positive asterisk readings reject a competing footnote candidate without treating silence as rejection. All five source lines were visually checked; only their marker tokens change relative to the 40-link checkpoint.

Both rebuilt editions contain all 45 exact numeric citation links with backlinks and zero chapter-level citation fallbacks. Disambiguating PDF 201 also permits its real asterisk footnote to link, bringing symbol links to 18. No book-specific phrase/page/coordinate override, new OCR model or remote request was needed. The review HTML exposes raw grayscale readings and corroborating engine rows alongside source crops. Validation now passes 191 tests, Black checks 47 Python files, and both EPUBs pass EPUBCheck with zero errors or warnings. All nine earlier book cases match unchanged baselines.

### Shared evidence and chapter-wide research alignment

The initial scanned-note selector already used chapter-wide increasing paths. Its confidence scale now comes from a shared `MarkerEvidence` adapter, retaining its previous decisions. Missing-citation research uses that representation and a separate conservative application policy: consistent measured glyph reads remain mandatory, while deterministic dynamic programming jointly evaluates competing observed placements. Each proposed assignment is compared with the best path excluding it; the required margin of 3 exceeds a single adjacency bonus of 2. Missing labels remain missing unless pixels supplied a reading. Alternatives from the same glyph, overlapping source crops and overlapping text edits cannot coexist.

Anchor bounds now use only existing markers present in every longest nondecreasing anchor sequence. Tied/conflicting or out-of-range anchors remain unchanged and are explicitly quarantined; unaffected chapter regions can still be researched. Reports retain unplaced/rejected regions as well as successful candidates, with evidence rejection reasons and sequence margins. Cache fingerprints cover extraction helpers separately from selection semantics. Synthetic tests compare scores and exclusion margins with exhaustive enumeration, and cover duplicate placements, contradictory readings, missing labels, overlapping edits/crops, repeated anchors and anchor conflicts. These scores are hand-set heuristics, not calibrated probabilities; adaptive typography, unified geometric placement and held-out crop evaluation remain further work. Validation passes 203 tests and Black checks 49 Python files. Both Natural Mind editions retain exactly the previous EPUB, corrected text, canonical model and coverage, including 45 numeric citation links and 18 symbol links. All nine earlier cases match unchanged baselines; both EPUBs pass EPUBCheck without errors or warnings.

A further safety pass addresses nonadjacent glyph reuse: adjacent edge checks alone could admit alternatives from one physical glyph separated by another marker. Connected duplicate-crop groups with inconsistent text positions are now quarantined before alignment, and the cached compatibility graph is reused for exclusion checks. Rejected OCR alternatives cannot supply evidence or adjacency bonuses; unresolved numeric competitors remain blockers rather than disappearing from the audit. Repeated consistent raw readings of another digit reject normalized-only options, while mixed noisy retries preserve the existing conservative fallback. The shared adapter also retains legacy `retry_readings`. Synthetic regressions cover nonadjacent/transitive collisions, rejected sequence bridges and raw-versus-normalized contradictions. The expanded suite passes 206 tests; both Natural Mind editions and their research JSON/HTML replay exactly against independent builds, retaining all 45 numeric links. Both EPUBs pass EPUBCheck without errors or warnings.

### Retry placement caching and performance telemetry

`scanned-note-placements` now caches complete verified text placements, including empty results, separately from glyph-reading retries. Cache keys include source PDF and page, row text/box, complete retry readings/box, Python/OCR/traineddata/image-library versions and placement/render helper semantics. Errors are not cached, and mismatched cache envelopes fail closed. Build-local LRU reuse retains two grayscale pages, 128 line OCR results keyed by pixels/options/backend and eight merged engine-page row sets; mutable results are isolated from callers.

`performance.json` records total and named-stage timings plus scoped OCR/render/cache counters. It is intentionally excluded from deterministic snapshots. Times can overlap for nested calls, and OCR/render counters cover the shared scanned-note primitive and marker resources rather than every backend or exported review/figure crop. Telemetry wrappers preserve extraction-helper introspection.

| Case | Initial cache-populating marker OCR calls | Fully warm marker OCR calls | Warm placement cache hits | Initial / warm build seconds |
|---|---:|---:|---:|---:|
| Natural Mind | 289 | 0 | 0 | 99.2 / 62.5 |
| Natural Mind reading edition | 262 | 0 | 0 | 81.1 / 57.5 |
| A Feeling for the Organism | 10 | 0 | 8 | 39.2 / 39.1 |
| Organism reading edition | 10 | 0 | 8 | 39.4 / 35.6 |
| Daimonic Reality | 365 | 0 | 251 | 73.0 / 4.7 |

A final Natural Mind timing breakdown attributes 41.3 of 62.5 seconds to PDF numeric-superscript attachment, while missing-marker research takes 0.26 seconds and cache preflight 0.15 seconds. This identifies source-PDF superscript matching as a separate next optimization target.

These are observed runs, not a controlled speed benchmark; machine load and first-run cache population differ. The operation counts demonstrate the avoided work. All five final published builds have zero retry-placement cache misses. Validation passes 214 tests; all 11 initial regression cases and all five affected warm cases match unchanged book baselines. Published EPUBs, corrected rows, canonical models and source coverage match their independent warm outputs. Tests cover successful and empty cache replay, source/page/row/readings/runtime invalidation, failures and malformed envelopes, eviction, changed engine files, mutation isolation and build-scope telemetry.

### PDF superscript attachment optimization

Profiling the first 50 Natural Mind pages with assembled corrected rows took 12.75 seconds: two `get_text("dict")` calls per page consumed 6.95 seconds, while scanning every span for every matched prose line performed roughly 800,000 point-containment checks. The extraction unnecessarily serialized scanned-page images.

Attachment now performs one text-only extraction, shares its data with native row reconstruction, and skips span geometry when the matched source line has no numeric superscript candidate. The same 50-page profiling pass takes 0.78 seconds. Existing callers of native extraction retain their default behavior through an optional keyword argument. No matching, geometry or OCR acceptance threshold changed.

Published source/reading builds observed attachment times of 3.06/4.65 seconds and total times of 29.68/35.42 seconds; the prior source build measured 41.34/62.52 seconds. These timings include variable machine load and concurrent regression work, so they are observations rather than a controlled benchmark. Both published editions match their independent regression outputs, including corrected rows, models, coverage and EPUB bytes. A new embedded-image fixture verifies identical extracted text/offsets/font geometry and a single extraction per attachment call. All 215 tests and all 11 book regressions pass against unchanged baselines (`work/regression/run-vsbosnns/report.json`). Both published Natural Mind editions pass EPUBCheck with no errors or warnings.

### Scanned illustration paper cleanup and compact JPEG export

*A Feeling for the Organism* opts into the shared `figure_cleanup: "white"` pass. All 18 reviewed illustrations are monochrome (four sparse diagrams and fourteen photographs); `figure_color_mode: "grayscale"` records that source fact without book-specific pixel rules. The [figure review](../output/feeling-organism/figure-cleanup/index.html) retains originals and final exports; a refreshed eighteen-image contact sheet is in `work/feeling-organism/cleanup-final-contact.jpg`. Original cropped pixels and normalized RGB lossless PNG masters remain in that external review folder. Neither audit copy is embedded in the EPUB. Processing starts from decoded source crop pixels and performs a single final JPEG encode, without intermediate compression/decompression.

The paper estimator samples light exposed borders, rejects strongly colored/dark backgrounds, and robustly fits a coarse quadratic illumination field. Dense regions are conservatively protected as photographs; low-contrast dense artwork does not become blank paper. Narrow exposed margins can use lower-dimensional fits. Normalization preserves gray strokes continuously instead of binarizing them. Independent checks assert exact protected photo pixels in lossless masters; final grayscale/JPEG export is evaluated separately. Automatic grayscale selection requires neutral pixels everywhere (at most two channel levels of spread), so even a small colored mark prevents it. Tinted scans require a reviewed monochrome profile fact; this classifier does not infer artwork semantics.

Lossless PNG exports initially produced roughly 26 MiB EPUBs. JPEG quality 95 slightly reduced faint-stroke contrast on two diagrams; quality 98 for line art and 95 for photographs passed the independent contrast gate. Optimized progressive encoding reduced the eighteen RGB assets from 9,587,801 to 9,166,844 bytes (4.39%), with identical decoded pixels for every image. Grayscale further reduced those assets to 7,917,984 bytes (13.62%); both EPUB editions are about 8.28 MiB. Color removal is intentional and distinct from JPEG error. Maximum measured JPEG luminance RMSE is 1.742 gray levels; diagram local-contrast retention is 99.82–99.92% under the documented diagnostic. These metrics complement source/image review rather than proving complete semantic preservation.

Both edition verifiers check all eighteen packaged assets against their review exports and compare text, canonical structure, notes, coverage and non-image ZIP members with the pre-cleanup builds. No package text members changed. Both final EPUBs pass EPUBCheck without errors or warnings. Synthetic checks cover faint strokes, protected halftones, narrow margins, colored marks, low-contrast dense regions, unsafe fits, source immutability, deterministic encoding, retained originals and verifier failure reports. All 226 unit tests pass and Black is clean. The previous nine unaffected book cases retain unchanged accepted baselines (`work/regression/run-8jyd4a_1/report.json`); only the two reviewed Organism image baselines change. Both isolated Organism rebuilds match the delivered snapshots exactly and pass another byte-identical replay (`work/regression/run-qw2wanfr/report.json`).

### Pixel-backed italic verse recovery

The Einstein epigraph on PDF 139 (printed 107) was preserved as a two-line verse block, but fresh OCR had no emphasis spans and the hidden PDF font labels were regular. The source scan visibly italicizes the quotation and keeps its credit upright. A shared opt-in `recover_scan_italics` pass now measures glyph slant directly in existing verse regions. It does not contain an author, phrase, page, or coordinate whitelist; the book's existing verse-region facts determine the bounded research scope.

The detector crops at 400 dpi, separates connected glyphs, and tries 33 horizontal shears from -0.4 to +0.4. Vertical projection concentration estimates stem direction. At least eight usable glyphs and two upright surrounding prose lines are required; a page-reference lean over 0.1 is uncertain. At least 80% of glyphs must support a relative shear of 0.14 and a concentration gain of 1.12. Comments explain these empirical conservative guards. Mixed/short/low-contrast lines abstain; whole-line emphasis is appended without replacing existing spans or changing wording. Measurements and source crop methods are retained in `corrections-applied.json` as `scan-italic-evidence`.

The Einstein line passes with 88% supporting glyphs, while its upright credit has no supporting votes. The same general pass recovers both italic Pascal lines on PDF 229 (printed 197), with approximately 97% and 93% support; its short credit abstains. Both scans were visually checked. Exactly three OCR rows gain `em` spans, producing changes in two XHTML chapter members per edition. Removing those emphasis tags reproduces the earlier XHTML bytes exactly. Text, note apparatus, coverage, image assets, metadata and model structure remain unchanged. Exact publisher font-family recovery for author credits is not attempted.

Validation passes 231 tests, including roman/bold/sans negative controls, mixed styles, insufficient glyphs/contrast, uncertain page reference, opt-in scope and preservation of existing spans and credits. Both delivered EPUBs pass EPUBCheck with zero errors/warnings; all eighteen figure verifications still pass. Nine earlier book cases pass unchanged (`work/regression/run-kctq9um5/report.json`); both reviewed Organism snapshots match independent rebuilds byte-for-byte (`work/regression/run-72d8afrz/report.json`). Only those two typography baselines were updated. Browser visual preview was unavailable because the browser URL policy disallows local file URLs; validation used source scan images, synthetic raster fixtures and exact generated XHTML comparisons instead.

### Conditional chapter-end note navigation

The renderer previously inserted “Notes for this chapter” immediately after every configured chapter heading under chapter-reference mode, even when every inline reference had been recovered. Navigation now follows the linker's actual chapter-start fallback backlinks. Fully linked chapters have no extra shortcut; chapters with missing markers retain a shortcut after their body and footnotes. Stable chapter-start anchors and every inline/backlink target remain unchanged.

Both Organism editions remove exactly thirteen redundant links while preserving all 157 inline references. Package comparison against the pre-change builds finds only those removed paragraphs; canonical models, corrected rows, notes, coverage, images and metadata are byte-identical. The Natural Mind also has complete inline references. Daimonic Reality still has 73 unlocated references across 21 chapters, so those chapters need end-of-chapter navigation. Regression coverage checks repeated note numbers, repeated citations, missing markers in one chapter, fully linked neighboring chapters, and disabled fallback mode.

All five affected published EPUBs pass EPUBCheck with no errors/warnings. Both Organism editions retain all eighteen passing figure checks, and the 231-test suite passes. All eleven cached book snapshots match the reviewed baselines after exactly five navigation-only baseline updates. Six unaffected cases pass unchanged; the affected cases preserve all non-navigation package bytes and canonical content (`work/regression/run-rc7i3dm1/report.json`, with expected pre-acceptance navigation differences; final review in `work/chapter-navigation-verification.json`). Both delivered Organism packages match their independent replay snapshots exactly. The other affected published editions were refreshed from those reviewed isolated outputs.

## OCR experiment

Ground truth comprises three visually transcribed excerpts, 1,854 normalized characters in total. Evaluation normalizes whitespace, typographic apostrophes/dashes and line-end hyphenation; it does not score italics, reading-order fidelity beyond these regions, page structure or semantic typography. Sample selection is exploratory and too small for a whole-book estimate.

| Sample (PDF page) | Embedded OCR CER | Vision CER | PP-OCRv4 mobile CER | Tesseract CER | OCRmyPDF CER |
|---|---:|---:|---:|---:|---:|
| Body paragraph (21), 460 chars | 0% | 0% | 0% | 0% | 0% |
| Permissions (4), 514 chars | 0.195% | 22.763% | 2.140% | 0.195% | 0.195% |
| Small footnote (32), 880 chars | 0% | 0.114% | 0.568% | 0% | 0.227% |

Vision's permissions failure included omitted lines. Tesseract was chosen for body text after these samples and disagreement inspection. Vision handled separated bibliography numbers and index typography better in inspected examples. These are book-specific observations, not a global ranking of engines. Deskew/clean through OCRmyPDF did not improve the three samples sufficiently to replace direct Tesseract. The embedded layer is surprisingly useful and should always be evaluated before discarding it.

Raw evidence: `output/ocr-benchmark.json`, `config/ocr-benchmark.json`, and cached per-page OCR. `scripts/benchmark.py` is deliberately a benchmark-specific harness; it is not the generic pipeline entry point.

## Correction experiment and policy

The implemented lexical stage combines the LibreOffice US-English Hunspell dictionary, Spylls affix lookup, SymSpell candidate generation/split suggestions, and frequency filtering. A protected lexicon preserves historical vocabulary such as “marihuana,” culturally specific names and technical terms. It currently yields 99 source-edition / 92 reading-edition distinct rare-word proposals, many legitimate words or compounds. Dictionaries do not establish that a token is wrong.

Scan inspection found literal printed typos including “adminster,” “anixous,” “ambivalance,” “experiencd,” and “nineteeth.” It also found a printed `experi-` / `ience` split. Preserve these in a diplomatic transcription; apply an explicit editorial overlay in a reading edition. Both outputs are generated and all seven editorial substitutions have occurrence preconditions and audit records. Accented “epená” misread as “epend” is an actual OCR correction. Whole-word overlays prevent corrupting “dependence.”

The approved five-question [TypeSafe Choice](https://docs.typesafe.ai/primitives/choice) experiment used `jev-1.13.0`, 2,226 input tokens and 245 output tokens. It chose administer, ambivalence, anxious, experienced and nineteenth with reported confidence 0.69–0.80. It is useful evidence for lexical ranking, not proof of source transcription; no reliability or calibration estimate can be drawn from five examples. Exact request and response are in `output/jev-proposals.json`. The [API contract](https://docs.typesafe.ai/api) is integrated without placing credentials in artifacts. No general generative model rewrote book prose.

Recommended correction cascade:

1. Normalize Unicode and OCR geometry; retain original text, boxes, source hashes and engine outputs.
2. Recover paragraph/line boundaries before spell checking; distinguish end-of-line hyphens from lexical compounds.
3. Propose token replacements from witnesses, confusion classes and lexicons; protect rare names and historical spelling.
4. Rank candidates with context and optional local language models; abstain on small margins or conflicting evidence.
5. Review against cropped scans. Record printed typos separately from OCR errors, and store exact preconditions.
6. Use remote classification or an OpenAI-compatible model only for unresolved proposals, with pinned model, cached requests, bounded options, provenance and no direct mutation.

## Tested versus future work

| Tool / method | Status here | Next useful experiment |
|---|---|---|
| Tesseract 5.5.3 English | All 242 pages, direct TSV; selected body primary | Alternative traineddata, PSM by region, confidence calibration |
| Apple Vision revision 3 | All 242 pages, accurate local OCR | Independent platform/version rerun; layout-aware crop sensitivity |
| Paddle PP-OCRv4 through RapidOCR 3.9.2 / ONNX | All 242 pages, mobile English CPU | PP-OCRv5/server recognition on held-out difficult regions; not equivalent to testing the full PaddleOCR document stack |
| OCRmyPDF 17.13.0 | Three pages, deskew + clean, sidecar-only | Skewed/noisy scans; ablate deskew and cleaning independently |
| pdf-craft 0.2.1 | Installed implementation inspected, not run end to end | Isolated compatible environment and small comparative fixture; do not confuse installed version with current GitHub code |
| Marker / Docling | Not installed or tested | Isolated environments; benchmark layout/footnotes/figure extraction, not just Markdown appearance |
| Hunspell / Spylls + SymSpell | Implemented proposal stage and dictionaries | OCR confusion costs, names/domain lexicons, frequency threshold ablation |
| KenLM | Optional adapter implemented; no model installed or evaluated | Pin a licensed independent corpus/model; compare context ranking against frequency baseline; prevent training/test leakage |
| LanguageTool | Local-server adapter implemented; not exercised | Rule allowlist for OCR errors; measure overcorrection on historical prose |
| Morfologik | Not integrated or tested | Use through LanguageTool where appropriate; evaluate inflection support on a multilingual corpus |
| SciPy statistics | Recurrence Beta intervals and robust geometry implemented | Annotated header/footer precision/recall; clustering with page-dependent translations; held-out-book validation |
| jev / TypeSafe Choice | One approved cached five-question experiment | Blinded mixed set of valid rare terms, OCR errors and printed typos; abstention calibration |
| OpenAI-compatible LLM | Not used | Final fallback only, candidate-bound edits and replayable responses |

Relevant primary projects: [pdf-craft](https://github.com/oomol-lab/pdf-craft), [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR), [RapidOCR](https://github.com/RapidAI/RapidOCR), [Tesseract](https://tesseract-ocr.github.io/), [OCRmyPDF](https://ocrmypdf.readthedocs.io/), [Marker](https://github.com/datalab-to/marker), [Docling](https://github.com/docling-project/docling), [SymSpell](https://github.com/wolfgarbe/SymSpell), [LanguageTool](https://github.com/languagetool-org/languagetool), [KenLM](https://github.com/kpu/kenlm), [Morfologik](https://github.com/morfologik/morfologik-stemming), [EPUBCheck](https://github.com/w3c/epubcheck).

## Validation and remaining limits

EPUBCheck and internal XML/link checks are quality gates, not content correctness proofs. Twenty-seven regression tests cover lost high body text, chapter-opening cutoffs, horizontal OCR ordering, hanging index entries, compound hyphens, recurring margins, note continuation, generated links, malformed jev choices, ISBN checksums, wrong-edition rejection, XML-safe metadata and copyright-scan exclusion, canonical cross-page text, source coverage, overlay preconditions, diagnostic geometry and whole-book vocabulary signals. The EPUB ZIP uses stable ordering, compression and timestamps. Repeat builds from the same cached OCR/profile/runtime are byte-compared; fresh inference or different rendering/library/runtime versions are outside that guarantee.

Offline HTML/CSS renders were inspected at a narrow reading width for title, chapters, bibliography and index. This caught merged index entries and a clipped emblem, both repaired. WeasyPrint is a layout proxy, not an EPUB reading-system compatibility test. Browser preview was unavailable because localhost navigation was blocked. Actual Apple Books/Kobo/Kindle rendering and accessibility review remain unverified.

The prototype does not yet fully recover inline italics, superscript bibliography citations, all quotation block styles or exact individual footnote-symbol links. Notes link by original page group. Chapter/page roles, note regions and exceptional cutoffs are curated. The figure extraction path is source-preserving but has not been evaluated on a diagram-rich book. A zero disagreement queue is not full proofreading; lexical proposals and unanimous OCR mistakes can remain. End-of-line dehyphenation now uses one shared lexical policy, including twelve scan-verified rare joins; ambiguous joins can still require review.

Next milestone: a stratified, independently transcribed evaluation set with pages containing footnotes, columns, figures, italics, skew, damage and rare vocabulary from several books. Measure character/word error rates, paragraph and reading-order errors, header/footer false removals, note/figure completeness, and correction precision/recall separately. Compare a frozen baseline against each preprocessing, OCR and correction change, with source-review workload and false-edit counts. Only then promote learned/Bayesian layout classifiers or language-model rankers into automatic decisions.

## ISBN and cover enrichment

Free [Open Library edition-by-ISBN endpoints](https://openlibrary.org/dev/docs/api/books) and the [Covers API](https://openlibrary.org/dev/docs/api/covers) were exercised. The legacy batch Books endpoint returned 404 in this environment; edition JSON succeeded. A keyless Google Books fallback probe returned HTTP 429/quota unavailable, so Google is not a working integration here. The implementation uses the successful Open Library endpoint and caches exact response bytes.

The [1972 edition record](https://openlibrary.org/books/OL4919777M) matches the ISBNs in the [exact scan's source metadata](https://archive.org/metadata/naturalmindneww00weil). The paperbound ISBN resolves to a distinct April 1973 record, retained separately. Source-verified metadata remains authoritative for title and author. API enrichment supplies subjects, classifications and library identifiers without silently merging editions.

Cover checks were useful: ISBN 0395139368 returned a tiny title page rather than the cover; the paperback cover returned 404; the work-level cover depicted a revised edition. The [exact-source cover download](https://archive.org/services/img/naturalmindneww00weil) matches the blue scan cover, but is only 180 × 278. It is embedded as a supplementary source-cover reference, while the higher-resolution scanned image is the main cover. Image dimensions, format, checksum, URL, acceptance reason and source records are retained. The copyright scan and its facsimile page/link were removed at the user's request; only checked reflow text remains.

## Assembly and statistical review

The canonical book model now holds assembled paragraph/note text and character spans linked to source row IDs and bounding boxes. Rendering and lexical review consume that model. Page-break spans are annotations at character offsets; note references are attached to complete paragraphs, preventing links from splitting joined words. A coverage ledger rejects dropped or duplicated retained OCR rows.

Whole-book statistics run only after assembly. Smoothed chapter IDF is `ln((N+1)/(chapter_df+1))+1`, with body footnotes counted in their chapter and references/index counted separately. The report records token counts, block/page/chapter spread, case forms, maximum chapter TF-IDF and approximate enrichment against wordfreq's language prior. A zero background Zipf value is marked censored, not treated as proven absence. One-edit competing book spellings (including transpositions) raise review priority. Dispersed rare terms are proposed for scan-backed protection; neither high IDF nor repetition automatically changes the book or its dictionary.

The offline proofreading sheet combines these statistics with source crops and OCR witnesses. Browser decisions can be exported; they are not silently applied. This cheaply consolidates review evidence, but does not detect every real-word substitution or establish a full-book error rate. Optional KenLM and LanguageTool integrations remain unevaluated.

## Second benchmark: Shamanic Trance in Modern Kabbalah

Source: Jonathan Garb, University of Chicago Press, 2011; ISBN-13 9780226282077. Input: 288-page publisher PDF, SHA-256 `41b6ceef0f3eb6ad5cac685fc6dc1881ed9c9d35a83f6d9fcc3921c5bfd04cc4`. Source metadata and selectable font spans establish a native-text input, so no OCR or model inference is needed. Only the two cover pages contain images; no drawing objects or interior diagrams occur in this PDF.

The separate `config/shamanic-trance` profile maps dedication, preface, six chapters, epilogue, appendix, notes, bibliography and index. Native extraction preserves italic/bold/superscript ranges, normalizes nonprinting control characters and ligatures, and treats encoded discretionary hyphens explicitly. Source-rendered review confirmed ten rare intraword wraps and nine tracked headings. The shared lexical join policy was corrected after discovering that Hunspell accepts artificial hyphen compounds such as `friend-ship`; dictionary acceptance alone no longer proves a lexical hyphen.

The retained-row ledger passes for 12,163 body rows and four on-page footnote rows; 324 selected rows are explicitly excluded as margin/title material. All 745 numbered endnotes appear in complete per-section sequences, match 745 superscript references and have backlinks. Citation numbers at hanging content margins are kept inside their note, rather than incorrectly becoming new note entries. Index page/note references route to unique individual notes; ambiguous source references retain a page target. Full-model rendering checks verify every canonical block's text, excluding navigation annotations.

Whole-book analysis counts 103,487 narrative and attributed-endnote tokens across nine sections; bibliography, index and dedication are separate from narrative statistics. The review queue contains 1,609 rare lexical groups and four repeated-word diagnostics, mostly reflecting multilingual scholarly names/titles rather than demonstrated errors. There are 415 evidence-based proposals for vocabulary protection, never automatic dictionary additions. No whole-book proofreading accuracy estimate is claimed. Native typography support does not establish full italics recovery for scanned PDFs, and visual QA uses an offline rendering proxy rather than a physical EPUB reader.

Validation commands are the profile-specific pipeline command in README, `python -m unittest discover -s tests -v`, and `python -m black --check .`. The suite now has 36 tests, including native encoding and style spans, endnote sequencing, bidirectional links, transliteration tokenization, index note/range targets, source-chapter statistical attribution and native corpus rendering. Both original benchmark editions were also rebuilt and passed EPUBCheck after the shared changes.

## Native scholarly article: Letter Kills

The third input is `For_the_Letter_Kills_but_the_Spirit_Giv.pdf`, SHA-256 `d6b2a44e168adde1670c4d776f43007538369a0528beea71098eca38cde084a9`. It is a 24-page publisher PDF, with no interior raster images. Native extraction avoids OCR. The profile is `config/letter-kills/book.json`; artifacts live in `output/letter-kills`.

This case exposed opaque font names whose PDF flags omit italics, a small note marker without the superscript flag, rotated download watermarks, a heading with mixed-size punctuation, normal first-line-indented endnotes, a funding note attached to the title, and a quotation continued across pages. Reusable profile options resolve these cases without title-specific code branches. Exact correction overlays now update inline offsets, preventing a diacritic replacement from moving later note anchors. `Zość żydowska` and German umlauts were checked against rendered source pages; printed spelling is preserved even when it appears mistaken. The German line wrap `reli-giösen` uses reviewed join vocabulary. A profile-declared typography normalization restores 86 printed dashes extracted as double hyphens, retaining the original strings in the audit. Source-internal `re-form` supplies evidence for retaining that lexical hyphen.

The article has 89 sequential endnotes and 89 linked references, including the title reference; every note has a return link. Source coverage maps all 977 retained rows once and classifies 30 rows as excluded. The 24 rotated watermarks are separately audited before row grouping. A deterministic SVG title cover supports sources without cover artwork; chapter section anchors provide a nested EPUB 3 contents list. Crossref enrichment accepts DOI-only sources, verifies author/title identity including a profile-declared title footnote suffix, and retains source and final-journal dates separately. Cached public metadata is the only remote input; no remote inference is used.

Whole-article analysis runs after assembly, including notes attributed to the article. There is only one IDF document: all occurring narrative terms have the same chapter IDF, so it offers no discrimination for this input. Page spread, recurrence, edit-distance alternatives and the approximate general-language prior remain useful review signals. The offline review contains 136 lexical groups and zero additional structural diagnostics; neither figure is a proofreading error count. Printed errors remain separate from extraction corrections.

Validation includes exact rendered XHTML/canonical text comparisons, strict note sequences and target checks, source-row coverage, regression tests, a byte-identical repeat build, Black, and EPUBCheck. Cover, title, opening text and endnotes were visually inspected with a WeasyPrint/PyMuPDF rendering proxy; this does not replace testing on actual EPUB reading devices.

## Scanned illustrated biography: A Feeling for the Organism

The fourth input is a 276-page scan, SHA-256 `59448237b057bd8b96cf9c5e33b50f6b43efc6e0123e170158984319b48f1a6a`. All pages were processed locally at 300 dpi with Tesseract, Apple Vision and RapidOCR's Paddle PP-OCRv4 English recognizer. Embedded OCR was also retained as a witness. Source inspection favored Vision for this highlighted scan; lower lexical review counts support triage but are not a word-error-rate measurement. No remote model was used for the initial conversion; a later approved Jev citation-context experiment returned uncertain without editing the book.

The seven index pages exposed the cost of a guessed gutter: a 0.52 split clipped initial letters in the right column. Measuring actual text bounds yielded a reviewed 0.485 split; all three engines were rerun for those pages. Explicit blank-page exclusions prevent bleed-through entering the canonical text. Consecutive quotation lines with matching indentation now assemble into paragraphs, and a checked cross-page continuation restores `analo- / gous`. A scan mark after `ap-` required a source-checked punctuation correction before normal dehyphenation could restore `approach`.

A reusable figure module extracts 18 photographs and diagrams with normalized profile coordinates, preserves captions separately, and audits image hashes and insertion positions. Visual inspection of crops caught clipped labels in the mitosis, corn life-cycle and breakage-fusion-bridge diagrams. Figure interiors are excluded from OCR text, avoiding duplicated diagram labels. Glossary entry labels define 87 independent paragraphs and italic spans; entry boundaries also prevent a new entry merging with the previous page's definition.

All 157 notes pass per-section sequence checks. The scan does not provide reliable inline superscript recovery, so navigation explicitly links chapters to their notes and notes back to chapters. This is a documented compromise, not reconstructed inline reference evidence. The supplied 1000 × 1500 cover supersedes a matching but smaller online image. ISBN API responses contain misspelled title, publisher and conflicting dates; exact source-reviewed overrides preserve raw cached records while retaining the scan's 2003 edition identity.

Seven exact OCR corrections and eleven separately recorded printed-typo corrections were verified against source crops. Examples of actual printed mistakes include `aminc`, `physican`, `chromsomes`, and a duplicated `was` across pages. Independent OCR agreement can therefore support a wrong printed spelling: it does not justify silently treating that spelling as an OCR error. The reading edition applies the editorial overlay; the default edition preserves those printed forms. Whole-book vocabulary analysis and source-linked review run after assembly. Unreviewed suggestions remain suggestions.

Validation checks source-row coverage, canonical text against rendered XHTML, figure inventory, glossary boundaries, strict note sequences, EPUBCheck, repeat-build bytes and the 48-test regression suite. Visual QA uses decoded UTF-8 XHTML through a WeasyPrint/PyMuPDF proxy; feeding XHTML as a filename without explicit decoding caused mojibake in the proxy, while the EPUB bytes were correct. This proxy does not establish behavior in actual EPUB readers, nor does the review queue establish complete proofreading.

Final artifact checks passed for both editions: 8,124 retained body rows mapped exactly once, 502 explicitly excluded rows, 18 figures, 157 endnotes and no orphan notes. Both EPUBs have zero EPUBCheck errors/warnings and byte-identical cached repeat builds. The source-spelling review contains 182 lexical groups and ten diagnostics; the reading-edition review contains 174 groups and eight diagnostics. Black and all 48 tests pass. The native Garb book and Huss article were also rebuilt to separate regression directories to check the shared assembly changes.

Source-layout follow-up: on PDF page 20 (printed xviii), scan skew displaced the left margin enough to misclassify “Kimber Award…” as a paragraph opening. A source-checked cross-page continuation now joins it to page 19's “chosen for the”. The following Marcus Rhoades passage is explicitly classified as a quotation. The profile disables first-line indentation inside block quotations; the default renderer behavior for previous books is unchanged. A regression checks the continuation and quotation role, and another checks profile-specific quotation indentation (49 tests total).

The page-20 override was subsequently removed in favor of generic inference. `scripts/paragraph_layout.py` fits deterministic robust left/right margin envelopes from long body rows. Indentation is measured relative to the sloping margin at each line's vertical coordinate; a sustained inset run needs evidence at both edges before becoming a quotation. This recovers the unindented page continuation and quotation without matching “Kimber Award” or page 20. Quotation first-line indentation is carried by inferred block evidence, rather than a book-wide styling switch. Sparse or unstable pages fall back; native fonts and hanging reference/index layouts retain the existing path. Models, fallback reasons and inferred quote row IDs are audited. The 54-test suite includes synthetic skewed pages, ordinary paragraph indentation, rejection of one-sided insets, sparse-page fallback, and native/reference exclusions.

On this scan, 191 page-column fits are accepted and 26 fall back; 25 blocks are classified as quotations. A sample contact sheet was compared to the scan's inset text, including the reported passage. Compared with the previous assembled text, the only additional wording change is restoration of `under- / standing` to `understanding`. All retained source rows remain covered exactly once. The native book/article rebuilds are byte-identical to their earlier regression outputs. Both Natural Mind editions retain identical text and coverage; paragraph segmentation can improve under the generic scan model, so byte identity is not claimed for those OCR books. The new AGENTS.md rule requires general pipeline fixes and regression checks, with source-specific evidence retained in profiles only where needed.


## Per-book build recipes and follow-up evidence

### The Natural Mind

The current reading copy is [the corrected EPUB](../output/reading-edition/the-natural-mind-corrected.epub). The [source-spelling edition](../output/the-natural-mind.epub) preserves six verified printed typos and one source line-wrap punctuation artifact. Both preserve the original cover, publisher emblem, back cover, verse, bibliography and index; the scanned book has no interior diagrams. The copyright text is reflowed without embedding the copyright-page scan. Continued footnotes are grouped and linked from their original pages. Index numbers link back to the text.

Primary body OCR is Tesseract. References/index use Vision. Paddle PP-OCRv4 through RapidOCR and the embedded OCR are witnesses. All three fresh engines were run over all 242 pages; the embedded layer is a fourth comparison source. OCRmyPDF was tested on three selected pages, not the whole book.

For this scan, Open Library and the exact Internet Archive source record identify the 1972 edition, ISBN-10 **0395139368**, ISBN-13 **9780395139363**. The printed paperbound ISBN is retained as a related print identifier, rather than merging its 1973 edition record into this one. EPUB metadata includes full title, author/author sort/role, language, publisher, publication date, rights, description/note when available, 15 topical subjects, Library of Congress/Dewey classifications, LCCN, OCLC, Open Library ID, print extent/place and source links. Unsupported or absent fields are left absent; no synopsis or edition facts are invented.

The matching blue cover was downloaded from the exact source item and embedded as `downloaded-cover.jpg` with a supplementary non-linear cover page. Its 180 × 278 resolution is lower than the scan, so the 1048 × 1620 scanned cover remains the main cover. A future visually approved JPEG at least 300 pixels on its short edge replaces the main cover automatically. The original ISBN API image was rejected for main-cover use: it is a 128 × 187 title-page thumbnail. A work-level cover from a revised edition was also rejected. No copyright-page scan is included.

The five-candidate experiment was explicitly approved and executed. All five proposed the expected lexical replacements; all five were actually printed typos, established by scan inspection. This illustrates why lexical plausibility alone cannot establish an OCR error. The default source-spelling edition preserves them; `--editorial` applies the separately recorded source-verified editorial overlay. No OpenAI-compatible fallback was used.

## Shamanic Trance in Modern Kabbalah

[The EPUB](../output/shamanic-trance/shamanic-trance.epub) is built from `Shamanic trance.pdf` with its own profile and output directory:

```sh
.venv/bin/python scripts/pipeline.py 'Shamanic trance.pdf' \
  --profile config/shamanic-trance/book.json \
  --work work/shamanic-trance --output output/shamanic-trance
```

This input is a publisher PDF with native text. Its profile selects `text_source: native`, so the pipeline extracts text, geometry and font spans locally without OCR. It preserves italics, bold headings, superscript references, quotations and the two-column index. The book has no interior figures; its original cover and back cover are retained. The downloaded matching ISBN cover is embedded as a source reference. Open Library supplies edition metadata for ISBN-13 9780226282077, with checked author/title/publisher identity and cached provenance.

All 745 numbered endnotes have individual links and backlinks. Endnote sequence checks fail on gaps, duplicates or references without targets. Index references link to individual notes where the source page/number identifies one unambiguously, otherwise to the printed page. Notes contribute vocabulary evidence to their source chapter; bibliography and index counts remain separate. Unicode modifier letters in transliterations such as `Baʿal` and `Peʿamim` stay within their words.

Ten rare line-wrap joins and nine tracked-heading normalizations were inspected against the source. Hunspell's ability to accept arbitrary hyphen compounds no longer overrides a supported joined spelling. Native publisher text can supply a single complete in-book spelling as join evidence; OCR still requires recurrence. All transformations retain source-row mappings and audit records. The [proofreading sheet](../output/shamanic-trance/proofreading-review.html) is offline and uses lazy image loading; it is large because of the scholarly vocabulary and source crops. Proposals remain unverified until reviewed, and no remote model was used for this book.

## For the Letter Kills, but the Spirit Gives Life

[The EPUB](../output/letter-kills/letter-kills.epub) converts the 24-page Boaz Huss advance article locally:

```sh
.venv/bin/python scripts/pipeline.py For_the_Letter_Kills_but_the_Spirit_Giv.pdf \
  --profile config/letter-kills/book.json \
  --work work/letter-kills --output output/letter-kills
```

The source has native text and no interior images or cover artwork. A deterministic typographic SVG cover replaces the absent cover. The EPUB retains the abstract, section navigation, quotations, inline italics, original page anchors and all 89 numbered endnotes, with backlinks including the title's funding note. Copyright is reflowed; publisher download watermarks are excluded before geometric row merging.

Free Crossref DOI metadata is checked against the profile's author/title and cached with checksums. Run `scripts/metadata.py --profile config/letter-kills/book.json --cache work/letter-kills/metadata/cache --offline` to replay enrichment, or omit `--offline` to fetch an uncached response. Metadata distinguishes the 2020 advance article from the final journal publication and pagination. No ISBN is invented. The title's printed spelling “Mysticim” and other printed mistakes are retained; seven source-checked diacritic corrections restore extraction errors. German `reli-giösen` is joined using reviewed vocabulary; source-supported `re-form` remains hyphenated.

The [offline proofreading sheet](../output/letter-kills/proofreading-review.html) contains 136 lexical review groups. This single article is one IDF document, so chapter IDF cannot distinguish terms here; recurrence, page spread and the language-frequency prior still supply review evidence. A successful source-row coverage check and EPUBCheck do not establish complete proofreading or reader-device compatibility.

## A Feeling for the Organism

[The reading edition](../output/feeling-organism/reading-edition/feeling-organism-corrected.epub) converts the 276-page scanned Evelyn Fox Keller book. [The source-spelling edition](../output/feeling-organism/feeling-organism.epub) retains verified printed mistakes; both correct verified OCR errors.

```sh
.venv/bin/python scripts/pipeline.py 'A feeling for the Organism.pdf' \
  --profile config/feeling-organism/book.json \
  --work work/feeling-organism --output output/feeling-organism
# Reuse complete OCR caches and apply the reviewed printed-typo overlay.
.venv/bin/python scripts/pipeline.py 'A feeling for the Organism.pdf' \
  --profile config/feeling-organism/book.json \
  --work work/feeling-organism --output output/feeling-organism/reading-edition \
  --skip-extraction --editorial
```

Local Apple Vision is the selected OCR source, with Tesseract and RapidOCR/Paddle witnesses. The book includes 18 source-cropped photographs and diagrams, reflowed captions, 87 italicized glossary labels, a two-column source index reflowed into reading order, and 157 sequential endnotes. Scan-based recovery supplies individual superscript links and return links for confidently located references. Unresolved references retain chapter-level navigation; `scanned-endnote-analysis.json` lists the missing numbers and uncertain candidates.

The supplied 1000 × 1500 JPEG is the cover. ISBN-13 **9780805074581** corresponds to ISBN-10 **0805074589**. Free ISBN APIs provide cached metadata, but the scan identifies the 2003 Owl Books edition; conflicting API dates and title/publisher errors remain in provenance, with explicit source-reviewed overrides. No copyright-page image is included.

Reusable profile additions include checked local covers, normalized figure crops, blank-page exclusions, glossary entry boundaries, continuous indented quotation lines, explicit cross-page continuation preconditions, and chapter-level endnote navigation. The [offline proofreading sheet](../output/feeling-organism/reading-edition/proofreading-review.html) retains uncertain lexical and structural proposals for review. Complete inline italics recovery and complete proofreading remain limitations. A separately approved Jev citation-context experiment returned `uncertain`; it made no book edits.

`recover_scanned_endnotes` enables a shared local recovery pass for configured endnote chapters. It detects small raised glyphs in 400-dpi scan pixels, estimates the skewed prose baseline, and recognizes isolated crops with three Tesseract segmentation modes. Character boxes and matched neighboring words locate the reference in the corrected text, including markers confused with quotes or letters. An increasing-sequence model spans each complete chapter and resets at its boundary; it ranks alternative readings against the expected endnotes, rejects tied or conflicting assignments, and never supplies digits without a crop reading. Subscripts and ordinary numbers are excluded geometrically, and punctuation checks protect mathematical superscripts. Detection evidence is cached by source, OCR version, algorithm and corrected rows; changing heuristic comments or sequence scores does not require OCR again. Thresholds and fallback rules are explained in `scripts/scanned_notes.py` and covered by synthetic and artifact regressions. The feature is opt-in, so earlier profiles keep their existing extraction behavior.

Scanned prose now uses a shared deterministic margin model: robust Theil–Sen slopes compensate for scan skew, and sustained symmetric insets supply block-quotation evidence. It runs on ordinary OCR prose columns after exclusions; native typography, hanging references, verse and reviewed paragraph margins retain their existing paths. Insufficient or unstable geometry falls back conservatively. `corrections-applied.json` records margin models, fallback reasons and source row IDs for inferred quotation runs. No title, page number or phrase is part of the detector.

The margin model distinguishes occasional paragraph-first-line indents from a quotation's stable inset. `recover_scan_font_metrics` optionally aligns hidden PDF text with fresh OCR and transfers glyph sizes only; it does not infer the original font family. Sustained smaller quote measurements yield relative EPUB font sizes. This requires a source with usable hidden-text geometry; absent or inconsistent evidence leaves the default size.

`scripts/jev_notes.py` prepares bounded citation-location questions for references whose crop digits agree but whose chapter sequence is ambiguous. It offers only existing OCR-backed locations plus `uncertain`; order conflicts and unlocated numbers are excluded. Responses are pinned to `jev-1.13.0`, validated and cached through the same client as lexical ranking. Results remain review proposals; AI confidence alone cannot establish scan fidelity or authorize a text edit. Jev accepts text rather than images, so digit recognition still requires local OCR or visual review.

The [visual note-review sheet](../output/feeling-organism/note-review.html) shows source scan crops, enlarged markers, paragraph context, matching Jev results and missing numbers by chapter. Regenerate it with `scripts/note_review.py PDF --profile PROFILE --input OUTPUT_DIRECTORY --output REVIEW.html`; it is self-contained and offline.

Chapter-order conflicts and ties now trigger a cached tight-crop retry using single-character segmentation, two scales, and nearest/smooth resampling. Newly read alternatives are ranked with the chapter sequence; common glyph confusions such as 6/8 carry a smaller relative penalty than unrelated substitutions. These are documented heuristic scores, not calibrated probabilities. A counter never supplies a digit without a new crop reading. This resolved PDF pages 84→6, 91→8, 128→9 and 178→5 locally, raising inline recovery to 136/157 after the complete-marker crop repair also resolved PDF 220→12. All five source-located review candidates are now resolved; the remaining 21 references lack a detected candidate. The earlier Jev duplicate-8 experiment is historical evidence of an OCR failure, not an outstanding ambiguity after retry.

```sh
.venv/bin/python scripts/jev_notes.py --profile config/feeling-organism/book.json \
  --input output/feeling-organism --output output/feeling-organism/jev-note-request-preview.json --dry-run
# Once the exact excerpt payload is approved, omit --dry-run to obtain cached proposals.
```

## Pharmako/Poeia

[Corrected reading edition](../output/pharmako-poeia/reading-edition/pharmako-poeia-corrected.epub) and [source-spelling edition](../output/pharmako-poeia/pharmako-poeia.epub) convert the supplied 256-page Dale Pendell scan. The scanned copyright page identifies the **1995 first edition**, despite the filename's 1994. ISBN-10 **1562790692**, ISBN-13 **9781562790691**. Gary Snyder is credited for the foreword using the EPUB contributor role, rather than as a coauthor. Free Open Library metadata and the matching downloaded cover are cached for offline rebuilding. Copyright is checked reflow text, with no copyright-page image.

```sh
.venv/bin/python scripts/pipeline.py \
  'input/Dale Pendell, Gary Snyder - Pharmako_Poeia_ Plant Powers, Poisons, and Herbcraft-Mercury House (1994).pdf' \
  --profile config/pharmako-poeia/book.json --work work/pharmako-poeia \
  --output output/pharmako-poeia --skip-extraction
# Reading edition additionally corrects five scan-verified printed mistakes.
.venv/bin/python scripts/pipeline.py \
  'input/Dale Pendell, Gary Snyder - Pharmako_Poeia_ Plant Powers, Poisons, and Herbcraft-Mercury House (1994).pdf' \
  --profile config/pharmako-poeia/book.json --work work/pharmako-poeia \
  --output output/pharmako-poeia/reading-edition --skip-extraction --editorial
```

All pages have local Apple Vision, Tesseract and RapidOCR/Paddle caches. Vision supplies the primary text. The book has 54 navigable sections, 110 reviewed artwork crops (including original contents, marginal symbols, woodcuts and separate Chinese ideograms), glossary entry boundaries, and an explicit map of irregular printed pagination. The **source is incomplete**: it ends at glossary page 247 and lacks the references and credits listed in its own contents. Printed numbers also jump over pages 28, 98, 116, 144, 154, 210 and 240; their contents are not inferred. An edition note and metadata record these limitations.

Generic improvements mask raw artwork OCR before horizontal line merging; preserve image-only page anchors; transfer inline styles only where fresh OCR agrees with PDF text and geometry; recognize short ragged verse and alternating indents; and preserve stanza gaps. Small-cap label/value rows and hanging italic field labels retain their entry boundaries. `recover_pdf_typography` is opt-in after verifying the hidden text's font evidence. `recover_ocr_regions` is also opt-in: tall garbled rows are replaced only when two fresh engines independently agree on each separate line, geometry matches, and adjacent retained rows would not be duplicated. Earlier profiles retain their extraction settings. `source_relative_figures` scales artwork from reviewed source proportions, with narrow ornaments floating beside the text.

Artwork extraction prefers the original raster when exactly one full-page scan covers the crop with a verified unrotated transform and no visible text overlaps it. Visible reconstructed captions and labels require page rendering. Profile-reviewed font/size/pattern exclusions suppress only verified spurious overlay glyphs, without modifying source images; removal evidence is recorded. Ambiguous placements and vector pages also fall back to rendering. Candidate image bounds still require scan review: disconnected components can be separate illustrations with intervening prose, and OCR text masks can erase parts of drawings.

The offline [proofreading sheet](../output/pharmako-poeia/reading-edition/proofreading-review.html) and JSON retain uncertain spellings, scientific terms and OCR disagreements. Source-checked OCR overlays and reviewed vocabulary are scoped to the profile; editorial spelling changes remain a separate edition. Automated recovery and sampled visual checks are not complete proofreading. Reproduction uses pinned tools, source/config/code hashes, checksum-verified cached metadata and complete OCR caches; fresh OCR across different tool or OS versions is not guaranteed byte-identical.


## Quotation and superscript follow-up

The quotation on PDF pages 196–197 beginning “As the summer passed” contains two paragraphs with first-line indentation and smaller serif text. The shared margin detector had rejected its deeper first lines, splitting the passage into four ordinary paragraphs. Stable quote margins now allow occasional paragraph indents; aligned hidden-text glyph measurements yield 90% and 92% relative type sizes for the two paragraphs. No original font-family identity is inferred. Both editions preserve the note-22 link at the quotation end. Earlier-book comparison against the same profiles/caches and HEAD shared modules produced identical EPUB bytes for all four prior books after guarding against an overly broad labeled-prose match.

A separately approved Jev request compared two candidate locations for note 8 and returned uncertain. Subsequent source inspection showed that the earlier location was actually 6: the purported duplicate was an OCR error. Chapter sequence initially considered only digits already recognized and could not request additional observations. Sequence conflicts now trigger tight-crop local retries. A documented visual-confusion prior favors similar digits (for example, 6/8) over unrelated substitutions, without supplying an unread digit. At PDF 220, the initial connected-component detector captured only the 1 of 12; the 2 was split into smaller fragments. A bounded search for adjacent raised components followed by tight trimming recovered the complete number, and fresh character placement removed the phantom asterisk from the earlier OCR witness.

At the tight-crop checkpoint, verified locations were PDF 84→6, 91→8, 128→9, 178→5, and 220→12. Inline recovery was 136/157; all five located candidates are resolved and 21 expected references remain unlocated, with chapter-level navigation retained. The [visual marker review sheet](../output/feeling-organism/note-review.html) retains the original OCR readings, retry readings and scan crops so these decisions remain inspectable. Jev is unnecessary for these five cases after local recovery.


## Short-line and omitted-marker follow-up

Source review identified Preface note 3 after “as yet only dimly understood” on PDF 21 and note 6 after “on” on PDF 23. The first lay outside the OCR right edge. The second followed only two body letters; the local height estimate mistook the note digit for body text, and the minimum line-length filter excluded the row. Detection now searches beyond the OCR right edge and borrows a cap-height estimate from nearby longer lines in the same column for short rows, keeping the current row’s baseline. Search clearance is trimmed before whole-line OCR: leaving it wide had changed recognition enough to lose two previously recovered markers.

Chapter 1 note 9 on PDF 40 and note 11 on PDF 42 were geometrically detected but discarded because the initial modes read them as letters/punctuation. Tight single-character retries supply actual numeric alternatives before sequence selection. The sequence resolves the weak 8/9 readings at note 9 using its neighbors, and the source-supported 11 is linked within the existing smaller block quotation. No book/page/phrase override was added.

This pass recovers 150/157 inline references: all six Preface and all sixteen Chapter 1 notes are linked. It adds fourteen verified locations relative to the 136-reference checkpoint. Scan crops were inspected for the added markers, and existing note links were retained. Seven expected references remain unlocated: Chapter 3 note 7, Chapter 4 notes 8 and 11, Chapter 5 note 1, Chapter 8 note 3, Chapter 10 note 28 and Chapter 11 note 3. One additional weak pixel candidate on PDF 20 remains rejected by chapter order; it is not a recovered reference. Updated inclusive search ranges are in [the review sheet](../output/feeling-organism/note-review.html) and [JSON](../output/feeling-organism/missing-reference-ranges.json). Earlier profiles do not enable scan-note recovery.

### Final seven source-located references: 157/157

The user located Chapter 3 note 7 (PDF 85), Chapter 4 notes 8 and 11 (PDF 106 and 107), Chapter 5 note 1 (PDF 111), Chapter 8 note 3 (PDF 161), Chapter 10 note 28 (PDF 199), and Chapter 11 note 3 (PDF 206). All seven now recover through shared logic with local OCR; no page/phrase/coordinate marker override or Jev request was needed.

The references after 1920 and 1953 needed four-digit year anchors: the prior placement guard treated those year digits as unrelated numeric material inside the edit gap. The unpunctuated Hopkins reference needs a matched capitalized name and following word, with no original prose letters in the replacement gap. The tiny final lines `it.` and `lished.` were recognized more accurately after masking the observed raised glyph, recognizing the prose alone and reinserting only the crop-read number. Baseline-relative vertical masking reduces neighboring-line noise.

PDF 111's blurry digit was fragmented by the original dark-ink threshold. Tall overlapping crops now receive a bounded contrast pass; a tight single-character mode reads 1 and chapter order supports it. PDF 161 had a confident, garbled two-line row duplicating the preceding quotation line and absorbing the line ending at note 3. The existing optional region recovery now retains matching neighbors once and restores the missing line using independent OCR evidence. Where one fresh engine adds a single digit-confusion token, exact embedded/fresh lexical agreement corroborates the other reading; prose substitutions are rejected. Enabling this shared region-recovery option made the old `itseld` manual correction obsolete, so its stale precondition was removed from the profile.

Both EPUB editions now contain all 157 inline references and backlinks. The missing-reference table is empty. Two extra pixel candidates remain rejected by chapter order and visible in the review sheet; they are not missing notes. Source-row coverage and canonical/rendered text checks pass. EPUBCheck reports zero errors and warnings for both editions, and all 102 tests and Black checks pass. Same-profile/cache comparisons using the previous OCR module confirm byte-identical EPUBs and unchanged canonical models, corrected rows and coverage for The Natural Mind, Shamanic Trance, For the Letter Kills, and Pharmako/Poeia; comparison evidence is in `work/feeling-organism/seven-backward-compatibility.json`.

A repeat build of the source edition is byte-identical; its hashes are recorded in `work/feeling-organism/seven-repeat-verification.json`.

## Note-crop binarization experiment

After committing input-integrity and review-binding work, a local benchmark compared six threshold paths on eleven difficult Organism markers and eleven adjacent prose controls. The manifest in `tests/binarization-cases.json` fixes the source checksum, row geometry, complete marker boxes and neighboring cap-height hints. Original inputs and a deterministic faded/uneven derivative are separate conditions. The 22 original crops were visually inspected; some crops retain neighboring-line fragments, deliberately exposing the detector to realistic noise. All OCR ran locally with the existing Tesseract model; no new dependency or external request was required.

Run `.venv/bin/python scripts/binarization_experiment.py`. The [visual comparison](../work/binarization-experiment/review.html) and [raw report](../work/binarization-experiment/report.json) retain 264 method/sample observations, crop hashes, model/tool/code provenance and reusable recognition caches. The current path preserves grayscale recognition except for its existing tall/faint binary fallback. Otsu uses a histogram threshold; Sauvola uses local mean/variance with k=0.2, R=127.5 and fixed 61/91-pixel windows. These settings follow the documented [threshold formulas](https://scikit-image.org/docs/stable/api/skimage.filters.html#skimage.filters.threshold_sauvola); they are experimental settings, not a fitted production policy.

Each cell below is original / synthetically faded. “Expected read” means the expected number occurs among raw OCR alternatives at a detected region covering at least 60% of the annotated full marker. It is an optimistic observation measure, not a selected or accepted reference. Controls contain no annotated marker on their selected prose row. Extra numeric regions count raw candidates outside the target, including noise in positive crops.

| Method | Full marker detected / 11 | Expected read / 11 | Controls with numeric candidates / 11 | Extra numeric regions |
|---|---:|---:|---:|---:|
| Current path | 10 / 0 | 7 / 0 | 0 / 0 | 2 / 0 |
| Fixed 150 | 9 / 0 | 9 / 0 | 0 / 0 | 2 / 0 |
| Fixed 180 | 11 / 1 | 9 / 1 | 0 / 2 | 1 / 3 |
| Otsu | 11 / 10 | 10 / 9 | 0 / 0 | 1 / 1 |
| Sauvola 61 | 3 / 3 | 3 / 2 | 0 / 0 | 0 / 0 |
| Sauvola 91 | 3 / 3 | 2 / 3 | 0 / 0 | 0 / 0 |

Otsu supplied the correct alternatives for the original 9 on PDF 128 and 5 on PDF 178, and found the complete 12 on PDF 220 where the baseline region covers only its first digit. It still read the original PDF 84 marker as 8 rather than 6. Under synthetic fading it failed to read the blurry PDF 111 digit 1 and fragmented PDF 220's 12. The original PDF 111 crop still produced an extra numeric noise region. Sauvola's tested settings lost many real markers, so it is not a useful default on this sample.

The existing production pipeline already recovers all 157 references through tight retries, placement and chapter sequence; this benchmark deliberately omits those steps. It does not demonstrate a further production coverage gain. One selected book and eleven negative controls are insufficient to estimate false acceptance reliably, and synthetic fading is not evidence from another scan. Keep production defaults unchanged. The next useful experiment is a larger independently annotated set across books/type scales, followed by a bounded Otsu retry comparison through full placement/sequence checks and the seven-case regression gate.

Verification: 128 tests pass, Black is clean and all eleven complete marker boxes lie within their source crops. Cached replay reproduces the report and visual sheet byte-for-byte. This research-only change does not rebuild or alter published EPUBs; the seven-case production regression passed before commit `3ec72d2`.

## Native textbook: The Skilled Helper

The supplied `input/Gerard Egan Robert J. Reese - The Skilled Helper (2019, Cengage Learning).pdf` is a 452-page publisher-native PDF, SHA-256 `b0895556f39a537c409e5006554b7dc134389e0d33fcb123470ac4ccf321ac1d`. Its title/copyright pages identify Gerard Egan and Robert J. Reese, the eleventh edition, copyright 2019, print year 2018 and ISBN 9781305865716. The [publisher record](https://www.cengage.com/c/new-edition/9781305865716/) gives publication 2018-03-20; that publication date is kept distinct from the copyright year. [Open Library's exact ISBN edition](https://openlibrary.org/books/OL30358841M) supplies both authors, identifiers, classification, subjects and a downloaded cover. Its 480-page print count conflicts with the supplied PDF's 452 pages ending at printed 432; the discrepancy is recorded without inventing missing material. The source itself warns of potentially suppressed third-party/media content.

```sh
.venv/bin/python scripts/metadata.py --profile config/skilled-helper/book.json \
  --cache work/skilled-helper/metadata/cache --offline
.venv/bin/python scripts/pipeline.py \
  'input/Gerard Egan Robert J. Reese - The Skilled Helper (2019, Cengage Learning).pdf' \
  --profile config/skilled-helper/book.json --work work/skilled-helper \
  --output output/skilled-helper
.venv/bin/python scripts/regression.py --book skilled-helper
```

The [EPUB](../output/skilled-helper/skilled-helper.epub) contains twenty navigable divisions: the introductory model, preface/dedication, guide, three part divisions, eleven chapters, references and two indexes. Native PDF bookmarks seed the main chapter boundaries after removing control padding. Original contents are replaced by EPUB navigation. The MindTap advertisement and repeated publisher footers are omitted; title and copyright information are reflowable. Roman front matter and the body offset (PDF 21 = printed 1) retain original page links. The unnumbered introductory model has an explicit nonnumeric page label. No copyright-page image is included.

Ten diagrams are preserved as visually reviewed, 300-dpi source crops: the front model and Figures 1.1, 2.1–2.4, 8.1, 9.1, 10.1 and 11.1. Caption text remains reflowable. Crops were enlarged after visual review found that a six-point caption clearance clipped lower arrows/bullets; the final boundary leaves one point before the caption's text box. Masking native labels before row merging prevents artwork labels from absorbing nearby prose. A checked 956×1368 source cover remains primary; the downloaded, visually matching 345×500 ISBN cover is included as a source reference. Both authors appear as EPUB creators and on the title page. The source LCCN 2017962286 supplements the otherwise missing API field through an explicit checked override.

Generic opt-in layout improvements preserve multi-span numbered/bulleted items and their hanging wraps, tightly wrapped native headings, smaller example text and child-index indentation. Mixed-size bold headings with positioned learning-objective labels remain headings even when synthetic separator spaces lack font tags. Lists preserve their actual source markers; current rendering uses hanging paragraphs, with semantic nested list markup and uncertain cross-page continuations left for further work. Examples become smaller indented block quotations; their original shaded panels and font-family identity are not reproduced.

Whole-book proofreading exposed a substantial configuration error: a single 0.53 gutter split interleaved bibliography columns on even pages, producing false repeated-word candidates such as “New New” and “and and.” Source geometry confirmed mirrored gutters, about 0.45 on even PDF pages and 0.53 on odd pages. Correcting those source facts restores independent references and reduces structural diagnostics from seventeen to fifteen. This demonstrates why post-assembly checks are useful even for native text. The remaining diagnostics include grammatical repeats, run-in labels followed by the same word, and the source brand Time2Track; none is silently rewritten. The [offline proofreading sheet](../output/skilled-helper/proofreading-review.html) retains 534 lexical review groups and fifteen diagnostics. References and indexes are excluded from chapter-IDF statistics. No OCR, Jev or LLM upload was needed.

Validation covers retained-row mapping, canonical/rendered text, internal links, repeatable EPUB packaging, focused layout tests and EPUBCheck. Sampled rendering reviewed learning objectives, wrapped headings, examples, figures, bibliography columns and the actual linked subject index. Automated checks and these samples do not establish complete proofreading or compatibility with every EPUB reader. The book now has its own regression case and independently replayed baseline; earlier-book baselines remain unchanged.

Verification: 134 tests pass, Black and `git diff --check` are clean, and EPUBCheck reports zero errors/warnings. All seven earlier edition cases pass unchanged (`work/regression/run-j7ks3upm/report.json`); the new case passes an independent replay (`work/regression/run-6sg01bwu/report.json`). A final focused Letter Kills replay also checks the existing DOI metadata branch. The final published package matches the isolated replay byte-for-byte.
## Scanned narrative: Wizard of the Upper Amazon

The supplied 215-page scan has a 203-page main text/appendix and a poor reconstructed text layer. PDF 1 is the jacket cover; PDF 11 and 12 are distinct South America overview and travel-route maps. A publisher title page is absent. The contents on PDF 10 agree with all 16 narrative chapter openings and the appendix. Printed body page numbers are PDF page minus ten. Foreword, acknowledgments, both maps and author biographies are retained as reading sections; the barely readable front and back jacket flaps were later omitted at user request; source contents are replaced by EPUB navigation. Copyright is checked reflowable text, with no copyright scan.

The scan states copyright 1971 and First Edition. The matching public Open Library edition is [OL2561783M](https://openlibrary.org/books/OL2561783M), published by Atheneum with 203 numbered pages and no ISBN. Kingsport Press is the printer, not the publisher. Later editions have different publishers, introductory material and ISBNs. The checked source copyright page prints LCCN 73–139314, which differs from the catalog record; the profile records this discrepancy and retains the source value. The edition-specific cover endpoint returned no cover. The user later explicitly selected `input/wizard of the upper amazon.jpg` as replacement reading-cover artwork (its checksum is frozen in the profile). This replacement does not establish the source edition or change its metadata; no later edition's ISBN is assigned.

A source defect emerged during OCR disagreement review: visible reconstructed PDF words overlap the original scan, producing doubled letters. Comparing PDF 78's rendered final word with its embedded image confirms the original reads “above” clearly. Every source page places one upright dominant scan (1291 × 2243 pixels). The generic `scan_raster_only` mode therefore supplies original pixels to Tesseract, Apple Vision and English PP-OCRv4/RapidOCR, and crops illustrations from those pixels. The first rendered-page OCR experiment remains in its separate cache. Scan pixel mode and extraction helper hashes bind the new caches, so they cannot silently be mixed with the original experiment.

The new `source_diagnostics.py` samples opening leaves and evenly spaced pages. It requires substantial painted text over a page scan and compares scan-only versus composed renders at identical placement, resolution and luminance thresholds. Added dark ink is evidence of visible reconstruction; hidden OCR or text occluded by the scan alone is insufficient. The Wizard sample flags eight pages. A native-text Kabbalah comparison returns no sampled overlay evidence, and synthetic tests cover damaged overlays, hidden/occluded text, genuine captions and ambiguous multiple scans. This diagnostic warns and records evidence; it does not silently discard possible real annotations.

The appendix's indole ring and amine side-chain diagrams, chemical subscripts and surrounding explanatory paragraph are preserved as one checked image; prose before and after it remains reflowable. Both maps use checked source-image regions. The former jacket-flap facsimiles are omitted at user request. Three asterisk footnotes occur on PDF 33, 42 and 47. Chapter-body cutoffs exclude decorative branch frames, and the foreword library stamp is excluded. Book facts and source-checked overlays live in `config/wizard-upper-amazon`; all new detection and metadata behavior is shared code.

All three OCR engines were rerun locally on original scan pixels. The hybrid selection uses Vision for front matter, chapter openings and the author biography, with Tesseract elsewhere; RapidOCR and the old PDF layer remain comparison witnesses. Source inspection resolved 86 initially disputed lines: 75 required corrections, eight retained the primary reading and three were running headers. Two additional source-checked corrections repair a line-end v/y confusion and the author's birth year, printed as 1913 but read as 1918 by both Vision and Tesseract. Agreement between two engines is therefore not proof of accuracy. The original source crop and the other two witnesses corroborate 1913.

Whole-book proofreading preserves printed errors such as “approachd,” “omnious” and “subleties” in this faithful edition, while retaining optional editorial proposals. Indigenous names and historical botanical spellings are source-checked protected terms. The offline review retains 135 lexical groups and eight structural diagnostics; a resolved OCR disagreement queue does not establish complete proofreading. Original inline italic typography is not fully recovered from this reconstructed, uniformly tagged PDF layer.

```sh
.venv/bin/python scripts/pipeline.py \
  'input/Manuel Córdova-Ríos_ F. Bruce Lamb - Wizard of the Upper Amazon-Kingsport Press (1971).pdf' \
  --profile config/wizard-upper-amazon/book.json \
  --work work/wizard-upper-amazon --output output/wizard-upper-amazon \
  --skip-extraction
.venv/bin/python scripts/regression.py --book wizard-upper-amazon
```

Omit `--skip-extraction` to regenerate OCR caches. Replaying a complete cache requires the same source, raster mode and extraction fingerprints. The initial conversion had 23 sections, four source illustrations/facsimiles, three linked footnotes and 211 original page anchors; reviewed changes below describe the current [EPUB](../output/wizard-upper-amazon/wizard-upper-amazon.epub). The [proofreading sheet](../output/wizard-upper-amazon/proofreading-review.html) retains remaining candidates, and [source analysis](../output/wizard-upper-amazon/source-analysis.json) records the sampled overlay evidence. Validation includes 140 passing tests, all nine book regression cases, checked source-row coverage, sampled visual rendering and EPUBCheck with zero errors or warnings. Earlier accepted book baselines remain unchanged.

The initial conversion EPUB SHA-256 was `476b74d1d055b99399f47304f5caf061274b78a8b8f22cf9538207fdd255b937`; subsequent reviewed rebuilds are tracked by the regression baseline. The profile contains 77 source-checked correction rows and 83 bound review decisions. The author biography retains the original printed birth year 1913.

### Maps, exact footnote markers and inset chants

Source inspection corrected an erroneous profile exclusion: PDF 11 is the South America overview map, not a duplicate cover. The maps now share one reading section, preserving PDF 11 before PDF 12 without renumbering later chapters. The prior completeness statement has been corrected. The existing generic `link_symbol_footnotes` pass is enabled for this profile so the unique page-scoped asterisks on PDF 33, 42 and 47 can provide exact references and return links instead of fallback page links.

A shared, opt-in `infer_inset_verse` rule recognizes colon-introduced runs of at least four aligned, deeply inset, ragged lines without relying on capitalization or font flags. It preserves both chants on PDF 42 and the chants on PDF 98 and 100 as indented blocks with source line breaks. Sustained prose, drifting margins, hyphenated continuations and other columns are rejected.

The source PDF has uniformly reconstructed font tags. The optional `recover_scan_inline_italics` pass therefore measures stem lean in original pixels, relative to nearby prose controls, and aligns complete word groups using local character OCR. Each word must independently support the style; groups need at least six components, 75% support and a relative median lean of .14. Detached dots and punctuation do not vote. These thresholds are conservative heuristics, not calibrated probabilities. Rows with weak OCR alignment, missing controls or unstable skew abstain. Page scans are decoded once and each glyph's trial shears are computed once per line, using batched projections equivalent to the former whole-line calculation. A contiguous pixel-stem prefilter avoids unnecessary character OCR. Positive and negative page results bind source pixels, classified rows, helpers and OCR/runtime versions; cover and metadata changes retain these observations. No book phrases, page coordinates or term lists drive the detector. Inline typography remains incomplete; this pass is not a guarantee that every italic word is recognized.

The revised book retains both maps, links all three asterisks with exact backlinks, and preserves four chants (PDF 42: 12 and 4 lines; PDF 98: 11 lines; PDF 100: 6 lines). All 45 recovered italic spans were compared with source crops; the three user-reported phrases are fully italicized. Remaining conservative omissions include short words and parts of longer italic titles (for example, “Mind” and “Review” on PDF 213). Source prose rows and all three footnote rows are unchanged; 28 garbled OCR rows inside the restored map are removed by the existing figure mask. The supplied JPEG is embedded byte-for-byte, and Calibre bookmark metadata is preserved.

Validation passes 239 tests and EPUBCheck without errors or warnings. Cold and cached builds match in every deterministic artifact and EPUB member. The cold build took 346 seconds, including 329 seconds of inline analysis; the cached build took 17 seconds, with 0.09 seconds of inline analysis. Ten earlier books match their accepted baselines; the interrupted exploratory Wizard build is not counted as passing. Only the reviewed Wizard baseline is updated. Evidence and raw regression paths are recorded in `work/wizard-upper-amazon/final-verification.json`.

Further simplification opportunities are a single registry for profile keys and types (currently split between `common.py` and `profile_validation.py`), and separating cached glyph/character observations from style acceptance. The latter would permit threshold experiments without repeating extraction; current page caches deliberately invalidate on helper changes. These are follow-up proposals, not implemented behavior.

### Quote-mark repair, short continuations and omitted flaps

PDF 117's opening quote before “Well-made blocks” was read as an asterisk by Tesseract, while Apple Vision and PP-OCR both read a quotation mark and otherwise agree on the complete line. The lexical reconciliation pass previously ignored that punctuation disagreement. Shared OCR reconciliation now repairs a leading asterisk only with this exact two-fresh-engine evidence, allowing straight/curly double quotes but no other textual differences. Embedded OCR cannot authorize the repair; genuine apparatus stars remain unchanged. This is an audited inference, not a phrase override.

PDF 161's “you.” was incorrectly split into a separate paragraph because the fixed 0.012-page gap threshold measured the whitespace between glyph boxes. A short lowercase line has a shallower box, which inflates that apparent gap. The shared assembler checks local center-to-center pitch before interpreting short, shallow, unindented continuations as paragraph starts. It requires at least eight prose pitches, a preceding full line and spacing within 30% of the local median; explicit starts, indentation, real gaps, verse, hanging entries and native text retain their boundaries. The same rule repairs source-checked continuations on PDF 104 (“after-” / “noon.”) and PDF 131 (“any more.”). No page or wording override is used by the pipeline.

The user requested omission of the barely readable front and back jacket flaps (PDF 2 and 215). Their reading sections and figure specifications were removed from the profile, with explicit omission reasons. The EPUB now has 21 sections and retains both maps, the chemical diagram, the supplied cover, three linked footnotes and four chant blocks. The remaining image bytes are unchanged. Size falls from 2,779,806 to 1,803,887 bytes before adding preserved reader bookmarks. The proofreading sheet is regenerated with the new chapter order.

Validation passes 241 tests, Black and source-row coverage; EPUBCheck reports zero errors and warnings. All ten earlier edition cases remain byte-for-byte consistent with their accepted snapshots (`work/regression/run-m4etux_b/report.json`). Only the reviewed Wizard baseline changes. Source-row comparison permits exactly the quote correction and omitted flap pages; all other OCR rows remain identical. The reviewed semantic changes affect Apprenticeship, Indian Caucho, Legends and Assassin. Independent Wizard replay passes against the reviewed baseline (`work/regression/run-7bflilml/report.json`). Published EPUB members match the rebuild, and existing Calibre bookmark bytes are preserved. The actual XHTML paragraphs contain the corrected quotation mark and uninterrupted “another chief for you.” Evidence is recorded in `work/wizard-upper-amazon/reported-fixes-verification.json`.

## Otherworlds: annotated scan, chemical notation and skewed index

The supplied `input/David Luke - Otherworlds-Aeon Academic (2019).pdf` contains 299 scanned pages with an ABBYY FineReader 12 hidden OCR layer and no bookmarks. The source copyright page (PDF 2) identifies **David Luke, Otherworlds: Psychedelics and Exceptional Human Experience, Muswell Hill Press, London, 2017**, ISBN **9781908995148**. Its edition is corroborated by the [author's university repository](https://gala.gre.ac.uk/id/eprint/19335/). The filename's year/publisher are not reliable bibliographic evidence. Exact-ISBN Open Library enrichment supplies identifiers, subjects, classification and description, but its publisher field conflicts with the scan. A recorded source override preserves Muswell Hill Press.

The PDF omits the exterior cover. A visually checked exact-ISBN Open Library cover is frozen in `config/otherworlds/isbn-cover.jpg` (331 × 500 pixels, SHA-256 `6179c74dd7633d11dbe593f8811995b119eb65e0b26cd8c6b80a599facdbbdf5`). Copyright is transcribed into XHTML; no copyright scan is included. Original illustrations and attributions are retained, rather than generated substitutes.

All pages were recognized locally at 300 dpi using Tesseract 5.5.3, Apple Vision accurate English revision 3 and RapidOCR/Paddle PP-OCRv4 English on CPU. ABBYY is another witness. Vision produced fewer review disagreements than Tesseract in the sampled body, so it is the primary engine. The scan has no sampled reconstructed-text overlay evidence. Its multiple full-page image layers require composed-page rendering; extracting one raw layer would lose content.

The source is heavily annotated: underlining, brackets, arrows, marginal words and question marks can be mistaken for author prose. Numbered offline crop sheets in `work/otherworlds/` were compared with the print to remove verified annotation text and repair letters, citations, names and Greek beta glyphs. Printed mistakes remain in the faithful edition, including repeated words where the scan actually prints them. Hunspell/SymSpell suggestions and whole-book diagnostics remain proposals. Domain vocabulary and source-checked names have a protected-word list; recurring unknown words are not automatically trusted. No book excerpts were uploaded to Jev or an LLM.

Three optional generic behaviors were added: strict three-witness recovery of a single digit confused with a letter in a common word, restoration of fully bold aligned heading rows, and robust left-margin fitting for hanging columns. The last reuses the existing Theil–Sen estimator with its support/spread/error guards; it fixes index entries that had merged because skew moved their starts past a fixed indentation threshold. Sparse or unstable columns retain the existing fallback. `exact_row` correction preconditions also distinguish a standalone annotation mark from identical prose punctuation. Earlier profiles retain their prior behavior by default.

Page-top review caught dropped opening lines: body text begins around normalized y=.095 on ordinary pages, so the reviewed cutoff is .085. Lowering it restores the dedication opening and cross-page continuations without retaining recurrent headers. Index OCR was rerun with a .49 gutter, except PDF 295 (.525) where the left column is wider. Stale corrections and acknowledgements on changed index readings were removed before review. Reusing caches with old column geometry correctly fails preflight.

The reading order has 23 sections: front matter, two part openings, 14 chapters, afterword, references and index. Chapter 3 retains its Devin Terhune credit. There are 18 numbered illustrations, five landscape sheets of Table 1 and both sheets of Table 2. Table captions and attribution are included in the crops. Four source paragraphs (PDF 112, 167, 169 and 188) preserve receptor subtype subscripts as facsimiles because every text layer corrupts them. These paragraphs and table/figure captions do not reflow or offer searchable text; their alt text describes the role, not a complete accessible transcription. Other prose remains reflowable. This is an explicit fidelity fallback, not a solved chemical-notation recognizer.

```sh
.venv/bin/python scripts/pipeline.py \
  'input/David Luke - Otherworlds-Aeon Academic (2019).pdf' \
  --profile config/otherworlds/book.json --work work/otherworlds \
  --output output/otherworlds --skip-extraction
.venv/bin/python scripts/regression.py --book otherworlds
```

Omit `--skip-extraction` to regenerate the local OCR evidence. The source SHA-256 is `d78f1b9fb631bd72f65a6e49cd3eaea554e4b9e7a79c5077484e6c50f670e697`. The [EPUB](../output/otherworlds/otherworlds.epub), [proofreading sheet](../output/otherworlds/proofreading-review.html), [OCR disagreements](../output/otherworlds/review-queue.json) and [source coverage](../output/otherworlds/text-coverage.json) are separate deliverables. Hundreds of disagreements remain, chiefly bibliographic punctuation/names, and the spelling sheet includes legitimate technical terms. Sampled source checks and row coverage do not establish complete proofreading or guarantee that every handwritten mark was excluded.

Initial conversion validation: 147 unit tests passed; Black and whitespace checks passed. All nine earlier regression cases passed against unchanged baselines. The initial Otherworlds baseline was accepted after source/layout review, and its independent cached rebuild matched the published EPUB, canonical model, corrected rows and covered regression artifacts exactly. EPUBCheck reported zero errors or warnings. The initial EPUB SHA-256 was `40fa3f14a377095ea4bf5b28df2c06954525a024f85f616bbc04c66ea333ea4c`; the proofreading repair below supersedes that artifact.

The profile has 255 checked correction rows and 490 evidence-bound review decisions, with no unmatched decisions. Coverage accounts for 10,527 retained body rows and 469 excluded rows, and the EPUB retains 279 original-page anchors. Of 618 remaining OCR disagreements, 615 are in the references; three are an elongated quoted utterance and two index lines. The initial lexical sheet had 949 groups plus nine whole-book diagnostics. An offline 20-page rendering sample in `work/otherworlds/layout-qa.pdf` checks the initial conversion's cover, openings, verse, an inset quotation, chemical notation, references and index. It is sampled layout evidence, not a full text proofread. Additional handwritten punctuation can survive agreement among engines; the review artifacts should remain part of the delivery.

Automatic verse inference pulled the short final line of prose before Bourdillon's poem into the verse block. For this source, `infer_verse: false` uses the three checked verse ranges instead, preserving the prose tail and both poem stanzas. Other profiles retain their existing automatic inference default.

User proofreading identified five straightforward spelling errors and an unjoined `asso- / ciators`. The lexical suggestions already contained most correct targets, but the suggestion-only stage could not edit text. Full-page engines can share errors; moreover, punctuation-sensitive reconciliation treats `atter . / after ,` as a two-token replacement and misses the otherwise corroborated spelling. These are distinct recognition, reconciliation and reconstruction failures.

The shared opt-in whole-book repair now combines a noisy-character channel, bundled SymSpell unigram/bigram counts, smoothed general/book Markov transitions, and targeted 600-dpi word OCR. Book statistics are frozen before edits; missing corpus bigrams reserve unigram backoff rather than penalizing common words for absent observations. Crop positions require matching neighboring words, so a correct word elsewhere in the row cannot supply false corroboration. Local Tesseract reads `after`, `beliefs`, `amnesia`, `earlier`, and `each` in both segmentation modes. The weak amnesia/amnesty ranking additionally has matching embedded OCR. Only those five spelling edits are accepted; a `centrai → central` proposal abstains because crop geometry is ambiguous. Names, domain vocabulary and the remaining proposals stay review-only. No new dependency or external API was needed.

The generic wrap repair joins corpus-attested rare forms and overrides a paragraph flag only for a normal-margin, same-kind, same-column continuation with verified word evidence. `associators` was below the old Zipf 2 threshold and absent from Hunspell; its frequency advantage over `asso-ciators` now supports the join. The false paragraph flag arose from recovered italic typography. Its italics remain intact after reconstruction. Additional repairs remove discretionary breaks in rare technical words such as `Neoplatonism`, `visuospatial`, `automaticity` and chemical names, without changing their letters. Known hyphenated compounds still take precedence. Existing profiles keep their prior defaults.

The regenerated [review sheet](../output/otherworlds/proofreading-review.html) has 933 lexical groups and nine diagnostics; its opening disclosure shows the five accepted spelling repairs and their exact source word crops. [Lexical repair evidence](../output/otherworlds/lexical-repair.json) records all accepted/rejected eligible decisions, ranks, crop readings and resource hashes. The remaining sheet contains legitimate technical terms as well as unresolved OCR; the reduced count does not establish complete proofreading.

Repair validation: 158 unit tests pass, Black reports 44 files unchanged, and whitespace checks pass. All nine earlier books match unchanged baselines. The independently rebuilt Otherworlds EPUB, canonical model, corrected rows, source coverage and lexical audit match the published output exactly; the reviewed Otherworlds baseline now includes the lexical audit. The updated EPUB SHA-256 is `7e9afd017e3c19511a952cc6299e628c321c666e64b2e2ec45ccad244e960788`. Source-row coverage still accounts for every retained row, with 29 figures and 279 page anchors. EPUBCheck reports zero errors or warnings. The offline review HTML contains all 942 grouped records and five checksum-checked repair crops.


### Preface opening recovery

The first two body lines on PDF 17 were present in fresh OCR but excluded by the profile's chapter-opening cutoff of 0.255. The actual prose begins at approximately 0.228, below the short centered Preface heading. This omission passed the previous coverage gate because those rows had been explicitly classified as title material; coverage alone cannot prove exclusion rules are correct.

The shared boundary resolver now detects a continuous body-prose run crossing a configured title cutoff and walks upward through matching adjacent lines. At least four retained prose lines establish column-local width, height, margin and line pitch. Short headings, uppercase banners, font-size changes, separating gaps and column changes stop recovery. Sparse openings and native PDFs retain their profile boundary. The effective cutoff stays in build state and feeds assembly, lexical context and coverage consistently; no Otherworlds-specific phrase, coordinate or profile override was added. `chapter-body-boundary` audit entries record recovered source rows and measurements.

The rule recovers exactly the two missing lines, joining `prohibi- / tion` as `prohibition`. Only the first Preface paragraph and `OEBPS/chapter-04.xhtml` change; removing the restored prefix reproduces all previous package bytes. Corrected OCR rows and apparatus are byte-identical. Retained coverage rises from 10,527 to 10,529 rows, while exclusions fall from 469 to 467. All 234 tests pass, including boundary continuity and heading/font/gap/column/sparse/native negative cases. A direct boundary analysis of all eleven cached editions finds this single adjustment and no others. All ten earlier cases replay against unchanged baselines. The reviewed Otherworlds baseline alone was updated, and every generated member of its independent output matches the delivered package (`work/regression/run-tq1gb7na/report.json`, which records the expected pre-acceptance content change; final review in `work/otherworlds/chapter-opening-verification.json`). Calibre added `META-INF/calibre_bookmarks.txt` during reader review; that external reading-position metadata is preserved and excluded from the content-equivalence assertion. EPUBCheck reports zero errors or warnings.

## Daimonic Reality (Patrick Harpur)

The supplied `Patrick Harpur - Daimonic Reality_ A Field Guide to the Otherworld (2003).pdf` has 319 image-only pages and no usable text layer. Its SHA-256 is `4670a8cc961b42034a19060b95fd3de216badf63c39762d4c00e96024f080525`. The [publisher catalogue](https://idyllarbor.com/product/daimonic-reality-a-field-guide-to-the-otherworld/) and [exact-ISBN Open Library edition](https://openlibrary.org/books/OL3577953M/Daimonic_reality) identify Pine Winds Press, 2003, ISBN 9780937663097 / 0937663093. Free ISBN enrichment is frozen in `config/daimonic-reality/enrichment.json`; the downloaded matching cover is frozen as `cover.jpg`, SHA-256 `dc1351042c959a85550ab03c9368b343dd1b0b91b0f10fec4e437edf61adca75`. The higher-resolution source cover stays primary, with the downloaded cover incorporated as a reference.

The scan is incomplete. PDF 318 explicitly says blank leaves were not scanned and the index was removed; the copyright leaf is also absent between title and dedication. The EPUB includes an explicit source-edition note rather than invented copyright text or reconstructed index entries. Eighteen missing even-numbered positions are consistent with the declared blank-leaf removal. Consequently a constant PDF-to-print offset is incorrect: the profile records explicit folios and inferred unprinted part/chapter openings, with descriptive labels for unnumbered front matter. Source contents pages establish the reading order but are replaced by EPUB navigation.

All pages were recognized locally at 300 dpi with Tesseract 5.5.3, Apple Vision accurate English revision 3 and RapidOCR/Paddle PP-OCRv4 English on CPU. An identical-mask comparison in `work/daimonic-reality/engine-choice.json` reports 662 retained-region disagreements with Tesseract primary versus 366 with Vision primary (738 versus 410 before region exclusions). These are disagreement counts, not accuracy measurements; checked body lines and severe Tesseract vertical-number errors in the references support choosing Vision. No book excerpts were sent to an external AI API.

The profile has 32 sections: front matter, introduction, three part openings, twenty chapters, epilogue, references, bibliography and the retained publisher page. Eleven numbered figures are source crops with their original captions and attributions, including the diagram relating proposed causes of crop circles. Captions inside those images are facsimiles and do not independently reflow or provide searchable caption text.

This image-only source exposed a lexical-repair geometry gap. Cached local Tesseract character boxes now locate word crops when embedded word boxes are absent, with neighboring-word anchors still required. This is geometry evidence, not an independent text vote. The whole-book repair corrects source-corroborated `sces → sees`, `bypotheses → hypotheses` and `carth → earth`; other candidates remain proposals. Source-checked domain vocabulary stays protected.

Generic opt-in image-only layout recovery uses normalized margins, median line pitch, neighboring prose and preceding sentence/spacing evidence to recover section headings. Center pitch tolerates overlapping Vision boxes. Right-aligned parenthesized credits following quoted text become attributions even on sparse leaves. Source-measured first-line indentation is rendered after headings and added navigation links. Original raster font families and all inline italics have not been recovered; this is a readable reflow edition, not exact typography reproduction.

The reference apparatus contains 477 entries in 22 sections. Missing/damaged hanging entry starts are reread locally, with text agreement, fresh digits and section order required; the strict complete reference-sequence check is retained. Dropped prefixes restore observed marker coordinates, instead of broadening the apparatus limit to accept citation continuation numbers. The crop detector optionally admits narrow serif ones and larger superscripts, reconnects small vertical breaks in light scans, and excludes nonbody regions before chapter sequencing. A detached OCR numeral is excluded only where it overlaps a marker already represented by a recovered reference.

A recognition-only Paddle experiment on a narrow printed `11` succeeds at two padding sizes with scores above 0.80 where Tesseract reads letters or bars. The opt-in recovery uses that local model alongside Tesseract crop readings, filters Paddle scores below 0.75 and records model/runtime fingerprints. Padding modes are correlated observations, and the model score is not a correctness probability. Placement and chapter order still gate acceptance; the apparatus retains chapter-level links for unlocated markers.

```sh
.venv/bin/python scripts/pipeline.py \
  'input/Patrick Harpur - Daimonic Reality_ A Field Guide to the Otherworld (2003).pdf' \
  --profile config/daimonic-reality/book.json --work work/daimonic-reality \
  --output output/daimonic-reality --skip-extraction
.venv/bin/python scripts/note_review.py \
  'input/Patrick Harpur - Daimonic Reality_ A Field Guide to the Otherworld (2003).pdf' \
  --profile config/daimonic-reality/book.json --input output/daimonic-reality \
  --output output/daimonic-reality/note-review.html
```

Omit `--skip-extraction` to regenerate the full local OCR caches. The [EPUB](../output/daimonic-reality/daimonic-reality.epub), [proofreading sheet](../output/daimonic-reality/proofreading-review.html) and [note-marker sheet](../output/daimonic-reality/note-review.html) separate the reading edition from uncertain evidence. The note sheet includes source crops and chapter-relative missing-reference search ranges. The [source coverage](../output/daimonic-reality/text-coverage.json), [apparatus checks](../output/daimonic-reality/apparatus-analysis.json) and [lexical audit](../output/daimonic-reality/lexical-repair.json) are independent validation artifacts. A rendered layout sample checks covers, openings, headings, figures and references; it is not a whole-book text proofread.

The delivered EPUB has 32 sections, 11 numbered figures and 311 original-page navigation anchors, including the figure-only PDF 158. All 477 reference entries pass strict section sequence checks: 404 have linked superscripts and 73 use chapter-level fallback links. The note review retains 246 uncertain candidate readings across 334 review locations; these candidates are distinct from the 73 unlocated reference numbers. The proofreading sheet contains 539 lexical groups and three diagnostics. Ten source-checked correction rows and ten evidence-bound review acknowledgements leave 569 unresolved OCR disagreement locations; the scan sheet also displays the acknowledged locations for traceability. Remaining candidates include legitimate vocabulary and unresolved OCR, so these counts do not establish complete proofreading.

Validation accounts for 10,043 retained body rows and 509 excluded rows, passes 168 unit tests, Black and whitespace checks, and reports zero EPUBCheck errors or warnings. All ten earlier book regression cases match their unchanged baselines. An independent rebuild of this book also matches its reviewed baseline. The 28-page rendered layout sample was refreshed from the delivered EPUB; epigraph credits, chapter indentation and superscripts, a diagram and the reference layout were rechecked. The final EPUB SHA-256 is `3d39d3c52614945fde120c89714b0495e18c081d7bd4d85b21a3ff1e0c810e14`.

## Translation settings (scripts/translate.py)

Per-model settings live in `config/translation-models.json` (exact name, then untagged name, then `default`; an untagged name means `:latest`). `qwen3.8:latest` (27.3B dense, Q4_K_M) was tuned on 2026-10-06 against 21 consecutive paragraphs (~9,500 characters, 37 first-person "I", 16 inline tags) from two chapters of the Calibre EPUB 3 conversion of *The Cosmic Serpent*, English to Russian, male narrator. Measures: wall time, paragraphs decoded with full markup, mixed Latin/Cyrillic words, masculine versus feminine first-person past forms, number of spellings of the book's core term, and reading of aligned paragraphs.

| Setting | Time | Markup kept | Mixed-script | Core-term spellings |
|---|---|---|---|---|
| one paragraph per request, no context | 686 s | 21/21 | — | — |
| 4k-character batches, 2k context, T=0 | 328 s | 21/21 | 6 | 2 |
| 8k batches, 3k context, T=0 | 288–302 s | 21/21 | 4–6 | 1–2 |
| 4k batches, T=0.3 | 375 s | 20/21 | 5 | 2 |
| 4k batches, Qwen non-thinking recommendation (T=0.7, top_p 0.8, presence 1.5) | 333 s | 21/21 | 1 | 2 |
| 4k batches, thinking `low` | 971 s | 21/21 | 1 | 2 |
| **8k batches, 3k context, T=0, glossary** | **273 s** | **21/21** | **0** | **1** |

All runs with the narrator note produced 25–28 masculine and 0 feminine first-person forms; a run whose note was accidentally omitted drifted to 18 feminine forms at T=0.3, so the note is required. Sampling and thinking did not improve markup or consistency, matching published Qwen3 MT results that greedy decoding is best and thinking adds little. Batched paragraphs with preceding translated context read as connected prose; per-paragraph requests without context lost markup on 15 of 21 paragraphs until a stray `<seg1>` wrapper was unwrapped. The glossary (143 recurring names and Hunspell-unknown words, translated once in JSON batches with an example sentence each, entries filtered per request) removed the remaining mixed-script loanwords and gave inflected, consistent renderings. Glossaries are saved beside the output as `<output>.glossary.json`; review its spellings before a full run, because they are applied book-wide.

Throughput at the chosen setting is about 35 source characters per second on this machine, roughly 2.5 hours for a 300 KB book. The `default` entry (4k batches, 2k context, glossary, T=0) is a conservative starting point for untuned instruct models; `translategemma` keeps its published single-paragraph prompt without batching, context or glossary.

`hy-mt2:latest` (Tencent Hy-MT2 30B-A3B MoE, Q4_K_M) has no system prompt; its [model card](https://huggingface.co/tencent/Hy-MT2-30B-A3B) publishes single-turn templates for background information, "X translates to Y" terminology and delimiter retention, which the `hy-mt` prompt style combines. Same sample and measures:

| Setting | Time | Markup kept | Lost sentences | Core-term spellings |
|---|---|---|---|---|
| one paragraph per request | 80 s | 21/21 | 0 | 3 |
| 4k batches, no context | 130 s | 21/21 | 0 | 1 |
| 4k batches, 2k background | 54 s | 21/21 | 0 | 1 |
| 4k batches, 2k background, own glossary | 107 s | 21/21 | 1 | 1 |
| 8k batches, 3k background, glossary | 99 s | 21/21 | 1 (truncated paragraph end) | 1 |
| 4k batches, glossary, T=0.7 (card recommendation) | 101 s | 21/21 | 0 | 1 |
| **3k batches, 2k background, own glossary, T=0** | **98 s** | **21/21** | **0** | **1** |

Hy-MT2 is about 2.8 times faster than qwen3.8 at the chosen settings and, read side by side, renders more idiomatically (fewer calques), with the narrator note obeyed (23–29 masculine, 0 feminine). It compresses as batches grow: at 8k it merged sentences and dropped the end of one paragraph, and paragraphs ran up to 18% shorter than the source, so batches stay at 3k. It builds the full 143-term glossary in JSON in 53 s. The glossary is model-specific (Hy-MT2 chose "айяуаска", qwen3.8 "айауаска"); because `<output>.glossary.json` is reused when present, delete or rename it when switching models for the same output.

`qwen3.6:35b-a3b-nvfp4` (35B MoE, 3B active) ships with Ollama defaults including `presence_penalty 1.5`, which penalizes the tags and glossary terms a translation must repeat; the `default` options now pin `presence_penalty` to 0 for every model. Same sample: 2k batches with 1.5k context and glossary took 73 s with 21/21 markup, no lost sentences and one core-term spelling; 4k and 8k batches left one English word untranslated and 8k lost markup on one paragraph; without the glossary the core term had three spellings; the card's non-thinking sampling (T=0.7, presence 1.5) shortened a paragraph; thinking took 1,034 s for no measurable gain. Its Russian is correct but follows English syntax closely.

`gemma4:26b-a4b` (26B MoE, 4B active) uses the `instruct` style; with thinking off it emitted no thought channel. 4k batches with 2k context and glossary took 65 s with 21/21 markup, all-masculine narrator and one core-term spelling, and it kept that spelling even without the glossary. Every non-thinking configuration produced one paragraph about 17% shorter than the source and an occasional dropped preposition. The card's T=1.0 sampling and thinking were far slower (runs above 20 minutes, under concurrent memory pressure) and were not pursued.

Comparison at each model's chosen settings, same 21 paragraphs:

| Model | Settings | Time | Reading |
|---|---|---|---|
| qwen3.8:latest | 8k batches, 3k context, glossary | 273 s | correct, literal |
| hy-mt2:latest | 3k batches, 2k background, glossary | 98 s | most idiomatic; compresses at large batches |
| qwen3.6:35b-a3b-nvfp4 | 2k batches, 1.5k context, glossary | 73 s | correct, closest to English syntax |
| gemma4:26b-a4b | 4k batches, 2k context, glossary | 65 s | fluent; occasional dropped word |
| translategemma:latest | one paragraph, published prompt, no context or glossary | 121 s | readable; markup lost on 4/21 paragraphs, core term spelled four ways |

All four obey the narrator note and keep markup with batching and glossary. On this sample Hy-MT2 gives the best prose at moderate speed; the scores are from one book's narrative prose and do not cover notes, verse or long-range drift.


## Russian ethnography: Материальная культура чукчей (1991)

Source: `input/Владимир Тан-Богораз - Материальная культура чукчей.pdf`, 263 image-only PDF pages, SHA-256 `bbcc7799b2bf2e4a334f8cb51f58e7ad80e4bd1f62c67f19cf4b48d448b97fcf`. Body scans are mainly 768 × 1181 pixels inside a larger PDF page, so enlargement cannot restore lost glyph detail. Profile: `config/chukchi-material-culture/`; evidence and full extraction caches: `work/chukchi-material-culture/`; EPUB and offline review: `output/chukchi-material-culture/`.

The printed title/copyright pages establish В. Г. Богораз, *Материальная культура чукчей*, authorized translation from English, Москва: Наука, Главная редакция восточной литературы, 1991; ISBN 5-02-016757-6 (9785020167575). Exact-ISBN Open Library metadata is frozen in `enrichment.json`. Its romanized title and Waldemar Bogoras authority name required explicit, source-evidenced record/author aliases; independent edition identity checks remain mandatory. The printed page count is 224; catalog text pagination differs. No eligible online cover was returned, so the original green cover is retained.

### Local OCR experiments and limits

Compared checksum-pinned best/fast Russian Tesseract, mixed `rus+eng`, Apple Vision Russian, and RapidOCR Cyrillic PP-OCRv5 recognition with PP-OCRv4 detection. Full selected caches: Tesseract best Russian at 200 dpi, with 31 Latin-heavy pages using `rus+eng`; Vision at 300 dpi; RapidOCR at 200 dpi. Russian-only Tesseract avoided many Latin intrusions into prose, whereas mixed recognition helped citations and indigenous transliterations. Vision helped comparison and the bibliographic/reference sections. RapidOCR frequently lost or corrupted dense small-font lines in this scan, so it is a comparison witness rather than the primary transcription. These are source-sample findings, not a measured whole-book CER/WER benchmark.

A small PDF 6 conditioning experiment (`ocr-conditioning/`) compared grayscale, Otsu, fixed threshold 180 and Sauvola-61 at 300 dpi. Thresholding produced worse text or no text; none of these experimental outputs was promoted. Recognition remains noisy. The ordinary shared two-witness pass applied 177 token corrections; 13 exact scan-verified opening-page corrections are recorded separately. Russian Hunspell/wordfreq/SymSpell produce proposals, not automatic normalization of historical or Chukchi words. At this conversion stage, English bigram/crop lexical repair was not yet generalized to Russian. The offline proofreading sheet contains 1,769 lexical groups and six additional diagnostics; the OCR disagreement queue is separate. Neither is an error count or proof of full proofreading.

### Layout and completeness

Fourteen navigable sections cover the eight numbered chapters, front editorial text, the inserted photographic plates, notes, bibliography and afterword. All 40 photographic plate leaves are retained, along with 114 reviewed illustration crops/leaves. Some plates are sideways in the supplied source and retain that orientation. Complex side-wrapped prose may remain inside source facsimiles instead of editable text. Suggestion-only connected-component grouping helped locate artwork; visual review rejected ordinary prose and footer false positives, consolidated thin-tool drawings, and checked the full plate inventory.

Short lower-left separator proposals supplied reviewed footer zones. Forty-eight page-group note blocks are accessible; seven symbol references have exact links, other groups use page-level navigation. Numeric inline note linkage and italics are not fully recovered. PDF 8's bibliographic footer continues onto PDF 9 and is retained as one page-group note. This should not be described as complete per-note apparatus recovery.

Printed pagination is not a constant PDF offset: PDF 6–144 maps to printed 5–143, PDF 145–191 to 146–192, followed by 40 plate leaves, then PDF 232–263 maps to printed 193–224. **Printed pages 144–145 are absent from this source**; `pagination-gap-check.png` records the inspected transition. A source-gap notice before PDF 145 prevents accidental sentence joining across the absent leaves. Missing text has not been invented.

Illustrations use original embedded scan pixels, monochrome JPEG export, and one encode from uncompressed crops. The larger PDF white frame originally forced 300-dpi rendering; accepting contained crops of a dominant 80%-area upright scan avoids that enlargement while retaining overlay safety. Color policy can now be used independently of paper normalization. The green cover remains RGB. Resource downloads are reproducible with `bootstrap.py --language ru`, whose additional manifest includes actual checksums; cache language and per-page language selection are validated before build.

### Replay

```sh
.venv/bin/python scripts/bootstrap.py --language ru --verify-only
.venv/bin/python scripts/pipeline.py \
  'input/Владимир Тан-Богораз - Материальная культура чукчей.pdf' \
  --profile config/chukchi-material-culture/book.json \
  --work work/chukchi-material-culture \
  --output output/chukchi-material-culture --skip-extraction
```

For fresh extraction, invoke `extract.py` with this profile and work directory separately: `--engine tesseract --dpi 200`, `--engine rapid --dpi 200`, `--engine vision --dpi 300`. The last command may require access to the local macOS Vision service outside an agent sandbox. No book text was uploaded to an LLM service during this conversion.

Validation: 270 unit tests passed; Black and `git diff --check` passed. EPUBCheck 5.4.0 reported no errors or warnings, and reconciled OCR-row coverage passed (not a claim of missing-line or spelling completeness). All 154 exported monochrome crops retain independent source crop dimensions; maximum mean JPEG pixel error was 1.154/255 and minimum PSNR 43.52 dB. All XHTML documents declare Russian, all 40 plate leaves and the source-gap notice are present. A UTF-8-aware rendered chapter-opening check displayed Cyrillic and paragraph layout correctly. Cached replay matches the new reproducibility baseline; eleven earlier edition snapshots remain unchanged. Reports: `work/chukchi-material-culture/artifact-verification.json`, `validation-summary.json`, `unit-tests.log`, `epubcheck-final.log`, `new-book-replay.log`.

Installing an unused Cyrillic ONNX model invalidated the existing English marker cache because that helper fingerprints all model files. The final Daimonic Reality regression used the original English model/dictionary set through the new `regression.py --models` option and passed. Two redundant global-model batches were stopped after their completed cases and this separate case covered all prior editions. Full-page extraction now fingerprints only used models; the marker helper's broader cache fingerprint remains an optimization opportunity. The separate English regression directory contains symlinks, not copied models.


## Избранники духов — В. Н. Басилов (Политиздат, 1984)

Source: `input/В. Басилов - Избранники духов-Политиздат (1984).pdf`, 207 image-only PDF pages, SHA-256 `0699f8ffd9b000050ab8660f6d6cd3220c9fa7cf1b6e28df7597ece6942ff540`. Native body scans are roughly 660 × 940 one-bit pixels. Profile: `config/chosen-by-spirits/`; OCR, source thumbnails and reviews: `work/chosen-by-spirits/`; EPUB and proofreading: `output/chosen-by-spirits/`.

Printed title, copyright and colophon establish Владимир Николаевич Басилов, *Избранники духов*, Москва: Политиздат, 1984, 208 с.: ил. The colophon credits editor Ю. В. Степанов and artist А. А. Брантман. No ISBN is printed; classification, stock and production codes were not misused as ISBNs. Metadata comes from the scanned edition, and the original color cover is retained. Ten navigable sections follow the printed contents. Body PDF 4–206 corresponds to printed 5–207; the last PDF leaf contains the printed contents and colophon. No body pagination gap was found in the page inventory; this does not establish that every source glyph was recognized.

### OCR, footers and illustrations

Full local caches were produced with Tesseract best Russian, Apple Vision `ru-RU`, and RapidOCR Cyrillic recognition, all at 300 dpi. Source samples clearly favored Vision for complete Russian prose; Tesseract dropped or corrupted portions of lines, and RapidOCR often missed dense lines. All pages therefore use Vision as primary, with the others as comparison witnesses. No book text was sent to an LLM service. Five source-verified name forms are protected; dictionary proposals do not automatically modernize terminology.

Vision emitted several boxes less than one pixel outside the raster. The shared extraction fix clips only this bounded overshoot, records raw coordinates, rejects larger/empty geometry, and fingerprints the normalization semantics in new caches. Earlier caches remain untouched. One Vision glyph was U+FFFE, illegal in XML. Reconciliation now substitutes a visible U+FFFD at the same character position and records code-point/offset review evidence. The particular winter-word hyphen was then checked against the scan and corrected through an exact overlay. Optional subtitles no longer cause title-page generation to fail.

All 30 illustration crops are preserved, including nine illustrated chapter-opening leaves. Crop review adjusted caption bounds and narrow side-wrapped diagrams; export uses native scan pixels, grayscale JPEG and one encoding, with the color cover kept separately. Twenty-three footnote regions were source-reviewed. Thin separator rules, relative footer type, markers and bibliographic initials/year evidence supply proposals; underlined body text and printer signatures were rejected. A source-checked bibliographic footer on PDF 123 was transcribed explicitly after primary OCR merged its two tiny lines into unreadable text. Seven exact OCR overlays are kept in `corrections.json`.

The verse detector now rejects Cyrillic hyphenated prose just as it rejects Latin wraps. A long, deeply inset, ragged run in smaller type can follow a completed sentence without a colon; eight lines, a block gap and type contrast are required. Limited OCR box overlap is accepted when line centers advance, since descenders can cross neighboring boxes. This recovers the ten-line prayer on PDF 119 without a page/phrase detector override. Short chants still use the established introduced-verse rule. Inline italics and exact numeric footnote backlinks remain incomplete; page-group note navigation is available. Automated correction and sampled layout review are not complete proofreading.

### Replay

```sh
.venv/bin/python scripts/pipeline.py \
  'input/В. Басилов - Избранники духов-Политиздат (1984).pdf' \
  --profile config/chosen-by-spirits/book.json \
  --work work/chosen-by-spirits \
  --output output/chosen-by-spirits --skip-extraction
```

For fresh extraction, use `extract.py` with this profile/work and `--dpi 300` for each of `--engine tesseract`, `--engine rapid`, and `--engine vision`. The Vision command requires the local macOS service. Source checks include the full-page contact sheets, figure-review sheets, note proposals, `footer-rule-check.jpg`, `footer-123.png`, `colophon.png` and opening-page source images.

Validation: 274 unit tests passed; EPUBCheck 5.4.0 reported no errors or warnings; reconciled OCR-row coverage passed. All 30 grayscale figure exports retain independent original-crop dimensions (minimum JPEG PSNR 48.91 dB; maximum mean pixel error 0.335/255). UTF-8 rendering checked the complete opening and ten-line prayer; five verse blocks are retained. The offline review has 820 lexical groups and three additional diagnostics; these are proposals, not measured error counts. All twelve earlier edition snapshots, including the deferred Chukchi book, passed; Wizard was checked again after the final verse changes. The old corrected-row artifacts contain no XML-invalid characters, so glyph sanitation does not change them. A new reproducibility baseline is recorded for this book. Reports: `artifact-verification.json`, `regression.log`, `verse-regression.log`, `new-book-regression.log`, `new-book-replay.log`, `unit-tests.log`, and `publish-final.log`.

### Russian whole-book correction follow-up

The first Basilov review exposed two shared gaps: noisy wrap dashes (`уме-.` / `ния`, `на-.` / `столько`) escaped source-line joining, and automatic lexical correction still used English resources. The source confirms `Алтайцы`, `шаманского` and `более` on PDF 85, 71 and 106. No book-specific spelling substitutions were added.

The shared ranker now selects language-specific frequency resources and dictionary-accepted observed inflections, then builds a smoothed whole-book bigram Markov model with unigram backoff. Russian one-edit insertions/deletions/substitutions and title-case words are eligible with dictionary acceptance, recurrence (at least two book observations), a Zipf floor of 2, and local crop verification. Protected forms, accepted words and references retain their guards. A regression example uses the same malformed token with two equally close targets (`коды` / `козы`); changing adjacent words changes the winner.

Russian line crops use the primary ink bounds rather than a two-point expansion that admitted neighboring scan lines. Word anchors are case insensitive. Conflicting Tesseract crops can use the pinned Cyrillic RapidOCR recognizer at two fixed scales; both readings must match the ranked target and score at least 0.90. These are correlated readings, and the score is not calibrated confidence. All readings, runtime/model hashes, source rectangles and rejected decisions remain auditable. Dictionary membership is cached within each immutable ranker to avoid repeated morphological lookups.

Noisy-dash joining is enabled by `repair_word_wraps`, preserving the default diplomatic behavior. The initial broad check caught an existing Natural Mind editorial overlay that deliberately keeps printed `func-. tioning` in its diplomatic edition; the opt-in guard preserves that source-specific edition choice.

The rebuilt Basilov edition has 63 locally verified lexical repairs (60 Tesseract crop pairs, three RapidOCR crop pairs), plus seven wrap joins (the two reported noisy seams and five additional rare-form joins). All accepted crops were visually checked. The scan-backed proofreading sheet now has 766 lexical groups and one diagnostic; these are review candidates, not confirmed errors. EPUBCheck reports zero errors/warnings, and retained-row coverage passes. Tests cover Russian Markov disambiguation, missing letters, title-case anchors, OCR conflict/low-score abstention, model-cache invalidation and noisy-dash scope.

Final verification: 286 tests pass; Black and whitespace checks pass. Every changed canonical-text token is accounted for by the 63 lexical edits or seven audited wrap joins; the 30 figures, five verse blocks and 23 note groups remain. All twelve earlier editions match their existing baselines after the Natural Mind scope fix. The new Russian output and lexical audit match an independent warm replay using the complete Russian model directory. An attempted mixed-case replay used the English-only model folder for Basilov and failed its missing Cyrillic-model dependency; the correctly configured Russian replay passes. Final evidence: `work/chosen-by-spirits/russian-repair-verification.json`, `russian-final-tests.log`, `russian-black.log`, `russian-book-replay.log`, `russian-earlier-regression.log`, and `russian-final-replay.log`.

### Evaluation harness and runtime checks (2026-10-07)

`scripts/translate_eval.py` replaces the session-only grid script. It cuts the windows listed in `config/translation-eval.json` (two *Cosmic Serpent* prose windows, an 8,000-character window of its unmarked notes — 4,000 characters was too few blocks for notes detection — and *Wizard of the Upper Amazon* verse/dialogue and endnotes; 74 blocks, ~27,000 characters) into one sample EPUB and runs it through the same code path as `translate.py`: glossary built from both whole books, runtime checks, typography. Metrics per run: time, model calls, fallback levels, blocks still flagged after retry, `quality_flags` counts over non-note blocks (notes keep citation sentences in English by design), output/source length ratio, glossary terms rendered under more than one spelling, and masculine/feminine first-person past forms. Spelling variants are matched by similarity only for renderings of six or more letters; shorter ones (Перу, Луна) otherwise matched ordinary words.

hy-mt2 baseline at its chosen settings: all 72 translated blocks decoded with full markup at the first attempt (the other two of 74 are citations kept in English), no quality flags, no spelling variants, 35 masculine and 0 feminine first-person forms, length ratio 1.00. The runtime checks retried nothing on this sample (a checks-off run replayed entirely from the checks-on cache), so they cost nothing when output is clean. Reducing `num_ctx` from 16,384 to 8,192 changed neither speed (286 s including glossary construction versus 273 s) nor swap use, which rose from 14.1 to 15.1 GB during both runs; the 8,192 setting is kept as the smaller reservation but is not a measured improvement.

### Notes batching, small caps and book brief (2026-10-07)

Notes made only of commentary (no citation sentence) now batch like prose; notes that mix citations and commentary keep the sentence-level path so citations stay byte-identical. On the evaluation sample, requests for the same 74 blocks fell from about 45 (Phase 1, excluding glossary construction) to 20 and the translation took 95 s, with all 72 translated blocks still decoded with full markup, no quality flags, no spelling variants and 35 masculine / 0 feminine first-person forms. On whole books the effect is larger where commentary notes dominate: 882 of 1,490 notes in *Shamanic Trance* and 51 of 228 in *Cosmic Serpent* qualify.

Faux small-caps headings (a capital outside a smaller-type uppercase span, as in Calibre's *Cosmic Serpent* chapter titles) are detected before translation and re-set around the translated words; 27 headings qualify in *Cosmic Serpent* and none in the pipeline-built books.

The book brief (genre, register, period, and the gender of each recurring capitalized name, built in batches of 30 names so requests fit an 8,192-token context) cost 18 extra requests on this sample and changed none of the automatic measures, which were already clean; its intended effect, gender agreement for named third persons, is not measured by them. Its people list was mostly right (e.g. the ethnographer Gebhart-Sayer as female) but labelled the Huni Kui people as a man, so it should be reviewed with `--review-glossary` before a run.

### Second-opinion review, timing, parallel documents, review sheet (2026-10-07)

`--review-model` post-edits prose blocks still flagged after the retry or that lost inline markup. The reviewer receives the source with its placeholder tags, the draft as plain text, and the glossary and brief entries for the passage; an edit is kept only if it decodes with the source's markup and the checks do not get worse. With translategemma as the primary model (6 of 72 blocks fell back to dropping emphasis) and qwen3.8 reviewing, 5 of those 6 regained full markup and one block flagged for a lost sentence was replaced; the sixth was a note, which the reviewer does not handle. The six reviews took 101 s. hy-mt2 produced no flagged or fallback blocks on the sample, so with it the reviewer would not run.

Ollama's per-request counters are now logged (`timing` in the run report). At hy-mt2's chosen settings prompt processing is 8.3% of model time (26,191 prompt tokens in 23.6 s versus 11,126 output tokens in 260 s, about 43 tokens/s); translategemma's single-paragraph prompts give 6.9%. Prompt-prefix reuse cannot save more than that, so it was not implemented; speed has to come from decoding.

Documents can be translated concurrently (`parallel` in the model config), each with its own context and a shared, locked cache; with a deterministic model the output is identical to a serial run. It needs Ollama started with `OLLAMA_NUM_PARALLEL` at least as high and has not been measured, because that requires restarting the user's Ollama service. The machine is an M5 Pro with 48 GB running Ollama 0.35.1; hy-mt2 is a GGUF build on the llama.cpp engine. Ollama's MLX engine and a Hy-MT2 1.8B draft model were not tried: both need new multi-gigabyte model downloads.

Every run now writes `<output>.review.html` (side-by-side source with placeholder tags and translation, flagged and fallback blocks highlighted) and `<output>.pairs.json` (block keys and source hashes), and applies `<output>.corrections.json` before the model; a correction whose source hash no longer matches stops the run.

### Ollama 0.40 and parallel documents (2026-10-07)

Ollama 0.40.0 runs supported architectures (qwen3.8, qwen3.6, gemma4, qwen3.5) on MLX automatically; hy-mt2 (`hy_v3`) still uses the `llamacpp` runner. On the evaluation sample with fresh caches, hy-mt2 serial took 368 s at 35 output tokens/s (43 tokens/s on 0.35.1; not separated from run-to-run variation). With Ollama started with `OLLAMA_NUM_PARALLEL=2` and `parallel: 2`, the same sample took 217 s (1.7 times faster) with unchanged results — all 72 translated blocks with full markup, no quality flags, 33 masculine / 0 feminine first-person forms — and no change in swap use. The two runs used different server sessions (before and after the restart). hy-mt2's config now sets `parallel: 2`; without the server setting the second request simply queues, and each document starts without the previous one's context either way.


### Basilov: divided words, page footnotes and source anchors (2026-10-07)

The next review exposed errors excluded by whole-word spelling repair: a valid short token with a damaged last letter (`Ем:`), a lost first syllable split over rows (`б лезни`), false punctuation inside divided words (`прак. тика`, `бару. си`), bullet noise at a continuation (`принима- • ют`), and mixed-script OCR (`Wa-манки`). The new shared non-English seam pass uses the frozen assembled-book Markov/vocabulary evidence, local source margins, and separate literal scan fragments. It reconstructs a verified zero-space seam rather than replacing a phrase in a book-specific rule. `шаманки` occurs repeatedly but is absent from the pinned Hunspell dictionary; repeated language-supported inflections now supply bounded candidates. `баруси` is reviewed protected vocabulary, allowing an exact join without guessed replacements of indigenous names.

The faint final letter in `Ем:` remained `емо` in fresh crop readings. A source-reviewed profile exception records the user's `Ему`; the shared detector still flags comparable short damaged tokens, and does not treat an OCR о as an automatic у substitution. Tests distinguish crop evidence, context proposals and reviewed exceptions.

Tight fragment crops avoid neighbouring prose, but using the same clearance for whole-word proofreading lost accents/descenders and regressed previously accepted repairs. Fragment and whole-word calls now share the recognizer with distinct crop clearance. Conflicting whole words try at most three fixed source-crop variants; the audit retains rejected readings as well as the successful variant. The verification compares the previous 63 accepted decisions with the final model instead of relying on a higher total correction count.

Numeric footnote calls are recovered from the body scan, then linked to the unique numbered footer on that source page. Fresh character boxes solve overlapping short verse rows. Connected ink keeps closing quotes separate; a detached dot rejects the neighbouring exclamation stem. PDF 35 and 37 supply OCR-verified serif 1 examples; the difficult call after “Разорвем на куски!” on PDF 38 matches both in normalized symmetric chamfer distance (0.0115 and 0.0114, threshold 0.03). Footer labels cannot supply an unseen body digit. All six accepted call locations were checked against source crops; unresolved eligible locations remain in `numeric-footnote-analysis.json` and keep page-group access.

Illustrations now anchor to source rows throughout reconstructed paragraphs, including paragraphs continuing from earlier leaves. Splits preserve complete words, annotations and unique row ownership. The smaller three-line photo caption/credit on PDF 43 is a caption beside its photograph, not text inside the paragraph about Nganasan spirits. The profile sets quote/verse text to 90% of body size; the PDF 36 prayer and photo/caption flow were rendered and checked. The original 30 artwork crops and five verse blocks remain.

Fresh serial runs of the other models on the same sample under 0.40 (each including construction of its own glossary and brief, which hy-mt2's runs above did not): qwen3.6:35b-a3b-nvfp4 ran on the MLX runner (the server log shows "MLX engine initialized") at 46 output tokens/s, 222 s, with 3 blocks falling back to plain text; gemma4:26b-a4b and qwen3.8:latest were loaded by the `llamacpp` runner despite their architectures being listed as MLX-supported — the locally installed builds are GGUF — at 37 and 10.6 tokens/s (322 s and 1,034 s), with 1 and 0 plain-text fallbacks. All three rendered "Indian"/"Indians" under two spellings; hy-mt2 had no fallbacks and no spelling variants. hy-mt2 with two parallel documents (217 s) remains the fastest clean configuration.

Final validation: 310 tests pass; Black and whitespace checks pass; EPUBCheck reports zero errors and warnings. There are 152 automatic lexical/span decisions, including 56 physical-seam repairs; all 63 accepted corrections from the previous edition remain accepted. Six numeric calls link to their original page footnotes, including the reported PDF 35, 37 and 38 calls. The Natural Mind, A Feeling for the Organism, Otherworlds and the deferred Chukchi conversion match their accepted snapshots. Source-row coverage reconciles 6,538 body/caption rows, 43 note rows and 293 excluded rows; this is not a claim that every OCR error is corrected. The offline review has 698 lexical groups plus one diagnostic.

An independent cached build matches the new accepted snapshot exactly, including EPUB members, canonical text, source geometry and links; numeric-footnote analysis also matches. Only the Basilov baseline entry was replaced. Evidence: `work/chosen-by-spirits/span-final-verification.json`, `work/regression-span-layout/run-6a_0mj4f/report.json` and `work/regression-span-replay/run-f2f63x53/report.json`.

### Basilov: punctuation, casing, high body lines and interior footnote calls

Further source review exposed distinct failure modes. The first PDF 52 line was present in Vision OCR but excluded by the common header cutoff. PDF 62's first body line had a tall enclosing box because the page is slanted, producing the same lost-line defect and an incoherent join after “Около него сидели”. Body-top recovery uses full-width lowercase prose and neighboring body dimensions rather than a fixed page exception.

Fresh source crops at two fixed scales agree on “полусумасшедшим”, “видимых” and “причин” on PDF 62. An exact lowercase line prefix with two following lexical anchors establishes the casing of the wrapped “подземным” on PDF 31. Matching letters without matching case is insufficient evidence.

The assembled punctuation pass addresses PDF 12's isolated point and “добычу.:”, the PDF 16 bullet, and PDF 18's extra bullet and omitted full stop. It also produces a machine-readable and HTML uncertainty review. Actual question marks on PDF 38 were checked visually in `verse-question-source.png`: all three reported marks are printed in the scan and remain. The pass validates source punctuation rather than guessing it from interrogative syntax.

PDF 10's first two rows lose substantial prefixes in primary OCR. Recognition-only Cyrillic PP-OCRv5 recovers much of the text, but crop engines disagree on initial glyphs and rare names. A generic partial-row diagnostic identifies missing extents; complete source-reviewed transcriptions are recorded as profile exceptions with `quotation-010.png` evidence. The rare names are protected. PDF 27's obscured “н:” has a machine “на” proposal but no literal crop agreement; the user's reviewed reading is retained explicitly.

The illustration on PDF 32 has a faint border that needs a lighter ink threshold than ordinary connected glyphs. Frame recovery restores its left edge and retains its small caption while excluding the following full-width body line. A bidirectional coverage guard rejects a smaller frame inside a reviewed multi-panel illustration.

The reported PDF 48 and 63 markers lie inside OCR rows, requiring bounded word-gap overlays rather than row-tail replacements. Footer OCR creates a separate problem: isolated serif 1 can be read confidently as 4, 3 or even 77. Matching normalized font shapes from independently read source pages, while retaining physical size, provides evidence to resolve those readings. A short quote stroke must not qualify merely because normalization makes its shape resemble 1.

The GGUF builds of qwen3.8 and gemma4 were replaced by Ollama's MLX builds `qwen3.8:27b-nvfp4` and `gemma4:26b-nvfp4` (the latter is the same 26B mixture-of-experts model with 3.8B active parameters; there is no MLX tag named `26b-a4b`), and both loaded on the MLX runner. On the same sample, qwen3.8 rose from 10.6 to 12.0 output tokens/s (1,034 s → 892 s) and gemma4 from 36.9 to 43.1 tokens/s (322 s → 224 s, both runs including glossary and brief construction), about 13–17% faster decoding, with quality measures unchanged: qwen3.8 kept full markup on all 72 blocks, gemma4 lost it on one, and both still rendered "Indian"/"Indians" under two spellings. MLX makes these models modestly faster, not faster than hy-mt2 with two parallel documents (217 s, no fallbacks or spelling variants), which stays the default.

The final rendered excerpt exposed a separate complete-row omission after “Часто па-” on PDF 62. Both primary Vision and Paddle detection missed the line, and whole-page Tesseract lost its leading “дал”. Measured line-pitch gaps locate it without a page rule. Recognition-only Cyrillic PP-OCRv5 on the complete source crop reads “дал в обморок, а во сне по ночам его мучали духи.” at both fixed scales; the cached lexical tail and dictionary-supported “па-” + “дал” join corroborate it. The same generic pass restores genuine omitted rows on PDF 26 and 78; all three were checked against source crops. A noisy PDF 40 neighbor shares three strong anchors with its candidate and is quarantined for review rather than duplicated.

Final source/output verification preserves all 152 previously accepted lexical/span decisions; the new build has 156 lexical/span repairs, five source-backed case repairs and 110 punctuation repairs. All nine reported numeric locations (PDF 35, 37, 38, 48, 53, 62, 63, 78 and 81) have packaged superscript links to their original notes. Nineteen numeric calls link directly; eligible groups on PDF 98, 107, 133 and 194 retain fallback access and explicit review. Complete quotation pairs normalize 2,002 marks, while 105 orphan/ambiguous quote locations remain review items. Thirty illustrations and five verse blocks remain. Coverage reconciles 6,582 body/caption rows, 43 note rows and 252 excluded rows.

Validation: 324 tests, Black and whitespace checks pass; EPUBCheck has zero fatal/errors/warnings. Source crops verify all 19 linked callouts, the three recovered missing rows and all five refined figure frames. A rendered EPUB excerpt verifies smaller indented verse, restored prose and superscript callouts. The Natural Mind, A Feeling for the Organism, Otherworlds and the Chukchi conversion match their accepted snapshots. An independent warm rebuild matches the accepted Basilov snapshot and all six added analysis reports exactly. Evidence: `work/chosen-by-spirits/punctuation-final-verification.json`, `work/regression-punctuation-final/run-knmsdm_i/report.json`, `work/regression-punctuation-replay-final/run-2qhu2yay/report.json` and its `auxiliary-verification.json`. Only the Basilov baseline was updated.

Further Basilov review exposed three conservative gates that suppressed valid repairs. Hunspell accepts the wrap prefix “представ”, so the sentence-ending guard skipped “представ. лялся” even though “представлялся” occurs five times. Exact dictionary wrap joins now precede neighboring inflection guesses and still require physical fragment OCR. On PDF 87, Markov ranking preferred “которые” over the literal “кото- • рых”; retaining the exact letters recovers “которых”. The PDF 67 bullet gaps also required quote/apostrophe lookalike comparison and a uniquely anchored one-character neighbor allowance (“Голько”/“Только”), without rewriting that neighbor.

On PDF 98, “ивет” was not a dictionary word: it remained a review item because “идет” ranked first, whereas crop PP-OCRv5 read “цвет” at insufficient scores. Whole-page Tesseract and fresh context-line crops at 600 and 300 dpi agree on “цвет”, bound by exact neighboring words. A generic bounded shortlist source-witness fallback now uses this evidence. Across the book, 38 additional lexical words and 14 physical wraps are repaired, for 208 accepted lexical/span repairs; all previous 156 remain. All 52 additions were visually checked against source contact sheets in `work/chosen-by-spirits/verification-seam-frame/`.

The missing prose on PDF 89 and 91 belonged to over-tall figure rectangles. The initial 70% crop-area guard mistook a left frame plus small right caption for a potential multi-panel image. Compact caption geometry and an outside-ink accounting gate now preserve those captions while excluding body text; a width gate protects narrow sub-panels with bottom captions. PDF 90 and 93 no longer retain body-glyph fragments, and the same inference improves PDF 113. Thirty figures remain, and the two returned body rows increase coverage from 6,582 to 6,584. Profiles do not gain page-specific coordinate overrides. Source/full-page and crop evidence is under `work/chosen-by-spirits/source{89,90,91,93,113}-full.png` and `new-frame-crops.jpg`.

Full-book run, *The Cosmic Serpent* (Calibre EPUB 3, 1,400 blocks), hy-mt2 with two parallel documents, glossary (144 terms), brief (17 people), checks and typography: 66.5 minutes wall time, 415 requests, 907 blocks translated and 493 kept in English as citations. Model time totalled 6,910 s, so two parallel documents gave 1.73 times the throughput; prompt processing was 5.6% of model time. 902 blocks decoded with full markup at the first attempt, one at the retry level and four as plain text. Ten blocks remained flagged after the automatic retry: three at a length ratio of 0.79 (just under the 0.8 threshold), four for a lost sentence at ratios 0.84–0.90, one at 0.66, one for leftover English and one for a mixed-script word. All are highlighted in `cosmic-serpent.ru.review.html`; EPUBCheck passed.

PDF 107 adds a separate two-stage numeric recovery defect: its isolated footer 1 lost its serif and narrowed to two pixels, then the ordinary body strip clipped the top of the raised 1 after “свое умение”. Footer-prefix matching now allows a bounded narrow stem only in that prefix position, retaining physical-height and two-page shape checks. The taller body retry is restricted to an unresolved literal numeric label already reported by primary OCR; fresh character geometry must locate it, and independent narrow-strip font samples must corroborate it. No page, phrase or coordinate override was added.

Globally widening every marker strip was rejected: preceding-row letters generated false digit readings, and a broad geometry prefilter rejected almost no rows in this fragmented scan. The rejected run found only ten links and incorrectly located a marker on PDF 98. Evidence is retained in `work/chosen-by-spirits/numeric-wide-rejected.py` and `numeric-wide-rejected-analysis.json`. The targeted fallback restores the original 19 calls at their exact source positions and adds only the genuine PDF 107 call. Twenty numeric links now work; PDF 98, 133 and 194 remain unresolved. Raw glyph observations are cached independently of selection rules, with padded pixels, page fingerprint, expected label and OCR resources/runtime in the key. The final warm build took 21.58 seconds; this is build-stage timing, excluding review/export and EPUBCheck.

Final checks: 332 tests, Black and whitespace pass; EPUBCheck reports zero fatal/errors/warnings. All 156 prior accepted lexical/span decisions remain; 52 source-checked additions bring the total to 208. The book has 132 punctuation repairs, five case repairs, 2,006 normalized quotation marks and 103 unresolved quote locations. Thirty illustrations, five verse blocks and all three recovered complete rows remain. Coverage reconciles 6,584 body/caption rows, 43 note rows and 252 excluded rows. The packaged figures on PDF 89–91, 93 and 113 were inspected, and the PDF 107 packaged superscript links to its original note. Only the Basilov baseline was updated. Evidence: `work/chosen-by-spirits/seam-frame-verification.json`, `work/regression-seam-frame/run-vw80bk_q/report.json`, and `work/regression-seam-frame-final-replay/run-xubt1te3/report.json` plus `auxiliary-verification.json`. The four earlier-book cases match accepted snapshots; the final independent warm replay matches canonical output, EPUB bytes/media and all six auxiliary analysis reports.

A second-opinion pass on the finished book (`--review-model qwen3.8:27b-nvfp4`; everything else replayed from cache) sent 12 blocks to the reviewer in 53 s. Three edits cleared their flags (two lost-sentence, one mixed-script) and were kept, leaving 7 flagged blocks. Edits that kept the same flags are now rejected; the first version of the rule accepted them, which replaced six imperfect translations with other imperfect ones. The reviewer could not restore markup for the four plain-text fallbacks (its output did not decode with the source's tags), so those stay without inline emphasis.


### Basilov: final three numbered footnotes (PDF 98, 133, 194)

The supplied locations exposed three shared failures. PDF 98 has a short `ткани...` tail whose primary box overlaps neighboring prose and omits the raised quote/digit. Its fresh OCR cap estimate was too tall to fit a baseline. The bounded retry borrows source letter height from nearby long rows and fits ordinary letter bottoms within the original row, keeping the raised mark out of the vote. Independent document-font samples verify the full digit. Two short adjacent quote strokes, a cached RapidOCR closing quote and positive tight-crop readings recover the missing quote while preserving the ellipsis.

On PDF 133, primary OCR merged two footer lines into one damaged row and lost the entire first bibliography line. Cached Tesseract and RapidOCR agree on the complete lexical content of both lines; fresh 300/600-dpi crops corroborate each. Shared recovery splits the merged footer and retains the independently observed Latin `XVIII` instead of its Cyrillic OCR lookalike. The restored first line reads `1 Авдеев А. Д. Алеутские маски в собраниях МАЭ. — Сборник Музея`; this allows isolated footer-label verification and the existing raised body candidate after `духов` to link.

PDF 194's punctuation gap contains an ellipsis, closing quote, misread marker, comma and dash. Counting whitespace made it exceed the gap limit. The guard now counts only non-whitespace characters, and the bounded overlay preserves the comma and spaced dash. The digit's tight OCR disagrees (including `i` and `2`), but its physical size and scan shape match independently verified serif-one samples from other pages. Fresh character overlap grounds this fallback even when OCR sees only the lower part of the glyph.

An unrestricted font fallback initially produced false competitors and only 21 links. Full-book verification caught a normal digit inside `1929` and a neighboring-line fragment. Unrelated numeric values in the proposed gap now block marker insertion; new font-only candidates additionally need fresh non-prose character overlap in both dimensions. Existing short-line and literal-digit adaptive retries retain their separate source guards. No book-specific override was added.

The final EPUB has 23 numeric footnote links, with no unresolved numbered page-footnote groups. All 20 previously accepted glyph coordinates and all 208 lexical/span decisions remain. Thirty figures, their packaged image bytes, five verse blocks and three recovered complete body rows are unchanged. Coverage reconciles 6,584 body/caption rows, 44 note rows and 252 excluded rows; the additional note row is the recovered bibliography line. The packaged calls and targets on all three supplied pages were checked, including nearby punctuation. EPUBCheck reports zero fatal/errors/warnings, and 346 tests pass. All four earlier-book cases match their accepted snapshots in `work/regression-last-three/run-7nxa7c3i/report.json`. Source/output evidence is in `work/chosen-by-spirits/last-three-verification.json` and `verify-last-three.log`. Only the Basilov accepted baseline was refreshed.

The independent final warm replay also matches the accepted canonical output and EPUB/media bytes, plus all six auxiliary analysis reports: `work/regression-last-three-replay/run-8tf2rxc_/report.json` and `auxiliary-verification.json`.

### Basilov: broken illustration border on PDF 111

The reviewed crop on PDF 111 ended at normalized y=0.83, enclosing the first prose row (y=0.8119–0.8394). Direct contour detection abstained because the thin illustration border is broken in the scan, so no crop refinement occurred. The shared frame detector now retries only after abstaining, using a seven-pixel morphological closing on its 200-dpi preview. This bridges sub-millimeter gaps; size, convexity, rectangularity, reviewed-region overlap and protection against dropping another artwork panel still apply. Ink-coverage validation uses the untouched image rather than the repaired detection mask. Already accepted direct frames retain their original result.

The inferred crop ends at y=0.7892, keeping the complete border and all three printed caption lines while returning the first prose row to the canonical text model exactly once. No page/phrase/coordinate override was added. Across this book, only PDF 111's crop and packaged figure bytes change; all other artwork stays identical. All 23 footnote positions and 208 accepted lexical/span repairs remain. Coverage increases to 6,585 body/caption rows, with 44 note rows and 252 excluded rows. Source, packaged JPEG and model ownership were checked in `work/chosen-by-spirits/frame111-verification.json` and `verify-frame111.log`. The focused fixture covers intact borders, bounded broken borders, excessive gaps, caption retention and recovery of the following text row; existing second-panel rejection fixtures still pass. The 350-test suite, Black, whitespace checks and EPUBCheck pass.

All four earlier-book regressions match accepted snapshots in `work/regression-frame111/run-ur15vy0p/report.json`. The independent warm replay matches the EPUB/canonical snapshot and all six auxiliary analysis reports in `work/regression-frame111-replay/run-492f7x__/report.json` and `auxiliary-verification.json`. Only the Basilov baseline was updated.

### Quality judge, terminology check, glossary phrases and approved examples (2026-10-07)

A terminology check flags paragraphs that spell a glossary term differently from its rendering (same first letter, differing within four letters, similarity 0.7, renderings of six or more letters). On the finished *Cosmic Serpent* translation it flagged 8 of 759 prose paragraphs, all the common spelling "аяуаска" where the glossary chose "айяуаска"; retries fixed 2 and the reviewer declined the rest, which points at the glossary entry rather than the translation. The glossary now also extracts recurring two- and three-word capitalized names (Carlos Perez Shuma, Pichis Valley, Richard Evans Schultes), dropping sentence openers, capitalized prepositions in credits and all-caps headings, and corrected paragraphs (200+ characters, up to three) are shown in every request as approved style examples.

Two judges were compared. On 16 evaluation-sample paragraphs paired with deliberately damaged versions (last sentence dropped, paragraph halved, sentence swapped in from elsewhere), the local gemma4:26b-nvfp4 judge (one 0–100 score per paragraph) rated the damaged version lower in 14 of 16, missing two dropped final sentences; TypeSafe Jev (jev-1.13.0, four Noul error questions — omission, meaning error, addition, terminology — and a four-level fluency Score per paragraph) rated it lower in 16 of 16: every damaged version had an error probability of 0.85 or more and every original 0.56 or less. On the whole book, gemma4 averaged 98.2 with no paragraph under 70 and 524 at 100; Jev (error probabilities under 0.5 treated as no error) averaged 93.5 with a spread from 14 to 100, labelling 21 additions, 11 terminology deviations, 10 omissions and 1 meaning error. The two judges' worst 37 paragraphs overlapped in only 4. Jev scored 759 paragraphs and, with qwen3.8:27b-nvfp4 post-editing its worst 5%, the pass took 724 s; 32 of 37 edits raised the Jev score and were kept (for example 14 → 92 and 29 → 92), 2 did not improve and 3 could not be rescored. Jev is the default judge; `--no-jev` uses the local model, `--no-judge` disables judging. Judging sends each paragraph and its translation to TypeSafe's API.

With the glossary rebuilt (160 terms including 16 multi-word names) and its spellings checked against Wikipedia, which changed exactly three entries — ayahuasca, ayahuasquero and ayahuasqueros from "айяуас-" to the encyclopedia's "аяуас-" — the book was re-translated with the Jev judge and qwen3.8 review in 60 minutes (260 new translation requests; 343 prose paragraphs changed text). Paragraphs flagged for glossary drift fell from 8 to 1 of 759 and the remaining structural flags were unchanged (4 short, 2 lost sentence); EPUBCheck passed. Jev re-scored 194 paragraphs differently; the book average stayed 93.5 with 3 paragraphs under 70, and 32 of the 37 lowest-scoring paragraphs were replaced by higher-scoring qwen3.8 edits.

### Word-per-line epigraphs and established translations of quotations (2026-10-07)

The *Cosmic Serpent* EPUB sets its Heraclitus epigraph one word per paragraph (eight `<p class="epi">` blocks), so it was translated word by word. Runs of three or more consecutive same-tag, same-class blocks of at most three words, without links, that end a sentence in their last block are now translated as one phrase and the translated words spread back over the same lines (capitals kept when the source is all capitals). Across five books only this epigraph qualified.

Attributed quotations — such an epigraph with the short author line after it, or a block followed by an `attribution` paragraph — are looked up before translation: the author's target-language name comes from Wikipedia's interlanguage link, candidate sayings from the author's Wikiquote page (`{{Q|…}}` templates and bullets) and from Wikisource works naming the author in their title, and a chooser picks the candidate that translates the quotation (TypeSafe Jev Choice with probability 0.6 or more, rounds of 100 candidates; a local model with `--no-jev`), taking the quoted span when a source sentence frames it. Russian Wikiquote's Heraclitus page (53 sayings) lacks this fragment; Jev's best guess there was a fragment of nearly opposite meaning at probability 0.4 and was rejected. With Wikisource added (571 candidates) it found the fragment in V. O. Nilender's 1910 translation, which the epigraph now uses. `--no-quotes` (or `--no-lookup`) turns the lookup off; only the author's name is sent to Wikimedia, while the chooser sees the quotation and candidates.

### Natural Mind: symbol footnotes and full-width smaller quotations

PDF 107's split `nar-` / `cotic®` contained a misrecognized asterisk. Vision and RapidOCR both retain the literal star at exactly the same lexical position. PDF 112's body `coca,*` was intact, but its footer began `°“...`; the two cached comparison engines omitted the marker entirely. Isolating that first source component shows the same ornate star shape as independently recognized footer markers elsewhere in the book. The shared recovery now uses two complete aligned OCR readings for the body confusion, and physically sized source-font matching to two other independently recognized pages for the isolated footer confusion. It never globally changes registered/copyright/degree symbols. The note-prefix parser also permits an opening quote directly after the marker.

The former apparent word matches were paragraph-end fallback navigation: PDF 107 had no recognized body symbol, and PDF 112 had no recognized footer prefix. Both editions now link the actual printed asterisk after `narcotic` and `coca,` to their original note, with exact-marker backlinks; these two page groups no longer emit the paragraph-end fallback. Symbol links increase from 18 to 20. The unresolved groups on PDF 67, 152 and 206 remain unchanged.

PDF 119's Schultes passage was classified as prose because it spans the full text width. A new opt-in inference rule uses an explicit colon introduction, gaps at both boundaries, stable margins, smaller glyph boxes and tighter line pitch; neither indentation nor small type alone proves a quotation. It recovers a 92% quotation scale on PDF 119 and also identifies source-checked smaller quotations on PDF 34, 72, 107, 137 and 149. Source images were inspected for all six runs. This profile enables the shared rule; earlier profiles retain the default. No phrase, page or coordinate override was added.

The packaged HTML in both source and corrected-reading EPUBs was checked for exact symbol-link positions, note targets/backlinks and the PDF 119 `<blockquote style="font-size:92%">`. Existing endnote links remain. Coverage still reconciles 7,128 body rows, 254 note rows and 581 excluded rows. Both EPUBCheck runs report zero errors/warnings, and the current 391-test suite passes. Evidence is in `work/natural-symbol-quote/verification.json` and the corresponding source/reading build logs. The corrected reading file also refreshes its existing `output/reading-edition/the-natural-mind.epub` download alias.

Both independent cached replays match the accepted Natural Mind source and reading snapshots, including EPUB and media bytes (`work/regression-natural-symbol-quote-replay/run-k8hcmbm7/report.json`). The four earlier-book cases also match their accepted snapshots: Organism, Wizard and Otherworlds in `work/regression-symbol-quote-english/run-6qzoa_0c/report.json`, and Basilov in `work/regression-symbol-quote-russian/run-bj687ryg/report.json`. Only the two Natural Mind baselines were refreshed.

### Natural Mind: disagreement-guided missing symbol research

The shared symbol pass now searches punctuation gaps on a single-entry footnote page that has no literal body call. Two independent aligned cached rows must preserve the complete lexical anchor sequence; disagreement or omission identifies a candidate gap rather than proving a replacement. It handles arbitrary punctuation/symbol misreads beyond the former fixed confusion list and can investigate a disputed footer prefix. Changed letters, ordinary numeric expressions, short lines, large gaps, existing calls and multi-entry groups are excluded. Numbered-marker ordering and glyph-confusion logic remain in the separate existing chapter research pass.

Fresh character OCR bounds each source crop between unchanged lexical and punctuation anchors. Inline candidates additionally need smaller raised ink near the current prose baseline, protecting against baseline symbols and neighboring lines. A single isolated component must physically and geometrically match verified star templates from two other pages. A page with two supported locations remains ambiguous. Template seeds require two literal cached OCR witnesses; inferred symbols never seed another recovery. Page images reuse the existing bounded build cache. `corrections-applied.json` retains both aligned readings, which engines disagree, candidate offsets, scan bounds, font witnesses and abstentions, separately from applied edits.

On PDF 152 (printed 144), the primary row reads `isms we encounter.” Conversely...`, while Vision and RapidOCR both retain `encounter.*`. The source crop confirms the star. The new rule discovers and verifies it without a page/phrase/coordinate exception, giving an exact `footnoteref-152` link and backlink in both editions. Ten candidate locations were examined: only that star passed; nine ordinary punctuation discrepancies abstained. The only corrected-row text change from the prior accepted edition is that character replacement. Symbol links rise from 20 to 21; only the two multi-entry groups on PDF 67 and 206 remain unresolved. Previous links, the six smaller quotations, row coverage and artwork remain unchanged. Packaged HTML, targets/backlinks and EPUBCheck were verified for both editions in `work/disputed-symbols/verification.json`.

The final 400-test suite, Black and whitespace checks pass. Both Natural Mind editions reproduce their accepted canonical and EPUB/media snapshots; Organism, Wizard and Otherworlds also match their earlier snapshots in `work/regression-disputed-symbol-verified-english/run-oqv3e0k9/report.json`. Basilov matches its earlier snapshot in `work/regression-disputed-symbol-verified-russian/run-yd8mbxj2/report.json`. Only the two Natural Mind baselines changed. The independently rebuilt recovery audits were refreshed after confirming identical canonical output and EPUB bytes (`work/disputed-symbols/replay-canonical-verification.json`).


### Concentration and Meditation: Element Classics scan (2026-10-09)

Christmas Humphreys's *Concentration and Meditation: A Manual of Mind Development* is a 252-page scan with an old ABBYY text layer. The source copyright leaf gives the Element Classics edition as 1993, this copy reprinted 1996, and ISBN 1852300086 (9781852300081). Open Library returned an earlier 1987 printing under that same ISBN; a source-evidenced metadata override retains 1993 rather than silently adopting the API date. A matching Element Classics cover was downloaded from Open Library's exact-ISBN cover endpoint and visually checked. The original copyright image is replaced by reflowed copyright information.

The profile preserves 24 sections: preface, introduction, four part leaves, fourteen chapters, two appendices, glossary and index. Printed body folios equal PDF page minus ten; vii–x remain Roman-labelled. Printed contents are replaced by linked EPUB navigation. Eight blank/slash-only leaves are excluded with reasons. All source pages were inspected in contact sheets; there are no interior diagrams or illustrations to extract. The Interlude begins midway through PDF 145, after prose from the preceding chapter; it remains an in-place subsection so that this prose is retained.

All 252 pages have complete local Tesseract, Apple Vision and PP-OCRv4 English extraction caches. A fixed index split cut right-column words and was rejected: the eleven index pages were re-extracted in all engines using source-checked per-page gutter midpoints. A whole-book comparison after dehyphenation found 421/398/673 dictionary-unknown types in Tesseract/Vision/RapidOCR respectively (779/758/1,082 occurrences). This includes valid Buddhist and British vocabulary and is a screening measure, not a truth-based accuracy score. Source-checked small-cap openings and prose favour Vision as primary; all other readings remain witnesses. Sixty-nine glossary labels, Buddhist terms and attested British spellings are protected rather than rewritten to more common words.

The first layout review rejected reference-style glossary reconstruction, which split definitions into individual lines, and ordinary prose reconstruction of Appendix II, which joined separate aphorisms. The glossary now uses term-start paragraph reconstruction (57 blocks); the sayings use source hanging alignment and wrapped continuations (67 blocks). Synthetic bold fonts in the old PDF do not suffice to classify glossary definitions as headings. Aligned emphasis and local scan-based italics are retained. Offline WeasyPrint/PyMuPDF samples inspected the cover, opening subsection, Interlude, aphorisms, glossary and linked index. Browser policy disallowed local-file previews, so no browser workaround was used.

Shared heading recovery now operates on fresh scan OCR geometry even if a hidden text layer exists. An opt-in centered-heading rule requires complete italic evidence, robust body-width/line-pitch calibration, following prose and preceding separation; a centered bold title may pair with its italic subtitle. This recovers Definition of Terms and the Interlude/subtitle without a phrase override. Letter-spaced source headings can transfer typography only with exact compact text agreement and at least three isolated letter tokens. Regression tests cover native/disabled handling, unstyled centered text, short prose controls, paired title/subtitle and paragraph indentation.

A handwritten stroke beside The Laws of Health on PDF 145 was independently inspected: it is outside the typeset title and is read as f, { or a bullet by different engines. A checked exact-row exception excludes this source annotation; it substitutes no printed wording. A diagnostic also flagged possible reconstructed overlays on PDF 32. Comparing original scan/rendered pixels and the six largest added-ink components showed the same printed words with edge thickening in the inspected regions, so scan-only mode was not enabled. This inspection does not assert that every source pixel is overlay-free.

The first rendered index revealed Vision's serif digit-1 readings as I, leaving references such as I60 unlinked. Switching the whole index to Tesseract recovered these but introduced wrong 3/5/6 digits and symbol noise, so that alternative was rejected and Vision retained. The generic opt-in recover_index_digits rule instead requires two fresh aligned engines to agree on the complete token sequence with unchanged word anchors; only short mixed digit/letter 1/I/l and 0/O confusions qualify. Pure Roman references and competing digits abstain. The rejected full-engine diff is retained in work/concentration-meditation/index-primary-diff.txt.

Two profiles produce the source-faithful EPUB and a corrected-reading EPUB. The latter uses the existing whole-book statistical/contextual spelling pass, source corroboration and cached-only Jev judgments; a build never sends fresh excerpts automatically. Its local crop pass recovers himseli as himself on PDF 154 (both targeted crop readings and the embedded source agree). A bounded eleven-candidate external spelling payload was prepared, but automatic approval review requires this payload's explicit approval; pending approval, no book excerpts were sent to TypeSafe. Uncertain spelling and OCR disagreements remain visible in the proofreading review rather than being silently guessed.

Final source and reading packages each contain 24 sections and 1,268 index links, whose targets were checked in the packaged XHTML. All 38 accepted index-digit changes were visually checked in source crops (work/concentration-meditation/index-digit-crops.png); the source text differs from the preceding Vision build only at those digit repairs. Both cover and 1993/ISBN metadata are packaged. Coverage reconciles 7,558 body and 385 excluded rows in each edition; this checks reconstruction accounting, not independent OCR completeness. Both EPUBCheck runs report zero errors or warnings. The corrected-reading review has 178 lexical groups plus two diagnostics; these are flags, not 178 confirmed errors. Package/metadata/link checks are recorded in work/concentration-meditation/verification.json.

The final 405-test suite, Black and whitespace checks pass. Two new cached regression cases cover both editions; their initial baselines are accepted only after the full local/source and layout review above. Earlier-book baselines are not refreshed.

The independent initial cached builds reproduce the reviewed source and reading outputs exactly, including canonical models/rows/text, coverage, apparatus, lexical reports, EPUB and all media bytes (work/concentration-meditation/replay-verification.json). Natural Mind, Organism, Wizard and Daimonic Reality also match their previously accepted snapshots in work/regression-concentration-final-index/run-4ub9bkew/report.json. A direct comparison with HEAD confirms every pre-existing baseline entry is unchanged; only the two new book cases were added. No fresh API proofreading calls were made.


### Обряд и фольклор в сибирском шаманизме: second edition (2026-10-11)

Elena Sergeevna Novik's *Обряд и фольклор в сибирском шаманизме: Опыт сопоставления структур* is a 308-page scan of the second, revised and enlarged edition (Восточная литература РАН, Moscow, 2004; 304 printed pages). The printed ISBN is 5-02-018475-6 / 9785020184756. Source title, copyright, contents and colophon were checked visually; printed folios equal PDF page minus two. The 17 reflow sections retain the bibliography, abbreviations, appendix and appendix bibliography. The abbreviation heading begins midway through PDF 295, so that page remains with the preceding bibliography rather than dropping its final entries. The appendix title retains its own printed note call. Institutions, series and edition credits are reflowed instead of adding redundant scanned title/copyright leaves.

All 308 source pages were inspected in six contact sheets. Ten source-checked image regions preserve diagrams, a full comparison table and two centered formulas with overbars; surrounding prose stays reflowable. Final crops were visually checked in `work/obryad-folklor/figures-final.jpg`. The source front and back covers are retained. An exact-ISBN cover was downloaded from Open Library and visually matched, but its 200×297 pixels are inferior to the original scan, so the original front cover is used. Open Library OL26780225M supplies cached edition enrichment. Its transliterated title and publisher have exact-record, source-evidenced normalization in the profile; the source year 2004 takes precedence over the API's March 2004 date (the colophon was signed for printing in November).

All 308 pages have complete local Vision, Tesseract best and RapidOCR Cyrillic caches with the exact source fingerprint. Vision is primary after full-line and terminology samples were compared against source images. Tesseract uses Russian throughout and Russian plus English for the mixed-script bibliography on PDF 282–295. RapidOCR occasionally returns empty or very sparse strings for dense Cyrillic lines; it remains an independent witness, and a blank does not count as agreement. The slower engines were extracted in disjoint page halves using identical model/render settings; complete-cache validation publishes their pointers only after all pages are present. No external proofreading API was called.

Machine proposals identified 62 footer regions. Visual review rejected ordinary prose on PDF 196 and a bibliography entry on PDF 294; 60 verified footer boundaries remain. Notes on PDF 132 and 167 continue the preceding page's note. A second note on PDF 82 shares its existing footer region. Numeric and symbol calls use shared source-backed linking and review logic. Protected terminology records only checked ethnographic terms and names; no book-specific text corrections were added. The source overlay diagnostic found no evidence in its sample, which does not assert that every page is overlay-free.

The opening Boas epigraph on PDF 8 was initially reconstructed as ordinary paragraphs, with its indented first line separated. A new opt-in shared rule requires a continuous inset run, smaller glyph heights and aligned font sizes, a fully italic right-aligned attribution, and at least eight broad following prose controls. It preserves the original wording and joins the 13 wrapped rows as one 87% quotation. Heading-like text, ordinary prose, full-size text, separate paragraphs, missing font evidence and sparse body controls abstain; narrow body columns are calibrated relative to their own width. Earlier profiles retain the default. The rendered epigraph was inspected offline in `work/obryad-folklor/epigraph-qa.png`.

The initial 406-test suite passed, including opening-epigraph positive and negative variants. The Basilov regression reports a stored lexical-report hash drift, but an independent build of HEAD 726660f against the same caches reproduces the current text, EPUB, model, coverage, apparatus and lexical report exactly. The accepted old lexical artifact was verified by its canonical hash before comparison: both have 882 decisions (208 correct, 674 review), with changes confined to crop paths in 86 decisions and fragment-attempt evidence in 61; resource fingerprints and actions are unchanged. This drift predates the epigraph change. The older baseline is left untouched; evidence is in `baseline-regression-diff.json` and `stored-baseline-lexical-summary.json` under this book's work directory.

A tighter-crop experiment for the three remaining missing-row conflicts (PDF 33, 68 and 215) still produced conflicting punctuation and glyphs. An opt-in generic completeness guard therefore retains their cached source OCR verbatim, with fresh Tesseract crops and an independent PP-OCR reading verifying the whole line within two character discrepancies. It deliberately does not choose a guessed correction. Each retained line carries uncertainty into canonical source ranges and the offline proofreading review; duplicate-neighbor quarantine still applies. This closes the known missing-line gaps while preserving explicit review of `0осо-`, `иужден` and `©`/`о`. Tests cover independent-engine absence, weak scores, incomplete/different lines, short labels, default-off behavior, verbatim retention and review propagation.

The user's wrap review found a layout classification error on PDF 7: its entire publisher's note had been configured as hanging bibliography, turning the ordinary introductory prose into separate paragraphs and bypassing line joining. Source inspection shows one opening prose paragraph, a two-line catalog introduction, then the list of publications. Generic `reference_regions` now restricts reference layout to the verified lower catalog region (y=0.305 onward); the opening paragraph correctly joins Издательской, аспектам, памятников, взаимодействии and проблемы while preserving сравнительно-типологического. The synthetic regression combines ordinary wrapped prose with two wrapped catalog entries and verifies all source rows remain.

A whole-book sweep found rare inflected forms absent from the existing Russian Hunspell data and direct Zipf lookup: диахроническую and неизученность were retained with spurious wrap hyphens. Wordfreq's multi-token hyphenated estimates are not evidence that a compound is attested. An opt-in pinned pymorphy3 2.0.6 / pymorphy3-dicts-ru 2.4.417150.4580142 lexicon now supports additional physical source-line joins from known dictionary forms, plus dictionary-backed negative-prefix nouns/adjectives. Suffix and unknown-prefix guesses, arbitrary prefix compounds such as арт-, and single-letter fragments abstain; known printed compounds remain protected. All 35 additional joins from the whole-book probe were inspected in source crops, including Оленекского across PDF 284–285. The evidence pairs each before/after with the original row boxes in `work/obryad-folklor/morphology-source-evidence.json`. This changes separators only, never supplies new letters. Earlier book profiles keep the default.


The final packaged-layout review found two additional completeness defects. A raised footer label put the first note line on PDF 27 just above the configured cutoff. The opt-in boundary recovery requires a unique independent OCR reading below the cutoff with matching long anchors, a compact crossing primary box, and no unverified neighboring row that the move would capture. It keeps the original text and glyph box, changing only the runtime boundary; only PDF 27 qualifies in this book. The complete note now reflows together and the existing numeric recovery verifies the printed superscript 3 after джалбыыр from three fresh readings. The inline source crop was visually checked. Direct note links increase from 29 to 30, with all 58 note-group backlinks retained; 28 groups still require exact-marker review, including multi-entry footers. Those are not silently linked to inferred prose words.

On PDF 295, Vision dropped the abbreviation ВФ before its definition. An opt-in reference-prefix recovery requires an eligible reference region, a physical left gap, a compact uppercase label, an unchanged definition, and complete agreement from both Tesseract and RapidOCR. Existing left-hand labels, ambiguous candidates, different definitions and other columns abstain. Only that abbreviation is recovered here. The source and packaged layout were inspected; inserting the prefix preserves inline style offsets. Both fixes have positive and negative regression coverage and default off for previous profiles.

The final word-level comparison against the saved pre-wrap source build has 44 changed regions: five publisher-paragraph joins, 35 morphology-supported joins, the source-verified superscript 3, relocation/joining of its first footer line (two diff regions), and restoration of ВФ. Every region was traced to its audit/source evidence; there are no other word changes. All 34 accepted lexical repairs across the two editions were also inspected against source crops. The 419-test suite, Black and whitespace checks pass. Both editions pass EPUBCheck with zero errors/warnings, package the source cover and verified 2004/ISBN metadata, and retain ten figure regions. Coverage reconciles 13,551 body, 365 note and 456 excluded rows. Source proofreading has 1,539 lexical groups plus eight diagnostics; reading has 1,546 plus eight. These are review flags, often valid terminology, not counts of confirmed errors. The three retained uncertain lines remain explicitly flagged. Inline mathematical overbars on PDF 104–105 still need review; the centered formulas are preserved as images.

The final Natural Mind regression passes. Basilov again differs only from its stored lexical-report hash; a fresh HEAD build against the same caches has zero snapshot differences from this change, including text and EPUB bytes (`layout-baseline-regression-diff.json`). Its accepted baseline remains untouched. Final package checks and the source comparison are in `work/obryad-folklor/verification.json` and `word-diff-final.json`; rendered samples are in `final-layout-check.pdf`.


The first parallel replay reproduced both EPUBs, all text, models, geometry and links byte for byte. Its source lexical audit differed at one field: the composite crop for болезни on PDF 195 was read while the other edition had truncated the shared PNG, yielding SHA-256 of empty bytes. The crop readings, component hashes and accepted action were identical. `composite_crop` now renders into memory, hashes those complete bytes, and publishes through a unique temporary file and atomic replacement. A regression simulates the empty-read race while twelve concurrent calls publish the same evidence image; hashes agree, the PNG decodes, and no staging files remain. This changes audit publication only, not recognition, corrections, text or media pixels. The source crop for that repair was inspected in the accepted-lexical montage.


After atomic publication, both independent cached replays match every reviewed canonical, text, EPUB and image hash. The runner reports `changed` only because the audit fingerprints the modified `span_repair.py`; that explicit resource-fingerprint change was recomputed from the current file and compared separately, with zero other snapshot differences. The independently rebuilt lexical audits were published, and initial baselines were added for the two new cases only after that comparison. Older baseline entries are unchanged. Evidence is in `replay-verification.json` under this book's work directory. The post-fix Basilov comparison likewise differs from clean HEAD only in that resource fingerprint: all 882 decisions, actions, crop evidence, text and EPUB bytes are identical. Its stored report baseline is not refreshed.


### Witness-backed index digits and citation-year spacing (2026-10-13)

Two shared OCR heuristics replace twelve source-reviewed overlays: eleven index
references in *The Natural Mind* and one citation year in *Otherworlds*. Index
recovery remains opt-in through `recover_index_digits` and is restricted to the
profile's index pages. The Natural Mind profile now enables it; no book-specific
phrase or coordinate rule was added.

The extended index rule handles `g → 9` and preserves an optional `n` note suffix,
including `16gn → 169n`. It requires a retained digit, reference-list syntax, a
result matching a printed page label computed from `page_labels` and
`printed_page_offset`, and two aligned fresh OCR rows. At least one witness must
read the replacement; the other may repeat the original, but a different number,
missing suffix, changed lexical anchor, or missing witness vetoes the edit. All
row tokens must agree, apart from the same bounded numeric confusions in other
reference slots. Existing `I/l/O` rules retain their previous behavior.

The citation rule proposes compacting whitespace within a four-digit year
(1500–2099), bounded by citation punctuation. Both fresh OCR witnesses must read
the identical compact year in the same row token slot, with every other lexical
token unchanged. Comma-led candidates require a capitalized author/publisher
anchor; quantities, unmatched years and conflicting witnesses abstain. Each new
audit records the source page, bbox, literal witness rows and accepted readings.

Source-crop review confirmed every removed overlay below. Each replacement is
now produced by the shared rule before checked overlays; its final row text
matches the baseline's manually corrected row exactly.

| Book / source PDF page | Removed manual correction | Printed evidence |
|---|---|---|
| Natural Mind / 230 | Christian Scientists, `16g → 169` | `169` |
| Natural Mind / 231 | Crowley, Aleister, `6g → 69` | `69` |
| Natural Mind / 232 | Gautama, `6g → 69` | `69` |
| Natural Mind / 232 | Homeopathy, `16gn → 169n` | `169n` |
| Natural Mind / 234 | effects reference, `86-8g → 86-89` | `86–89` |
| Natural Mind / 234 | nology reference, `18g → 189` | `189` |
| Natural Mind / 235 | Osteopathy, `168-16g → 168-169` | `168–169` |
| Natural Mind / 235 | Prohibition, `18g → 189` | `189` |
| Natural Mind / 235 | Rapture, `g0 → 90` | `90` |
| Natural Mind / 236 | Soma, `6g → 69` | `69` |
| Natural Mind / 237 | Withdrawal, `12g → 129` | `129` |
| Otherworlds / 10 | Luke, `(201 1) → (2011)` | `(2011)` |

The rules also add three corrections absent from the baseline commit:

| Book / source PDF page | Full-output word difference | Source and audit explanation |
|---|---|---|
| Natural Mind / 232 | `172, 18g; and crime` → `172, 189; and crime` | Print reads `189`; fresh rows read `189` and `18g`, with all other tokens aligned. Audit rule: `aligned-index-page-label`. |
| Natural Mind / 233 | `129, 188, 18g, 195; as active` → `129, 188, 189, 195; as active` | Print reads `189`; fresh rows read `189` and `18g`, with all other tokens aligned. Audit rule: `aligned-index-page-label`. |
| Otherworlds / 263 | Hubbard bibliography entry `(201 1).` → `(2011).` | Print reads `(2011)`; both fresh engines read that exact year, with all other lexical tokens aligned. Audit rule: `two-aligned-citation-years`. |

The two index differences occur in both Natural Mind editions. Corrected-page
differences change only those rows' text. Canonical models, coverage row records
and the affected XHTML chapters change consistently with those source edits;
Otherworlds' later inline offsets move left by one character after its repaired
year. No other textual or typographic changes are intended.

Validation uses detached baseline commit `d7ffa22` in a git worktree sharing the
same `work/` caches, not older published outputs or stored hashes alone. Evidence
is in `work/heuristics-comparison.json`, the per-case build directories under
`work/heuristics-baseline-regression/`, `work/heuristics-regression/` and
`work/heuristics-final-regression/`, and `work/heuristics-source-crops-{1,2,3}.png`.
Removed overlays with their replacement audits are retained in
`work/heuristics-{natural,otherworlds}-removed-overlays.json`. The 430-test suite
passes; focused tests cover missing/conflicting witnesses, positional reference
conflicts, note suffixes, unavailable pages, Roman numerals, quantities and
split-year boundaries. All three changed EPUBs pass EPUBCheck with zero fatals,
errors, warnings or infos. Stored regression baselines are unchanged.

All 17 cached source/reading cases rebuilt successfully on both trees. Fourteen
have identical regression snapshots, including all EPUB members and lexical
audits. Only `natural`, `natural-reading` and `otherworlds` differ from the fresh
baseline commit, by the three source-confirmed corrections above. Every case
retains its coverage counts, noteref/backlink counts and figure inventory. The
stored-hash runner reports additional `changed` cases on the unchanged commit
too; those pre-existing differences were not attributed to these heuristics or
accepted into the baseline.

## Source-supported word spacing (2026-10-13)

The shared opt-in `repair_ocr_word_spacing` stage fixes the seven additional
Pharmako/Poeia errors found in the spacing survey. This is a generic detector,
not seven profile corrections: two cached non-primary OCR engines must supply
identical letter-preserving splits with two neighboring anchors, an unknown
original must split into known words, and fresh 600/300-dpi line crops must
corroborate the same anchored change. It runs before reviewed manual overlays.
The existing page-30 `Ilearned` overlay remains because fresh crops lose the `I`.

Every difference below matches the inspected print. All audits use
`source-word-spacing`, reason `literal-row-and-crop-spacing`, with literal cached
and fresh readings in `word-spacing-repair.json` and `corrections-applied.json`.
Coordinates are normalized source-row boxes; full-precision boxes remain in the
audit. Punctuation and every non-space character retain their original reading.

| PDF page | Full-output word difference | Source bbox | Per-difference explanation |
|---|---|---|---|
| 6 | `orillegal → or illegal` | `[.2432,.7209,.6187,.7355]` | Print separates the conjunction and adjective; prose row. |
| 92 | `ofkentucky, → of kentucky,` | `[.5244,.3939,.8226,.4084]` | Print separates the preposition; lowercase place name and comma retained. |
| 111 | `oflife → of life` | `[.2971,.5436,.5748,.5581]` | Printed verse separates the two words; verse line retained. |
| 131 | `oflife? → of life?` | `[.2942,.5347,.4827,.5494]` | Printed verse separates the two words; question mark and verse line retained. |
| 186 | `oftwo → of two` | `[.2121,.3924,.5973,.4085]` | Printed verse separates the preposition and number word; verse line retained. |
| 230 | `ofivy → of ivy` | `[.2451,.2355,.5331,.2530]` | Print separates the preposition and noun; prose row. |
| 247 | `offascination → of fascination` | `[.2621,.4084,.7825,.4215]` | Print separates the preposition and noun; prose row. |

Validation compares freshly rebuilt detached commit `c73c730` against this tree
using identical caches. All 17 cases build; 16 snapshots are identical. Pharmako
has exactly the seven word differences above, with associated corrected rows,
canonical text, coverage text hashes, audit and affected XHTML changes. Coverage
counts, figures, noterefs and backlinks are unchanged; the character-by-character
formatting of all affected blocks is retained. Evidence is in
`work/spacing-full-comparison.json`, `work/spacing-fix-comparison.json`, baseline
`work/spacing-full-baseline/run-i2bn4il_` and changed
`work/spacing-full-regression/run-24knvb31`. The added enabled-pass diagnostic is
also a required hashed regression artifact; a focused rebuild under
`work/spacing-audit-regression/` validates its snapshot inclusion.

The refreshed published EPUB matches that validated focused build
(`work/spacing-published-comparison.json`) and EPUBCheck reports zero fatals,
errors, warnings or infos (`work/spacing-fix-epubcheck.json`). All 445 tests pass,
including literal boundary guards, conflicting witnesses/crops, repeated
occurrences, multiple edits and inline offsets, native bypass, and diagnostic
snapshot integrity. Stored regression baselines are unchanged; the runner's
`changed` status is expected for the reviewed seven fixes.

Further research is reproducible with `scripts/spacing_research.py` and
`tests/spacing-cases.json`: 18 reviewed positives and five source controls.
Zero-edit segmentation gets 14 positive answers and retains all controls.
Leave-source-row-out context improves ranking but still favors two erroneous
controls; character gap distributions overlap. A dictionary-based original veto
finds two additional source-confirmed `ofthe` splits, while a rare
`synesthetes` join exposes remaining vocabulary/crop limitations. Those expansions
are research-only. [Word-spacing research](word-spacing.md) records the primary
sources, findings, benchmark command and proposed next bounded heuristic.

## Classical correction literature and cross-book ablation (2026-10-13)

[The full review](classical-ocr-correction.md) verifies the requested primary
papers and records practical qualifications: Evershed's decoder uses stochastic
search; Drobac's finite-state token corrector cannot change spaces; period-mismatched
language models worsened the French results in Afli's experiment. Ten useful
PDFs and their provenance/checksum manifest are saved under [papers/](papers/README.md).
The PoCoTo full text was subsequently supplied by the user and reviewed, along
with its cited repository and successor; see the completion note below.

`scripts/statistical_ocr_research.py` evaluates directed multi-character edit
costs, bounded rewrite candidate generation, witnessed book vocabulary, word and
character context, peer agreement and deterministic ridge ranking. It uses 91
reviewed errors plus 90 paired correct-input controls across five books, holds
out entire books for supervised training, and excludes all benchmark pages from
raw book priors. Wrapped fragments and references/indexes are excluded.

Candidate recall rises from 58/91 to 70/91 with witnessed book vocabulary;
learned rewrite expansion adds no further answer. Weighted edits alone do not
beat unit costs. Context plus peer agreement gets 40/91 top-1 and 56/91 top-3;
adding character trigrams gets 41/91 top-1. A training-perfect ridge margin makes
seven wrong held-out changes, ruling out deployment as an acceptance policy.
A conservative cached-witness proposal gate produces three correct proposals
and no wrong changes in this set, but requires fresh crops before any production
use. These selected cases do not establish whole-book CER/WER or calibrated
false-positive rates.

The [case-level report](statistical-ocr-evaluation.json) retains source/overlay
provenance, candidate rankings, fold rules and resource fingerprints. Evaluation
replay is byte-identical and 451 tests pass. Production detection/correction,
profiles, EPUB outputs and regression baselines are unchanged.

### PoCoTo completion and error-series applicability

The user supplied `docs/papers/PoCoTo-2014.pdf`; its checksum and provenance are
in the paper manifest. The page-5 GitHub citation is `thorstenv/PoCoTo`, which
points to `cisocrgroup/PoCoTo`. Successor source at
`737b4055ee9e38c5ea681c9a25c6d6b0944b787a` confirms selective, token-ID-based
batch correction and separately configured profiling-service calls. The paper's
two-channel model distinguishes printed historical spelling from OCR corruption.
Its user-study productivity numbers are not automatic-correction accuracy.

Retrospective grouping of the 91 reviewed benchmark pairs finds 12 same-book
error-pattern groups covering 28 pairs. A blanket substring rewrite would also
expose 62 correct controls; grouping therefore belongs in a scan-concordance
review interface with member exclusions. The experiment is oracle groupability,
not new error discovery or measured review-time reduction. Reproduce with
`scripts/pocoto_research.py`; group membership/provenance is saved in
`docs/pocoto-grouping-evaluation.json`. Full details and pinned repository links
are in [the completed review](classical-ocr-correction.md#pocoto-completed-paper-and-repository-review).


## Witnessed vocabulary and occurrence-reviewed correction exports

The classical-paper review now feeds shared review improvements: witnessed
book vocabulary, two-peer anchored disagreements (including valid words and
spacing), and PoCoTo-style pattern groups with every occurrence's source crop.
Each member has its own decision and exclusion; grouped actions require an
explicit checked-crop acknowledgement. Version-2 exports bind source, model,
profile, row text, geometry and exact position. The exporter rejects stale,
unchecked, conflicting, overlapping and ambiguous edits, derives unserialized
row IDs with the build helper, and rebases multiple edits while preserving
inline style offsets. OCR and editorial overlays remain separate. No automatic
acceptance rule, book profile or published EPUB text changed.

Validation: 471 Python tests passed, including 17 workflow tests; the shipped
JavaScript passed DOM-double control tests. Candidate generation passed on
seven earlier books, including Russian and native PDFs, plus the refreshed
Pharmako sheet. Its 1,867 review occurrences include 1,812 exact row bindings
and 55 cases retained for manual review. Vocabulary proposals on 338 word
groups and 70 two-peer proposals measure review coverage, not verified errors.
All ten archived paper checksums match. Actual browser rendering and downloads
remain unverified because Chrome's local-file URL policy blocked the smoke test.

All 17 cached build cases were compared with a fresh detached `4acc3b7`
worktree using the same `work/` caches. Complete regression snapshots and
correction audits are identical: text, canonical sources, coverage, noterefs,
backlinks, figures, media and EPUB bytes. Both runs reported the same differences
against the older stored baseline; those are unrelated to this review-only
change. No baseline was accepted or modified.

The exporter validates against current corrected rows. A later automatic repair
or editorial reconstruction normalization may differ at the earlier overlay
application phase; rebuild preconditions then reject the overlay. Preserve the
exact anchors and review the phase mismatch. The exporter does not install
overlays into profiles or rebuild books automatically. See
[classical OCR correction](classical-ocr-correction.md) and
[validation evidence](review-workflow-evaluation.json).


### OpenCodeReview fixes and simplification

OpenCodeReview completed an 11-file frozen-source pass with all selected files
covered and zero failed tool calls. Its four low-severity findings were resolved:
remove an unused research import, hoist invariant confusion-rule sorting,
document that the renderer's HTML summary is internally generated and escaped
at its caller, and use one source-bound replacement predicate for batch and
export checks. A completed four-file recheck reported zero findings and zero
failed tool calls; the other seven reviewed file hashes remained unchanged.
Reports remain under ignored `work/`; Python tests and documentation were
reviewed locally because of the tool's default path/extension exclusions.

The preliminary pass also exposed useful fixes: browser/exporter whitespace
agreement, source-document closure on crop failure, visible corrupt-state
restoration warnings and skipped batch selections, and strict JavaScript DOM
doubles with complete export assertions and storage-fingerprint checks. That
preliminary pass had a transient file-read failure and was not treated as clean.

Shared edit chunks remove review/research duplication without relaxing the
separate automatic spacing rule. Oracle grouping now counts every edit chunk
before enforcing its short single-error criterion, so a discarded long chunk
cannot hide another error. The benchmark's 12 groups/28 pairs/62 exposed
controls remain unchanged. Suggestion/occurrence merges preserve generators and
attestations through indexes; review deduplication uses a set; rendering avoids
a second compaction; exports index source rows and only deep-copy mutable rows.
Case-folded patterns merge equivalent groups while member spelling stays
literal: Pharmako's 1,867 occurrences are grouped into 845 patterns.

The final suite passed 471 Python tests plus strict JavaScript checks; research
case results, fold results and aggregate metrics replay identically. The prior
17 fresh-HEAD build comparisons remain applicable: all subsequent changes are
confined to review/research helpers, tests and documentation, and no build/OCR
acceptance/reconstruction/rendering source changed. No stored baseline was
accepted. Browser layout/download smoke testing remains unverified.

### Adaptive document profiling and review-efficiency follow-up

[The follow-up review](adaptive-ocr-profiling.md) archives seven more primary PDFs
(17 total), inspects pinned CIS Profiler adaptive candidate/lexicon code, and
separates Fink et al.'s false-positive reduction from the recall gain supplied by
uninterpretable-token handling. Three full texts remain pending retrieval.

The offline `scripts/adaptive_profile_research.py` experiment adds confirmed
same-book spellings and single short-chunk transformations as advisory candidates.
Whole annotated pages are held out. First-20%-page feedback adds one correct
candidate among 72 later errors and exposes 5/71 correct controls to alternatives;
first-50% feedback adds two among 45 errors and exposes 10/45 controls. An
optimistic every-other-page diagnostic increases candidate coverage from 70/91
to 73/91 while exposing 35/90 controls. Two new answers are occurrences of the
same rare `iuxibo` spelling; the third is `con → eon`. These are candidate-recall
results, not detector precision, automatic edits or time savings. Fractions
refer to annotated error pages, not the entire book or token population.

Adaptive unchanged-form suppression, a no-suggestion unresolved queue, timed
counterbalanced review studies and missing-candidate language classification
remain separate hypotheses. The crowdsourcing study uses injected errors;
AdaptOCR's pilot uses different samples and its handwriting route uses an LLM.
Neither establishes measured efficiency for this pipeline. All 475 Python tests
pass, four added tests guard feedback isolation and candidate scope, and the
experiment replays identically. Production source and regression baselines are
unchanged; no EPUB rebuild was needed.

#### Supplied Reffle full texts: completed review

The user supplied `docs/papers/reffle2013.pdf` and `reffle2011.pdf`; both were
read in full and added to the manifest with source provenance and checksums.
The archive now has 19 verified PDFs, and only Xu & Smith (2017) remains pending.
The [updated follow-up](adaptive-ocr-profiling.md) distinguishes the 2011 virtual
historical candidate generator from the 2013 EM-style document profiler.

The 2013 ranking gains condition on the correct answer already being in the
candidate pool; exact lexical matches bypass error interpretation. Recurring
names, historical/OCR ambiguity and sparse errors in short documents are observed
failure modes. The 2011 evaluation measures speed and candidate counts on injected
errors, not source-faithful correction precision. Its nonoverlapping historical
rewrites and separate traces are useful design constraints, but valid language/
period resources and appropriate test labels are prerequisites. No EM or finite-
state method was run, and the previous feedback experiment/results are unchanged.
Document identity, key tables, PDF checksums and local links were checked; this
update changes documentation only.

### Simple-method research and prioritized improvement plan

The [new plan](ocr-improvement-plan.md) adds four primary-source papers (Furrer &
Volk 2011, Reynaert 2016, Smith 2011 and Neudecker et al. 2021), bringing the
archive to 23 PDFs. The research-only `scripts/simple_ocr_research.py` evaluates
literal/accent-key vocabulary lookup, edit-radius expansion, bounded shared
trigrams, raw recurrence, peer candidate injection, queue ordering and simulated
confirmed-unchanged feedback on frozen evidence.

Peer strings add four answers to the previous 70/91 research pool. This is a
benchmark omission: the production review CLI already merges anchored two-peer
disagreements. It is not four newly demonstrated pipeline recoveries. Raw
recurrence adds one distinct answer (`mapiá`); trigrams add only `university`,
already supplied by peers. Radius 3 and accent lookup add none. Of 21 missing
answers only one appears in the witnessed research bank; nine carry diacritics.
The bank is weaker than production's aligned distinct-page vocabulary, and the
paired controls are synthetic, so these results establish neither whole-book
precision nor production gains.

Unknown-first review ordering finds 37 errors in 50 selected-case slots versus
32 for peer-first; no time savings were measured. Initial-20%-annotated-page
unchanged feedback deprioritizes two synthetic controls and no held-out known
error. The plan starts with production-equivalent evaluation and review telemetry,
then book-local confirmed forms and timed group/context experiments. Broader
fuzzy matching and complete EM/finite-state systems are deferred until their
prerequisites and unique gains justify them. Frozen results are in
`simple-ocr-evaluation.json`; production outputs and baselines remain unchanged.

### Production review-rule benchmark and local timing

[Implementation notes](production-review-evaluation.md) and
[frozen results](production-candidate-evaluation.json) evaluate shared CLI detection
and capped lexical suggestions plus production `ReviewWitnesses` rules on exact,
unrepaired source-row fixtures. Whole annotated pages are excluded from vocabulary.
These fixtures honor chapter ranges but do not reproduce full reconstructed-layout
inclusion, so the result is not end-to-end built-book recall.

Of 91 selected errors, 79 surface for review and 62 receive the reviewed answer.
Six short tokens, five dictionary-valid words and one frequent word are filtered
out. Peer proposals supply 29 answers, including 21 unique to that generator;
general suggestions supply 38 and witnessed vocabulary 28, with overlap. The prior
70/91 and 74/91 pools bypassed detection/display limits and used a weaker bank:
the new figure exposes evaluation scope rather than an output regression.

An optional occurrence timer records local explicit inspection time, pauses on
switch/hide/acknowledgement/export, and adds source/model/profile-bound
`review_metrics` to decision exports. Untimed occurrences receive no estimate;
source correctness and actual efficiency remain prospective measurements.
Queue ordering and automatic acceptance remain unchanged. All 488 Python tests
and strict JavaScript tests pass. Full baseline/current candidate CLI outputs for
Natural Mind and Wizard of the Upper Amazon match byte-for-byte; the benchmark
also replays identically. No EPUB or baseline acceptance was required.

### Confirmed-form feedback: implemented, no unique forward gain

[The opt-in ledger](review-feedback.md) derives earlier-page advisory vocabulary
and unchanged-form priority hints from the latest source/model/profile-bound
decision snapshot. Exact row validation is shared with reviewed overlay export.
Only acknowledged OCR-error and keep decisions with complete alphabetic token
bindings qualify; editorial proposals and uncertainty do not seed forms. Removing
a decision revokes it, and peer conflicts veto deprioritization. No items are
hidden and no automatic edits are applied.

`scripts/feedback_research.py` evaluates the shipped ledger against the frozen
production-rule pool. First-20%-annotated-page feedback adds **zero** answers to
51 baseline answers among 72 later selected errors. Three errors receive advisory
suggestions but are already covered. No suggestions reach 71 later synthetic
controls and no errors or controls are deprioritized. This does not demonstrate
review savings or a useful detector expansion; the option remains experimental.
Natural correct-text samples and further reviewed rare forms are prerequisites
for promoting the direction. Results are in `feedback-evaluation.json`.

### Formal evaluation tooling

The offline [metrics evaluator](evaluation.md) computes detection confusion
matrices, candidate Recall@k, generator contributions, exact correction precision
and damage, full-page CER/WER, paired book/page bootstrap intervals and
gold-scored timed-review outcomes. Complete-page inputs require full source-span
coverage, checked source identities and calibration/test separation by book.
This adds measurements without changing correction or review behavior.

The frozen selected-case experiment gives 79/91 detection recall (86.8%), 62/91
full-pool answer coverage (68.1%), and stored-order Recall@5 of 60/91 (65.9%).
Its TP=79, FP=21, TN=69, FN=12 give diagnostic F1=82.7%. Counterfactual controls
and omitted contextual reranking prevent interpreting these as population F1 or
deployed top-k ranking performance. Representative precision, page CER/WER and
review savings remain unmeasured pending new annotations and prospective timed
sessions. Calculations and input/helper fingerprints are in
`evaluation-metrics.json`; editable annotation and study templates are provided.

### Reader-sized artwork and conversion preflight

The King and the Corpse prompted a shared 1600-pixel longest-edge limit for
embedded JPEG and PNG assets. The source scan and figure-review lossless masters
remain full size. Its sword-bridge plate changed from 2079 × 909 pixels and
1,045,883 bytes to 1600 × 700 pixels and 493,563 bytes; the tarot plate changed
from 1065 × 2229 pixels and 1,183,023 bytes to 764 × 1600 pixels and 521,058
bytes. Both resized plates were visually inspected. The complete EPUB changed
from about 5.4 MB to about 2.9 MB; text, notes and source-row coverage did not
change. EPUBCheck 5.4.0 reported zero findings.

An earlier-book comparison rebuilt *A Feeling for the Organism* at pre-change
commit `48f3845` in a detached worktree against the same OCR and model caches.
The current build differs in only five EPUB members: `back-cover.jpg` and
`figure-004.jpg`, `figure-008.jpg`, `figure-044.jpg`, `figure-053.jpg`. Their
longest edges fell from 1608, 1732, 1756, 1626 and 1696 pixels to 1600;
respective byte counts fell from 335010, 930656, 779190, 541062 and 258938
to 303008, 583865, 466147, 353898 and 155930. The full text, canonical
model, corrected pages, coverage, apparatus and correction audit are identical.
The figure-cleanup verifier passed all 18 figures. The stored regression
baseline was already stale on clean master in the preceding conversion; it was
not accepted here.

`conversion_preflight.py` combines existing local figure and footer detectors
with chapter/page-label proposals, sampled OCR peer comparisons, index gutter
measurements and abstained note-link review. Its JSON and source-page/cropped
footer images are review artifacts only. On this book it produced 30 chapter
range proposals for review, one four-page printed offset run (-16), 15 sampled
OCR pages and 47 unresolved links with source crops. The 30 proposals include
front-matter and heading false positives, so no profile facts were accepted
automatically. OCR peer agreement likewise does not identify the source truth.

### King text and footnote completeness review (2026-10-13)

The `b0bac02` baseline was rebuilt in a detached worktree against the same
`work/king-and-the-corpse` and `work/models` caches. The new build has 18 changed
OCR rows. Source crops confirm the initial-word repairs on PDF pages 72, 106,
111, 123, 155, 156, 203, 250, 259, 301, 329 and 360. The remaining changes
are source-checked corrections of the contents numeral on page 13, a false
apostrophe where page 30 prints a raised note 1, note numbers 3 and 2 on pages
96 and 100, note number 3 on page 206, and a spurious index token on page 354.
The source-checked case of `Sais` on page 357 remains intact: consensus repair
now preserves the three witnesses' capitalization. No other OCR rows changed.

Printed small-type numbered footers on PDF pages 40, 92, 93, 96, 114, 280,
290 and 332 were previously inside body text. Their boundaries were checked
on the scans and recorded as note starts. The new build retains those rows as
notes: source-row coverage remains passed, body rows fall from 11,724 to 11,609,
note rows rise from 269 to 384, and excluded rows remain 845. EPUB footnote
links and backlinks rise together from 63 to 71; all seven figures remain. The
source page 42 section numeral, and the same layout on page 83, are centered in
the EPUB. Fallback links now show source note numbers or a page's contiguous
number range rather than `[note]`. The recovered page 40 footer is consequently
readable as a footnote, not a misplaced paragraph.

The release preflight now stops before EPUB writing on failed source-row
coverage, an unclassified numbered footer, or unresolved high-risk opening OCR
disagreement. It records the specific findings in JSON for scan review. This
is a targeted completeness gate, not a claim that the remaining OCR review
queue has been proofread. Exact inline marker placement remains unresolved in
49 numeric-footnote cases; their note text and page-level backlinks are retained
and their marker labels state the source note numbers or range.

Selected earlier-book regression builds used a `b0bac02` worktree and the
same cached inputs. *A Feeling for the Organism* changes only PDF page 176
`ft` to the printed `fit` and its corresponding chapter XHTML; *Pharmako
Poeia* changes only PDF page 255 `SOLANACEE` to the printed `SOLANACEAE` and
its chapter XHTML. Both changes were verified on source crops. *Wizard of the
Upper Amazon* has identical corrected rows, coverage and EPUB members to the
baseline build; its existing manual page 67 correction keeps priority over
three-witness automation. *Chosen by Spirits* likewise has identical corrected
rows, coverage and EPUB members after section-number CSS was limited to books
where a centered number was detected. Stored regression hashes for these books
were already stale when their baseline commit was rebuilt, so they were not
accepted as new baselines.

### Low-cost numeric call recovery and focused review (2026-10-13)

A `cb3a6fc` baseline was rebuilt in a detached worktree using the same King OCR
and model caches. On this ABBYY scan the hidden text uses `^` at many printed
superscripts, including places where the main OCR reads `*`, `?`, a quote or
nothing. The new shared fallback uses that caret only as a position proposal:
it matches exactly one body row, finds one small raised component at that source
coordinate, requires two agreeing local digit readings with no conflicting
digit, and permits only a bounded punctuation-gap edit. Ambiguity abstains.
It runs only after the wider numeric search finds zero verified calls, and never
infers a digit from a note sequence or from Jev text ranking.

For King, 15 formerly unresolved calls on PDF pages 30, 40, 51, 97, 102,
118, 140, 174, 191, 208, 216, 219, 261, 283 and 292 were recovered. Every
placement and numeral was checked on an enlarged source crop. The remaining
unresolved count fell from 49 to 34; source-row coverage and its counts are
identical to baseline. The word diff consists only of those 15 marker gaps.
Only eight chapter XHTML members change; 71 noterefs, 71 backlinks and seven
figures remain. This method needs no external request. Its repeated Tesseract
crop modes are stability checks, not independent OCR engines.

`review_focus.py` provides a smaller first pass over the existing OCR review
queue. King has 51 rows where embedded, Vision and Rapid agree against the
primary, 50 where Vision and Rapid agree, and 252 other disagreement rows. All
353 stay in JSON; the 101 consensus rows get source crops in a 2.6 MB offline
sheet. The sheet exports only explicitly scan-checked decisions and never edits
the book. A 19-question, 16.8 KB Jev Choice request preview for single-token
fresh-peer ambiguities was prepared with `sent: false`; Jev cannot inspect the
scan. Neither the queue order nor this preview has measured review-time savings.
A source-bound timed study remains necessary before claiming that it is faster.

An earlier numeric-footnote book, *Chosen by Spirits*, was rebuilt with the
same caches at `cb3a6fc` and with this change. Its corrected rows, canonical
model, coverage and all EPUB members are identical; the stored regression hash
was already stale and was not accepted.

### Complete numbered apparatus for *The King and the Corpse* (2026-10-14)

The `01ffbea` baseline was rebuilt in a detached worktree against the same
OCR/model caches. It found 37 numeric calls but left 34 call-bearing pages
unresolved; 32 calls linked to notes and 39 note entries lacked exact links.
The revised build finds **91 printed calls**, creates 91 distinct note targets,
and links all 91 with backlinks. Both unresolved lists are empty. The source-row
ledger passes: the total stays 12,838; seven lines at the top of PDF page 148
move from excluded to body, and twelve lines at page 332 move from body to
notes after the source-checked footer cutoff. All six reported figures remain.

The word-by-word baseline diff was traced to the `raised-page-footnote-call`
entries in `numeric-footnote-analysis.json` and `corrections-applied.json`.
Each entry records the PDF page, physical glyph box, digit readings, and the
exact before/after text. Enlarged source strips were checked for all 58 new
page/label/position records, including these changed body pages: 55, 56, 57,
59, 63, 64, 93, 96–100, 114, 120, 142, 148, 149, 151, 166, 169, 176,
185, 186, 190, 192, 197–199, 202, 206, 207, 210, 212, 230, 237, 279,
280, 323, and 332. On pages 56, 93, 100, 142, and 148 a formerly accepted
“1” was actually the printed “2” or “3”; the independent glyph readings and
separate footer labels now prevent that relabeling. The other changes replace
OCR punctuation or a missing glyph with the printed superscript at its source
position. Page 120 retains the printed gap before the following quotation.

Several physical pages contain two or three numbered footer entries. A
complete consecutive run at the same hanging margin now divides their note
blocks and gives each a distinct target. This explains the added `Notes,
original PDF page ...` headings in the plain-text diff on pages 56, 93,
96–100, 142, 148, 149, 198, 206, 210, 280, and 332: the note wording is
retained. PDF page 148 carries the preceding chapter's final paragraph above
the new chapter's prose. Its reviewed split at normalized y=0.245 restores
those seven lines, places them in the preceding chapter, and makes calls 1 and
2 link across the chapter boundary to their notes. Source page 207 prints
`1 O. Jones`, not OCR `10. Jones`; its profile correction is source-specific.
Page 279 prints a gap in `1 [Kama`; the source text confirms the generic
bracket-gap repair. Page 332 has two footer entries beginning at y=0.5006 and
0.7034; the prior y=0.702 cutoff omitted the first and misnamed the second.

King's profile now requires the build to stop before EPUB emission if any
printed call or note link remains unresolved. *Chosen by Spirits* was rebuilt
at both commits using the same caches: plain text, corrected rows, canonical
model, lexical audit, apparatus, and coverage are byte-identical (23 numeric
links, none unresolved). This required retaining independently verified font
evidence for a sole note 1 on its PDF pages 107 and 194; page 194's scan
visibly prints the raised 1 despite a noisy digit OCR vote. Stored regression
hashes were not accepted merely to silence a changed report.

The other earlier numeric-footnote book, *Obryad i folklor v sibirskom
shamanizme*, was also rebuilt at both commits with the same caches. Its word
diff changes only source-checked raised-call punctuation on PDF pages 15, 26,
72, 102, 111, 112, and 234, and restores a printed full stop after call 5
on page 131. Enlarged scan strips show the numeral before the full stop and
no question/exclamation mark before it. Page 26's second printed call now
links to its own note; a new plain-text note heading reflects that split.
Numeric links rise 30 to 32, unresolved note entries fall 28 to 27, while
source-row coverage counts and all ten figures are unchanged. The remaining
unresolved entries in that older book were not accepted as a new baseline.


### Potapov: Алтайский шаманизм (2026-10-18)

Source: `input/Potapov_Altayskiy-shamanizm.pdf`, 321 image-only pages.
The title, full author name, publisher, date and ISBN 5-02-027324-4 are
source-checked against PDF 1, 2 and 321. The title page supplies the EPUB cover;
the dedication on PDF 3 is retained in the edition information. No external
metadata or reconstructed missing material is imported.

`config/altayskiy-shamanizm/book.json` records the source hash, reviewed main
chapter ranges, opening cutoffs and artwork boxes. All 321 pages were inspected
in contact sheets, with enlarged checks of the openings, bibliography boundaries,
index, colophon and every retained image crop. The scan contains two photographic
plates on PDF 204–205 (caption: «Рис. 5. Шаманка в маньяке»), three opening
vignettes and three closing ornaments. Small photographic captions remain inside
the facsimiles. The two-column terminology index is recognized column by column.
This is sampled textual review and a full visual inventory, not complete
proofreading or a measured whole-book OCR accuracy score.

Notes follow the introduction and each main chapter: the reviewed note zones
begin at PDF 18 (y=0.418), 107 (0.590), 233 (0.485) and 298 (0.262).
Subsequent note leaves continue the same source groups. The conclusion ends on
PDF 315 above its four references and the abbreviations list: a chapter split at
y=0.535 preserves both parts. Hanging-reference layout on that mixed page applies
only to abbreviations below y=0.59; the concluding prose and four references
above it retain their ordinary first-line indents. Notes retain grouped
page navigation; individual source superscripts have not been fully recovered or
linked. Russian, foreign-language citations and indigenous transliterations remain
subject to the offline review queue.

Vision is primary except for the English summary (PDF 319–320), which uses
English Tesseract. Bibliographic pages use Russian+English Tesseract witnesses;
other pages use Russian. All three OCR engines retain their independent cached
observations. Ten checked overlays restore four raised initial note labels read
as apostrophes, three damaged conclusion-reference labels, two OCR errors
in the English summary's first paragraph, and the visibly printed щ in the
opening «непрекращающийся». The last is a reviewed exception: automatic seam
letter substitution deliberately requires repeated corpus evidence, absent here.
They preserve the printed wording; no editorial spelling normalization is used.

The generic `separate_undotted_notes` option adds HTML line breaks for consecutive
numbered note entries whose source starts are indented beyond the local
continuation margin. It changes no canonical words, styles or source anchors.
Sparse or absent geometry and nonconsecutive labels abstain. Numeric citation
continuations at the ordinary margin remain joined. The option defaults off;
existing profiles are unchanged. Focused tests cover these cases and preserve
legacy dotted-note behavior.

Rebuild recipe:

```sh
OMP_THREAD_LIMIT=1 .venv/bin/python scripts/pipeline.py \
  input/Potapov_Altayskiy-shamanizm.pdf \
  --profile config/altayskiy-shamanizm/book.json \
  --work work/altayskiy-shamanizm --output output/altayskiy-shamanizm \
  --skip-extraction
```


### Concurrent OCR cache publication (2026-10-18)

Two forced-overlap tests reproduce the original failures at `e0449e0`: a word
crop reader observes a truncated PNG while another build writes the same key,
and a page extraction loses its image when an overlapping extraction deletes the
shared filename. These are distinct races; retrying or merely using atomic JSON
writes does not fix their image lifetimes.

`write_bytes_atomic` now publishes complete binary cache entries through unique,
closed staging files. Word crops, context crops and gap-recovery crops use it;
fragment audit crops share the same helper. Crop digests come from the bytes
rendered by that writer. Cached recognition is reused only when its PNG exists
and matches its stored checksum, so damaged images from older runs are rebuilt.
Page extraction uses a private temporary directory for each page/column and
cleans it on both success and failure. Reused OCR-page JSON is also atomic.
Cold Vision compiles use private build directories and atomically publish
executables keyed by Swift source, allowing different source revisions to share
a work directory without rewriting each other's binaries. Outputs remain in
separate directories.

The six concurrency tests cover suspended partial image writes, overlapping
extraction cleanup, missing/corrupt cached crops, failed publication, failed OCR,
and simultaneous cold compiles for matching and different Swift sources. Both
forced overlaps fail on the original code and pass on the corrected code. Four
real cold extraction jobs (two Tesseract and two Vision) sharing one work cache
also passed; both engines' page JSON matched their previous cached observations
exactly, and all private scratch directories were removed.

The Potapov build additionally exposed a dictionary-only Russian-letter repair
changing the correctly recognized Altai transcription «Акі» to «Аки». The dot is
visible in the PDF 316 index crop. The generic rule now preserves an i-family
letter when an aligned independent engine corroborates that original token,
including case differences. This narrows substitutions; it adds no textual
edits. Tests cover both transliteration and historical dotted-letter spellings,
contradictory normalization, and the existing ordinary-Russian fallback.


Regression review of the initially broader glyph guard found one unwanted word
change: *Chosen by Spirits*, PDF 171, would restore OCR «соответствуєт» where the
scan clearly prints «соответствует». An *Obryad* audit entry on PDF 272 changed
without a text change; its header prints «Часть». Enlarged source strips were
checked for both. The final guard is therefore limited to the visibly distinct
i-family (І, і, Ї, ї), retaining the existing e/є look-alike behavior for ordinary
Russian print. This is a general alphabet distinction, not a page/phrase exception.
The narrowed tests cover agreeing-but-wrong e/є OCR as well as corroborated dotted
letters. Stored older-book baselines have not been accepted to hide differences.


Final checks of *Chosen by Spirits* and *Obryad* against fresh `e0449e0`
worktree builds found byte-identical EPUBs, text, canonical models, corrected
rows, coverage, apparatus and correction decisions. The only regression-snapshot
difference is `lexical-repair.json/resources/span_repair.py`: that source checksum
now records the shared atomic binary helper refactor. Removing just this resource
checksum makes each complete lexical report identical. Full-output differences
outside snapshots are runtime counters, the build-input fingerprint and review
HTML's checkout-relative source links. No older baseline was updated. Two full
*Obryad* builds also completed concurrently against the same work cache with
identical outputs, reproducing the formerly failing execution pattern safely.
The final suite passes all 549 tests.


The optional lexical pass was evaluated and rejected for this profile. Its 59
accepted proposals were inspected against enlarged source strips; several
shortened valid inflected words or indigenous terms (for example PDF 271
«молениях» and PDF 283 «Кудай»). Therefore `repair_lexical_confusions` is false
for this book; none of those automatic proposals are published. This feature
selection does not override a shared rule or change earlier profiles. Remaining
OCR errors belong to the review queue; this conversion does not claim fully
proofread text. Candidate-generation and source-crop evidence from the
experimental run remain under `work/altayskiy-shamanizm/`.


Delivery validation: the final Potapov profile passes source coverage (13,998
body rows and 1,587 note rows, with 354 explicitly excluded rows), text-quality
gates and a deterministic cached rebuild. The new `altayskiy-shamanizm`
regression case and initial snapshot were added only after source/image review;
all previous baseline entries are byte-for-byte unchanged as JSON values. The
final chapter opening retains «Вопросы теологии» and reconstructs
«непрекращающийся». UTF-8 render samples cover the introduction, first chapter,
abbreviations, terminology index and English summary; all eight retained
figures were checked against the scans. Grouped notes and remaining OCR review
limitations described above still apply.

The completed final pipeline also writes an offline review sheet (7,536
occurrences in 2,559 pattern groups) and passes EPUBCheck with zero errors or
warnings. The reviewed EPUB SHA-256 is
`b54024972c161f013663275e2ef8523c605934f12af24f070d245440f6336220`.
`work/altayskiy-shamanizm/delivery-validation.json` records the final checks.


### Page-first prose incorrectly promoted to navigation (2026-10-18)

The Potapov PDF 51 (printed 51) begins «М. Кашгарского. Упоминание о
«шаманском языке» есть и у». This is a full-width prose continuation of PDF
50, ending «встречается уже в словаре». An enlarged scan confirms ordinary
body type and continuation on the following line. The image-only subheading
rule had accepted the missing preceding row as if its spacing test passed,
marking the line as a heading and adding `section-2-82` to EPUB navigation.

The shared detector now requires independent title evidence for a page-first
line: narrow measure (at most 65% of the local body width), uppercase lettering,
or the existing opt-in centered italic style. Full-width mixed-case prose
without a preceding row abstains. Interior labels still require the existing
preceding sentence/spacing tests. Audit descriptions now distinguish page-first
evidence from measured preceding spacing; there is no book/page/phrase override.
Regression tests reproduce the false positive on ordinary and chapter-opening
pages, with adaptive detection enabled and disabled; positives retain narrow,
uppercase and centered italic headings. The final suite passes 552 tests.

Both versions were rebuilt from commit `19d87c0` and the modified tree using the
same OCR caches. Potapov's fresh baseline exactly matches its committed snapshot.
The modified book retains every word, identical source coverage and apparatus,
and all figures. Only the erroneous heading is removed; the paragraph joins
across PDF 50–51, with a normal `<p>` and no contents entry. Canonical model,
corrected rows and TXT whitespace change accordingly; EPUB changes are confined
to chapter 2 and navigation. The reviewed Potapov snapshot is updated for these
changes only.

A detector replay over cached rows for Daimonic Reality (319 pages), both
Concentration and Meditation profiles (252 pages), both Obryad profiles (308
pages), and Potapov (321 pages) adds no headings and removes only this line and
Obryad PDF 152's first prose line «В недавно вышедшем сборнике «Памятники
культуры народов». The Obryad scan confirms ordinary opening prose below the
printed chapter title; the actual title remains. Genuine page-first titles,
including the centered Interlude title pair, survive the narrowed rule.
Evidence and comparisons are retained in
`work/altayskiy-shamanizm/heading-fix/`.

Fresh Obryad baseline/current builds likewise retain identical word sequences,
coverage, apparatus and complete lexical-repair audits. The sole heading removal
on PDF 152 changes model/row classification and TXT whitespace; EPUB differences
are confined to chapter 9 and navigation. No text corrections, notes, backlinks
or media are lost. Its existing stored baseline already differs from fresh HEAD
in the previously documented span-helper checksum; neither Obryad baseline was
accepted here. Fresh-output comparisons isolate this change independently.

The published rebuilt Potapov EPUB matches the reviewed snapshot and passes
EPUBCheck with zero errors or warnings. Its SHA-256 is `6d2c19c272f554792c2bc69d64c8243afbde7318e274f2e52db2cac6bc91ecf9`.
The offline review sheet is regenerated. Validation is recorded in
`work/altayskiy-shamanizm/heading-fix/validation.json`.


### Composite printer footers excluded from reading text (2026-10-18)

On Potapov PDF 51, the printed gathering mark `4*` sits left of the folio `51`.
OCR merged them into one wide row. The original layout detector recognized only
pure numeric folios, and the short-footer fallback stopped at four characters,
so `4* 51` entered prose. The same failure affected recurring author/gathering
labels and OCR-damaged signatures. This is margin matter, not a textual typo.

The shared layout analysis now extends the existing folio sequence using at
least five distinct supporting pages. Repeated numeric observations on one page
cannot outvote a sequence. Composite rows must agree with the printed/PDF offset,
the local median/MAD footer band, compact line height and the outer folio edge.
Two numeric groups must span a broad box, protecting compact arithmetic and
citations. Decoration-prefixed folios can be narrow. Repeated textual printer
labels require three exact seed pages with matching folios and geometry; damaged
initials may match only an established family with an exact final long word,
unique bounded similarity and no fuzzy propagation. Bare labels require the
known family and a compact left-side box in the same footer band. There is no
Potapov phrase, page or coordinate override.

`corrections-applied.json` records each exclusion with rule, page, source box and
geometry evidence. `layout-analysis.json/footer_analysis` records supporting pages, label families,
accepted rows with their geometry controls, and plausible but unaccepted rows for
review. Rows rejected by geometric evidence are retained. The final text-quality
gate independently checks source coordinates and blocks EPUB publication if any
detected footer row is reintroduced into body text or notes, including after a
text edit. This check covers recognized footer matter; unrecognized OCR still
requires source review. Tests cover sequence offsets, sparse/duplicate evidence,
merged and damaged labels, wrong folios/positions, compact arithmetic and low
prose, source preservation, and the final leakage check. All 560 tests pass.

The preceding heading fix remains in place. A fresh baseline checkout at
`19d87c0` plus that heading patch, against the same OCR caches, exactly reproduces
the heading-only Potapov snapshot. Thus the following differences isolate footer
analysis. All 34 accepted footer rows were visually checked in enlarged scan
strips. PDF 3's `1* 3` was already excluded; the other 33 rows are newly excluded:

| Source pages | Printed matter and reason for exclusion |
| --- | --- |
| 17, 33, 49, 65, 81, 97, 113, 129, 145, 161, 193, 209, 225, 241, 257, 273, 289 | Gathering number, author label and outer folio; all are printer matter in the scan, including damaged OCR initials/numbers. |
| 35, 51, 67, 83, 99, 131, 147, 195, 227, 259, 275, 291, 307 | Starred gathering number and outer folio. PDF 147 prints `10*`, misread as `10%`; geometry excludes the row without rewriting its OCR. |
| 177, 305 | The recurring gathering/author label, with the folio separately observed or absent from that OCR row. |
| 274 | A decorated folio, misread as `• 274`; the scan confirms page-number matter. |

Every retained source row and its text is identical; no source rows are added.
Word-by-word diff deletes only the above printer matter and restores three
previously interrupted page-turn joins: PDF 131–132 `перевод- / чиков`, PDF
209–210 `Историко-этногра- / фический`, and PDF 307–308 `происхож- / дения`.
Enlarged source strips confirm all three. Coverage changes from 354 excluded,
13,998 body and 1,587 note rows to 387 excluded, 13,968 body and 1,584 note rows.
Apparatus is identical, all figures and links survive, and EPUB changes are
confined to chapters 1–5. Original page-navigation anchors remain available.
The Potapov snapshot is updated only after this review. Evidence is retained in
`work/altayskiy-shamanizm/footer-fix/`.

Layout replay on 15 earlier profiles preserves every original header/footer row
and inferred page-number offset. Fresh Chosen by Spirits and Obryad builds from
the heading-only baseline and footer-fixed tree produce identical regression
snapshots, EPUBs, text, correction audits and lexical audits. Stored earlier
baselines remain unchanged; their previously documented stale fingerprints and
heading differences are not accepted away. The final Potapov rebuild matches its
reviewed snapshot, with the reported `4* 51` absent.

The final EPUB passes EPUBCheck with zero errors or warnings; SHA-256 is
`7f3ec04e421190f72f12f8c92e4906e242fea87f336b1a1a6d26e28d869c4bee`. An independent build with footer-exclusion audit records
reproduces every regression snapshot field and EPUB byte. Its 34 new audit
entries and matching build report are published alongside the same validated
reading artifact. Validation is recorded in `footer-fix/validation.json`.


## The Antipodes of the Mind conversion (2026-10-19)

The supplied Benny Shanon PDF has 488 scanned leaves and an ABBYY hidden text
layer, no PDF bookmarks, and a source SHA-256 of
`eb6dfa0ed49ce75af562aa9b94501a77e2dbb2ddf83299680b940521d99c3f5e`.
The source diagnostic finds no painted-text overlay evidence in its deterministic
sample; this does not certify unsampled pages. Fresh Tesseract, RapidOCR and
Apple Vision observations are retained in `work/antipodes-of-the-mind/`. Vision
requires access to the local macOS recognition service outside the agent sandbox.
No book excerpts were sent to a remote language-model service.

### Reviewed source structure

`config/antipodes-of-the-mind/book.json` records the prologue, three parts, all
23 chapters, epilogue, quantitative appendix, references and index. The opening
epigraphs begin around y=0.24, above the old default chapter-body cutoff of 0.27;
reviewed title boundaries retain their first lines. The title and publication
page are represented by the generated title and checked reflowed publication
text. The cover is typographic: the supplied file starts with a title page, not
an identified cover. Both print ISBNs are retained in the publication text; the
binding of this scan is not inferred.

The appendix splits printed 419 into PDF 428/429, 420 into 430/431, 428 into
439/440, and 429 into 441/442. Continued halves receive b labels, retaining the
ordinary printed label on the first half. Quantitative tables use checked source
crops and lossless PNG exports rather than flattening unrelated cells into prose.
The surrounding text on mixed PDF 419 and 426 remains reflowable. The single
visible uncaptioned artwork leaf, PDF 413, is preserved. The Figures notice
describes four illustrations, but additional artwork is not invented.

The index's first page (PDF 466) has a full-width introduction above its two
columns. A full-height split would cut that introduction in half. The shared
`index_column_starts` setting now describes the vertical transition: one upper
OCR clip, then left and right lower clips. `page_columns.py` supplies both fresh
OCR clipping and embedded/native witness column assignment. Crop coordinates
map through both axes back to page coordinates, and build preflight rejects
changed clip geometry until it is re-extracted. Other profiles omit the setting
and retain their previous two-column behavior. Tests cover complete region
coverage, nonzero crop origins, separate column order, native/embedded agreement
and invalid boundaries. Reviewed per-page gutters avoid cutting the ends of
left-column entries.

Footer review combined embedded-type proposals with independent fresh-engine
proposals and enlarged source crops. Inline superscripts and smaller quotations
were rejected as cutoffs. A malformed first label can hide an earlier note in a
multiple-note footer: PDF 273's note 5 was read as `s` in the old layer, while
note 6 was recognizable. The cutoff was moved to the actual beginning of note 5,
without changing its text. The unclassified-footer build guard then caught the
long note on PDF 339 beginning near y=0.58. The proposal helper now considers the
lower half rather than only the bottom third, preserving its small-type, gap
and no-body-prose-below checks. This remains review-only; a regression test
protects small quotations followed by body prose.

### Rejected text-extraction optimization

`build_resources.page_text()` decodes and serializes scan image blocks before
filtering them out. Removing `TEXT_PRESERVE_IMAGES` preserved text and geometry
and appeared faster, but changed later OCR crop pixels through MuPDF's image
store. Chosen by Spirits PDF 96 lost the correct repair “шапка”. Warming the image
store using `get_image_info(xrefs=True)` fixed that book and a synthetic Group 4
fax-scan probe, but the wider audit then found Daimonic Reality PDF 298 changed
note 11 to 1 and failed its endnote sequence check. The unchanged HEAD build
succeeded and preserved 11. The optimization is therefore entirely rejected;
the original unrestricted dictionary extraction remains in production. A new
synthetic test explicitly demonstrates the cold-crop drift and requires the
shared helper to preserve the original crop pixels. Text and bbox equality alone
are insufficient evidence for an extraction performance change. Intermediate
optimized builds and their lexical gains are not accepted baselines.

### Earlier-book difference review

Stored snapshots are not treated as quality scores. Fresh builds at HEAD
`26afe21` using the same caches reproduce the task tree's complete snapshots for
The Natural Mind (both editions), Shamanic Trance and A Feeling for the Organism.
Their observed differences from older accepted snapshots therefore predate this
conversion's changes. Historical accepted snapshots are also rebuilt in detached
worktrees. The Natural Mind at `5ec849d` exactly reproduces both accepted
snapshots. The earliest `3ec72d2` snapshot commit omitted the then-local book
profiles; recovering them from their first tracked revision `cfc288a` allows its
Shamanic Trance and Pharmako/Poeia builds to reproduce their accepted snapshots
exactly. This recovered-profile provenance is retained in the audit evidence.

Source-checked differences so far:

| Book | Difference and source evidence | Assessment |
| --- | --- | --- |
| The Natural Mind, both editions | PDF 223 prints 1969; PDF 232 and 233 print 189. Audits use `citation-year-digit` and `witnessed-index-digit`; old OCR had 196g/18g. | Three improvements; identical coverage counts and apparatus. |
| A Feeling for the Organism, both editions | Fresh historical `89817d2` outputs preserve the accepted text; 63 source rows differ in the new build. Enlarged crops of all 63 confirm 64 printed em dashes (`two-fresh-em-dash`), “thoughtful” on PDF 13 (`fresh-word-for-nonword`), and “fit” on PDF 176 (`three-witness-initial-word`). | Improvements. Coverage, notes and backlinks are identical; all 18 figure stems survive, with four line-art exports changing JPEG to PNG. |
| Pharmako/Poeia | PDF 6, 92, 111, 131, 186, 230 and 247 visibly separate or illegal, of kentucky, of life (twice), of two, of ivy and of fascination. `source-word-spacing` retains fresh row/crop witnesses. PDF 255 prints SOLANACEAE, restored by `three-witness-initial-word`. | Eight improvements; all eight full source-row crops checked. |
| Shamanic Trance | No words, coverage, apparatus, notes, backlinks or figure inventory change against the historical accepted build. Cover and back cover resize from 1200×1800 to 1120×1680 under the existing reader-viewport export rule. | Image-size tradeoff, not a text-quality improvement. |

Word diffs, source-row mappings, audit links and enlarged source strips are under
`work/antipodes-of-the-mind/`; accepted historical builds and fresh HEAD builds
are separate from the current regression outputs. Baselines are not accepted
merely because a build reports changed.

The Organism historical replay's only deviations from its stored snapshot are
JPEG asset hashes under today's rendering/encoding environment; its text and
canonical snapshot fields reproduce the accepted values. Pixel verification of
all 18 current figure-cleanup exports passes. This does not convert an encoding
difference into a textual improvement. `organism-audit-0.png` through
`organism-audit-6.png`, `organism-audit-links.json`, and the historical word diffs
record the full row-by-row inspection. Some other OCR errors remain unchanged;
this is a difference review, not a claim of complete proofreading.

The Skilled Helper historical `cfc288a` replay exactly reproduces its accepted
snapshot. All ten changed diagrams were compared side by side with the fixed
current build (`skilled-image-review-0.png` and `-1.png`): the existing export rule
reduces their widths to 1264 pixels, retaining aspect ratio and the complete
content. This is a resolution/size tradeoff, with identical text and apparatus,
not evidence of improved transcription.

Chosen by Spirits has 27 word-level differences and 39 changed source rows after
the pixel-stability fix. All 39 were mapped to their audit entries and inspected
against fresh enlarged source crops (`chosen-final-0.png` through `-5.png`,
`chosen-final-audit-links.json`). The lexical changes restore printed Russian
letters/words, initials, running headings and caption text; numero and Roman
numeral changes normalize encoding. One important limitation: PDF 22's changed
`ХІ` → `XI` is encoding normalization of an already incomplete reading; the
print says XVII. It is not counted as an OCR accuracy improvement. Other unchanged
errors remain visible (for example missing letters beside corrected words).
The fixed task tree and unchanged HEAD have identical full Chosen snapshots, so
these changes predate this task. No blanket baseline acceptance is justified.

### Chapter-continuous note labels and technical notation

Antipodes uses chapter-continuous numeric footnote labels. The opt-in
`numeric_footnote_numbering: "chapter"` recognizes consecutive footer runs that
start above 1 and verifies every footer prefix against its own scan glyph. It
supports two-digit labels only when aligned raised components and crop readings
agree. Known conflicting digits cannot be replaced by the legacy “1” shape
heuristic. Default page numbering retains earlier-book behavior. Dedicated tests
cover arbitrary consecutive runs, contradictory digits, two-component labels,
and a later note whose own scan establishes its label.

The source's Consciousness₁–₅ and Self₁–₃ technical notation on PDF 278–280 is
badly damaged by all OCR engines; the hidden layer also lacks reliable subscript
geometry. Exact row overlays preserve the scanned subscripts after visual review
of the defining passages, including the later Consciousness₄ reference on PDF
366. These are source-specific, preconditioned transcriptions, not a general
word-replacement rule. The bibliography's case-only GOSWAMI correction is also
bound to its source and review evidence: the quality gate's case-folded token
comparison otherwise cannot distinguish the corrected initial token.

Wizard of the Upper Amazon's historical `c95b485` build reproduces its accepted
snapshot. The fixed current build has identical rendered text, canonical model,
coverage counts, notes and backlinks. Its sole corrected-row change is on the
excluded scanned contents page (PDF 10): `Pision-Causing` → `Vision-Causing`,
confirmed by `wizard-toc-source.png` and `fresh-word-for-nonword` evidence. Both
maps retain their full content and aspect ratio while shrinking from 1059×1956
to 910×1680 (`wizard-maps-review.png`). Thus the row change is an improvement;
the map changes are the same existing viewport-size tradeoff.

Otherworlds has 63 word-level changes across 62 corrected source rows, all mapped
to audit entries and inspected in `otherworlds-final-0.png` through `-7.png`.
They largely restore printed letters in prose and bibliography and year digits.
The fresh unchanged HEAD reproduces the current rendered text, model, coverage
and package; only the lexical decision report differs. These changes therefore
predate the Antipodes work. The review does **not** approve the set wholesale:
PDF 252 now retains `Soci-ely` where the earlier output joined the already damaged
`Sociely`; the scan prints a physical `Soci-` / `ety` wrap. This remains defective
and the added retained hyphen is not an improvement. Other partial repairs, such
as `Fi-rotherapia` → `Fi-totherapia` and `chorac-five` → `chorac-tive`, improve a
letter while leaving earlier wrap/spacing errors. Their source rows are retained
for further generic reconstruction work. No baseline is accepted from this set.

The first visual Antipodes preview exposed why hidden OCR typography must be
reviewed: whole appendix prose was tagged bold and became a sequence of headings.
The source profile now disables PDF style transfer, uses existing scan-geometry
heading/font-metric recovery, and excludes the measured running-head band above
normalized y=0.098. Scanned contents/list/epigraph leaves preserve source line
breaks. These are measured source-format facts, not phrase-based text overrides.

After fully restoring unrestricted image decoding, Daimonic Reality's complete
current snapshot exactly matches the fresh unchanged HEAD snapshot
(`daimonic-final-head-differences.json`, zero differences). Against accepted
`89817d2`, its single word change is `spacecraff` → `spacecraft` on PDF 173,
verified in the full source row (`daimonic-spacecraft-source.png`) and its
`fresh-word-for-nonword` audit. Notes, backlinks and coverage counts remain equal;
the back cover's only content-preserving change is existing viewport resizing.
This is one textual improvement, independent of the rejected optimization.

Both Concentration and Meditation editions hit the same newer quality gate on
unchanged HEAD: PDF 3's first “It” conflicts with fresh OCR “Ir”. Enlarged source
review confirms the existing “It” is correct (`concentration-gate-source.png`).
The historical `c793c7c` replay preserves accepted text, model, EPUB and apparatus;
only lexical-decision report hashes differ. This is a pre-existing gate false
alarm, not demonstrated text damage. Chukchi's historical `e1d5310` replay exactly
passes its accepted snapshot, while unchanged HEAD and the task tree share the
same 46 unresolved high-risk rows. Those disagreements are not 46 proven errors;
no gate or baseline is waived merely to obtain a green batch.

All 47 proposed chapter-footer prefix edits were visually inspected in
`footer-label-review-0.png` through `-3.png`. Two crop-consensus readings would
have damaged correct existing 8s (PDF 33 and 131), and another read PDF 437's
printed 6 as 4. Chapter mode now refuses to overturn **any** different existing
numeric prefix from crop consensus alone; it retains the conflicting evidence
for review and abstains from linking. A regression test captures that failure.
Three genuinely damaged numeric prefixes (104, 308, 437) are restored through
exact source-reviewed row overlays. The other source-confirmed symbol-to-digit
recoveries remain generic. This review demonstrates why OCR agreement cannot
substitute for source review, even when all crop passes agree.

Обряд и фольклор в сибирском шаманизме has 116 changed source rows against
historical `0f4ed46`. Every row was visually checked in `obryad-source-0.png`
through `-12.png` and linked to its audit in `obryad-final-source-rows.json`.
Printed em dashes, Russian initials/letters and final note punctuation are
restored; many differences only normalize № or Latin Roman-numeral encoding.
Some normalized running heads retain pre-existing wrong numerals, and the dot
added after note 5 on PDF 131 leaves an older stray bullet intact: neither is
presented as complete error correction. The two additional links are PDF 26's
printed calls 1 and 2, source checked in `obryad-added-call-1.png` and source sheet
0. No old call disappears when compared by source page, label and target instead
of the changed anchor-ID format. Body/note/excluded coverage counts remain
13,551/365/456. All eight figures/diagrams remain; side-by-side `obryad-images-0.png`
and `-1.png` show complete content at the existing smaller viewport dimensions.

### Final verification and delivery

The final profile's upper margin is 0.098 rather than the initial 0.10 estimate:
review of every long excluded margin row found two genuine first body lines at
0.09927 (PDF 11 and 77). Both are retained; all remaining long margin exclusions
are running heads. This catches a limitation of coverage accounting: a row can
be explicitly excluded and still need a source-based justification.

Final delivery is `output/antipodes-of-the-mind/antipodes-of-the-mind.epub`.
EPUBCheck reports zero fatals, errors, warnings or infos. Source-row coverage
passes with 19,514 body rows, 446 note rows and 566 explicitly excluded rows.
There are 35 reflow sections and 16 source-image assets (one artwork and fifteen
table crops). The numeric stage recovers 59 call markers; 55 calls are linked.
52 unresolved call locations retain grouped page notes and return links rather
than guessed associations. This is not a claim of complete manual proofreading
or complete numeric linkage. Review sheets and OCR candidates remain beside the
EPUB. The profile contains 39 exact, source-reviewed transcription overlays.

A fresh final replay has zero differences across the complete regression
snapshot, including text, model, coverage, apparatus, image inventory, EPUB
members and EPUB bytes (`delivery-replay-differences.json`). Final package SHA-256:
`07a46e251d967a9f1f25ad83b48082f4b2c52b35417c07cd10424221ee58f4e2`;
the report hash matches the delivered bytes. Final visual review uses offline
rendered PNGs from the actual delivery XHTML, including contents, technical
subscripts, appendix/table layout and index. Browser file preview was unavailable;
no browser policy was bypassed.

All 570 unit tests pass, Black leaves all 125 Python files unchanged, and
`git diff --check` passes. The final earlier-book replay covers all 18 cases:
15 complete snapshots are identical to fresh unchanged HEAD builds; the other
three reproduce the same pre-existing quality blocks (Chukchi and both
Concentration editions). Against the older stored accepted hashes the batch has
2 passes, 13 changed cases and those 3 failures. The historical/source audit above
explains why “changed” is not a quality verdict. **No earlier baseline was
accepted or modified.** Exact HEAD comparisons are saved in
`final-earlier-head-comparisons.json`; historical word diffs, source strips and
per-row audit mappings remain under the book's work directory.

The Обряд reading edition has one additional word change beyond the conservative
edition's 116 word diffs: PDF 47 `внебнем` → `внешнем`, verified against
`obryad-reading-extra-source.png` and its `fresh-word-for-nonword` audit. Both
reading and conservative final snapshots independently match unchanged HEAD.


## Cross-book manual-correction audit and shared repairs (2026-10-19)

The audit covered 17 profiles, 510 transcription overlays, 26 separate editorial
entries, 658 scan acknowledgements and 22 line-join decisions. Page-stage replay
identified 17 overlays whose complete replacement rows and bounding boxes were
already reproduced by `three-witness-initial-word`: Natural Mind (1), Otherworlds
(7), and Wizard of the Upper Amazon (9). Their full before/after builds retain
identical text, corrected pages, canonical models and EPUB bytes. Retire only
those proven overlays; page-stage non-reproduction does not prove the remaining
entries necessary, since reconstruction and lexical repair also run later.

Citation suffix repair now requires two independent fresh readings at the same
lexical slot. It keeps every non-year word and four-digit year base aligned,
handles repeated years with different suffixes, and derives the letter from
witnesses rather than a digit-to-letter map. A valid four-digit year is never
extended. Rows with pending manual overlays remain protected, preserving their
replacement preconditions. Each event has rule `two-aligned-citation-suffixes`,
page, bbox, both witness rows and positional readings. Antipodes gains 72
source-verified repairs; the word diff contains only these suffix changes.
The following table records every changed occurrence (repeated entries on a
page represent separate source locations). All replacements match the print.
Exact bboxes and source-strip panels are in
`work/manual-edit-improvements/reviewed-suffixes.json`; panels 1–71 are in
`suffixes-1.png` through `suffixes-6.png`, and bibliography PDF 462 is in
`suffix-p462.png`. The fixed Vision/Rapid diagnostic found 71 eligible occurrences. Production
uses the profile-selected independent pair: on Vision-primary bibliography
PDF 462, Tesseract and Rapid both read `1993b`, supplying the 72nd repair.
Vision itself is the damaged primary there and is not counted as a fresh vote.

| PDF page | Source-verified suffix changes |
| --- | --- |
| 23 | `19782` → `1978a`; `19862` → `1986a` |
| 25 | `19734` → `1973a`; `19738` → `1973b` |
| 36 | `19842` → `1984a`; `19844` → `1984b`; `19865` → `1986b`; `19732` → `1973a`; `19734` → `1973a`; `19732` → `1973a`; `19734` → `1973b` |
| 41 | `19736` → `1973b` |
| 42 | `19932` → `1993a`; `19934` → `1993a` |
| 43 | `19892` → `1989a`; `19934` → `1993b`; `19894` → `1989b` |
| 44 | `19934` → `1993a` |
| 55 | `19734` → `1973b` |
| 56 | `1973¢` → `1973c` |
| 81 | `19662` → `1966a` |
| 93 | `19892` → `1989a` |
| 96 | `20025` → `2002b` |
| 106 | `19784` → `1978b` |
| 114 | `19842` → `1984a`; `19862` → `1986b` |
| 126 | `19732` → `1973a`; `19736` → `1973b` |
| 156 | `19842` → `1984a`; `19864` → `1986b` |
| 167 | `19882` → `1988a`; `19932` → `1993a` |
| 174 | `19932` → `1993a` |
| 176 | `19932` → `1993a` |
| 186 | `19782` → `1978a` |
| 188 | `20002` → `2000a` |
| 191 | `19732` → `1973a` |
| 225 | `19732` → `1973a` |
| 235 | `19982` → `1998a` |
| 257 | `19854` → `1985b`; `19854` → `1985a` |
| 259 | `19852` → `1985a` |
| 260 | `19792` → `1979a` |
| 275 | `19885` → `1988b`; `19892` → `1989a` |
| 296 | `19892` → `1989a` |
| 318 | `19934` → `1993a` |
| 319 | `19732` → `1973a` |
| 320 | `19932` → `1993a` |
| 328 | `19784` → `1978b` |
| 329 | `19934` → `1993a` |
| 332 | `19794` → `1979b`; `19842` → `1984a` |
| 335 | `19784` → `1978b` |
| 344 | `19932` → `1993a` |
| 345 | `19932` → `1993a` |
| 347 | `19934` → `1993a` |
| 349 | `19932` → `1993a` |
| 355 | `19894` → `1989b` |
| 356 | `19732` → `1973a`; `19792` → `1979a` |
| 357 | `19934` → `1993b` |
| 365 | `19934` → `1993a` |
| 370 | `19794` → `1979a` |
| 378 | `19982` → `1998a` |
| 381 | `19932` → `1993a` |
| 385 | `19934` → `1993a` |
| 389 | `19842` → `1984a` |
| 409 | `19932` → `1993a` |
| 422 | `19732` → `1973a`; `19864` → `1986b` |
| 462 | `19936` → `1993b` |

Native PDF extraction now composes separately positioned accents before
constructing inline ranges. Unicode accent identity, overlapping glyph boxes,
near-coincident origins, a unique adjacent base and NFC composition are required.
For a glyph encoded as `€`, the embedded font must independently draw two raised
similarly sized dots. The renderer checks that glyph in a separate in-memory
font probe; actual euro glyphs and nonoverlapping marks remain literal. Source
font names, phrases and page coordinates are not overrides.

Letter Kills PDF 20 has `u¨` → `ü` twice and `o¨` → `ö` once; PDF 22 has
`u¨` → `ü` three times and `€a` → `ä` three times. These reproduce the nine
accents in six reviewed overlays, which were removed. The complex Polish
transcription on PDF 7 remains manual. Full-book plain text is unchanged.
Two style differences are improvements: PDF 22 keeps only `Hebräer` italic,
leaving `, übersetzt` roman; the second row keeps `Hebrär,”` roman and begins
italics at `Jahrbücher für Speculative Philosophie`. The old multi-span manual
replacements had widened these ranges. Embedded font spans and source crops
confirm both boundaries. No other native model differences occur in that book.

The same generic rule repairs Shamanic Trance PDF 200 and 264, `Aves´a` →
`Aveśa`. Both acute marks sit over the printed s; rendered source crops confirm
`Aveśa` in each bibliography entry. The two `native-detached-accent` audits
record their glyph origins and boxes. These are the only new word changes in
that book. Skilled Helper remains unchanged.

The quality gate now compares the actual rendered first word before deciding
whether its raw OCR disagreement remains unresolved. A checked case-only repair
can resolve that word even when case-folded tokens are equal. Punctuation-only
changes, edits later in the row, and capitalization that still contains damaged
mixed case do not resolve it. Antipodes' `GOswAMI` → `GOSWAMI` transcription now
passes without its separate acknowledgement workaround; the exact source-checked
transcription overlay remains. Removing the acknowledgement does not waive any
other review row.

One report-only difference needs explicit accounting: Otherworlds lexical
crop evidence for PDF 139 `beliets` → `beliefs` and a second `each` crop has
changed cache and PNG hashes. The two crops retain their dimensions and OCR
readings; 20/27,025 and 33/19,950 pixels respectively differ by exactly one
gray level at most. The lexical decisions, corrected pages, canonical model,
plain text and EPUB are identical. An unchanged baseline replay reproduces its
original fingerprints, and the isolated candidate reproduces the candidate
fingerprints. The observed change is limited to grayscale rounding in evidence; its trigger
was not isolated. It introduces no additional text edit; the accepted regression baseline is deliberately not refreshed.
Both source readings remain correct. Pixel comparisons and full JSON diffs
are retained under `work/manual-edit-improvements/`.

Validation uses a HEAD worktree plus the preserved pre-existing conversion
patch for fresh before builds, and a second HEAD worktree containing only the
new pipeline/profile changes for isolated candidate regression. Both share the
same source/cache trees. The Antipodes profile is separately checked with the
existing conversion changes present on both sides. No baseline acceptance flag
is used. Tests cover positional suffix agreement and contradictions, protected
overlays, accent geometry and style offsets, real currency preservation,
glyph-shape rejection and checked capitalization versus unrelated edits.


Final validation: all 575 unit tests pass; the final added assertions also pass
in focused reruns. Black checks all 127 Python files and `git diff --check`
passes. Twenty earlier-book edition cases cover the sixteen earlier source
profiles: thirteen snapshots are identical, three have the explained native
text/style or crop-evidence differences above, and four reproduce unchanged
quality blocks. The standard eighteen-case suite has fifteen successful builds
and its same three blocked cases; supplemental King and the Corpse is identical,
while Synchronicity reproduces seven high-risk rows. For all four blocked cases,
corrected pages, model, coverage, apparatus and quality reports are identical on
both sides. Their gates were not waived. The Antipodes fresh before build is
identical to its previous delivery; its after build has exactly 72 changed word
tokens, each matched to a source-verified audit. Note calls, backlinks, figure
inventory and coverage counts are unchanged throughout the paired comparisons.
No accepted baseline has been modified.

The three changed deliverable EPUBs pass EPUBCheck 5.4.0 with zero fatal, error,
warning or informational messages and replace their corresponding `output/`
directories. Previous outputs are preserved under
`work/manual-edit-improvements/superseded-output/`. Updated Antipodes SHA-256:
`3d674357d68d6f282d7313e8151dd7abcae46e1cbc4ffd0cf3ea19b29bce7b3f`.
Replay comparisons, word diffs, source crops, retired-overlay evidence, unchanged
quality-block checks and published artifact hashes remain in
`work/manual-edit-improvements/`. This work removes 23 proven redundant manual
overlays (510 → 487) and one obsolete case-only acknowledgement; it adds no
book-specific text or coordinate exception to shared repair logic.

The isolated HEAD candidate contains only this improvement patch. Its complete
eighteen-case replay matches the corresponding main-tree candidate outputs:
fifteen complete snapshots are identical and three have identical quality
blocks. This verifies that the pre-existing Antipodes conversion work did not
mask earlier-book effects. The isolated supplemental King/Synchronicity pair
is included in the twenty-case comparison above.

## Concentration opening review (2026-10-19)

The fresh committed baseline (442e7d6) blocks both editions on PDF 3,
`It is now many years since I began to draft the material`. Source rendering
(`work/concentration-fix/opening-source.png`) shows the small-cap opening It:
the final glyph has the t crossbar, not r. Primary Vision reads It; the
page-stage row also correctly reads I in `since I began`. RapidOCR reads Ir.
The quality gate deliberately sends a chapter-opening single-peer conflict to
review, so this is a review false positive, not evidence that the correct
transcription should be rewritten or that the generic gate should be narrowed.

Record one source-bound decision in the shared Concentration profile, covering
both its conservative and editorial builds. `bound_decision` binds the source
SHA-256, exact primary text and complete OCR evidence digest. The evidence field
also records the source-crop hash. No wording, manual transcription, chapter
boundary or quality-gate rule changes. An in-process probe verifies that the
original risk is present, the exact reviewed row matches, and changing a witness
invalidates the acknowledgement. All eight review-decision regression tests pass.

Fresh before/after builds use 442e7d6 in an isolated worktree with the same
caches. Both editions now pass the gate; corrected rows, the entire canonical
model, coverage, apparatus and lexical-repair report are identical to their
blocked baseline counterparts. The single decision matches with no orphaned or
invalid bindings. Both EPUBs pass EPUBCheck with zero messages and replace
`output/concentration-meditation/` and its `reading-edition/` child. Previous
published copies remain in `work/concentration-fix/previous-output/`. No
accepted baseline was changed, and no other book profile or shared code changes
are involved in this fix.

## Synchronicity scan-artifact recovery (2026-10-19)

The committed baseline blocks seven rows. Source review in
`work/synchronicity-fix/blocked-source-sheet.png` confirms six OCR underscores
produced from isolated scan specks and one list-label confusion, `1].` for 11.
These are actual transcription errors, so acknowledging the damaged text would
be inappropriate. The shared page-correction path now provides the opt-in
`recover_ocr_edge_artifacts` rule, enabled for this reviewed noisy scan. It has
no book names, phrases, page lists, coordinates or fixed label values.

Two independent fresh engines must agree with the complete proposed row after
whitespace normalization; every other letter and punctuation mark must match.
Only lowercase word-edge single underscores and a closing bracket shaped like
1 in a numbered `N]. ` prefix are candidates. Internal/doubled underscores,
uppercase identifiers, one-letter variables and remaining code/math delimiters
are not candidates. Rows with pending manual overlays remain protected.
A disabled flag preserves the old path. The profile key registry recognizes the flag, and boolean validation rejects
non-boolean values. Five focused tests cover corroboration, conflicting
witnesses, syntax controls, opt-in behavior and manual overlay protection.

Every whole-book proposal matches one of the seven source-reviewed cases below;
there are no additional prospective edits. Each audit records the original
primary row and both complete witness rows, page and bbox, using kind
`two-fresh-edge-artifact` and rule `two-independent-complete-prose-rows`.

| Source page | Before | After | Source evidence |
| --- | --- | --- | --- |
| 32 | `_this` | `this` | Plain word this; tiny margin speck is not an underscore. |
| 79 | `_normal` | `normal` | Plain normal; isolated margin dot. |
| 85 | `_is` | `is` | Plain is; isolated margin speck. |
| 156 | `1]` | `11` | Printed note label is 11. |
| 160 | `_able` | `able` | Plain able; isolated margin speck. |
| 172 | `an_` | `an` | Printed an followed by a space; small speck below baseline. |
| 220 | `_outward` | `outward` | Plain outward; tiny isolated margin speck. |

Exact source crops are `work/synchronicity-fix/source-<page>.png`; the candidate
inventory is `proposed-edits.json`. Earlier profiles retain the disabled default.

Final paired Synchronicity builds use the committed 442e7d6 baseline and the
same caches. The complete word diff contains exactly the seven repairs above;
all seven source rows retain their bounding boxes. Source-row coverage remains
8,590 body / 192 note / 383 excluded. Chapter/block/note grouping, all nineteen
figure names and the existing note/link counts are unchanged. The new build has
zero high-risk rows and no unmatched/invalid review decisions. EPUBCheck reports
zero messages. The editorial EPUB replaces the published Synchronicity package;
its existing `synchronicity.epub` filename is preserved as an identical alias of
`synchronicity-corrected.epub`. Prior files remain under
`work/synchronicity-fix/previous-output/`.

All 580 unit tests pass; Black checks all 128 Python files and diff whitespace
checks pass. Fresh paired earlier-book builds of Natural Mind, Letter Kills,
Otherworlds and Daimonic Reality have identical full snapshots. Together with
the disabled-default and strict profile-boolean tests, these bound the generic
opt-in change without accepting a new baseline. The library report now records
21 published editions; only Chukchi retains its previously blocked version.
