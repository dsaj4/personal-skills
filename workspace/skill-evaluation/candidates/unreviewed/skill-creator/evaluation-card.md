---
name: skill-creator
current_status: unreviewed
original_locations:
  - C:\Users\Administrator\.codex\skills\skill-creator
current_location: E:\Project\personal-skills\workspace\skill-evaluation\candidates\unreviewed\skill-creator
trigger_surface:
  - create skill
  - edit skill
  - optimize skill description
  - run skill evals
overlap_with:
  - C:\Users\Administrator\.codex\skills\.system\skill-creator
depends_on:
  - eval workspace conventions
  - scripts for benchmark aggregation and review viewer
affected_by_removal:
  - Basic skill creation still routes to Codex native .system/skill-creator.
  - Advanced eval workflows are unavailable until restored or renamed.
risk_if_global:
  - Name conflicts with Codex native skill-creator.
  - Broad trigger can override the simpler native creation workflow.
recommended_action: rename and revise as skill-evaluator focused on benchmarking, evals, and description optimization
last_reviewed_at: 2026-06-05
---

# Evaluation Card

## Summary

This skill has real value as an advanced skill evaluation and optimization workflow, but it should not share the same active name as the Codex native `skill-creator`.

## Notes

Target transformation: rename to `skill-evaluator`, narrow description to "evaluate, benchmark, iterate, and optimize existing or draft skills", and delegate basic new-skill creation to the native `skill-creator`.
