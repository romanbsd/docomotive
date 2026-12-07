# Dependency compatibility

The modern pipeline requires Python 3.12+. The December 2026 dependency
refresh was tested on Python 3.14.10. The core and visual dependencies also
install on Python 3.12.16 and pass import and rendering smoke tests.
Direct pins are in `pyproject.toml`; the
`requirements-research.lock.txt` snapshot covers the core, visual, patched
extractor and development dependencies.

## doc-page-extractor on Python 3.14

[Upstream](https://github.com/moskize91/doc-page-extractor) 1.2.1 declares
`>=3.10,<3.14`. Its released Python modules match commit
`44b2fc8e301d406deda0347dc6d4f46d8841d1f8`; all 30 lightweight upstream tests
pass on Python 3.14.8, including parser, extraction, adapter/error handling,
import boundaries and script helpers.

The upstream-ready [patch](../patches/doc-page-extractor-python314.patch):

- Extends the package range through Python 3.14, retaining a Python 3.15 cap.
- Adds the Python 3.14 classifier and regenerates the Poetry lock metadata
  with Poetry 2.1.3; dependency versions remain unchanged.
- Adds a separate Python 3.10–3.14 PR test matrix using ordinary pip installation.

The [builder](../scripts/build_doc_page_extractor.py) archives the exact commit,
applies the patch in an isolated temporary source directory, checks its Python
range, stamps local version `1.2.1+docomotive.1`, and runs the upstream tests.
It pins Poetry Core 2.1.3 and fixes wheel timestamps to 2000-01-01.
Two builds produced the same wheel SHA-256:
`51069546065453c49b412d875c2935bf6c7a9288b3859b690be53643de6b318c`.
The generated provenance records source revision, patch, builder and wheel hashes.

```sh
.venv/bin/python scripts/build_doc_page_extractor.py
.venv/bin/pip install '.[research,visual]' --group dev \
  --find-links work/dependency-compat/dist
.venv/bin/pip check
```

The patched wheel installs in a clean Python 3.14 environment with Pillow
13.0.0 and Requests 2.34.2. Upstream 1.2.4 still declares Python `<3.14`.
[Release metadata](https://pypi.org/project/doc-page-extractor/1.2.4/)

Local Hugging Face model inference requires the upstream CUDA environment.
It was not tested on this Mac. The lightweight tests use injected adapters and
mocked vendor responses; they establish runtime/package compatibility, not
OCR accuracy or live-provider conformance. No book content was sent to an API.

## Legacy pdf-craft

pdf-craft 0.2.1 pins doc-page-extractor 0.2.2 and imports its `DocExtractor`,
`Rectangle` and related API. Those exports are absent from the redesigned
1.2.1 API. Its legacy extractor also requires NumPy below 2 and Pillow below 11.
Relaxing metadata alone cannot make these two APIs compatible.

The legacy stack therefore has a separate environment and constraints snapshot.
This preserves pdf-craft without downgrading the modern pipeline or claiming
an untested API migration:

```sh
# Use a Python 3.12 interpreter, not the core Python 3.14 environment.
python3.12 -m venv work/dependency-compat/pdf-craft-venv
work/dependency-compat/pdf-craft-venv/bin/pip install \
  -c requirements-pdf-craft.lock.txt pdf-craft==0.2.1
work/dependency-compat/pdf-craft-venv/bin/pip check
```

The December refresh updates compatible legacy dependencies. The resulting
Python 3.12.16 environment passes dependency checks, imports pdf-craft and
the legacy extractor API, and runs an English RapidOCR sample. LangChain
Core 0.3.86 requires `packaging<26`, which resolves to 25.0. Full pdf-craft
model extraction was outside the smoke test.

## Dependency refresh, 2026-12-06

The refreshed modern pins include PyMuPDF 2.2, lxml 6.2.1, NumPy 2.5.5,
ONNX Runtime 1.32.0, headless OpenCV 5.1.0.95, SymSpell 6.10.2 and
Black 26.12.0. The modern snapshot includes the layout and Markdown
integrations installed by PyMuPDF 2.x. [PyMuPDF changelog](https://pymupdf.io/changelog)

The 622-test pipeline suite has the same six errors and two failures before
and after the refresh. Fresh RapidOCR samples on one English page and one
Cyrillic page return identical text and bounding boxes, with some differences
in confidence scores. WeasyPrint rendered extractable English and Cyrillic
text in a PDF smoke test. The local extractor wheel rebuilt to the same SHA-256
and passed all 30 upstream tests against the refreshed snapshot.

Matched builds from the same OCR caches produced byte-identical EPUBs and
plain text for The Natural Mind, The Skilled Helper, The Invisible Landscape,
and Altayskiy Shamanizm. Output differences were limited to timings, audit
hashes and runtime provenance, and recognition confidence scores in the
Russian row-gap report. The Invisible Landscape passed its EPUB acceptance
checks. The stored baselines were left intact.


## Dependency patch refresh, 2026-10-29

PyPI reported compatible patch releases for ONNX Runtime (1.31.1) and SymSpell
(6.10.1). The project pins, `requirements.txt`, and modern Python 3.14
environment lock snapshot were updated together. The environment was upgraded
and reinstalled from the project metadata; `pip check` reports no broken
requirements. No book regression or OCR accuracy claim has been made for this
patch refresh. The Python 3.12 `pdf-craft` constraints environment remains
separate because its NumPy, Pillow, and legacy extractor API requirements are
incompatible with the modern dependency set.

## Dependency refresh, 2026-10-18

RapidOCR 3.10.0 remains the [latest stable release](https://pypi.org/project/rapidocr/);
it was already installed in the modern environment. The stale legacy constraint
is updated from 3.9.2 to 3.10.0, and actual English OCR passes there with NumPy
1.26.4, Pillow 10.4.0, OpenCV 4.11 and ONNX Runtime 1.30.0. Legacy numeric/image
pins remain separate from the modern package set.

The modern project now depends directly on `opencv-python-headless`, matching
RapidOCR's dependency. No project code uses OpenCV GUI APIs. Both old OpenCV
distributions were removed before installing the headless wheel, avoiding shared
`cv2` files from overlapping installations. An unused DocLayout-YOLO duplicate
was removed from the modern environment; it remains installed in the legacy
environment. Packaging stays at 25.0 because an installed LangChain research
package requires `<26`; upgrading it independently broke dependency checks.

Other refreshed pins include FontTools, OmegaConf, Platformdirs, Pycparser,
Pydyf, Shapely and wcwidth. Brotli and Zopfli are explicitly pinned so the frozen
visual environment includes FontTools' WOFF dependencies. `requirements.txt`
now mirrors all core `pyproject.toml` pins, including Russian morphology, NumPy
and headless OpenCV. There are no prerelease dependencies or OCR-model changes.

Fresh Russian/English RapidOCR probes produce 32/56 lines with the same model
hashes. Small raw-reading differences remain: Russian `И` becomes `и`, English
`shanans` becomes `shainans`, and dash spacing changes. Both English spellings
are OCR errors for printed `shamans`; this smoke check establishes execution,
not an accuracy improvement. ONNX-version fingerprints create separate cache
keys, retaining previous observations. Existing book caches were preserved.

A fresh Potapov build before/after the runtime update has identical EPUB bytes,
text, canonical model, corrected source rows, coverage, apparatus and regression
snapshot. Its correction audit has numerically identical JSON values; a few
rounded slopes serialize as `-0.0` instead of `0.0`. No book baselines were
updated for the dependency refresh. English/Cyrillic visual rendering also
passes with the refreshed WeasyPrint dependencies. Evidence and resolver reports
are in `work/dependency-upgrade-20261018/`.
