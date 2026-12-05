"""One-command local pipeline. Profiles explicitly describe source-specific layout."""

import argparse
from collections import Counter
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from pathlib import Path

from common import file_digest, load_profile, read_json, write_json

ROOT = Path(__file__).resolve().parents[1]


def run_ace(epub, output, executable, *, skip=False):
    """Record findings separately from missing tooling and checker failures."""
    digest = file_digest(epub)
    report_dir = output / "ace" / digest
    report_path = report_dir / "report.json"
    summary = dict(epub_sha256=digest, status="skipped" if skip else "unavailable")
    if not skip and executable is not None:
        summary["status"] = "error"
        try:
            with TemporaryDirectory(prefix=".ace-", dir=output) as staging:
                result = subprocess.run(
                    [str(executable), "-E", "-f", "-o", staging, str(epub)],
                    timeout=300,
                    check=False,
                )
                if result.returncode not in (0, 2):
                    raise ValueError(f"Ace exited with status {result.returncode}")
                report = read_json(Path(staging) / "report.json")
                outcome = report["earl:result"]["earl:outcome"]
                if outcome != ("pass" if result.returncode == 0 else "fail"):
                    raise ValueError("Ace exit status and report outcome disagree")
                rules = Counter(
                    item["earl:test"]["dct:title"]
                    for document in report["assertions"]
                    for item in document.get("assertions", [])
                    if item["earl:result"]["earl:outcome"] == "fail"
                )
                shutil.copytree(staging, report_dir, dirs_exist_ok=True)
            summary.update(
                status="passed" if outcome == "pass" else "findings",
                violations=sum(rules.values()),
                rules=dict(sorted(rules.items())),
                report=str(report_path.relative_to(output)),
            )
        except (
            OSError,
            ValueError,
            KeyError,
            TypeError,
            subprocess.TimeoutExpired,
        ) as error:
            summary["error"] = str(error)
    write_json(output / "ace-validation.json", summary)
    print(f"Ace: {summary['status']}", flush=True)
    if summary["status"] == "error":
        raise RuntimeError(summary["error"])
    return summary


def main():
    p = argparse.ArgumentParser()
    p.add_argument("pdf", type=Path, metavar="source", help="PDF or DjVu source")
    p.add_argument("--profile", type=Path, default=ROOT / "config/book.json")
    p.add_argument("--work", type=Path, default=ROOT / "work")
    p.add_argument("--output", type=Path, default=ROOT / "output")
    p.add_argument("--models", type=Path, default=ROOT / "work/models")
    p.add_argument("--editorial", action="store_true")
    p.add_argument(
        "--epubcheck",
        type=Path,
        default=ROOT / "work/tools/epubcheck-5.4.0/epubcheck.jar",
    )
    ace_options = p.add_mutually_exclusive_group()
    ace_options.add_argument(
        "--ace",
        type=Path,
        help="Ace executable (default: node_modules/.bin/ace when installed)",
    )
    ace_options.add_argument(
        "--skip-ace", action="store_true", help="Skip the accessibility audit"
    )
    p.add_argument(
        "--skip-extraction",
        action="store_true",
        help="Require and reuse existing complete caches",
    )
    p.add_argument(
        "--skip-lexical", action="store_true", help="Skip dictionary proposals"
    )
    p.add_argument(
        "--fetch-metadata",
        action="store_true",
        help="Populate cached ISBN or DOI enrichment before building; network access required for cache misses",
    )
    a = p.parse_args()

    def run(script, *args):
        subprocess.run(
            [sys.executable, str(ROOT / "scripts" / script), *map(str, args)],
            check=True,
        )

    if a.fetch_metadata:
        run("metadata.py", "--profile", a.profile, "--cache", a.work / "metadata/cache")
    book = load_profile(a.profile)
    run("source_diagnostics.py", a.pdf, "--output", a.output / "source-analysis.json")
    if not a.skip_extraction and book.get("text_source") != "native":
        for engine in ["tesseract", "rapid", "vision"]:
            run(
                "extract.py",
                a.pdf,
                "--profile",
                a.profile,
                "--work",
                a.work,
                "--models",
                a.models,
                "--engine",
                engine,
            )
    run(
        "build.py",
        a.pdf,
        "--profile",
        a.profile,
        "--work",
        a.work,
        "--output",
        a.output,
        "--models",
        a.models,
        *(["--editorial"] if a.editorial else []),
    )
    run(
        "review_focus.py",
        a.pdf,
        "--profile",
        a.profile,
        "--input",
        a.output,
        "--output",
        a.output / "review-focus.html",
    )
    if not a.skip_lexical:
        run(
            "candidates.py",
            "--profile",
            a.profile,
            "--output",
            a.output,
            "--models",
            a.models,
            "--work",
            a.work,
        )
        run(
            "proofread.py",
            a.pdf,
            "--profile",
            a.profile,
            "--output",
            a.output,
            "--work",
            a.work,
        )
    if not a.epubcheck.exists():
        raise FileNotFoundError("Install EPUBCheck or specify --epubcheck")
    slug = book["slug"] + ("-corrected" if a.editorial else "")
    epub = a.output / (slug + ".epub")
    subprocess.run(
        [
            "java",
            "-jar",
            str(a.epubcheck),
            str(epub),
            "--json",
            str(a.output / "epubcheck.json"),
        ],
        check=True,
    )
    local_ace = ROOT / "node_modules" / ".bin" / "ace"
    executable = (
        a.ace.absolute() if a.ace else local_ace if local_ace.is_file() else None
    )
    run_ace(epub, a.output, executable, skip=a.skip_ace)


if __name__ == "__main__":
    main()
