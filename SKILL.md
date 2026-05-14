---
name: analyse-research
description: User-invoked only. Use only when the user explicitly asks to use the analyse-research skill, run analyse research, run research, or set up the named Analyse Research pipeline in a folder. Do not invoke autonomously for generic research, transcripts, interviews, synthesis, or product strategy tasks.
---

# Analyse Research

## Purpose

Set up and run the reusable Analyse Research multi-agent pipeline in a project folder. The skill normalizes a folder containing a research brief and transcripts, copies the reusable pipeline directives into place, creates output/log folders, optionally cleans up original root-level input copies, and then follows the pipeline runbook.

## Core Rule

Use this skill only when the user explicitly invokes it. Do not use this skill merely because a folder contains research files, transcripts, or analysis outputs.

## Quick Start

1. Resolve the target run folder from the user's request. If unspecified, use the current working directory.
2. Run the setup script:

```bash
python3 /Users/resource-guru/.codex/skills/analyse-research/scripts/setup_research_run.py /path/to/run-folder
```

3. If the script reports `cleanup_original_inputs: ask`, ask the user whether to remove the original root-level copies after confirming files were copied into `01-Inputs/`.
4. If the user says yes, rerun setup with:

```bash
python3 /Users/resource-guru/.codex/skills/analyse-research/scripts/setup_research_run.py /path/to/run-folder --cleanup yes
```

5. If the user says no, rerun setup with:

```bash
python3 /Users/resource-guru/.codex/skills/analyse-research/scripts/setup_research_run.py /path/to/run-folder --cleanup no
```

6. If the user explicitly requested cleanup in the original prompt, use `--cleanup yes` immediately. If they explicitly requested preserving originals, use `--cleanup no`.
7. After setup, run the pipeline from the target folder using `00-Directives/run-analysis-pipeline.md`.

## Setup Behavior

The setup script:

- creates `00-Directives/`, `01-Inputs/`, `02-Outputs/`, and `03-Logs/`;
- copies reusable directives from `assets/pipeline/00-Directives/`;
- creates all expected output subfolders;
- detects one likely brief and one or more transcript files from the target folder root;
- copies the brief to `01-Inputs/strategic-research-brief.md`;
- copies transcripts to `01-Inputs/transcript-01.md`, `transcript-02.md`, and so on;
- creates `03-Logs/orchestration-log.md` and `03-Logs/eval-results.md` if missing;
- writes `pipeline.config.md` with setup decisions.

Cleanup is conservative:

- remove only root-level files that the setup script copied successfully into `01-Inputs/`;
- never remove files inside `01-Inputs/`;
- never remove directories;
- never remove files unless cleanup is explicitly set to `yes` by the user's prompt or stored config.

## Running The Pipeline

After setup, follow the local runbook:

```text
00-Directives/run-analysis-pipeline.md
```

Use the local directives copied into the run folder, not the skill asset files, when executing a particular run. Write all outputs and logs in the run folder.

Run the matching eval after each step from:

```text
00-Directives/evals/scripts/
```

Stop at Step 5 until human approval is recorded in:

```text
02-Outputs/05-Human-Review/review-packet.md
```

## If Inputs Are Ambiguous

If the setup script cannot confidently identify the brief or transcripts, do not guess silently. Ask the user which file is the strategic brief and which files are transcripts, then rerun setup with explicit paths:

```bash
python3 /Users/resource-guru/.codex/skills/analyse-research/scripts/setup_research_run.py /path/to/run-folder --brief /path/to/brief.md --transcripts /path/to/t1.md /path/to/t2.md
```
