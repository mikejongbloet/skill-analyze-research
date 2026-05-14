from __future__ import annotations

from eval_common import PROJECT_ROOT, CheckResult, print_and_exit, read_text, theme_ids


theme_map = PROJECT_ROOT / "02-Outputs" / "01-Theme-Discovery" / "research-themes.md"
brief_dir = PROJECT_ROOT / "02-Outputs" / "01-Theme-Discovery" / "specialist-briefs"
ids = theme_ids()
missing_briefs = [theme_id for theme_id in ids if not (brief_dir / f"{theme_id}-specialist-brief.md").is_file()]

results = [
    CheckResult("1.1", "Research theme map exists", theme_map.is_file(), str(theme_map.relative_to(PROJECT_ROOT))),
    CheckResult("1.2", "Theme IDs are present", len(ids) > 0, f"Found {len(ids)} theme(s): {', '.join(ids)}"),
    CheckResult("1.3", "Every theme has specialist brief", not missing_briefs and len(ids) > 0, ", ".join(missing_briefs) if missing_briefs else "All specialist briefs present"),
]

if theme_map.is_file():
    content = read_text(theme_map)
    results.append(CheckResult("1.4", "Theme map has required sections", "## Research Goal" in content and "## Scope Rules" in content, "Checked Research Goal and Scope Rules"))

print_and_exit(results)

