from __future__ import annotations

import re

from eval_common import PROJECT_ROOT, CheckResult, print_and_exit, read_text


path = PROJECT_ROOT / "02-Outputs" / "10-Product-Ideation" / "product-ideation.md"
content = read_text(path) if path.is_file() else ""
required_sections = [
    "# Product Ideation",
    "## Ideation Lens",
    "## Concept Set",
    "## Strongest Candidates For Further Exploration",
    "## Concepts To Treat Carefully",
]
missing_sections = [section for section in required_sections if section not in content]
blocked_sections = ["Patterns Across Concepts", "Suggested Next Discovery"]
blocked_found = [section for section in blocked_sections if section in content]
concept_blocks = re.findall(r"^### Concept \d+:", content, flags=re.MULTILINE)
required_fields = [
    "**Concept type:**",
    "**High-level idea:**",
    "**Customer problem it responds to:**",
    "**Evidence that inspired it:**",
    "**Underlying assumption:**",
    "**What would need validating next:**",
    "**Potential value:**",
    "**Risks or reasons to be cautious:**",
]
missing_fields = [field for field in required_fields if field not in content]
roadmap_terms = [
    r"\bcommitted roadmap\b",
    r"\bcommitted feature\b",
    r"\bmust build\b",
    r"\bwill build\b",
    r"\bimplementation ticket\b",
    r"\bfeature spec\b",
]
roadmap_found = [
    pattern.strip(r"\b").replace("\\", "")
    for pattern in roadmap_terms
    if re.search(pattern, content, flags=re.IGNORECASE)
]
concept_types_found = {
    concept_type
    for concept_type in ["Conservative", "Adjacent", "Ambitious"]
    if re.search(rf"\*\*Concept type:\*\*\s*{concept_type}", content, flags=re.IGNORECASE)
}

results = [
    CheckResult("10.1", "Product ideation output exists", path.is_file(), str(path.relative_to(PROJECT_ROOT))),
    CheckResult("10.2", "Output has required sections", not missing_sections, ", ".join(missing_sections) if missing_sections else "All sections present"),
    CheckResult("10.3", "Output includes concept set", len(concept_blocks) > 0, f"Found {len(concept_blocks)} concept(s)"),
    CheckResult("10.4", "Concepts include required fields", not missing_fields and len(concept_blocks) > 0, ", ".join(missing_fields) if missing_fields else "All fields present"),
    CheckResult("10.5", "Concepts include varied ambition levels", len(concept_types_found) >= 2, ", ".join(sorted(concept_types_found)) if concept_types_found else "No concept types found"),
    CheckResult("10.6", "Output contains no quote blocks", "\n>" not in content, "No markdown quote blocks found"),
    CheckResult("10.7", "Output omits removed sections", not blocked_found, ", ".join(blocked_found) if blocked_found else "No blocked sections found"),
    CheckResult("10.8", "Output avoids roadmap/spec commitment language", not roadmap_found, ", ".join(roadmap_found) if roadmap_found else "No roadmap/spec commitment language found"),
]

print_and_exit(results)
