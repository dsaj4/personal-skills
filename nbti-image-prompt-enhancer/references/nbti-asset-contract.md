# NBti Asset Contract

Use this contract to normalize every image prompt task before writing the final prompt.

## Asset Types

```ts
type ImageAssetType =
  | "result-share-card"
  | "person-card-portrait"
  | "report-scene-card"
  | "og-image"
  | "series-entry-visual"
  | "growth-campaign";

type UsageSurface =
  | "report-page"
  | "share-card"
  | "open-graph"
  | "homepage-series-entry"
  | "growth-campaign";
```

## Brief Shape

```ts
type ImageAssetBrief = {
  id: string;
  seriesId: string;
  seriesVersion: string;
  assetType: ImageAssetType;
  usageSurface: UsageSurface;
  status: "DRAFT" | "REVIEW" | "READY";
  subject: {
    personId?: string;
    displayName?: string;
    resultName?: string;
    tagline?: string;
    thinkingTags: string[];
    thinkingMove: string;
    isHiddenResult?: boolean;
  };
  layout: {
    size: "1:1" | "4:5" | "9:16" | "16:9" | "1200x630";
    composition: "hero-card" | "portrait-card" | "scene-card" | "og-banner" | "series-grid";
    textDensity: "none" | "low" | "medium";
    requiredText: string[];
    forbiddenText: string[];
  };
  styleProfile: {
    visualFamily: "sbti-inspired-internet-card";
    colorMode: "light" | "dark" | "gradient";
    accentPalette: string[];
    texture: "clean-digital" | "soft-grain" | "paper-card" | "glossy-ui";
    illustrationMode: "symbolic-portrait" | "abstract-scene" | "card-ui" | "mixed";
    humorLevel: 1 | 2 | 3 | 4 | 5;
  };
  prompt: {
    positive: string;
    negative: string[];
    modelNotes: string[];
  };
  safety: {
    publicDomainMode: boolean;
    noModernPortrait: boolean;
    noAuthorizationImplication: boolean;
    noPsychDiagnosis: boolean;
    riskLevel: "low" | "medium" | "high";
    qaNotes: string[];
  };
  traceability: {
    sourceDossierId?: string;
    sourceClaimIds: string[];
    caseSeedIds: string[];
    riskNoteIds: string[];
  };
};
```

## Defaults

- `seriesId`: infer from context, otherwise `"nbti"`.
- `seriesVersion`: infer from context, otherwise `"draft"`.
- `status`: default `"DRAFT"` unless review notes are complete and no risk remains.
- `textDensity`: default `"low"` for share cards and OG images, `"none"` or `"low"` for scenes.
- `forbiddenText`: include diagnosis, authorization, endorsement, real inner life, and superiority claims.
- `riskLevel`: default `"medium"` when public figures, historical thinkers, political themes, or SBTI references are involved.

## Required Visible Text

Keep visible text short. Usually include at most:

- result name or asset title
- display name or thinker name
- one short tagline
- 2-4 thinking tags
- optional tiny note: "趣味测试 / 非心理诊断" when Chinese text is acceptable

Do not put long explanations, disclaimers, source notes, or report paragraphs inside the image.
