# Step 4: Theme Analysis And Verification

## Inputs

- `02-Outputs/01-Theme-Discovery/research-themes.md`
- `02-Outputs/01-Theme-Discovery/specialist-briefs/*.md`
- all files in `02-Outputs/03-Verified-Extracts/`

## Subagent Spawning

The orchestrator must explicitly spawn one new `theme-analyst-subagent` per specialist brief when the runtime permits subagent spawning.

Each theme analyst receives all verified extracts, not pre-filtered evidence. The specialist brief defines what to focus on.

## Theme Analysis Outputs

- `02-Outputs/04-Theme-Analysis-Verification/theme-analyses/[theme-id]-analysis.md`

Include only insights that are meaningfully supported by the verified evidence.

Every insight must include:

- a short expansion paragraph explaining the insight beyond the heading
- participant count
- supporting quotes
- contradictions or limits
- confidence rating
- confidence rationale

Theme analysts must use `00-Directives/skills/confidence-rating-skill.md`.

If the evidence does not support any insight for a theme, the theme analyst must explicitly write `No evidence-backed insights for this theme` and explain the evidence gap.

## Second Verification Pass

After all theme analyses are complete, invoke `quote-verifier-agent` again to verify all quotes in the theme analyses.

Theme-analysis quotes must use this format:

```markdown
> Exact quote text [T02-Q03]
>
> -- <cite>Participant Name</cite>
```

The quote verifier must ignore the trailing quote ID in square brackets when comparing quote text against verified extracts.

Verified outputs go to:

- `02-Outputs/04-Theme-Analysis-Verification/verified-theme-analyses/[theme-id]-verified-analysis.md`
