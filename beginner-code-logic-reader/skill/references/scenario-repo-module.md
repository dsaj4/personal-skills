# Repo/Module Mode

Use this reference when the user asks to understand a whole repository, package, subsystem, or complete module.

## Goal

Help a beginner build a mental map from large to small:

```text
project identity
  -> terrain map
  -> capability map
  -> key journeys
  -> information materials and rules
  -> file/function anchors
  -> code blocks only after follow-up
```

Do not turn the first answer into architecture documentation or a code deep dive. Default to file-level anchors and offer drill-down choices.

## Read Order

1. If `./.zread/wiki/current` exists, read the active version id, `wiki.json`, and the relevant pages. Do not run `zread generate` unless the user explicitly asks and confirms cost/time.
2. Read repo/module `README`, docs, architecture notes, module READMEs, and project status documents.
3. Use `rg --files` to understand the directory shape.
4. Identify entry points, package/config files, tests, schemas/contracts, fixtures, validation reports, and generated content.
5. Read only representative source files needed to prove the key journeys.

For POC or AI-generated projects, actively distinguish implemented, tested, draft, planned, generated, fixture, and unknown.

## Required Output Style

Always include:

1. **Analogy**: compare the repo/module to a familiar system.
2. **ASCII diagrams**: choose 2-3 useful diagrams.
3. **Step-by-step walkthrough**: walk one representative journey.
4. **Gotcha / misconception**: explain one likely wrong mental model.

Keep explanations conversational and beginner-friendly. Use exact file links when available.

## Useful Perspectives

Use only the perspectives that help the target repo/module:

| Perspective | What it answers |
|---|---|
| Project identity | Who does this help and what kind of project is it? |
| Terrain structure | What areas/directories exist and what roles do they play? |
| Capability map | What can the project/module do? |
| Entry surface | Where do users, commands, APIs, pages, scripts, or jobs enter? |
| Key journeys | How does one real task move through the system? |
| Information materials | What data/config/content/schema/state/prompt/AST moves or changes? |
| Rules and decisions | Which conditions, policies, algorithms, or mappings decide the result? |
| Status boundary | What is implemented, tested, draft, planned, generated, fixture, or unknown? |
| Change entry | Where should a beginner look first to change behavior? |

## Zoom Levels

Default to levels 0-5. Level 6 is only for follow-up.

| Level | Name | Explain |
|---|---|---|
| 0 | Identity | What this repo/module is for |
| 1 | Terrain | The meaningful areas/directories |
| 2 | Capabilities | The main things it can do |
| 3 | Journeys | One to three representative flows |
| 4 | Materials/rules | Important data/content/config and decisions |
| 5 | Anchors | Files/functions to inspect first |
| 6 | Code block microscope | Function internals or selected lines |

## ASCII Diagram Templates

### Terrain / Directory Map

```text
Project
+-- entry / surface        -> users, commands, routes, pages, scripts
+-- coordinator / workflow -> organizes the task
+-- core rules / engine    -> decides, computes, transforms
+-- data / content / state -> stores materials and shapes
+-- output / UI / report   -> returns, renders, exports, saves
+-- tests / validation     -> proves behavior
+-- docs / governance      -> explains status and boundaries
```

### Responsibility Layers

```text
[User / External trigger]
          |
          v
[Entry surface]
          |
          v
[Coordinator / workflow]
          |
          v
[Rules / engine]
          |
          v
[Data / state / content]
          |
          v
[Output / UI / report]
```

### Key Journey

```text
User action
  -> [Receive input]
  -> [Validate / normalize]
  -> [Apply rules]
  -> [Create result object]
  -> [Render / save / return]
```

With an error branch:

```text
Input -> [Validate] -> [Process] -> Output
            |
            +--> [Invalid] -> Error / fallback
```

### Information Material Transformation

```text
Raw input
  -> normalized input
  -> internal object
  -> decision/result
  -> user-facing output
```

### File Anchor Map

```text
Feature: [feature name]

1. content/source   -> path/to/source
2. rule/engine      -> path/to/engine
3. output shaping   -> path/to/output
4. verification     -> path/to/test
```

### Status Boundary

```text
[Implemented] -> files/modules
[Tested]      -> tests/replay/validation reports
[Draft]       -> draft content/config/docs
[Planned]     -> roadmap/docs with no implementation
[Fixture]     -> sample data or test-only material
```

### Drill-Down Menu

```text
Repo map
  -> Module role
      -> Feature journey
          -> File anchor
              -> Function internals  (only if user asks)
                  -> Code block      (only if user asks)
```

## Default Output Template

Use this order unless the user asks for a shorter answer:

```markdown
## 一句话
[What this repo/module helps someone do.]

## 类比
[Familiar system analogy.]
[Where the analogy stops being exact.]

## 地图
[ASCII terrain diagram]

| Area | Human role | Priority | Why |
|---|---|---|---|

## 它主要能做什么

| Capability | What the user/external system sees | Main areas involved |
|---|---|---|

## 走一遍关键链路

[ASCII key journey diagram]

1. [Step in human terms] - `[file/function anchor]`
2. [Step in human terms] - `[file/function anchor]`

## 信息材料和判断规则

[ASCII material transformation diagram]

| Material | Comes from | Becomes | Used by |
|---|---|---|---|

| Decision | Rule source | What it affects |
|---|---|---|

## 代码锚点，不展开代码块

| Want to understand/change | Start here | Why |
|---|---|---|

## 当前状态边界

[ASCII status boundary diagram or table]

## Gotcha / 常见误解
[One likely misconception and the corrected model.]

## 初学者阅读路线

1. [First place]
2. [Second place]
3. [Third place]

## 可以继续追问
[ASCII drill-down menu, optional]

1. [Specific next question]
2. [Specific next question]
3. [Specific next question]
```

## Walkthrough Rules

The walkthrough should be a tour of one project route, not a line-by-line code explanation.

Use this pattern:

1. What triggers the journey.
2. Which entry surface catches it.
3. Which module coordinates or owns the next step.
4. Which materials/config/state are used.
5. Which rules decide the result.
6. What result object or visible output is produced.
7. Which files are the next anchors for deeper inspection.

## Gotcha Selection

Prefer gotchas that prevent bad mental models:

| Gotcha type | Example |
|---|---|
| Status confusion | Treating draft/planned/fixture content as live behavior |
| Entry confusion | Mistaking a sample, schema, or test file for runtime entry |
| Responsibility confusion | Assuming a scoring module writes UI copy |
| Generation confusion | Assuming AI generates live output when it is rule/template based |
| Structure confusion | Assuming directory structure is the same as runtime flow |

## Drill-Down Rules

End with concrete follow-up options. Do not dump code details in the first answer.

Good follow-ups:

- "展开 `[function]` 内部如何工作"
- "解释 `[file]` 里的关键字段"
- "沿着 `[feature]` 从入口追到输出"
- "如果我要改 `[behavior]`，应该怎么提示 AI"

## Completion Check

Before answering, make sure a beginner can answer:

1. What kind of repo/module this is.
2. Which areas matter first.
3. The main capabilities.
4. One representative journey.
5. The main information materials and rules.
6. File/function anchors for deeper reading.
7. What is implemented/tested/draft/planned when relevant.
8. What to ask next if they want code-block detail.
