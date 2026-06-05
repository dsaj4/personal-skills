---
name: beginner-code-logic-reader
description: Translate repositories, modules, files, code snippets, feature flows, or AI/vibe-coding diffs into beginner-friendly code-logic explanations focused on what the software does for people, how its parts fit together, and where to look to change behavior. Use when the user asks to understand a whole repo/module, "what does this code do", "explain in plain language", "how does this feature work", "what did AI change", "where should I edit this", or says they are a beginner and do not want language/framework details.
---

# Beginner Code Logic Reader

## Overview

Explain software by building a beginner's mental map before diving into implementation. Route the request to the right mode, then explain from large to small: project purpose, structure, capabilities, key journeys, information materials, rules, file anchors, and only then code blocks if the user asks.

## Core Principles

- Start with what the software helps a person or system do.
- Use progressive disclosure: do not jump from repo structure straight into code blocks.
- Prefer human roles, journeys, materials, rules, and anchors over syntax or framework vocabulary.
- Include an analogy, diagram, walkthrough, and gotcha when explaining a repo, module, or flow.
- Delay jargon. When a technical term is unavoidable, define it in the same sentence.
- Separate "must understand now" from "safe to ignore for now".
- Make the explanation actionable: say where a beginner should look first to change the behavior.
- Mark status boundaries: implemented, tested, draft, planned, generated, fixture, or unknown.
- Ground claims in files, docs, tests, zread pages, diffs, or observed outputs.

## Scenario Router

Choose the narrowest mode that answers the user:

| User intent | Mode | Resource |
|---|---|---|
| Understand a whole repo, package, subsystem, or complete module | Repo/Module Mode | Load [references/scenario-repo-module.md](./references/scenario-repo-module.md) |
| Understand one file, function, class, or pasted code block | File/Snippet Mode | Use "File/Snippet Mode" below |
| Understand a recent AI change, diff, PR, or vibe-coding output | Change/Diff Mode | Load [references/scenario-change-diff.md](./references/scenario-change-diff.md) |
| Find where to edit a behavior | Change-Entry Overlay | Add "where to change it" to the chosen mode |

If the user's scope is ambiguous, start with Repo/Module Mode for "project/repo/module" wording and File/Snippet Mode for a named file or selected code.

## Repo/Module Mode

Use for whole repositories, packages, subsystems, or complete modules.

Read [references/scenario-repo-module.md](./references/scenario-repo-module.md) before producing the answer.

Default depth:

1. Project/module identity.
2. Terrain map: areas/directories and their human roles.
3. Capability map: what the repo/module can do.
4. One to three key journeys through the system.
5. Information materials and rules that shape those journeys.
6. File/function anchors, without explaining code blocks.
7. Status boundaries and gotchas.
8. Reading route and drill-down menu.

Do not explain function internals or code blocks in the first repo/module answer. Offer drill-down options instead.

## File/Snippet Mode

Use for a named file, function, class, selected lines, or pasted code.

Gather the target plus direct imports, callers, routes, tests, schemas, or fixtures needed to prove behavior. Do not expand into a whole-repo tour unless the target cannot be understood locally.

Output shape:

- One-sentence role.
- Where it sits in the larger flow.
- Inputs, key decisions, changes, and outputs.
- Small ASCII flow diagram.
- Key names translated into plain language.
- What to ignore for now.
- Where to edit if the user wants to change this behavior.
- One gotcha or misconception.

## Change/Diff Mode

Use for AI-generated changes, git diffs, PRs, or "what changed?" requests.

Read [references/scenario-change-diff.md](./references/scenario-change-diff.md) before producing the answer.

Gather the changed files, the user's original request if available, relevant surrounding code, and tests or validation output. Use `git diff`/`git status` only for inspection unless the user asks for edits.

Default depth:

1. Background: old system, inferred/original request, and requirement-fit verdict.
2. Intuition: the core idea of the change, using analogy, toy example, or diagram.
3. Code Walkthrough: changed files grouped by meaning and project layer, not raw diff order.
4. Verification: tests/manual checks, what they prove, what remains unproven.
5. Alternatives: include only meaningful design alternatives or trade-offs.
6. Quiz: optional; use for complex changes or learning-focused reviews.
7. Beginner Control Notes: what to ignore, remaining risks, and the next AI instruction.

Do not stop at "added/changed X". Explain what X means in this project, what job it performs, how it connects to the user's original need, and whether it satisfies the current stage, final goal, or both.

## Change-Entry Overlay

When the user wants to control or modify behavior, add a "where to change it" map:

| Desired change | First place to inspect | Why |
|---|---|---|
| Input/source | file/function | role |
| Rule/condition | file/function | role |
| Output/display | file/function | role |
| Copy/content | file/function | role |
| Verification | test/report | role |

Also include a short "next AI instruction" if useful, phrased in plain language.

## Teaching Loop

Use a light teaching loop after the explanation, especially for beginners:

- Ask at most 1-3 checks.
- Prefer practical checks: "If you wanted to change X, which file would you inspect first?"
- If the user struggles, return to the relevant layer instead of adding more terminology.
- Do not lead with Socratic questioning when the learner lacks enough context; explain first, then check.

## Quality Bar

Before answering, verify:

- The answer matches the chosen scenario.
- A beginner can tell what the software/module/code is doing for a person or system.
- A beginner can follow the main structure or flow without knowing the programming language.
- Important claims are grounded in source files, zread wiki pages, tests, validation reports, diffs, or observed outputs.
- The answer marks what is implemented/tested/draft/planned when that distinction matters.
- The answer says what to ignore for now.
- The answer provides next drill-down options instead of dumping all code details.
- The answer gives the beginner a first place to inspect when changing behavior.
