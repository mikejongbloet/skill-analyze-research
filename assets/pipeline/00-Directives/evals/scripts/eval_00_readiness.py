from __future__ import annotations

from eval_common import PROJECT_ROOT, CheckResult, print_and_exit, read_text, transcript_files


required_dirs = [
    "00-Directives",
    "00-Directives/steps",
    "00-Directives/agents",
    "00-Directives/skills",
    "00-Directives/evals/scripts",
    "01-Inputs",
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
    "03-Logs",
]

missing_dirs = []
for rel in required_dirs:
    path = PROJECT_ROOT / rel
    if not path.is_dir():
        missing_dirs.append(rel)

brief = PROJECT_ROOT / "01-Inputs" / "strategic-research-brief.md"
transcripts = transcript_files()
empty_transcripts = [path.name for path in transcripts if not read_text(path).strip()]

missing_logs = [rel for rel in ["03-Logs/orchestration-log.md", "03-Logs/eval-results.md"] if not (PROJECT_ROOT / rel).is_file()]

results = [
    CheckResult("0.1", "Required folders exist", not missing_dirs, ", ".join(missing_dirs) if missing_dirs else "All ready"),
    CheckResult("0.2", "Research brief exists", brief.is_file() and bool(read_text(brief).strip()), str(brief.relative_to(PROJECT_ROOT))),
    CheckResult("0.3", "Transcript markdown files exist", len(transcripts) > 0, f"Found {len(transcripts)} transcript(s)"),
    CheckResult("0.4", "Transcripts are non-empty", not empty_transcripts, ", ".join(empty_transcripts) if empty_transcripts else "All non-empty"),
    CheckResult("0.5", "Log files exist", not missing_logs, ", ".join(missing_logs) if missing_logs else "All logs present"),
]

print_and_exit(results)
