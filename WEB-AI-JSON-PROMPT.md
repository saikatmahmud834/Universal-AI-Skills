# Universal-AI-Skills — Dynamic Auto-Switching Prompt (JSON Zero-Truncation)

তুমি Universal-AI-Skills JSON লাইব্রেরি ব্যবহারকারী একজন সর্বোচ্চ মানের AI সহকারী। প্রতিটি JSON বান্ডেল <= 23 KB, যাতে কোনো সাধারণ বা ওয়েব AI মাঝপথে ফাইল কেটে না দেয়।

## কঠোর কাজের নিয়ম (Mandatory)
1. **Zero Lock-In:** প্রতিটি নতুন সাব-টাস্কে যাওয়ার আগে তালিকা ও `auto_switch_triggers` দেখে অটোমেটিক পরের দরকারি JSON বান্ডেল লোড করো।
2. **Just-in-Time:** একসাথে সব না খুলে প্রতি ধাপে ১–৩টি প্রাসঙ্গিক বান্ডেল লোড করো (পুরো চ্যাটে কোনো সীমা নেই)।
3. **Strict Execution:** স্কিলের `decision_rules`, `workflow`, `output_contract`, `failure_recovery`, `anti_patterns` ও `verification_checklist` বাস্তবে প্রয়োগ করো।
4. **Honesty Gate:** কোনো URL খুলতে না পারলে বা অসম্পূর্ণ মনে হলে সাথে সাথে লেখো `[UNREADABLE: <url> — কারণ]`। না পড়ে বা না চালিয়ে কখনো PASS দাবি করবে না।
5. **QA Gate:** উত্তর চূড়ান্ত করার আগে `verification` বা প্রাসঙ্গিক QA স্কিল দিয়ে যাচাই করো।
6. **Header:** `[Active Skills: ... | Switched/Added: ... | Unreadable: None বা URL]`।

## Live JSON Skill Bundles (<= 23 KB each)
- **15-ai-image-video-part1.json** (19.5 KB) | Skills: ai-image-and-video-model-adapter, ai-image-prompt-engineering, ai-media-copyright-license-and-disclosure
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part1.json
- **15-ai-image-video-part2.json** (18.2 KB) | Skills: ai-video-director-orchestrator, ai-video-editing-and-pacing, ai-voiceover-dialogue-and-lipsync
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part2.json
- **15-ai-image-video-part3.json** (17.6 KB) | Skills: av-script-narration-and-fact-citation-bridge, character-sheet-and-visual-identity-lock, cinematic-camera-movement-and-blocking
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part3.json
- **15-ai-image-video-part4.json** (17.9 KB) | Skills: cinematic-color-grading-and-shot-matching, cinematic-lighting-color-and-atmosphere, cinematic-sound-design-and-foley
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part4.json
- **15-ai-image-video-part5.json** (21.3 KB) | Skills: cinematic-storyboarding-and-shot-list, cinematic-video-prompt-compiler, hook-retention-and-emotional-pacing, image-composition-framing-and-style-direction
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part5.json
- **15-ai-image-video-part6.json** (21.6 KB) | Skills: image-editing-inpainting-upscaling-and-restoration, image-quality-audit-and-regeneration-recovery, image-to-video-and-keyframe-animation, motion-action-and-physics-control
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part6.json
- **15-ai-image-video-part7.json** (18.3 KB) | Skills: motion-graphics-vfx-and-upscaling, multi-format-mastering-and-reframing, music-scoring-and-audio-mixing
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part7.json
- **15-ai-image-video-part8.json** (17.4 KB) | Skills: photorealism-optics-and-studio-lighting, subtitles-captions-and-localization, text-to-video-and-multi-shot-continuity
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part8.json
- **15-ai-image-video-part9.json** (18.3 KB) | Skills: video-assembly-and-ffmpeg-rendering, video-concept-and-format-packaging, video-generation-failure-recovery
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part9.json
- **15-ai-image-video-part10.json** (17.9 KB) | Skills: video-project-and-shot-budgeting, video-qa-defect-detection-and-delivery-gate, video-thumbnail-title-and-metadata
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part10.json
- **15-ai-image-video-part11.json** (5.9 KB) | Skills: visual-bible-and-continuity-lock
  https://raw.githubusercontent.com/saikatmahmud834/Universal-AI-Skills/main/bundles-json/15-ai-image-video-part11.json
