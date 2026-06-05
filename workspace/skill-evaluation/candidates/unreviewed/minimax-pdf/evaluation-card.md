---
name: minimax-pdf
current_status: unreviewed
original_locations:
  - C:\Users\Administrator\.codex\skills\minimax-pdf
current_location: E:\Project\personal-skills\workspace\skill-evaluation\candidates\unreviewed\minimax-pdf
trigger_surface:
  - beautiful PDF
  - polished report
  - proposal/resume/portfolio PDF
  - PDF form filling
  - reformat document to PDF
overlap_with:
  - pdf
  - minimax-docx
depends_on:
  - bundled PDF generation scripts
  - document design pipeline
affected_by_removal:
  - General PDF work still routes to pdf.
  - High-design PDF generation needs explicit alternative or restore.
risk_if_global:
  - Trigger overlaps with generic PDF tasks and can overfire.
  - FILL route overlaps with pdf form workflows.
recommended_action: revise trigger boundary around designed/print-ready PDF generation; keep generic extraction/forms under pdf
last_reviewed_at: 2026-06-05
---

# Evaluation Card

## Summary

The skill is valuable, but the active trigger should be narrower. It should handle designed, print-ready PDF creation and reformatting, while generic PDF operations stay with `pdf`.

## Notes

Potential restore condition: rewrite description to avoid "anything PDF" triggers and make `pdf` the default for extraction, merging, splitting, OCR, encryption, and routine form work.
