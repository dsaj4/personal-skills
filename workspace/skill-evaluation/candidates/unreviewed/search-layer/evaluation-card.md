---
name: search-layer
current_status: unreviewed
original_locations:
  - C:\Users\Administrator\.codex\skills\search-layer
current_location: E:\Project\personal-skills\workspace\skill-evaluation\candidates\unreviewed\search-layer
trigger_surface:
  - web search
  - lookup
  - latest/status/news/research queries
overlap_with:
  - agent-reach
  - Codex built-in web search
depends_on:
  - Exa API credentials
  - Tavily API credentials
  - Grok API credentials
  - local Python requests package
affected_by_removal:
  - Agents will fall back to built-in web search or other installed search/read skills.
  - Its broad DEFAULT search instruction will no longer override normal search routing.
risk_if_global:
  - Over-broad trigger description can route all searches through a partially configured layer.
  - Current machine has no EXA_API_KEY, TAVILY_API_KEY, GROK_API_KEY, or search.json credentials.
  - Skill references non-Codex web_search naming and may not align with the current Codex web tool.
recommended_action: revise before restoring; narrow trigger and add environment readiness checks
last_reviewed_at: 2026-06-05
---

# Evaluation Card

## Summary

`search-layer` has useful intent classification, query expansion, source ranking, and thread-pulling scripts, but its global trigger is too broad for the current environment. It should stay out of global active scope until credentials/tool routing are verified.

## Notes

If restored, consider renaming to `search-planner` or making it a non-default strategy skill unless Exa/Tavily/Grok credentials are configured and tested.
