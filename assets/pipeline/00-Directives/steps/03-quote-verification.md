# Step 3: Quote Verification

## Inputs

- `01-Inputs/transcript-*.md`
- `02-Outputs/02-Extracts/*.md`

## Agent

Invoke `00-Directives/agents/quote-verifier-agent.md`.

## Outputs

- `02-Outputs/03-Verified-Extracts/verified-extract-[transcript-id].md`

## Verification Labels

- `Verified` — quote matches the transcript and context is fair.
- `Corrected` — quote was inaccurate but has been corrected.
- `Removed` — quote is fabricated or badly misrepresents context.
- `Needs human review` — quote cannot be confidently verified.

Stop before Step 4 if any quote is marked `Needs human review`.

