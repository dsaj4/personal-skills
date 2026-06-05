---
name: pptx-generator
current_status: unreviewed
original_locations:
  - C:\Users\Administrator\.codex\skills\pptx-generator
current_location: E:\Project\personal-skills\workspace\skill-evaluation\candidates\unreviewed\pptx-generator
trigger_surface:
  - PPT
  - PPTX
  - PowerPoint
  - presentation
  - slide/deck generation or editing
overlap_with:
  - slides
depends_on:
  - PptxGenJS
  - markitdown for extraction workflows
affected_by_removal:
  - PPT tasks should route to slides as the primary active skill.
  - Some design-system and slide-type references are no longer active unless merged into slides.
risk_if_global:
  - Strong overlap with slides can cause inconsistent PPT workflows.
  - Lacks the render/validation helper stack bundled in slides.
  - Encourages one-JS-file-per-slide workflow that may conflict with slides helper conventions.
recommended_action: merge useful references into slides, then retire or keep as backup-only
last_reviewed_at: 2026-06-05
---

# Evaluation Card

## Summary

`pptx-generator` provides useful reference material for slide types, design systems, editing, and PptxGenJS pitfalls. Its active role overlaps heavily with `slides`, which has stronger validation and helper scripts.

## Notes

Recommended next step is to extract/merge `references/design-system.md`, `references/slide-types.md`, and `references/editing.md` into `slides/references/`, then retire this skill or keep it as `backup-only`.
