from __future__ import annotations

from eval_common import PROJECT_ROOT, CheckResult, print_and_exit, read_text


path = PROJECT_ROOT / "02-Outputs" / "05-Human-Review" / "review-packet.md"
content = read_text(path) if path.is_file() else ""
results = [
    CheckResult("5.1", "Review packet exists", path.is_file(), str(path.relative_to(PROJECT_ROOT))),
    CheckResult("5.2", "Review packet has warnings and contradictions", "## Warnings" in content and "## Contradictions" in content, "Checked required sections"),
    CheckResult("5.3", "Review packet has explicit approval state", "Approval status: Approved" in content or "Approval status: Revise" in content or "Approval status: Reject" in content, "Approval status found" if "Approval status:" in content else "Missing approval status"),
]

print_and_exit(results)

