from __future__ import annotations

from eval_common import PROJECT_ROOT, CheckResult, print_and_exit, read_text, theme_names


path = PROJECT_ROOT / "02-Outputs" / "07-Gap-Analysis" / "gap-analysis.md"
content = read_text(path) if path.is_file() else ""
names = theme_names()
missing = [name for name in names if name not in content]
valid_coverage = ["Well answered", "Partially answered", "Unanswered"]
missing_coverage = []
for name in names:
    marker = f"### Theme"
    if name not in content:
        continue
    start = content.find(name)
    next_heading = content.find("\n### ", start + 1)
    block = content[start: next_heading if next_heading != -1 else len(content)]
    if not any(f"**Coverage:** {coverage}" in block for coverage in valid_coverage):
        missing_coverage.append(name)
results = [
    CheckResult("7.1", "Gap analysis exists", path.is_file(), str(path.relative_to(PROJECT_ROOT))),
    CheckResult("7.2", "Gap analysis covers every theme", not missing and bool(names), ", ".join(missing) if missing else "All themes covered"),
    CheckResult("7.3", "Every theme has valid coverage classification", not missing_coverage and bool(names), ", ".join(missing_coverage) if missing_coverage else "All theme blocks classified"),
]

print_and_exit(results)
