"""Command-line entry point."""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from .metrics import read_csv
from .report import render_markdown
from .scorecard import DEFAULT_THRESHOLDS, build, load_thresholds


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="qscore", description="Generate a one-page quality scorecard.")
    parser.add_argument("--test-runs", required=True, help="CSV: run_id,date,commit,test,status")
    parser.add_argument("--defects", required=True, help="CSV: id,severity,found_in,opened,closed")
    parser.add_argument("--releases", required=True, help="CSV: date,outcome")
    parser.add_argument("--thresholds", help="JSON thresholds file (defaults to built-in values)")
    parser.add_argument("--title", default="Quality Scorecard")
    parser.add_argument("--as-of", default=date.today().isoformat(), help="Report date (YYYY-MM-DD)")
    parser.add_argument("--output", help="Write Markdown here instead of stdout")
    args = parser.parse_args(argv)

    try:
        results = build(
            read_csv(args.test_runs),
            read_csv(args.defects),
            read_csv(args.releases),
            load_thresholds(args.thresholds) if args.thresholds else DEFAULT_THRESHOLDS,
        )
    except (OSError, ValueError, KeyError) as error:
        print(f"qscore: {error}", file=sys.stderr)
        return 1

    markdown = render_markdown(results, args.title, args.as_of)
    if args.output:
        Path(args.output).write_text(markdown, encoding="utf-8")
    else:
        sys.stdout.write(markdown)
    return 0
