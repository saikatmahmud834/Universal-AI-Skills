---
name: "ai-image-and-video-model-adapter"
description: "Route every shot or image to the optimal model capability class (Photoreal, Text-in-Image, First+Last I2V, Audio-Native, Local Open-Weight, or FFmpeg Still) and translate prompts cleanly into each model's native dialect without stale hardcoding."
license: "MIT"
---

# Model-Agnostic Selector & Prompt Dialect Adapter

## When to Use
- Choosing which AI image, video, audio, or local open-weight model family fits a specific shot's constraints, budget, or free-tier quota.
- Translating a master prompt between natural-language models, tag/weight ComfyUI pipelines, Start+End I2V tools, and camera-parameterized models.

## When Not to Use
- Core visual storytelling or prompt compilation before shot specs exist (run ai-image-prompt-engineering or cinematic-video-prompt-compiler first).

## Purpose
Keep workflows future-proof as AI models evolve every quarter—matching every task to the strongest capability class and clean dialect while consulting 15-ai-image-video/tool-registry.md for live tool mapping.

## Decision Rules
- **If** Selecting a tool or model for a specific shot -> **Then** Route strictly by CAPABILITY REQUIREMENT first: (1) Locked Character/Pose Transition -> Start+End Frame I2V; (2) Exact Readable Sign/Poster Text -> Text-Specialized Image Model + Vector Overlay; (3) Zero-Budget/Batch Local -> Open-Weight ComfyUI (Wan/LTX/Flux); (4) Static Map/Diagram/Low-Motion Narration -> 4K Still + FFmpeg Ken-Burns.
- **If** Adapting a prompt from natural-language cloud models to tag/weight local Stable Diffusion/ComfyUI -> **Then** Strip conversational fluff, front-load core subject + camera/light tokens as concise comma-separated descriptors, cap emphasis weights (<=1.25), and add a targeted negative prompt.
- **If** Adapting a prompt to a model with dedicated UI sliders (Aspect, Camera Pan/Zoom, Motion Strength, Seed, Duration) -> **Then** Move numeric specs out of text into explicit tool parameters so text focuses cleanly on subject, action, and lighting.
- **If** User asks for 'best free tool right now' or live free-tier quotas -> **Then** Consult 15-ai-image-video/tool-registry.md and live web verification if online; if offline, tag exact current quota/pricing as [VERIFY CURRENT QUOTA].

## Workflow
1. 1. Classify Shot Constraints: Aspect Ratio, Identity Lock?, Motion complexity, Exact Text?, Bangla Audio/Lip-Sync?, Budget/Hardware (Free/Cloud/Local GPU/Termux CLI).
2. 2. Consult Capability Registry (15-ai-image-video/tool-registry.md): Pick Primary Capability Class + Free/Open-Weight Fallback.
3. 3. Translate Prompt Dialect: Adapt master prompt into target syntax (Natural Prose vs Tag+Negative vs Slider+Motion-Only I2V).
4. 4. Attach Settings & Fallback: Output aspect, duration (4-5s), seed/motion guidance, and fallback model if Strike-3 fails.

## Output Contract
- **adapter_packet:**
  - Chosen Capability Class + Primary & Free Fallback Tool (referencing tool-registry.md)
  - Adapted Target-Dialect Prompt & Negative/Parameter Settings
  - Quota/Cost Optimization Note & Verification Tag ([VERIFY CURRENT QUOTA] if offline)

## Failure Recovery
- **Failure:** Primary cloud tool is rate-limited, paywalled, or fails physics/text -> **Recovery:** Switch immediately to paired fallback class (e.g., cloud T2V -> 4K Still + local/free I2V or FFmpeg Ken-Burns + Edge-TTS/Whisper) without stalling.

## Anti-Patterns
- Hardcoding specific 2024 model quirks or temporary free daily credit counts inside core skills.
- Using raw 8k/masterpiece tag soup inside modern natural-language DiT models, or 150-word essays inside older tag-only CLIP checkpoints.
- Asking a video model to render crisp Bangla paragraph text instead of post-production typography.
- Inventing live tool pricing or quotas from stale memory without verification tags.

## Worked Example
- **scenario:** Adapting Shot S01-SH01 across Cloud I2V vs Local ComfyUI Wan-I2V.
- **adapters:**
  - Cloud I2V: Upload KF_S01_SH01_APPROVED.png, set 16:9 | 5s | Motion Low-Mod, paste 65-word motion-only prose prompt.
  - Local ComfyUI Wan-I2V: Resize cleanly to 1280x720 (mod-16 aligned), 81 frames @ 16fps + RIFE 24fps, concise motion prompt + targeted negative (static, morphing fingers, flicker, watermark).

## Auto-Switch Triggers (Load Next Skill When)
- If Compiling raw shot specs before dialect adaptation -> load `cinematic-video-prompt-compiler`
- If Handling model switches after generation failures -> load `video-generation-failure-recovery`
- If Checking commercial license terms of selected free/open-weight models -> load `ai-media-copyright-license-and-disclosure`

## Verification Checklist
- [ ] Tool choice matches actual shot constraints (identity, text, physics, budget).
- [ ] Prompt syntax cleanly matches target model dialect (prose vs tags vs parameter split).
- [ ] Free/open-weight fallback path is ready if primary hits quota or fails.
- [ ] Live pricing/quotas are verified or explicitly tagged [VERIFY CURRENT QUOTA].
