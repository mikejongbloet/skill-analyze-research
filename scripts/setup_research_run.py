#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
PIPELINE_DIRECTIVES = SKILL_ROOT / "assets" / "pipeline" / "00-Directives"

OUTPUT_DIRS = [
    "02-Outputs/01-Theme-Discovery/specialist-briefs",
    "02-Outputs/02-Extracts",
    "02-Outputs/03-Verified-Extracts",
    "02-Outputs/04-Theme-Analysis-Verification/theme-analyses",
    "02-Outputs/04-Theme-Analysis-Verification/verified-theme-analyses",
    "02-Outputs/05-Human-Review",
    "02-Outputs/06-Final-Report",
    "02-Outputs/07-Gap-Analysis",
    "02-Outputs/08-Directional-Framing",
    "02-Outputs/09-Product-Strategy",
    "02-Outputs/10-Product-Ideation",
]

CONFIG_NAME = "pipeline.config.md"
INPUT_DIRS = {"00-Directives", "01-Inputs", "02-Outputs", "03-Logs"}


def read_config_cleanup(path: Path) -> str | None:
    config = path / CONFIG_NAME
    if not config.is_file():
        return None
    match = re.search(r"^cleanup_original_inputs:\s*(true|false)\s*$", config.read_text(encoding="utf-8"), re.MULTILINE)
    if not match:
        return None
    return "yes" if match.group(1) == "true" else "no"


def is_markdown_or_text(path: Path) -> bool:
    return path.suffix.lower() in {".md", ".txt"}


def root_input_candidates(run_folder: Path) -> list[Path]:
    candidates = []
    for path in sorted(run_folder.iterdir()):
        if path.name.startswith(".") or path.name == CONFIG_NAME:
            continue
        if path.is_dir() or path.name in INPUT_DIRS:
            continue
        if is_markdown_or_text(path):
            candidates.append(path)
    return candidates


def choose_brief(candidates: list[Path]) -> Path | None:
    briefish = [path for path in candidates if re.search(r"(brief|research[-_ ]?brief|strategy|strategic)", path.name, re.IGNORECASE)]
    if len(briefish) == 1:
        return briefish[0]
    exact = [path for path in candidates if path.stem.lower() in {"brief", "strategic-research-brief", "research-brief"}]
    if len(exact) == 1:
        return exact[0]
    return None


def choose_transcripts(candidates: list[Path], brief: Path | None) -> list[Path]:
    remaining = [path for path in candidates if path != brief]
    transcriptish = [
        path
        for path in remaining
        if re.search(r"(transcript|interview|participant|session)", path.name, re.IGNORECASE)
    ]
    return transcriptish or remaining


def copy_tree(source: Path, destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(source, destination)


def copy_file(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source.resolve() == destination.resolve():
        return
    shutil.copy2(source, destination)


def write_config(run_folder: Path, cleanup: str, copied: list[tuple[Path, Path]]) -> None:
    lines = [
        "# Analyse Research Pipeline Config",
        "",
        f"cleanup_original_inputs: {'true' if cleanup == 'yes' else 'false'}",
        "",
        "## Copied Inputs",
        "",
    ]
    for source, destination in copied:
        lines.append(f"- `{source.name}` -> `{destination.relative_to(run_folder)}`")
    lines.append("")
    (run_folder / CONFIG_NAME).write_text("\n".join(lines), encoding="utf-8")


def remove_originals(copied: list[tuple[Path, Path]]) -> list[str]:
    removed = []
    for source, destination in copied:
        if source.resolve() == destination.resolve():
            continue
        if source.is_file() and destination.is_file():
            source.unlink()
            removed.append(str(source))
    return removed


def main() -> int:
    parser = argparse.ArgumentParser(description="Set up an Analyse Research pipeline run folder.")
    parser.add_argument("run_folder", type=Path)
    parser.add_argument("--brief", type=Path)
    parser.add_argument("--transcripts", type=Path, nargs="*")
    parser.add_argument("--cleanup", choices=["ask", "yes", "no"], default="ask")
    args = parser.parse_args()

    run_folder = args.run_folder.resolve()
    run_folder.mkdir(parents=True, exist_ok=True)

    if not PIPELINE_DIRECTIVES.is_dir():
        raise SystemExit(f"Missing pipeline directives asset: {PIPELINE_DIRECTIVES}")

    cleanup = args.cleanup
    stored_cleanup = read_config_cleanup(run_folder)
    if cleanup == "ask" and stored_cleanup:
        cleanup = stored_cleanup

    candidates = root_input_candidates(run_folder)
    brief = args.brief.resolve() if args.brief else choose_brief(candidates)
    transcripts = [path.resolve() for path in args.transcripts] if args.transcripts else choose_transcripts(candidates, brief)

    if not brief or not brief.is_file():
        print(json.dumps({"status": "needs_input", "reason": "brief_not_found", "candidates": [str(path) for path in candidates]}, indent=2))
        return 2
    if not transcripts:
        print(json.dumps({"status": "needs_input", "reason": "transcripts_not_found", "candidates": [str(path) for path in candidates]}, indent=2))
        return 2

    (run_folder / "01-Inputs").mkdir(exist_ok=True)
    (run_folder / "03-Logs").mkdir(exist_ok=True)
    for rel in OUTPUT_DIRS:
        (run_folder / rel).mkdir(parents=True, exist_ok=True)
    copy_tree(PIPELINE_DIRECTIVES, run_folder / "00-Directives")

    copied: list[tuple[Path, Path]] = []
    brief_destination = run_folder / "01-Inputs" / "strategic-research-brief.md"
    copy_file(brief, brief_destination)
    copied.append((brief, brief_destination))

    for index, transcript in enumerate(transcripts, start=1):
        destination = run_folder / "01-Inputs" / f"transcript-{index:02d}.md"
        copy_file(transcript, destination)
        copied.append((transcript, destination))

    for log_name in ["orchestration-log.md", "eval-results.md"]:
        log_path = run_folder / "03-Logs" / log_name
        if not log_path.exists():
            log_path.write_text("", encoding="utf-8")

    removed = remove_originals(copied) if cleanup == "yes" else []
    if cleanup in {"yes", "no"}:
        write_config(run_folder, cleanup, copied)

    result = {
        "status": "ready",
        "run_folder": str(run_folder),
        "cleanup_original_inputs": cleanup,
        "brief": str(brief_destination.relative_to(run_folder)),
        "transcripts": [f"01-Inputs/transcript-{index:02d}.md" for index in range(1, len(transcripts) + 1)],
        "removed_originals": removed,
        "next_step": "Run 00-Directives/run-analysis-pipeline.md" if cleanup != "ask" else "Ask whether to remove original root-level input copies, then rerun with --cleanup yes or --cleanup no.",
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
