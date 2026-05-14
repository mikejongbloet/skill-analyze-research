from __future__ import annotations

import re

from eval_common import PROJECT_ROOT, CheckResult, print_and_exit, read_text


path = PROJECT_ROOT / "02-Outputs" / "09-Product-Strategy" / "product-opportunity-briefing.md"
content = read_text(path) if path.is_file() else ""
required_sections = [
    "# Product Opportunity Briefing",
    "## Problem Space",
    "## What The Research Suggests",
    "## Opportunity Areas",
    "## Open Product Decisions",
    "## Recommended Next Discovery",
]
missing = [section for section in required_sections if section not in content]
opportunity_blocks = re.findall(r"^### Opportunity:", content, flags=re.MULTILINE)
missing_opportunity_fields = []
if opportunity_blocks:
    for field in ["**Customer problem:**", "**Evidence basis:**", "**Who it matters for:**", "**Potential product directions:**", "**Risks / caveats:**", "**Confidence:**"]:
        if field not in content:
            missing_opportunity_fields.append(field)
blocked_sections = ["Non-Opportunities", "Not Yet Supported"]
blocked_found = [section for section in blocked_sections if section in content]

results = [
    CheckResult("9.1", "Product opportunity briefing exists", path.is_file(), str(path.relative_to(PROJECT_ROOT))),
    CheckResult("9.2", "Briefing has required sections", not missing, ", ".join(missing) if missing else "All sections present"),
    CheckResult("9.3", "Briefing includes opportunity areas", len(opportunity_blocks) > 0, f"Found {len(opportunity_blocks)} opportunity area(s)"),
    CheckResult("9.4", "Opportunity areas include required fields", not missing_opportunity_fields and len(opportunity_blocks) > 0, ", ".join(missing_opportunity_fields) if missing_opportunity_fields else "All fields present"),
    CheckResult("9.5", "Briefing contains no quote blocks", "\n>" not in content, "No markdown quote blocks found"),
    CheckResult("9.6", "Briefing omits non-opportunities section", not blocked_found, ", ".join(blocked_found) if blocked_found else "No blocked section found"),
]

print_and_exit(results)
