# Step 6: Final Report

## Inputs

- approved `02-Outputs/05-Human-Review/review-packet.md`
- `02-Outputs/04-Theme-Analysis-Verification/verified-theme-analyses/*.md`
- `01-Inputs/strategic-research-brief.md`
- `02-Outputs/01-Theme-Discovery/research-themes.md`

## Agent

Invoke `00-Directives/agents/report-writer-agent.md`.

## Output

- `02-Outputs/06-Final-Report/interview-analysis.md`

## Required Sections

- executive summary
- research goal and sample
- theme-by-theme findings
- cross-theme synthesis
- confidence and evidence strength
- contradictions and limits
- decision-relevant implications

## Formatting Rules

- Use human-facing theme headings such as `Theme 1: Workflow Position And Mental Model`.
- Do not expose internal theme IDs such as `theme-01-workflow-position` in the final report body.
- Internal IDs may remain in source files, logs, evals, and backend artifacts.
- Do not give every theme equal space by default. Let evidence strength, relevance, and decision value determine emphasis.
- Preserve gaps, contradictions, and uneven evidence instead of smoothing them into a tidy narrative.

Do not create an Opportunity Writer or separate opportunity synthesis.
