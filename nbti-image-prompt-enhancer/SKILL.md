---
name: nbti-image-prompt-enhancer
description: Enhance image prompts for NBti visual assets without directly generating images. Use when creating, rewriting, reviewing, or adapting prompts for NBti result share cards, symbolic thinker portraits, report scene cards, OG images, series entry visuals, growth campaign assets, or any NBti image brief that needs project-specific safety, traceability, typography, visual style, and GPT Image 2 prompt structure.
---

# NBti Image Prompt Enhancer

Use this skill to turn NBti asset ideas, report payloads, person-card drafts, or rough image prompts into review-ready image prompts. Do not call image generation tools from this skill unless the user separately and explicitly asks for image execution.

## Quick Workflow

1. Identify the target asset type and usage surface.
2. Build or normalize an `ImageAssetBrief`.
3. Select exactly one NBti asset pattern.
4. Borrow only useful visual structure from GPT Image 2 prompt libraries.
5. Render an enhanced prompt with NBti-specific style, text, safety, and negative constraints.
6. Return structured output with QA notes and traceability.

## Load References

Read only the reference needed for the task:

- `references/nbti-asset-contract.md`: required brief fields and output shape.
- `references/asset-type-playbook.md`: asset type selection and visual patterns.
- `references/prompt-patterns.md`: prompt skeletons and GPT Image 2 adaptation rules.
- `references/risk-rules.md`: hard bans, required rewrites, and text safety.
- `references/rubric.md`: self-review checklist before final output.

For most tasks, read `nbti-asset-contract.md`, `asset-type-playbook.md`, and `risk-rules.md`. Read `prompt-patterns.md` when writing or rewriting the prompt body. Read `rubric.md` before marking a prompt ready.

## Decision Rules

- Use NBti project rules as the source of truth.
- Use GPT Image 2 libraries as inspiration for structure, layout, and prompt discipline, not as a replacement for NBti safety and traceability.
- Prefer one clear asset pattern over mixed templates. If the user asks for a result card plus a scene plus an OG image, split them into separate outputs.
- Keep in-image text short. Put disclaimers and long explanations in page copy, not inside the image.
- Ask a question only when asset type, size, required visible text, or subject identity is missing and cannot be safely inferred.

## Output Format

Return this structure:

```ts
type NbtiImagePromptOutput = {
  brief: ImageAssetBrief;
  enhancedPrompt: string;
  negativePrompt: string[];
  qaNotes: string[];
  templateChoice: {
    assetPattern: string;
    borrowedVisualPattern?: string;
    reason: string;
  };
  traceability: {
    sourceClaimIds: string[];
    caseSeedIds: string[];
    riskNoteIds: string[];
  };
};
```

If the user asks for multiple candidate directions, return 2-3 compact variants using the same structure, but keep the brief fields consistent.

## Non-Goals

- Do not run image generation APIs.
- Do not install tools, configure keys, or create runtime scripts.
- Do not copy SBTI visual identity, logos, exact UI, result type system, or page copy.
- Do not imply psychological diagnosis, real inner life, endorsement, authorization, or exact portrait likeness.
