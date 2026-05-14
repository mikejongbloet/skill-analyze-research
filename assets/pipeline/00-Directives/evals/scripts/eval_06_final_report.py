from __future__ import annotations

from eval_common import PROJECT_ROOT, CheckResult, print_and_exit, read_text


path = PROJECT_ROOT / "02-Outputs" / "06-Final-Report" / "interview-analysis.md"
content = read_text(path) if path.is_file() else ""
review_path = PROJECT_ROOT / "02-Outputs" / "05-Human-Review" / "review-packet.md"
review_content = read_text(review_path) if review_path.is_file() else ""
required = ["# Executive Summary", "## Research Goal", "## Theme Findings", "## Cross-Theme Synthesis", "## Confidence And Evidence Strength", "## Contradictions And Limits"]
missing = [item for item in required if item not in content]
results = [
    CheckResult("6.1", "Final report exists", path.is_file(), str(path.relative_to(PROJECT_ROOT))),
    CheckResult("6.2", "Final report has required sections", not missing, ", ".join(missing) if missing else "All sections present"),
    CheckResult("6.3", "Final report excludes unapproved material", "Needs human review" not in content and "Approval status: Reject" not in content, "No blocked material found"),
    CheckResult("6.4", "Human review approved final-report inputs", "Approval status: Approved" in review_content, "Review packet approved" if "Approval status: Approved" in review_content else "Review packet is not approved"),
]

print_and_exit(results)
