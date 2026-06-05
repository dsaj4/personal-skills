# vision-test skill 对比摘要

日期：2026-05-20

## 案例项目

`E:\Project\vision-test` 是一个 NBti / VisionTree POC 工作区。核心链路可以概括为：

```text
人物研究 / 题库 / 报告素材
-> series-pack.json
-> 用户答案
-> scoreAnswers(...)
-> ScoreResult
-> generateReportPayload(...)
-> ReportPayload
-> 报告页展示和分享入口
```

## 对比目标

让不同解释类 skill 面对同一个真实项目，观察它们是否能帮助初学者理解：

- 项目在替用户完成什么事。
- 关键流程如何流动。
- 当前实现、草稿和计划之间的边界。
- 如果要改功能，应该先看哪里。

## 总体结论

`beginner-code-logic-reader` 最贴合“让初学者理解代码本质逻辑并能调控 vibe-coding 产物”的目标。它的优势是从用户任务和事件流出发，并自然给出“改功能先看哪里”。

需要继续吸收的能力：

- 从 `explain-code` 吸收更稳定的类比、ASCII 图和 walkthrough 表达。
- 从 `code-explanation` 吸收验证意识，避免只讲故事不查证。
- 从教学类 skill 吸收 1-3 个轻量理解检查，但不要一开始就变成问答课堂。

## 建议进入下一版

```text
事件流解释
+ 状态边界
+ 轻量验证
+ 改哪里地图
+ 1-3 个理解检查
```

## 后续用途

这份对比作为 eval 设计依据。后续应补充三个测试场景：

- 完整仓库 walkthrough。
- 单文件或函数解释。
- AI diff / PR 改动解释。
