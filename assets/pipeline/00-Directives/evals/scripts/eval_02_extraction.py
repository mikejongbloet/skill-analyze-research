from __future__ import annotations

import re

from eval_common import PROJECT_ROOT, CheckResult, markdown_files, print_and_exit, read_text, theme_ids, transcript_files


extract_dir = PROJECT_ROOT / "02-Outputs" / "02-Extracts"
transcripts = transcript_files()
extracts = markdown_files(extract_dir)
missing = []
bad_structure = []
no_quotes = []
missing_theme_sections = []
malformed_quotes = []
ids = theme_ids()
for transcript in transcripts:
    expected = extract_dir / f"extract-{transcript.stem}.md"
    if not expected.is_file():
        missing.append(expected.name)
        continue
    content = read_text(expected)
    if "source_transcript:" not in content or "## Theme Evidence" not in content or "## Extraction Quality Notes" not in content:
        bad_structure.append(expected.name)
    if "- **Quote ID:**" not in content and "not meaningfully addressed" not in content:
        no_quotes.append(expected.name)
    missing_ids = [theme_id for theme_id in ids if f"### {theme_id}:" not in content]
    if missing_ids:
        missing_theme_sections.append(f"{expected.name}: {', '.join(missing_ids)}")
    quote_blocks = re.split(r"- \*\*Quote ID:\*\*", content)[1:]
    for block in quote_blocks:
        if "- **Speaker:**" not in block or "\n> " not in block or "**Observation:**" not in block:
            malformed_quotes.append(expected.name)
            break

results = [
    CheckResult("2.1", "Every transcript has extract", len(missing) == 0 and len(extracts) == len(transcripts), f"{len(transcripts)} transcript(s), {len(extracts)} extract(s); missing: {', '.join(missing)}"),
    CheckResult("2.2", "Extracts include source metadata and theme evidence", not bad_structure and len(extracts) > 0, ", ".join(bad_structure) if bad_structure else "All structured"),
    CheckResult("2.3", "Extracts include quotes or explicit thin-evidence notes", not no_quotes and len(extracts) > 0, ", ".join(no_quotes) if no_quotes else "All extracts have evidence or explicit thin-evidence notes"),
    CheckResult("2.4", "Extracts include every theme section", not missing_theme_sections and len(ids) > 0, " | ".join(missing_theme_sections) if missing_theme_sections else "All theme sections present"),
    CheckResult("2.5", "Quote blocks include speaker, quote, and observation", not malformed_quotes, ", ".join(malformed_quotes) if malformed_quotes else "All quote blocks complete"),
]

print_and_exit(results)
