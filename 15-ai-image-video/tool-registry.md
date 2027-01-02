# AI Image & Video Model Capability Registry (Reference)

> **Policy:** Keep all 33 skills in `15-ai-image-video/` 100% model-agnostic. Update ONLY this single file when model tiers, free quotas, or capabilities change. Always verify live pricing/terms on official vendor pages before committing budget.

## Image Generation Capability Profiles
| Profile | Best Use Case | Prompt Dialect | Key Strengths / Watchouts |
| :--- | :--- | :--- | :--- |
| Photoreal Editorial / Flux-class | Realistic portraits, cinema keyframes, optics | Natural descriptive prose (optics + lighting) | Avoid tag soup; specify skin texture & camera lens |
| Stylised / Art-Directed | Concept art, painterly/anime, poster style | Aesthetic/medium lock + crisp composition | Lock color palette & era explicitly |
| Text-in-Image / Typography | Thumbnails, posters, UI callouts, signs | Short quoted exact words (`"EXACT TEXT"`) | Keep <=4 bold words; verify spelling on QA pass |
| Identity-Lock / Reference Editing | Character turnaround sheets, inpainting, outpainting | Anchor plate + exact preservation constraints | Lock face/outfit IDs; edit one region at a time |
| Local Open-Weight (ComfyUI / SDXL / Flux) | Zero-per-render cost, privacy, LoRA/ControlNet | Node workflow + CFG/steps/ControlNet weights | Verify VRAM budget & model commercial license |

## Video Generation Capability Profiles
| Profile | Best Use Case | Recommended Workflow | Key Strengths / Watchouts |
| :--- | :--- | :--- | :--- |
| Keyframe-Locked I2V | Primary cinema shots from Pillar 01 stills | Start-frame or Start+End frame I2V | Best identity lock; keep 1 clear motion per 4-6s clip |
| Camera-Controlled Video | Orbit, dolly, push-in, crane establishing shots | Explicit single camera vector + calm subject | Avoid stacking 3 simultaneous camera moves |
| Audio-Native / Dialogue Video | Lip-sync, talking-head, ambient-synced scenes | Short breathable lines + close/medium framing | Audit lip drift & voice artifacts in QA Gate |
| Stylised / Animation Video | 2D/3D/anime shorts, motion graphics | Strong silhouette keyframe + controlled motion | Watch flickering linework & background melt |
| Local Open-Weight (Wan / Hunyuan / ComfyUI) | Offline/zero-API-cost iteration | I2V + frame-chaining + FFmpeg upscale/assembly | Check exact model license & GPU time budget |

## Post-Production & Audio Toolchain (Deterministic / Executable)
- **Assembly / Trim / Reframe / Loudness:** `ffmpeg` + `ffprobe` (`-ar 48000`, `loudnorm=I=-14:TP=-1.0:LRA=11`)
- **Subtitles / Timing:** `whisper` / `faster-whisper` -> SRT / ASS (safe-zone verified)
- **NLE Handoff:** DaVinci Resolve / CapCut / Kdenlive / Premiere via clean Shot-ID timeline + EDL
