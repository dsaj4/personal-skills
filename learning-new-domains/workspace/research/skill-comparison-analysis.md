# 帮助学习陌生领域的 Skill 对比调研

调研日期：2026-05-29  
目标：为 `learning-new-domains` 设计一个可参考的能力边界，兼顾“从零进入陌生领域”“调研信息地图”“陪练与检查理解”。

## 结论

最适合作为核心参照的是 `learning-path-builder`：它以评估、目标、路径排序、资源策展、检查点和进度追踪为主轴，和“陌生领域快速入门”高度贴合。

`learning-coach`、`education-tutor`、`socratic` 更适合作为学习过程中的模式，而不是单独承担完整路径设计。`bmad-domain-research` 适合补足前期信息地图，尤其是行业、业务、专业主题，但它不是完整学习教练。

因此，本项目的 `learning-new-domains` 应采用组合式设计：

1. 先用 domain research 建立领域地图。
2. 再用 learning path builder 形成分阶段路线。
3. 学习过程中使用 tutor/coach/socratic 三种教学姿态。
4. 每个阶段必须带主动回忆、实践任务和检查点。

## 候选 Skill 对比

| Skill | 适用场景 | 可借鉴点 | 局限 | 对本项目的影响 |
|---|---|---|---|---|
| `learning-path-builder` | 想从零学习一个领域，按基础、核心、实践、检查点推进 | 评估起点、定义目标、概念排序、资源策展、里程碑和进度追踪 | 更偏“路径生成”，对领域事实核验和陪练不一定充分 | 作为主骨架 |
| `learning-coach` | 需要陪学、检查理解、调整节奏 | 动态反馈、鼓励、学习节奏调整、下一步行动 | 单独使用时可能缺少系统领域地图 | 作为学习会话模式 |
| `education-tutor` | 通用教学、概念讲解与问答 | 分层解释、适配学习风格、练习题、知识缺口诊断 | 面向教育辅导较宽泛，专业领域深度依赖资料质量 | 作为讲解和练习生成模式 |
| `socratic` | 已有一点基础，希望通过追问建立理解 | 通过问题暴露假设、促成自我解释和迁移 | 不适合完全零基础开局；过早追问会制造挫败 | 作为第二阶段或复习模式 |
| `bmad-domain-research` | 快速建立行业、业务或专业主题的信息地图 | 强调当前 web 数据、验证来源、完整研究文档和引用 | 偏调研报告，不负责把知识变成学习路径和练习 | 作为前置信息地图模式 |

## 互联网调研记录

### learning-path-builder

来源：`rysweet/amplihack@learning-path-builder`，skills.sh/Skills Leaderboard 页面显示安装命令为：

```bash
npx skills add https://github.com/rysweet/amplihack --skill learning-path-builder
```

公开描述强调它会创建个性化、结构化的学习路径，流程是 Assessment -> Goal Setting -> Path Sequencing -> Resource Curation -> Progress Tracking -> Adaptation。它还要求路径匹配当前水平、学习目标、时间线、学习风格，并包含 checkpoints 和 milestones。

判断：这是本项目最关键的参照。`learning-new-domains` 的默认四阶段路径“Foundation / Core / Practice / Checkpoint”直接吸收其主干，但增加了“先建领域地图”和“研究可信度标注”。

### learning-coach

`npx skills find "learning coach"` 找到：

```bash
npx skills add sunnypatneedi/claude-starter-kit@learning-coach
npx skills add skills.volces.com@openclaw-learning-coach
```

判断：学习教练类 skill 的价值不是一次性输出路线，而是在学习过程中做检查、调速、复盘和下一步压缩。本项目把它吸收到 `Coaching Modes`，用于跟进学习路径后的每次学习会话。

### education-tutor

`npx skills find "education-tutor"` 找到：

```bash
npx skills add jmsktm/claude-settings@education-tutor
```

SkillsMP 页面描述其触发包括 “help me understand”“explain this concept”“study plan”“lesson plan”“learning difficulty”，能力覆盖概念讲解、学习风格适配、练习题、知识缺口识别和学习策略。

判断：适合作为通用导师参考，但本项目要避免变成泛泛讲解器。它的价值应落到“解释 -> 练习 -> 诊断”闭环里。

### socratic

`npx skills find "socratic"` 找到：

```bash
npx skills add rysweet/amplihack@socratic-review
npx skills add nickcrew/claude-ctx-plugin@socratic-questioning
npx skills add pchalasani/claude-code-tools@socratic-quiz
```

判断：Socratic 模式适合已经具备一些词汇和基本概念的学习者，用来检查假设、辨析边界、促成自我解释。对零基础学习者，应该先给地图、术语和例子，再追问。

### bmad-domain-research

skills.sh 没有直接返回 `bmad-domain-research`，但公开目录 ClaudSkills 显示该 skill 的目标是使用当前 web 数据和验证来源进行综合领域/行业研究，产出带叙事和引用的研究文档。BMad 官方文档也把 `bmad-domain-research` 放在 Analyst/Mary 的 Domain Research 触发器里，用于验证市场、技术或领域假设。

判断：适合作为陌生领域学习的第一步信息地图，尤其在行业、业务、市场和专业主题上；但它不应该独立承担教学路径、练习和复习。

## 学习科学依据

这轮调研中，最应该纳入 skill 的学习原则是：

- 先连接先验知识。CMU Eberly Center 的学习原则强调，学生已有知识会帮助或阻碍学习，知识组织方式会影响学习和应用。
- 用目标、评估和活动对齐。CMU 的教学原则强调学习目标、评估和教学活动要对齐。
- 主动回忆优先。CMU 把 retrieval practice 描述为通过回忆增强记忆、理解和应用能力的主动学习方式。
- 分散练习和练习测试。Dunlosky 等人在 2013 年综述中把 practice testing 和 distributed practice 评为高效学习技术。
- 交错练习和迁移。对陌生领域，不能只顺序阅读，应通过分类、对比和迁移任务检查是否真的能应用。

这些原则对应到 skill 设计上：

| 原则 | Skill 设计落点 |
|---|---|
| 先验知识影响学习 | Intake 中询问相邻经验和误区 |
| 知识组织影响迁移 | 先产出 Domain Map |
| 目标、评估、活动对齐 | 每个阶段都有 `You can...`、练习和 checkpoint |
| 主动回忆 | 每个阶段加入 recall prompt |
| 分散练习 | 学习会话后安排 review/checkpoint |
| 交错和迁移 | 用对比、分类、应用新案例作为检查点 |

## 对 `learning-new-domains` 的设计建议

### 应该做

- 触发时先判断用户是零基础、部分了解、还是正在实践。
- 零基础时先解释和建图，不要一上来苏格拉底式追问。
- 每条学习路径必须包含基础、核心、实践、检查点。
- 每个资源都要绑定一个练习或检查点，避免“阅读清单幻觉”。
- 对新兴或变化快的领域，必须联网查证并标注来源日期。
- 对行业/业务主题，先产出参与者、价值链、术语、关键争议和来源地图。

### 不应该做

- 不要只给课程链接。
- 不要把学习风格当作唯一排序依据。
- 不要过早进入专家论文或源码。
- 不要把 Socratic 模式用于完全零基础用户的第一轮。
- 不要把调研报告当作学习完成。

## 可安装参考

```bash
npx skills add https://github.com/rysweet/amplihack --skill learning-path-builder
npx skills add sunnypatneedi/claude-starter-kit@learning-coach
npx skills add jmsktm/claude-settings@education-tutor
npx skills add rysweet/amplihack@socratic-review
```

`bmad-domain-research` 可参考 ClaudSkills 或 BMad 生态安装说明；它不在本次 `npx skills find` 的 skills.sh 结果中直接出现。

## Sources

- https://skills-rank.com/skill/rysweet/amplihack/learning-path-builder
- https://skillsmp.com/zh/skills/sunnypatneedi-claude-starter-kit-skills-personal-learning-coach-skill-md
- https://skillsmp.com/skills/jmsktm-claude-settings-skills-education-tutor-skill-md
- https://claudskills.com/skills/bmad-domain-research/
- https://docs.bmad-method.org/reference/commands/
- https://docs.bmad-method.org/reference/workflow-map/
- https://www.cmu.edu/teaching/principles/index.html
- https://www.cmu.edu/teaching/resources/instructionalstrategies/activelearningstrategies/retrievalpractice/index.html
- https://pubmed.ncbi.nlm.nih.gov/26173288/
