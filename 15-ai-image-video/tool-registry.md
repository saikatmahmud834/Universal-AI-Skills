# Live AI Image, Video & Audio Tool Capability Registry (Model-Agnostic Reference)

> **Policy:** Keep all skills model-agnostic. Update ONLY this single reference file when free quotas, model versions, or capabilities change. Always verify live pricing/quotas against official provider docs (`[VERIFY LIVE QUOTA]` if offline).

## 1. Image Generation Capabilities (Choose by Task)
- **Photorealism & Natural-Language Prompt Fidelity:** Modern DiT natural-language models (Flux-class, Imagen-class, GPT-Image-class, Seedream-class, Midjourney v6+). *Prompt style:* 60-140 word descriptive sentences; zero `8k/masterpiece` spam.
- **Exact In-Image Typography / Posters / Signs:** Text-specialized models (Ideogram-class, GPT-Image-class, Flux-Text). *Tip:* Always use clean vector overlay for small Bangla/UI text.
- **Consistent Character Turnarounds & Context Edits:** Reference/Kontext/Omni-Ref image-editing models or local ComfyUI (IP-Adapter / FaceID / LoRA).
- **Surgical Inpainting & Local Upscaling (Free/Local):** ComfyUI / Automatic1111 / Krita AI / Fooocus (local open weights) or built-in web canvas inpaint editors.

## 2. Video Generation Capabilities (Choose by Shot Need)
- **Character-Consistent First-Frame / Start+End Keyframe I2V:** Models with First-Frame + Last-Frame locks and motion sliders (Kling-class, Runway-class, Veo-class, Seedance-class, Hailuo-class, local Wan2.x I2V in ComfyUI).
- **Native Synchronized Dialogue / Audio-First Video:** Audio-native video models (Veo-class audio, Sora-class, Seedance/Kling audio tiers) — verify Bangla accent accuracy before relying on native TTS vs dedicated voiceover + lip-sync.
- **Atmospheric / Nature B-Roll T2V (Zero Recurring Characters):** Fast T2V models (Wan, Luma, Hailuo, Pika, Runway, Sora, Veo).
- **Free / Open-Weight Local Stack (0 API Cost, Needs GPU/Colab):** ComfyUI + Wan2.1/2.2 I2V/T2V, HunyuanVideo, CogVideoX, LTX-Video (fastest draft previews).

## 3. Audio, Voice, Lip-Sync & Post-Production (Free & Local-First)
- **Lip-Sync & Talking-Head Refinement:** LatentSync / MuseTalk / Wav2Lip (local open-weight) or Hedra/Sync/Runway Act-One-class tools.
- **Bangla & Multilingual Voiceover:** ElevenLabs (high natural prosody), Edge-TTS (`edge-tts` free CLI for drafts/Bangla), XTTS-v2 / Fish-Speech (local open-weight), or human mic + Audacity/FFmpeg cleanup.
- **Subtitles & ASR Timing:** `faster-whisper` / `openai-whisper` (free local high-accuracy SRT/VTT generation).
- **Editing, Color, Audio Mixing & Delivery (Free / CLI):** `ffmpeg` + `ffprobe` (CLI/Termux/CI) and DaVinci Resolve / CapCut / Kdenlive (GUI timeline).
