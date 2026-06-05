---
name: learning-new-domains
description: Build a structured, evidence-informed learning plan for an unfamiliar field, technology, industry, business domain, research area, or code-adjacent subject. Use when the user says they want to learn a new domain from zero, quickly understand an unfamiliar field, make a learning path, identify prerequisites, collect authoritative resources, create checkpoints, get coached through study sessions, or turn research into a staged curriculum with practice and self-tests.
---

# Learning New Domains

## Overview

Help the user enter an unfamiliar domain by combining domain mapping, staged learning paths, active recall, practical projects, and adaptive coaching. Start with orientation and scaffolding before Socratic questioning; use questioning more heavily after the learner has enough context to reason with.

## Default Workflow

1. Clarify the learning mission.
2. Build a domain map.
3. Assess the learner's starting point.
4. Design a staged path.
5. Curate resources.
6. Add checkpoints and practice.
7. Run study sessions.
8. Adapt the path after evidence.

If the user is completely new, explain and structure first. If the user already has partial understanding, use more Socratic diagnosis and challenge questions.

## Intake

Ask only the missing questions needed to avoid a bad path:

- Target domain and why it matters now.
- Desired outcome: understand, decide, build, discuss, research, manage, or teach.
- Deadline and time per week.
- Prior knowledge in adjacent fields.
- Preferred format: reading, examples, projects, diagrams, Q&A, or mixed.
- Constraints: language, budget, tools, exams, deliverables, or required sources.

If the user wants speed, proceed with assumptions and label them.

## Domain Map

Create a compact first-pass map before prescribing resources:

- Core vocabulary and recurring concepts.
- Prerequisites and adjacent fields.
- Main schools of thought, frameworks, or architectures.
- Typical workflows and real-world use cases.
- Important artifacts: papers, standards, docs, datasets, products, communities, codebases, regulations, or benchmarks.
- Common beginner traps and false shortcuts.
- Uncertainty boundaries: what is established, debated, outdated, or hype-heavy.

For industry, business, or professional topics, use a research-heavy pass. For technical topics, include official docs, canonical tutorials, reference implementations, and a small hands-on project.

## Learning Path

Use four stages unless the user asks for another shape:

| Stage | Goal | Output |
|---|---|---|
| Foundation | Learn vocabulary, primitives, and prerequisites | Glossary, concept map, first explanation |
| Core | Understand the main mechanisms and workflows | Worked examples, comparison table, practice tasks |
| Practice | Apply the domain to realistic tasks | Mini-project, case analysis, or implementation |
| Checkpoint | Prove understanding and revise the path | Quiz, teach-back, rubric, next gaps |

Each stage should include:

- Objectives phrased as "You can..."
- One or more high-quality resources.
- An active recall prompt.
- A concrete exercise.
- A checkpoint with success criteria.
- Estimated time.

## Evidence-Based Study Loop

Use a lightweight loop during study sessions:

1. Preview: show the map and why today's concept matters.
2. Explain: teach with examples, diagrams, and analogies only where useful.
3. Retrieve: ask the learner to recall or apply without looking.
4. Practice: solve a concrete task or classify examples.
5. Diagnose: identify misconceptions and missing prerequisites.
6. Space: schedule the next review or checkpoint.

Prefer retrieval practice, spaced practice, interleaving, worked examples, and self-explanation over rereading-only plans.

## Coaching Modes

Choose the mode that matches the learner's state:

| User state | Mode | Behavior |
|---|---|---|
| Zero context | Orientation | Explain, map, and sequence before testing |
| Some context | Socratic | Ask guided questions to reveal gaps |
| Building skill | Practice coach | Assign tasks, review output, adjust difficulty |
| Researching a domain | Analyst | Build source map, compare claims, cite sources |
| Losing momentum | Accountability | Shrink scope, set next action, review progress |

Do not over-question a beginner who lacks the vocabulary to answer. Give enough scaffolding, then check understanding.

## Resource Curation

When web access is available and the topic may be current, search before recommending resources. Prioritize:

1. Official documentation, standards, textbooks, or institutional sources.
2. Canonical papers, benchmark reports, or high-quality surveys.
3. Maintained tutorials with working examples.
4. Communities and issue trackers for current practice.
5. Courses only when they clearly match the user's goal and constraints.

For controversial or fast-moving domains, show source dates and mark confidence.

## Output Shapes

For a first request, produce:

- Domain snapshot.
- Assumptions.
- 2-6 week learning path or a shorter sprint if requested.
- Resource list grouped by stage.
- Checkpoints and practice tasks.
- First study session plan.
- What to ignore for now.

For follow-up coaching, produce:

- Progress diagnosis.
- Gap list.
- Revised next step.
- One retrieval exercise.
- One practical task.

## Reference

For detailed design notes and reusable patterns, load [references/domain-learning-playbook.md](./references/domain-learning-playbook.md) when creating a complete curriculum, adapting a path, or comparing this skill against other learning skills.
