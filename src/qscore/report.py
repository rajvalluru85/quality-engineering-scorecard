"""Render a scorecard as a one-page Markdown document."""
from __future__ import annotations

from typing import Sequence

from .scorecard import AMBER, GREEN, RED, Result, format_value, overall

ICON = {GREEN: "🟢", AMBER: "🟡", RED: "🔴"}


def render_markdown(results: Sequence[Result], title: str, as_of: str) -> str:
    lines = [
        f"# {title}",
        "",
        f"_As of {as_of}_",
        "",
        f"**Overall: {ICON[overall(results)]} {overall(results)}**",
        "",
        "| Metric | Current | Target | Status |",
        "|---|---|---|---|",
    ]
    for r in results:
        lines.append(f"| {r.label} | {format_value(r.value, r.unit)} | {r.target} | {ICON[r.rating]} {r.rating} |")

    attention = [r for r in results if r.rating != GREEN]
    lines += ["", "## Needs attention", ""]
    if attention:
        for r in sorted(attention, key=lambda x: x.rating != RED):
            lines.append(f"- **{r.label}**: {format_value(r.value, r.unit)} against a target of {r.target} ({r.rating})")
    else:
        lines.append("All metrics are within target.")
    return "\n".join(lines) + "\n"
