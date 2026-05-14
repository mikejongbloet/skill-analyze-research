# Step 2: Extraction

## Inputs

- `01-Inputs/strategic-research-brief.md`
- `01-Inputs/transcript-*.md`
- `02-Outputs/01-Theme-Discovery/research-themes.md`

## Subagent Spawning

The orchestrator must explicitly spawn one new `extraction-subagent` per batch of up to 10 transcripts when the runtime permits subagent spawning.

If subagent spawning is unavailable, log that limitation in `03-Logs/orchestration-log.md` and process the same transcript batch as a scoped unit.

## Outputs

- `02-Outputs/02-Extracts/extract-[transcript-id].md`

## Rules

- Produce one extract per transcript.
- Extract quotes and observations only.
- Do not synthesize findings.
- Do not rate confidence.
- Preserve exact participant wording in quote blocks.
- Organize evidence by the brief-derived themes.
- Do not use a fixed number of quotes per transcript or per theme.
- Include evidence only when it is substantively relevant to a theme.
- It is acceptable for themes to have different numbers of quotes, including zero quotes, in a given transcript.
- If a transcript has thin evidence for a theme, mark that theme as thin or not addressed rather than filling it with a weak quote.
- Include an `Unmapped or surprising evidence` section for important material that does not fit a theme cleanly.
- Do not force ambiguous evidence into the closest available theme. Mark it as ambiguous or unmapped.
