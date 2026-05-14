from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]


@dataclass
class CheckResult:
    eval_id: str
    name: str
    passed: bool
    notes: str


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def markdown_files(folder: Path) -> list[Path]:
    return sorted(path for path in folder.glob("*.md") if path.is_file())


def transcript_files() -> list[Path]:
    return sorted(PROJECT_ROOT.joinpath("01-Inputs").glob("transcript-*.md"))


def theme_ids() -> list[str]:
    path = PROJECT_ROOT / "02-Outputs" / "01-Theme-Discovery" / "research-themes.md"
    if not path.is_file():
        return []
    return re.findall(r"\*\*Theme ID:\*\*\s*([a-z0-9-]+)", read_text(path), flags=re.IGNORECASE)


def theme_names() -> list[str]:
    path = PROJECT_ROOT / "02-Outputs" / "01-Theme-Discovery" / "research-themes.md"
    if not path.is_file():
        return []
    return re.findall(r"^## Theme \d+:\s*(.+)$", read_text(path), flags=re.MULTILINE)


def markdown_results(results: list[CheckResult]) -> str:
    lines = ["| Eval | Result | Notes |", "|---|---|---|"]
    for result in results:
        notes = result.notes.replace("\n", " ")
        lines.append(f"| {result.eval_id} {result.name} | {'Pass' if result.passed else 'Fail'} | {notes} |")
    return "\n".join(lines)


def print_and_exit(results: list[CheckResult]) -> None:
    print(markdown_results(results))
    raise SystemExit(0 if all(result.passed for result in results) else 1)
