from __future__ import annotations

from eval_common import PROJECT_ROOT, CheckResult, print_and_exit, read_text


path = PROJECT_ROOT / "02-Outputs" / "08-Directional-Framing" / "directional-framing.md"
content = read_text(path) if path.is_file() else ""
results = [
    CheckResult("8.1", "Directional framing exists", path.is_file(), str(path.relative_to(PROJECT_ROOT))),
    CheckResult("8.2", "Directional framing contains no quote blocks", "\n>" not in content, "No markdown quote blocks found"),
    CheckResult("8.3", "Directional framing references final report findings", "Final report basis:" in content, "References final report" if "Final report basis:" in content else "Missing final report basis"),
]

print_and_exit(results)

