# Cinematic Shot Direction — Claude, Muse AI, ChatGPT, Gemini & Antigravity

Direct a shot before you shoot it. Write one dramatic working sentence per beat ("in this beat the audience must see [subject/change], understand [relationship/geography], feel [quality], while [information] stays hidden"), use a locked camera unless the move has a job, separate distance, lens height, and angle, keep the 180-degree axis with eyeline match and match on action, and give every shot one controlled camera idea with start frame, path, trigger, speed, and end frame. Proven on the "Pohon Pisang" horror series (portrait 9:16 and landscape 16:9, each with its own camera), the lidi series, and the dialog series.

- **Rule zero:** no camera move without a job. If it has no job, lock the camera. A move needs a trigger (the exact moment it starts) and an end frame (what the audience is looking at when it stops).
- **Three separate decisions:** distance (how much the audience sees), lens height (whose eye level the audience shares), angle (the direction the lens points). Never write "low angle" alone — always write the height and the axis direction separately.
- **One shot = one camera idea.** A shot with two moves is three shots written as one. A move must change the frame, and a move without a trigger is not a shot, it is a wish. Zoom-out is a cut, never a slow move.
- **The most extreme frame is reserved for the scariest moment.** In "Pohon Pisang", the closest frame in the whole series is ~85% of the frame on the creature's face in Part 3 — everything else stays wider, so the extreme frame still means something.
- **Two formats, two designs.** Never centre-crop one format to make the other: portrait keeps action and faces in the middle 70% (bottom 20% is captions/CTA), landscape composes in left–middle–right layers and never leaves the middle empty.

## Free edition (this repo)

This is the free edition (v1). It contains the complete system: `SKILL.md` (the 10-section workflow), the full intent table with 9 worked cases (`references/INTENT_TABLE.md`: dread, fear, curiosity, calm, tension, sadness, shock, reverence, explanation — each mapped to framing / movement / light), all 5 templates (`SHOT_SPEC.md`, `WORKING_SENTENCE.md` with filled examples, `INTENT_TABLE_TEMPLATE.md`, `SHOT_LIST_TEMPLATE.csv`, `AXIS_CHECK.md`), and the shot-list validator `scripts/shot_check.py` (Python stdlib only, 13 checks) with its 15 tests. The portrait/landscape rules and the 5-question per-beat redesign checklist are in `SKILL.md` §6.

The worked shot lists (`references/SHOT_LIST_POHON_PISANG.md` — "Pohon Pisang" Part 1–3, 21 shots, portrait + landscape redesign notes; `references/SHOT_LIST_LIDI_DIALOG.md` — one lidi video, one dialog video) and the full 9:16 vs 16:9 redesign guide with a worked redesign of one beat (`references/ASPECT_REDESIGN.md`) are **not** in this repo — they are in the complete edition.

## Complete edition ($2 on Agensi.io)

The complete edition adds the worked shot lists and the full redesign guide: https://www.agensi.io/skills/cinematic-shot-direction

## Structure

```
├── SKILL.md                 # Workflow + operating rules (read this first)
├── README.md                # This file
├── LICENSE.md               # MIT License
├── ATTRIBUTION.md           # Credit to the adapted source (calesthio, MIT)
├── .gitignore               # Ignores Python bytecode caches
├── references/
│   └── INTENT_TABLE.md      # Full emotion → framing / movement / light table, 9 worked cases
├── templates/
│   ├── SHOT_SPEC.md         # One-shot specification template (start frame / path / trigger / speed / end frame)
│   ├── WORKING_SENTENCE.md  # Dramatic working sentence template + filled examples
│   ├── INTENT_TABLE_TEMPLATE.md  # Blank intent table
│   ├── SHOT_LIST_TEMPLATE.csv    # Shot-list CSV template (columns the validator checks)
│   └── AXIS_CHECK.md        # 180° axis / eyeline / match-on-action checklist
└── scripts/
    ├── shot_check.py        # Shot-list validator (Python stdlib only, 13 checks)
    └── tests/
        └── test_shot_check.py  # 15 tests for the validator
```

## How to use

1. Install this folder as a skill in Claude, Muse AI, ChatGPT, Gemini, or Antigravity.
2. Ask for shot direction: give it one beat and the skill guides it from the dramatic working sentence to the camera (distance, height, angle), the single camera idea, the axis check, and the intent table.
3. Run the validator on every shot list before calling it done: `python3 scripts/shot_check.py <shot-list.csv>` — it catches duplicate shots, moves without triggers, moves that do not change the frame, bad timecodes, and invalid distance/height/angle values.

## Origin & credit

Original work, written from scratch by Ade Nurcahya Dandika (© 2026, MIT). The workflow pattern is adapted from **generative-media-skills** (skill `cinematic-shot-direction`) by **calesthio** (https://github.com/calesthio/generative-media-skills, MIT License, Copyright (c) 2026 generative-media-skills contributors) — the original text was NOT copied; the pattern (one dramatic working sentence per beat before choosing a camera; locked camera as the default with a move only when it has a trigger and an end frame; distance, lens height, and angle as three separate decisions; 180-degree axis with eyeline match and match on action; one shot = one camera idea with start frame, path, trigger, speed, and end frame; an emotion → framing / movement / light intent table) was adapted. The original MIT license text is reproduced in `ATTRIBUTION.md`.

## License

MIT License — Copyright (c) 2026 Ade Nurcahya Dandika. See `LICENSE.md`.

## More Skills from the Same Creator

- **Stickman World Unstoppable Shorts — Claude, Muse AI, ChatGPT & Gemini** (free) — vertical 9:16 animated shorts with cute 3D stickman characters, a stylized 3D cartoon world, and professional camera moves. https://github.com/shadowxrimuru/Melek-ilmu-stickman-shorts-claude
- **Oyen Stick Figure Shorts — Claude, Muse AI, ChatGPT & Gemini** (free) — vertical 9:16 stick-figure Shorts: a thin-line blue figure under a full moon, a minimalist house, and big bilingual text (Indonesian + English). https://github.com/shadowxrimuru/Oyen-stick-figure-shorts-Claude-Muse-ai-cgpt-Gemini-
- **Stickman World Unstoppable Shorts — Claude, Muse AI, ChatGPT & Gemini** ($2) — the complete edition on Agensi.io. https://www.agensi.io/skills/stickman-world-unstoppable-shorts
- **Oyen Stick Figure Shorts — Claude, Muse AI, ChatGPT & Gemini** ($2) — the complete edition on Agensi.io. https://www.agensi.io/skills/oyen-stick-figure-shorts-claude-muse-ai-chatgpt-gemini
- **Animated Short Film Studio — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — make a vertical 9:16 animated short film from a raw idea to a finished MP4: character sheets, story bible, keyframes, shot plans, Indonesian TTS narration, ffmpeg assembly. https://github.com/shadowxrimuru/Animated-short-film-studio-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **YouTube Chapter Clipper — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — turn a YouTube video into meaningful chapter clips: semantic chapter map, frame-accurate cuts, batch English → Indonesian subtitles, bilingual SRT, burned subtitles. https://github.com/shadowxrimuru/YouTube-chapter-clipper-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Animated Short Film Studio — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the technical notes (CATATAN-TEKNIS.md) not in the free version. https://www.agensi.io/skills/animated-short-film-studio-claude-muse-ai-chatgpt-gemini-antigravity
- **YouTube Chapter Clipper — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the technical notes (CATATAN-TEKNIS.md) not in the free version. https://www.agensi.io/skills/youtube-chapter-clipper-claude-muse-ai-chatgpt-gemini-antigravity
- **Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — Indonesian village horror videos in 9:16: 8 characters, 3-layer scenes, jumpscare timing, blood-drip titles, TAMAT ending with aqidah correction. https://github.com/shadowxrimuru/Horror-village-video-ai-portrait-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Horror Village Video AI Landscape — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — Indonesian village horror videos in 16:9: 8 characters, 3-layer scenes, jumpscare timing, blood-drip titles, TAMAT ending with aqidah correction, for long-form YouTube. https://github.com/shadowxrimuru/Horror-village-video-ai-landscape-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete asset libraries (70 buildings, 7 vegetation, 6 PNG assets) and the complete 107-movement vocabulary. https://www.agensi.io/skills/horror-village-video-ai-portrait
- **Horror Village Video AI Landscape — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete asset libraries (70 buildings, 7 vegetation, 6 PNG assets) and the complete 107-movement vocabulary. https://www.agensi.io/skills/horror-village-video-ai-landscape
- **Animated Story Shorts 3D World — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — a ~60 s vertical animated story short in the "2D characters in a colourful 3D world" style, rendered with three.js inside Remotion: Indonesian village world, stickman characters, measured look values, look-match loop. https://github.com/shadowxrimuru/Animated-story-shorts-3d-world-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Animated Story Shorts 3D World — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete audio synthesis system (templates/audio) not in the free version. https://www.agensi.io/skills/animated-story-shorts-3d-world
- **Kinetic Typography Reels — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — kinetic typography reels for Reels and Shorts: Indonesian syllable karaoke, three original WebGL layers, shape-continuity transitions, music from the same timeline, rendered with three.js inside Remotion. https://github.com/shadowxrimuru/Kinetic-typography-reels-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Kinetic Typography Reels — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete audio synthesis system (templates/audio) not in the free version. https://www.agensi.io/skills/kinetic-typography-reels
- **Character Bible & Continuity — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — keep a recurring character recognizably the same across every shot of a series: layered bible with Locked / Flexible / Story-changing tolerances, per-shot continuity ledger with a Python validator, 5-paragraph prompt bundle, reference pack guide. https://github.com/shadowxrimuru/Character-bible-continuity-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Character Bible & Continuity — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($2) — the complete edition on Agensi.io, with the worked horror bibles (Agus, Mbah Kamil, Siti starter) and the worked 12-row ledger from the "Pohon Pisang" series not in the free version. https://www.agensi.io/skills/character-bible-continuity
- **Cinematic Shot Direction — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — direct a shot before you shoot it: one dramatic working sentence per beat, locked camera unless the move has a job, distance / lens height / angle as three separate decisions, 180-degree axis with eyeline match and match on action, one shot = one camera idea, emotion → framing / movement / light intent table with 9 worked cases, 5 templates, Python shot-list validator with 15 tests. https://github.com/shadowxrimuru/Cinematic-shot-direction-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Cinematic Shot Direction — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($2) — the complete edition on Agensi.io, with the worked shot lists ("Pohon Pisang" Part 1–3, 21 shots, portrait + landscape redesign notes; one lidi video; one dialog video) and the full 9:16 vs 16:9 redesign guide with a worked redesign of one beat, not in the free version. https://www.agensi.io/skills/cinematic-shot-direction
