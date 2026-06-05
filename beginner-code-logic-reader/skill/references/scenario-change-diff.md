# Change/Diff Mode

Use this reference when the user asks to understand a recent code change, git diff, pull request, commit, AI/vibe-coding output, or whether a change satisfied their request.

## Goal

Create a rich beginner-friendly change explanation based primarily on the `tasks-explain-diff` structure:

```text
Background
  -> Intuition
  -> Code Walkthrough
  -> Verification
  -> Alternatives
  -> Quiz
```

This mode keeps that document-first design, then adapts it for beginners who need to control vibe-coding output:

1. Explain whether the change satisfied the user's need.
2. Explain how the change satisfies the need, with plain design logic.
3. Explain what project areas changed.
4. Translate technical names before relying on them.
5. Show how the beginner can verify or ask AI for the next adjustment.

Detail is welcome. Beginners usually fear unclear summaries more than long explanations. Prefer a structured long explanation over a short technical summary.

## Read Order

1. Capture the user's original request, acceptance criteria, or intended behavior. If unavailable, infer cautiously and mark it as `Original request unknown / inferred from commit, diff, and surrounding code`.
2. Inspect the change source:
   - `git status --short`
   - `git diff --stat`
   - `git diff`
   - `git diff --cached` if staged changes exist
   - `git show --stat HEAD` and `git show HEAD` for a commit
   - PR/diff files if provided by the user
3. Include untracked new files from `git status --short`; `git diff` will not show them.
4. Read surrounding code needed to understand changed behavior: callers, imports, routes, tests, schemas, fixtures, configs, docs, generated files, and status/validation files.
5. For milestone, POC, launch, migration, or pipeline changes, read README/status/roadmap/ADR/validation docs to detect stage boundaries and documentation drift.
6. Run targeted verification only when safe and useful. Prefer existing tests for the changed area. If verification is not run, say why.

Do not mutate the repo while explaining a diff unless the user asks for fixes. If a build/generation script writes files, do not run it in read-only explanation mode; inspect the script and generated artifacts instead, and say that you avoided it because it is not read-only.

For large diffs, do not try to explain every line. Use this sampling order:

1. Commit message, `git show --stat`, and changed file list.
2. Governance/docs/contracts that explain intent.
3. Entry points and changed tests that prove behavior.
4. Core changed source files that implement the behavior.
5. Generated artifacts, fixtures, or large JSON only enough to confirm shape, counts, ids, status, and important fields.
6. Mechanical changes last, only if they affect understanding.

## Output Contract

Use this order unless the user asks for a shorter answer. This is the main design of Change/Diff Mode.

```markdown
## Background

[Explain the existing system relevant to this change.]
[Include a requirement-fit verdict early in this section.]

| User need | How the change addresses it | Evidence | Status |
|---|---|---|---|

## Intuition

[Explain the core idea of the change with an analogy, toy example, or diagram.]
[Explain why this design helps satisfy the need.]

## Code Walkthrough

[Group and order changes by meaning, not raw diff order.]

### 1. [Change unit / project layer]

- What changed:
- Why it matters:
- Key terms translated:
- Evidence:

## Verification

[Explain tests, manual checks, build/type/lint checks, and what remains unproven.]

| Check | What it proves | Result / status | What failure would look like |
|---|---|---|---|

## Alternatives

[Include only meaningful alternatives or trade-offs. Omit if not identifiable.]

| Alternative | Pros | Cons | Why this change likely chose / avoided it |
|---|---|---|---|

## Quiz

[Optional unless the user wants a learning review, the change is complex, or the answer is meant as a study note.]

1. [Question]
   > A. [Option]
     - [Why correct/incorrect]
   > B. [Option]
     - [Why correct/incorrect]

## Beginner Control Notes

### What you can ignore for now

- [Mechanical/support details that do not affect the mental model.]

### Remaining risks or unknowns

- [Untested edge, missing integration, unclear requirement, migration risk, UI not checked, doc drift, etc.]

### Next AI instruction

> [Plain-language prompt the beginner can send next.]
```

## Section Rules

### Background

Purpose: explain the old system and the user's need before explaining the code.

Must include:

- The original request or inferred request.
- The old behavior or old structure.
- The problem the change is trying to remove.
- A requirement-fit verdict.
- Stage boundary when relevant: draft/POC/internal/test vs ready/live/production/publishable.
- A stage table for POC, pipeline, launch, release, migration, or status-heavy changes.

Requirement-fit table:

| User need | How the change addresses it | Evidence | Status |
|---|---|---|---|
| [Plain-language requirement] | [Plain-language mechanism] | `[file/function/test]` | Satisfied / Partial / Not satisfied / Unknown |

Status meanings:

| Status | Use when |
|---|---|
| Satisfied | Code evidence and verification match the user need. |
| Partial | Some parts are implemented, but an edge, UI path, test, or integration is missing. |
| Not satisfied | The changed code does not implement the requested behavior or conflicts with it. |
| Unknown | The diff alone cannot prove the behavior, or the original request is missing. |

For staged work, use two levels when helpful:

```text
For the DRAFT/POC/internal-test stage: [satisfied / partial / not satisfied].
For the final live/publish-ready goal: [satisfied / partial / not satisfied].
```

Stage table:

| Stage | What this stage means | Does this change reach it? | Evidence |
|---|---|---|---|
| DRAFT / POC | Internal proof that the idea works | [yes/partial/no] | `[file/test/report]` |
| READY | Ready for QA/release preparation | [yes/partial/no] | `[file/test/report]` |
| LIVE / publishable | Safe and integrated for real users | [yes/partial/no] | `[file/test/report]` |

### Intuition

Purpose: explain the core idea before details.

Borrow from `tasks-explain-diff`:

- Focus on the essence, not every file.
- Use concrete examples with toy data.
- Use diagrams liberally.

Beginner adaptation:

- The analogy must say where it stops being exact.
- The toy example should show how a user action or input changes after the diff.
- The section should answer: "Why is this a reasonable way to satisfy the request?"

Useful diagrams:

```text
Before:
User action -> old path -> old result

After:
User action -> changed path -> new result
```

```text
User asked for: [need]
        |
        v
[Background problem]
        |
        v
[Core idea of the change]
        |
        v
[New visible behavior]
```

```text
Old scattered pieces
  -> new organizing object / rule / component
  -> downstream code now uses it
```

### Code Walkthrough

Purpose: explain what changed in an understandable order.

Borrow from `tasks-explain-diff`:

- Group and order changes in an understandable way.
- Explain the purpose of each significant change.
- Link to specific files and line numbers when available.

Beginner adaptation:

- Group by change unit or project layer, not raw diff order.
- Translate important identifiers in the same section where they appear.
- For each significant change, connect it back to the user need.
- Separate core behavior from support/mechanical work.

Project layers:

| Layer | Meaning | Typical files |
|---|---|---|
| Entry / trigger | Where a user action, command, request, route, event, job, or import enters | routes, pages, CLI, handlers |
| Rule / decision | Where code checks, chooses, filters, scores, validates, or branches | services, reducers, validators, algorithms |
| Data / state | Where information is stored, shaped, cached, migrated, or passed around | schemas, models, stores, fixtures, config |
| Output / display | What the user or next system receives | UI, reports, API responses, exports, logs |
| Verification | How behavior is proven | tests, snapshots, fixtures, validation reports |
| Docs / status | Documents that describe progress, release readiness, roadmap, or decisions | README, ADR, status docs, validation reports |
| Support / mechanical | Changes that help the code build, organize, or import correctly but are not the core behavior | renames, formatting, package config, wiring |

Recommended walkthrough unit:

```markdown
### [Layer or change unit]

- What changed:
- Why it matters to the request:
- Key names translated:
  - `[identifier]`: [human meaning in this project]
- Evidence:
```

### Verification

Purpose: explain how we know the change works.

Borrow from `tasks-explain-diff`:

- Include unit tests, integration tests, and manual QA.
- Explain step-by-step guide for manual QA when relevant.

Beginner adaptation:

- Explain what each check proves, not just "tests passed".
- Explain what it does not prove.
- Include what failure would look like.
- Include docs/status drift checks when milestone or POC status matters.
- Distinguish read-only checks from build/generation commands that would write files.

Verification table:

| Check | What it proves | Result / status | What failure would look like |
|---|---|---|---|

Manual QA pattern:

```text
1. Do [user action].
2. Expect [visible result].
3. If you see [bad result], this change did not fully work.
```

Read-only generation boundary:

```text
I did not run `[build script]` because it writes generated files.
Instead, I inspected:
1. The script logic.
2. The generated artifact already committed.
3. The validation/test output that proves the artifact is coherent.
```

### Alternatives

Purpose: help the beginner understand design choice and trade-offs.

Borrow from `tasks-explain-diff`:

- Include 1-2 alternative approaches when identifiable.
- Include pros and cons.
- Omit when no meaningful alternatives exist.

Beginner adaptation:

- Explain alternatives in outcome terms, not architecture jargon.
- Add why the current approach is reasonable for the user's request.
- Do not invent fake alternatives for tiny mechanical diffs.

### Quiz

Purpose: help the user check understanding after a complex change.

Borrow from `tasks-explain-diff`:

- Use multiple-choice questions with explanations.

Beginner adaptation:

- Quiz is optional by default.
- Include it when the user asks for learning, the change is complex, or the output is a long review document.
- Prefer 2-5 questions.
- Test mental model, not syntax trivia.

Good quiz targets:

- What user need was satisfied?
- What changed before vs after?
- Which file/layer owns the core rule?
- What remains unproven?
- Which next AI instruction would be appropriate?

### Beginner Control Notes

Purpose: turn explanation into vibe-coding control.

Always include:

- What the beginner can ignore for now.
- Remaining risks or unknowns.
- A plain-language next AI instruction when any follow-up is useful.

Next instruction examples:

```text
Please run the UI path manually and confirm the changed behavior from the user's perspective.
```

```text
Please explain whether this change is complete for the draft stage or also ready for production, using tests and status docs as evidence.
```

```text
Please inspect the changed files and point out which identifiers are core behavior versus support wiring.
```

## Term Translation Rules

Professional terms are allowed, but they must be explained before they become load-bearing.

Translate these when they appear:

| Term type | Beginner-friendly phrasing |
|---|---|
| function | a named action the code can run |
| variable | a named piece of information |
| module | a file or folder that groups related code |
| component | a reusable UI piece |
| prop | information passed into a UI piece |
| state | information the app remembers while it runs |
| hook | a helper that lets UI code use state, data, or side effects |
| endpoint | a URL-like door where another system sends or asks for data |
| schema | a rulebook for what information is allowed to look like |
| fixture | sample data used for tests or demos |
| migration | a change that reshapes stored data |
| payload | the bundle of information passed to another part of the system |
| config | settings that change behavior without rewriting core code |

Prefer project-specific translations over generic definitions.

Example:

```text
`seriesPack` is the bundle of quiz questions, people, scoring rules, and report text used by this test.
```

## Gotchas

Prefer gotchas that prevent false confidence:

| Gotcha type | Example |
|---|---|
| Summary illusion | A file was changed, but the user-visible behavior may not be connected yet. |
| Test illusion | Unit tests pass, but the UI/API path was not checked. |
| Naming illusion | A function name sounds right, but its callers may not use it. |
| Scope illusion | The change solves the demo path but not all real-world cases. |
| Mechanical-change confusion | Formatting/import/package changes are support work, not the core feature. |
| Generated-code confusion | Generated or fixture files may not be runtime behavior. |
| Stage confusion | A change can satisfy a DRAFT/POC stage while still not satisfying publish-ready launch. |
| Status drift | Code and tests can advance while README/status docs still describe an older state. |

## Detail Policy

Do not be artificially brief in Change/Diff Mode.

Use detail for:

- Background the beginner needs.
- Core intuition.
- Requirement coverage.
- Before/after behavior.
- Project layer impact.
- Key identifier translations.
- Verification and remaining risks.
- Alternatives for meaningful design choices.
- Stage boundaries such as DRAFT, READY, LIVE, publishable, migration complete, or production-ready.

Avoid detail for:

- Long raw code blocks.
- Long generated artifacts; summarize shape, counts, status, ids, and important fields instead.
- Syntax explanations unrelated to the requested behavior.
- Listing every trivial import/formatting change.
- Fake alternatives for tiny changes.
- Quiz when the user wants a quick acceptance check.

## Completion Check

Before answering, make sure a beginner can answer:

1. What did I ask AI/code to change, or what did this commit appear to intend?
2. Did the change satisfy the current-stage need, final goal, or neither?
3. What did the old system do?
4. What is the core intuition of the new design?
5. Which project layers changed?
6. Which key names are functions, variables, modules, components, data, or configs, and what do they mean here?
7. Which checks prove the change, and what remains unproven?
8. Are there meaningful alternatives or trade-offs?
9. Did docs/status files keep up with code?
10. What should I ask AI next if I want to adjust or confirm it?
