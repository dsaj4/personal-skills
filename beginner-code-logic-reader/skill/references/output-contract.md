# Beginner Code Logic Reader Output Contract

Use this reference when producing a full beginner-oriented explanation of code, a feature flow, a repository, or a recent diff.

## Full Code Logic Explanation

Use this section order for a complete explanation:

1. `## 一句话`
   - Explain the job this code performs in one sentence, without jargon.
2. `## 它处理的真实事情`
   - `触发`: who or what starts it
   - `输入`: what information arrives
   - `判断`: what rule/check/branch matters
   - `改变`: what data, state, UI, file, request, or response changes
   - `结果`: what the user or next component sees
3. `## 可以把它想成`
   - Provide an everyday analogy.
   - Add one sentence saying where the analogy stops being exact.
4. `## 流程图`
   - Use Mermaid when supported:

     ```mermaid
     flowchart LR
       A["User action"] --> B["Code receives input"]
       B --> C{"Rule / decision"}
       C --> D["Change or compute something"]
       D --> E["Show / return result"]
     ```

   - Use ASCII if Mermaid is not suitable:

     ```text
     User action -> Receive input -> Decide -> Change/compute -> Result
     ```

5. `## 对应到代码`

   | Code location | Plain-language role | Why it matters | Ignore for now |
   |---|---|---|---|
   | `path/to/file` | Receives the user's action | It starts the flow | Framework setup |

6. `## 这段逻辑最重要的 3 件事`
   - Keep this to three short mental-model points.
7. `## 如果要改功能，先看哪里`
   - Change what the user sees: `[file/function]`
   - Change the rule/condition: `[file/function]`
   - Change where data comes from or goes: `[file/function]`
8. `## 常见误解`
   - Explain one likely wrong mental model and the corrected model.
9. `## 小检查`
   - Ask 1-3 short checks about tracing, locating, or ignoring details.

## Recent Diff / AI Change Explanation

Use this section order for vibe-coding or AI-generated changes:

1. `## 这次改动想解决什么`
   - Connect the diff back to the user's request or visible behavior.
2. `## 改动前`
   - Describe the previous behavior in plain language.
3. `## 改动后`
   - Describe the new behavior in plain language.
4. `## 改了哪些地方`
   - Use a table: `File | Human explanation | Relation to the request`.
5. `## 一条具体例子`
   - Walk one toy input/user action through the changed behavior.
6. `## 怎么确认它真的有效`
   - Automated check
   - Manual check
   - What failure would look like
7. `## 初学者先不用管`
   - List supporting or mechanical changes that are not part of the core logic.

## Repository Walkthrough

Use this when the target is a whole unfamiliar project. Prefer existing `./.zread/wiki/` pages if available.

Use this section order:

1. `## 这个项目帮谁做什么`
   - One-sentence product/job description.
2. `## 最先看哪 3-5 个地方`
   - Use a table: `File/page | Role in plain language | Why first`.
3. `## 一条典型用户路径`
   - User action -> system receives -> rule/processing -> result.
4. `## 暂时不用看的地方`
   - Generated files, framework boilerplate, build artifacts, low-level config.
5. `## 想改功能时怎么找入口`
   - UI/display
   - Business rule
   - Data
   - Integration/API

## Style Rules

- Write in the user's language.
- Prefer concrete nouns and verbs over abstract architecture terms.
- Use file links and line references when available.
- Do not dump long code blocks unless the user asks.
- Do not pretend uncertainty is certainty; say "the source suggests" when context is partial.
- Keep checks short. The goal is confidence, not an exam.
