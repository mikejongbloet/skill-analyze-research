from __future__ import annotations

import re

from eval_common import PROJECT_ROOT, CheckResult, markdown_files, print_and_exit, read_text


extract_dir = PROJECT_ROOT / "02-Outputs" / "02-Extracts"
verified_dir = PROJECT_ROOT / "02-Outputs" / "03-Verified-Extracts"
extracts = markdown_files(extract_dir)
verified = markdown_files(verified_dir)
missing = [path.name.replace("extract-", "verified-extract-") for path in extracts if not (verified_dir / path.name.replace("extract-", "verified-extract-")).is_file()]
bad = []
unbalanced = []
status_mismatch = []
for path in verified:
    content = read_text(path)
    quote_count = len(re.findall(r"- \*\*Quote ID:\*\*", content))
    status_count = len(re.findall(r"- \*\*Verification status:\*\* Status: (?:Verified|Corrected|Removed|Needs human review)", content))
    if quote_count > 0 and status_count == 0:
        bad.append(path.name)
    if quote_count != status_count:
        status_mismatch.append(f"{path.name}: {quote_count} quote(s), {status_count} status label(s)")
    counts = {label: int(match.group(1)) for label in ["Total quotes checked", "Verified", "Corrected", "Removed", "Needs human review"] if (match := re.search(rf"{label}:\s*(\d+)", content))}
    if len(counts) != 5 or counts["Verified"] + counts["Corrected"] + counts["Removed"] + counts["Needs human review"] != counts["Total quotes checked"] or counts.get("Total quotes checked") != quote_count:
        unbalanced.append(path.name)

results = [
    CheckResult("3.1", "Every extract has verified extract", not missing and len(verified) == len(extracts), f"{len(extracts)} extract(s), {len(verified)} verified; missing: {', '.join(missing)}"),
    CheckResult("3.2", "Every verified extract has quote statuses", not bad and len(verified) > 0, ", ".join(bad) if bad else "All have statuses"),
    CheckResult("3.3", "Every quote has exactly one verification status", not status_mismatch, " | ".join(status_mismatch) if status_mismatch else "All quotes have one status"),
    CheckResult("3.4", "Verification summary counts balance", not unbalanced and len(verified) > 0, ", ".join(unbalanced) if unbalanced else "All balanced"),
]

print_and_exit(results)
