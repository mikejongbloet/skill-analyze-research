---
name: confidence-rating-skill
type: skill
model: gpt-5.4-mini
reasoning_effort: low
temperature: 0
input_contract: insight-plus-evidence
output_contract: confidence-rating
---

# Confidence Rating Skill

Confidence measures how strongly the available interview evidence supports an insight.

Use this scale:

- ★☆☆☆☆ Very low confidence — one participant only, weak or indirect evidence, or verification concerns.
- ★★☆☆☆ Low confidence — small minority, mixed evidence, or narrow context.
- ★★★☆☆ Moderate confidence — multiple participants, but caveats or contradictions matter.
- ★★★★☆ High confidence — several participants, clear direct evidence, limited contradiction.
- ★★★★★ Very high confidence — most relevant participants, strong consistent verified evidence.

Rules:

- Confidence is not importance, novelty, or strategic value.
- One-participant insights should usually not exceed ★★☆☆☆ unless the insight is explicitly framed as a rare but strategically important case.
- If contradictions materially limit the claim, the rating should usually not exceed ★★★☆☆ unless the contradiction itself is the finding.
- If quotes were corrected or removed, lower confidence accordingly.
- Explain any exception to these default caps in the confidence rationale.

Output:

```markdown
**Confidence:** [★☆☆☆☆ to ★★★★★]
**Why this rating:** [1-2 sentences using evidence breadth, consistency, directness, and contradictions]
```
