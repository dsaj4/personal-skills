# Prompt Patterns

Use structured natural language by default. Use JSON-like blocks when there are many layout elements.

## Base Skeleton

```text
Create a {assetType} for NBti, an internet-native thinking-style matching experience.
Usage: {usageSurface}. Size: {size}.

Subject:
- Display name: {displayName}
- Result name: {resultName}
- Tagline: {tagline}
- Thinking move: {thinkingMove}
- Tags: {thinkingTags}

Composition:
{layout rules, safe margins, hierarchy, mobile readability}

Visual style:
Internet-native result-card energy: bold but thoughtful, clean digital surface,
strong title hierarchy, vivid accent used sparingly, symbolic thinking objects,
subtle grain, polished screenshot-friendly layout.
Adapt it for NBti: more thoughtful, less pure parody, centered on thinking moves.

Typography:
Required visible text: {requiredText}
Keep text short, readable, and limited to 2-3 text layers.

Safety:
Do not imply psychological diagnosis, real inner life, endorsement, authorization,
exact portrait likeness, or copied SBTI identity.

Negative:
{negativePrompt}
```

## GPT Image 2 Adaptation Rules

- Write concrete layout instructions before style adjectives.
- Lock aspect ratio and usage surface early.
- Use exact visible text when text must appear.
- Describe safe margins and mobile readability.
- Use positive constraints and negative constraints.
- Avoid asking the image model to render long paragraphs.
- For historical thinkers, use symbolic or illustrated representation, not photorealistic likeness.
- For technical or report visuals, say whether the output is a bitmap illustration, not an editable diagram.

## Common Borrowed Visual Patterns

- UI mockup: for share cards, result cards, app screenshots, report modules.
- Poster layout: for OG images, campaigns, result-card variants.
- Scene storytelling: for report scenes and thinking-move metaphors.
- Infographic engine: for structured report summaries, comparison cards, or thinking maps.
- Editorial portrait: for thinker identity visuals.
- Abstract terrain or symbol field: for homepage and series entry backgrounds.

## Prompt Enhancement Checklist

Before finalizing, ensure the prompt states:

- image task and NBti context
- asset type and usage surface
- size or aspect ratio
- subject and thinking move
- layout composition
- style profile
- required and forbidden text
- safety constraints
- negative prompt
- QA notes outside the image
