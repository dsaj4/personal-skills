# Code Logic Skill 调研摘要

## 调研目标

调研一组与“帮助初学者理解代码本质逻辑”相关的 skill 和工具思路，判断哪些模式适合吸收进 `beginner-code-logic-reader`。

## 主要观察

| 来源类型 | 可吸收内容 | 不直接照搬原因 |
|---|---|---|
| 代码解释类 skill | 类比、图示、步骤化解释、gotcha | 常从代码结构出发，缺少“人和事情”的第一层 |
| 教学类 skill | 受众校准、渐进披露、理解检查 | 容易变成课堂，不一定回答“要改哪里” |
| diff 解释类 skill | 需求、前后行为、验证、风险 | 对普通 repo walkthrough 太重 |
| 仓库 wiki 类工具 | 目录材料、模块说明、页面索引 | 更像输入材料，不是最终解释体验 |

## 结论

`beginner-code-logic-reader` 应该是一个组合型 skill：吸收解释类 skill 的表达能力、教学类 skill 的受众意识、diff 类 skill 的验证意识，并把它们统一到“初学者能控制代码产物”的目标上。

## 建议

- 继续保持 `SKILL.md` 精简，把长模式拆到 `references/`。
- 为三个模式分别建立 eval prompts。
- 在 workspace 中记录每次盲测、验证和结论。
- 把“哪里可以改”作为稳定输出，而不是可选附加项。
