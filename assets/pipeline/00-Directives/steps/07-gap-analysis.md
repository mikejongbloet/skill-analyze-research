# Step 7: Gap Analysis

## Inputs

- `01-Inputs/strategic-research-brief.md`
- `02-Outputs/01-Theme-Discovery/research-themes.md`
- `02-Outputs/06-Final-Report/interview-analysis.md`

## Agent

Invoke `00-Directives/agents/gap-analyst-agent.md`.

## Output

- `02-Outputs/07-Gap-Analysis/gap-analysis.md`

## Process

For each theme or research question, classify coverage as:

- well answered
- partially answered
- unanswered

Tie gaps to evidence limits, confidence ratings, contradictions, or missing coverage.

## Formatting Rules

- Use human-facing theme headings such as `Theme 1: Workflow Position And Mental Model`.
- Do not expose internal theme IDs such as `theme-01-workflow-position` in the gap analysis body.
- Internal IDs may remain in source files, logs, evals, and backend artifacts.
