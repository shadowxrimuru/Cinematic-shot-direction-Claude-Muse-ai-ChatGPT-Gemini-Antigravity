---
name: Cinematic Shot Direction — Claude, Muse AI, ChatGPT, Gemini & Antigravity
description: Direct a shot before you shoot it. Write one dramatic working sentence per beat ("in this beat the audience must see [subject/change], understand [relationship/geography], feel [quality], while [information] stays hidden"), use a locked camera unless the move has a job, separate distance, lens height, and angle, keep the 180-degree axis with eyeline match and match on action, and give every shot one controlled camera idea with start frame, path, trigger, speed, and end frame. Proven on the "Pohon Pisang" horror series (portrait 9:16 and landscape 16:9, each with its own camera), the lidi series, and the dialog series. Use when the user asks for shot direction, camera work, framing, a shot list, or says "use the shot direction skill".
---

# Cinematic Shot Direction

Proven example: **"Pohon Pisang" (3 parts, 8 December 2026)**. The
same story was shot twice — portrait 9:16 for TikTok, Instagram,
Facebook and YouTube Shorts, and landscape 16:9 for the full YouTube
video — and each version has **its own camera**. The landscape is not
a crop of the portrait: the blocking, the eyeroom, and the movement
space were redesigned per format. The most-used move in the whole
series is the simplest one: cut wide, push in 3–8 seconds at 1.5–3×
to the object the narration names, hold, cut wide. Every push-in has
a trigger — Mbah Kamil's eyes rising to the window, Agus's hand
reaching for the parang — and no push-in exists "because it looks
cinematic".

This skill covers **camera direction only**: what the audience must
see, understand, and feel in each beat, and how the camera serves
that. It does not teach character design (see the Character Bible
skill), story structure, lighting design in depth, or audio — it
tells the camera what to do and when to stay still.

**No model lock-in.** The instructions are plain steps and plain
tables. Any capable model (Claude, Muse, ChatGPT, Gemini) can run
them. No code engine is required; the only script in this package is
a small shot-list validator (`scripts/shot_check.py`).

> **Free edition (GitHub):** this repo contains the complete shot
> direction system (working sentence, distance / height / angle,
> one-shot-one-idea, 180-degree axis, intent table with 9 worked
> cases, all 5 templates, shot-list validator with 15 tests) and
> the portrait/landscape rules with the per-beat redesign
> checklist in §6. The worked shot lists ("Pohon Pisang" Part
> 1–3, one lidi video, one dialog video) and the full 9:16 vs
> 16:9 redesign guide with a worked redesign of one beat are in
> the complete edition on Agensi.io: https://www.agensi.io/skills/cinematic-shot-direction

## 0. The one rule — no camera move without a job

**A camera move must have a job. If it has no job, lock the camera.**

A move without a job is the most common camera mistake: "slow
cinematic push-in" written into a shot list with no trigger, no
subject, and no end frame. It makes the audience feel motion without
meaning, and it hides the thing the narration is talking about.

The test, before any move is approved:

- Name the **trigger** — the exact moment the move starts ("the
  moment Mbah Kamil's eyes rise to the window", "the moment the
  narration says the word *parang*"). A move with no trigger is a
  move with no job.
- Name the **end frame** — what the audience is looking at when the
  move stops. If you cannot describe the end frame, the move is not
  designed yet.
- Ask: **does the working sentence (§1) still work with a locked
  camera?** If yes, use a locked camera. The locked camera is the
  default, not the fallback.

What happened in "Pohon Pisang" Part 3: the first cut had push-ins
on almost every shot, and the part felt restless — the camera moved
more than the characters did. The fix was not a better move; it was
fewer moves. The push-ins that survived all had triggers in the
narration, and the rest became locked shots.

## 1. The dramatic working sentence — one sentence before any camera

Before choosing any camera, write **one dramatic working sentence**
for the beat:

> "In this beat the audience must see **[subject / change]**,
> understand **[relationship / geography]**, feel **[quality]**,
> while **[information]** stays hidden."

Every bracket must be filled. A sentence with an empty bracket is a
beat that is not understood yet — do not choose a camera for it.

Examples from "Pohon Pisang" (written for the real shots):

- Part 1, the banana tree at night: "In this beat the audience must
  see **the banana tree standing where it should not be cut**,
  understand **that the tree is between Agus and the house**,
  feel **dread**, while **what is behind the tree** stays hidden."
  → Locked wide shot, three layers, tree centre. No move: the
  sentence works locked.
- Part 2, Mbah Kamil at the window: "In this beat the audience must
  see **Mbah Kamil's eyes rising to the window**, understand **that
  something is outside and he is inside**, feel **the trap closing**,
  while **the face outside** stays hidden." → Cut wide, then a slow
  push-in (3–8 s, ~2×) that starts the moment his eyes rise and
  ends on his face at the window. The move has a trigger and an end
  frame.
- Part 3, the creature's line ("Kamil, kamu bilang nggak akan ada
  yang tahu tempat ini"): "In this beat the audience must see **the
  creature's mouth moving while Agus freezes**, understand **that the
  creature knows Mbah Kamil's name**, feel **exposure**, while **the
  creature's full body** stays hidden." → Cut to medium-close on
  the creature, locked. The shock is the cut, not a move.

Examples from the lidi series (night, one stickman, one lesson):

- "In this beat the audience must see **Diki bowing his head**,
  understand **that the night is quiet and he is alone with the
  lesson**, feel **calm**, while **the morning** stays hidden."
  → Locked medium shot. Lidi lives on locked shots; the lesson is
  the move, not the camera.
- Punch line ("Kamu istighfar 100 kali, kenapa harus segitu!?"):
  "In this beat the audience must see **the number 100 filling the
  frame**, understand **that the number is the whole question**,
  feel **curiosity**, while **the answer** stays hidden." → One
  push-in to the number, triggered by the word *seratus*. One move
  in the whole video, and it lands because it is the only one.

If the sentence still works with a locked camera, use a locked
camera. Movement is earned by the sentence, never assumed.

## 2. Distance, height, and angle — three separate decisions

"Low angle" means nothing on its own. It hides three decisions that
must be made separately:

| Decision | Choices | What it controls |
|---|---|---|
| **Distance** | extreme-wide, wide, medium-wide, medium, medium-close, close-up, extreme-close-up | How much of the subject and the world the audience sees |
| **Lens height** | floor, waist, chest, eye, above-eye | Where the camera stands — whose eye level the audience shares |
| **Angle / axis direction** | straight, low (lens looking up), high (lens looking down), dutch (tilted horizon) | The direction the lens points, and the power balance it creates |

Rules:

- **Place the camera first for the perspective you want, then
  choose the focal length.** Focal length is the last decision, not
  the first. A wide lens from the wrong place is still the wrong
  place.
- **Never write "low angle" or "high angle" alone.** Always write
  the lens height and the axis direction separately, e.g. "lens at
  waist height, looking up" — that is a low angle with a named
  height, and a reader can reproduce it.
- **Height is meaning.** Eye level is neutral and honest. Lens at
  floor height looking up makes the subject loom (the banana tree,
  the creature). Lens above eye height looking down makes the
  subject small (Agus alone in the yard at night). Choose the height
  for what the beat must feel (§5), not for variety.
- **Distance is information.** A wide shot tells the audience where
  things are; a close-up tells them what matters. If the narration
  names an object, the camera must be close enough to show it — the
  push-in exists for exactly this (§0).

## 3. One shot = one camera idea

A shot list entry contains **one** camera idea. A shot with two
moves ("push in, then pan left, then tilt up") is three shots written
as one, and it will be shot as none of them.

Every shot specification has exactly these five fields:

| Field | Meaning | Example |
|---|---|---|
| **Start frame** | What the audience sees when the shot begins | Wide: yard, house, banana tree centre, Agus at the gate |
| **Path** | The single move, or "locked" | Slow push-in, 2×, 5 s |
| **Trigger** | The exact moment the move starts (empty if locked) | The moment Mbah Kamil's eyes rise to the window |
| **Speed** | slow / medium / fast (empty if locked) | slow |
| **End frame** | What the audience sees when the shot ends | Medium-close: Mbah Kamil's face at the window, frame in front |

Rules:

- **One move per shot.** If a beat needs two moves, it needs two
  shots. Cut between them.
- **A move must change the frame.** If the start frame and the end
  frame are the same, the move is decoration — delete it or lock the
  camera. The validator (§7, `scripts/shot_check.py`) enforces this.
- **A move without a trigger is not a shot, it is a wish.** The
  validator enforces this too: any movement other than `locked`
  must have a trigger.
- **Zoom out is a cut.** Never write a slow zoom-out as a move.
  Cut from the close shot to the wide shot. (This is also the rule
  in the horror skill: zoom-in is felt by cutting wide, pushing in,
  holding, then cutting wide.)
- **The most extreme frame is reserved for the scariest moment.**
  In "Pohon Pisang", the closest frame in the whole series is ~85%
  of the frame on the creature's face in Part 3. Everything else
  stays wider, so the extreme frame still means something.

## 4. The 180° axis, eyeline match, and match on action

Continuity of space is the audience's sense of where everyone is.
Break it and the audience spends the next shot re-learning the room
instead of following the story.

**The 180° axis.** Draw an imaginary line between the two people
(or the person and the thing they look at). The camera stays on one
side of that line for the whole scene. Note, per shot, who is on the
screen-left and who is on the screen-right. If the camera crosses
the line, the two people swap sides and the audience reads it as a
different room.

**Eyeline match.** When a character looks at something, the next
shot shows what they look at — from a camera placed where their eyes
are, looking in the same direction. Record per shot: who looks, in
which direction, and at what target. In "Pohon Pisang" Part 2, the
ghost is outside the window and Agus is inside: the window frame and
glass must be **in front of** the ghost, between the ghost and the
camera — the window blocks the ghost, not the other way around. The
eyeline is: Agus looks out → cut to the ghost behind glass.

**Match on action.** Cut in the middle of a movement, not before or
after it. Record the state of the action at the cut point: which
foot is on the ground, which hand holds the prop, whether the door
is half open. Example: Agus's right foot steps into the puddle in
the wide shot; the close-up continues with the same right foot in
the same puddle. If the foot changes sides, the cut is felt.

Checklist per scene (template: `templates/AXIS_CHECK.md`):

1. Who is screen-left / screen-right in every shot of the scene?
2. Who looks where, and at what target?
3. What is the state of the action at every cut point?
4. Where does each character enter and exit the frame (which edge)?

## 5. The intent table — emotion → framing / movement / light

Do not choose a shot because it "looks cinematic". Choose it because
the beat needs a feeling, and the table maps the feeling to the
framing, the movement, and the light. Full table with examples:
`references/INTENT_TABLE.md`.

| Beat needs to feel | Framing | Movement | Light |
|---|---|---|---|
| **Dread** (something is wrong, not yet seen) | Wide, subject small in the frame | Locked | One practical lamp + cold moon rim; background darker |
| **Fear** (the threat is visible) | Close-up or extreme close-up | Slow push-in, triggered by the threat | Key on the face, surroundings darker |
| **Curiosity** (a question with no answer yet) | Medium, object centred | Slow push-in to the object | Even, bright enough to read the object |
| **Calm** (night lesson, lidi) | Medium or wide | Locked | Soft moonlight, low contrast |
| **Tension** (two people, one disagreement) | Medium-close, both in frame or alternating | Locked, or one slow push-in | Hard key, shadows visible |
| **Sadness** | Medium-close | Cut to wide (a slow zoom-out is a cut, §3) | Soft, slightly high angle |
| **Shock** (jumpscare, revelation) | Cut to extreme close-up | None — the cut IS the move | Hard flash of key, then hold |
| **Reverence** (prayer, doa) | Close-up | Locked | Warm practical light, face in the key |
| **Explanation** (math trick, how-to) | Medium-wide, board/prop in frame | Locked | Bright, even, object readable |

Rules:

- **One row per beat.** If a beat needs two feelings, it is two
  beats — split it before choosing shots.
- **Light is part of the shot, not decoration.** Write the light in
  every shot specification (§3): key source, direction, and what is
  darker. A shot without a light note is not specified.
- **The table is a starting point, not a law.** If the working
  sentence (§1) contradicts the table, the sentence wins — the
  sentence knows the story, the table only knows the feeling.

## 6. Two formats, two designs — 9:16 and 16:9

**Never centre-crop one format to make the other.** A portrait shot
and a landscape shot of the same beat are two different designs:
blocking, eyeroom, and movement space are redesigned per format.
The full redesign guide with a worked redesign of one beat
(`references/ASPECT_REDESIGN.md`) is in the complete edition on
Agensi.io. The portrait/landscape rules and the per-beat
redesign checklist below are complete in this free edition.

**Portrait 9:16 (TikTok, Reels, Shorts):**

- Keep the action and the faces in the **middle 70%** of the frame.
  The bottom 20% belongs to captions, the call-to-action, and the
  platform's own interface — never put a face or a crucial prop
  there.
- The frame is narrow, so depth is made with layers (foreground /
  middle / background), not with width. In "Pohon Pisang" portrait,
  the foreground is grass and hanging leaves, the middle is the tree
  and the character, the background is the house, the moon, and the
  fog.
- A push-in in portrait travels a short distance — 1.5–3× is
  already a lot. Do not push further; the frame runs out.
- Thumbnails are posters, not frames — the shot list does not design
  the thumbnail.

**Landscape 16:9 (long-form YouTube):**

- The frame is wide, so the middle must not be empty. Compose in
  left–middle–right layers: something on the left, something in the
  middle, something on the right.
- Detail moments get their own camera: a close-up of the banana
  tree is **at least 40% of the frame width**; a close-up of a face
  holds the eyes in the upper third.
- Movement has room: a tracking shot can travel, a pan can reveal.
  But the rule of §0 still applies — the move still needs a job.
- The landscape version has no jumpscare and no "to be continued"
  cut (horror rule) — the camera direction must serve a full video,
  not a cliffhanger.

**Redesign checklist (per beat, per format):**

1. Where is the subject in this format — centre, left, right?
2. Where is the eyeroom (the empty space the character looks into)?
3. Where is the movement space (the empty space the character or
   the camera moves into)?
4. What is in the foreground, middle, and background — in this
   format?
5. Is anything important in the caption zone (portrait bottom 20%)
   or cut by the safe area?

If the answer to 5 is yes, the shot is not designed for that format
yet.

## 7. The shot-list review loop — 3 checkpoints per part

A shot list is reviewed three times before it is shot. Each
checkpoint has one question, and a "no" sends the list back.

1. **Sentence check** (before any camera is chosen): does every
   beat have a complete working sentence (§1)? One empty bracket =
   the beat is not ready.
2. **One-idea check** (after the list is written): does every shot
   have exactly one camera idea (§3)? Run
   `scripts/shot_check.py` on the CSV — it catches duplicate shots,
   moves without triggers, moves that do not change the frame, bad
   timecodes, and invalid distance/height/angle values.
3. **Space check** (after both formats are designed): does the 180°
   axis hold (§4), and is each format redesigned, not cropped (§6)?
   Walk the scene shot by shot on paper: left/right, eyeline,
   action state at every cut.

Fix one variable at a time. If a shot fails two checks, fix the
sentence first — the sentence is the cause, the camera is the
symptom.

## 8. What is in this package

| File | What it is |
|---|---|
| `SKILL.md` | This skill |
| `LICENSE.md` | MIT License, © 2026 Ade Nurcahya Dandika |
| `ATTRIBUTION.md` | Source of the adapted pattern (calesthio, MIT) |
| `references/INTENT_TABLE.md` | Full emotion → framing / movement / light table with worked cases |
| `references/SHOT_LIST_POHON_PISANG.md` | Complete edition only — worked shot list, "Pohon Pisang" Part 1–3, portrait + landscape redesign notes (Agensi.io) |
| `references/SHOT_LIST_LIDI_DIALOG.md` | Complete edition only — worked shot lists, one lidi video, one dialog video (Agensi.io) |
| `references/ASPECT_REDESIGN.md` | Complete edition only — 9:16 vs 16:9 redesign guide with the per-beat checklist and a worked redesign (Agensi.io) |
| `templates/SHOT_SPEC.md` | One-shot specification template (start frame / path / trigger / speed / end frame) |
| `templates/WORKING_SENTENCE.md` | Dramatic working sentence template + filled examples |
| `templates/INTENT_TABLE_TEMPLATE.md` | Blank intent table |
| `templates/SHOT_LIST_TEMPLATE.csv` | Shot-list CSV template (columns the validator checks) |
| `templates/AXIS_CHECK.md` | 180° axis / eyeline / match-on-action checklist |
| `scripts/shot_check.py` | Shot-list validator (Python stdlib only) |
| `scripts/tests/test_shot_check.py` | Tests for the validator |

## 9. Gotchas

- **"Slow cinematic push-in" with no trigger.** The most common
  shot-list filler. If the trigger field is empty, the move does
  not exist yet — lock the camera or find the trigger.
- **"Low angle" written alone.** Low angle without a lens height is
  unreproducible. Always write height and axis direction
  separately (§2).
- **Two moves in one shot.** "Push in, then pan left" is two shots.
  Write two rows, cut between them.
- **The centre crop.** Cropping a portrait frame to make a
  landscape frame (or the reverse) breaks the blocking, the eyeroom,
  and the movement space. Redesign per format (§6).
- **A move that does not change the frame.** If start frame =
  end frame, the move is decoration. Delete it.
- **Zoom-out as a move.** Zoom-out is a cut, never a slow move
  (§3). The audience reads a slow zoom-out as the video ending.
- **The extreme frame spent early.** If the closest frame appears
  in minute one, there is nowhere closer to go for the scariest
  moment. Save ~85% frames for the peak.
- **Axis crossed by accident.** The classic cause: a second camera
  placed on the wrong side "for variety". Variety is not a reason
  to cross the line (§4).
- **Light forgotten.** A shot with no light note will be lit by
  habit, and habit lights everything evenly — which is the opposite
  of dread. Write the light in every shot (§5).

## 10. License

This skill is © 2026 Ade Nurcahya Dandika, MIT License
(`LICENSE.md`). The workflow pattern is adapted from
`calesthio/generative-media-skills` (skill
`cinematic-shot-direction`, MIT, © 2026 generative-media-skills
contributors) — see `ATTRIBUTION.md`. The pattern was adapted; all
text, templates, examples, shot lists and scripts in this package
were written anew, with examples from the author's own series.
