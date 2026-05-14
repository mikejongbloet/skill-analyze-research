from __future__ import annotations

import re

from eval_common import PROJECT_ROOT, CheckResult, markdown_files, print_and_exit, read_text, theme_ids


ids = theme_ids()
analysis_dir = PROJECT_ROOT / "02-Outputs" / "04-Theme-Analysis-Verification" / "theme-analyses"
verified_dir = PROJECT_ROOT / "02-Outputs" / "04-Theme-Analysis-Verification" / "verified-theme-analyses"
missing_analysis = [theme_id for theme_id in ids if not (analysis_dir / f"{theme_id}-analysis.md").is_file()]
missing_verified = [theme_id for theme_id in ids if not (verified_dir / f"{theme_id}-verified-analysis.md").is_file()]
missing_confidence = []
missing_expansion = []
missing_insight_or_no_evidence_note = []
missing_second_verification = []
second_status_mismatch = []
missing_quote_citation_format = []
for path in markdown_files(analysis_dir):
    content = read_text(path)
    insights = content.count("### Insight")
    confidence = len(re.findall(r"\*\*Confidence:\*\*\s*[★☆]{5}", content))
    no_evidence_note = "No evidence-backed insights for this theme" in content
    if insights == 0 and not no_evidence_note:
        missing_insight_or_no_evidence_note.append(path.name)
    if confidence < insights:
        missing_confidence.append(path.name)
    for block in re.split(r"(?=^### Insight)", content, flags=re.MULTILINE)[1:]:
        before_count = block.split("**Participant count:**", 1)[0]
        paragraphs = [line.strip() for line in before_count.splitlines()[1:] if line.strip() and not line.startswith("#")]
        if not paragraphs:
            missing_expansion.append(path.name)
            break
    quote_blocks = re.findall(r"^> (.+?)\s+\[[A-Z]\d{2}-Q\d{2}\]\n>\n> -- <cite>.+?</cite>", content, flags=re.MULTILINE)
    legacy_quote_ids = re.findall(r"- \*\*Quote ID:\*\*", content)
    if legacy_quote_ids or ("**Supporting quotes:**" in content and not quote_blocks):
        missing_quote_citation_format.append(path.name)
for path in markdown_files(verified_dir):
    content = read_text(path)
    quote_count = len(re.findall(r"^> .+?\s+\[[A-Z]\d{2}-Q\d{2}\]\n>\n> -- <cite>.+?</cite>", content, flags=re.MULTILINE))
    status_count = len(re.findall(r"- \*\*Second-pass verification status:\*\* Status: (?:Verified|Corrected|Removed|Needs human review)", content))
    if "Second-pass quote verification" not in content or (quote_count > 0 and status_count == 0):
        missing_second_verification.append(path.name)
    if quote_count != status_count:
        second_status_mismatch.append(f"{path.name}: {quote_count} quote(s), {status_count} second-pass status label(s)")

results = [
    CheckResult("4.1", "Every specialist brief has theme analysis", not missing_analysis and len(ids) > 0, ", ".join(missing_analysis) if missing_analysis else "All present"),
    CheckResult("4.2", "Every analysis has insights or explicit no-evidence note", not missing_insight_or_no_evidence_note and len(markdown_files(analysis_dir)) > 0, ", ".join(missing_insight_or_no_evidence_note) if missing_insight_or_no_evidence_note else "All analyses are explicit"),
    CheckResult("4.3", "Every insight has confidence rating", not missing_confidence and len(markdown_files(analysis_dir)) > 0, ", ".join(missing_confidence) if missing_confidence else "All rated"),
    CheckResult("4.4", "Every insight has expansion paragraph", not missing_expansion and len(markdown_files(analysis_dir)) > 0, ", ".join(sorted(set(missing_expansion))) if missing_expansion else "All expanded"),
    CheckResult("4.5", "Theme-analysis quotes use citation blockquote format", not missing_quote_citation_format and len(markdown_files(analysis_dir)) > 0, ", ".join(sorted(set(missing_quote_citation_format))) if missing_quote_citation_format else "All formatted"),
    CheckResult("4.6", "Verified theme analyses exist", not missing_verified and len(ids) > 0, ", ".join(missing_verified) if missing_verified else "All present"),
    CheckResult("4.7", "Theme analysis quotes have second-pass verification", not missing_second_verification and len(markdown_files(verified_dir)) > 0, ", ".join(missing_second_verification) if missing_second_verification else "All verified"),
    CheckResult("4.8", "Every theme-analysis quote has one second-pass status", not second_status_mismatch, " | ".join(second_status_mismatch) if second_status_mismatch else "All quotes have one second-pass status"),
]

print_and_exit(results)
