"""Command-line entry point. Thin wrapper over core.score / report.render."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .core import score
from .report import render, render_json


def main(argv: list[str] | None = None) -> int:
    # The report uses ✗/•/box-drawing chars; a legacy Windows console (cp1252)
    # crashes on them. Force UTF-8 so the binary works on a stock terminal.
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

    parser = argparse.ArgumentParser(
        prog="ats-score",
        description="Score a resume for ATS-readiness, content, and writing. "
                    "Add --jd to also match it against a job description.")
    parser.add_argument("--version", action="version",
                        version=f"%(prog)s {__version__}")
    parser.add_argument("resume", nargs="+",
                        help="resume file(s) (.pdf or .docx); with several files "
                        "the model loads once and each resume is scored in turn "
                        "(batch mode, JSON emits a list)")
    parser.add_argument("--jd", metavar="FILE_OR_TEXT",
                        help="job description file (or text) to match against")
    parser.add_argument("--json", action="store_true",
                        help="emit machine-readable JSON instead of a report")
    parser.add_argument("--md", nargs="?", const="", metavar="OUTFILE",
                        help="export the resume as structured Markdown (optional "
                             "output path; defaults beside the resume) and exit")
    parser.add_argument("--force", action="store_true",
                        help="overwrite the --md output if it exists "
                             "(default: auto-rename name-1.md, name-2.md, …)")
    args = parser.parse_args(argv)

    if args.md is not None:
        if len(args.resume) > 1:
            print("error: --md takes exactly one resume", file=sys.stderr)
            return 2
        from .tomd import export_markdown
        try:
            out = export_markdown(args.resume[0], args.md or None, force=args.force)
        except FileNotFoundError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        except ValueError as e:  # unsupported file type
            print(f"error: {e}", file=sys.stderr)
            return 2
        print(f"wrote {out}")
        return 0

    reports = []
    for path in args.resume:
        try:
            reports.append(score(path, args.jd))
        except FileNotFoundError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        except ValueError as e:  # unsupported file type
            print(f"error: {e}", file=sys.stderr)
            return 2

    if args.json:
        if len(reports) == 1:
            print(render_json(reports[0]))
        else:
            import json as _json
            print(_json.dumps(
                [_json.loads(render_json(r)) for r in reports],
                ensure_ascii=False, indent=2))
    else:
        for path, report in zip(args.resume, reports):
            if len(reports) > 1:
                print(f"===== {path} =====")
            print(render(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
