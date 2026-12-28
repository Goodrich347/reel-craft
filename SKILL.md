---
name: reel-craft
description: Use when making any attractive reel, idea to export.
version: 0.1.0
author: Hassan Tavangar, Hermes Agent
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [reels, instagram, hook, retention, storyboard, editing, music, pacing]
---

# Reel Craft

Turns a topic, product or pile of footage into a vertical reel people watch to the end. It covers the decisions (idea, hook, structure, rhythm, sound, end) and the gates between them. It works with any image, video, music or editing tool.

Marks: **[IG]** = stated by Instagram or its head. **[H]** = a human creator's verdict on a real edit. **[C]** = craft judgement, untested on audience data. Never present [C] as proven.

## When to Use
- "Make a reel about X", "make this more social", "why is this reel boring".
- Any subject: clinic, architecture, product, app, teaching, personal brand.
- Not for: long-form video, or only re-encoding a finished file.

## What a reel is judged on
- Watch time, likes per reach, sends per reach. Sends weigh slightly more with non-followers, likes slightly more with followers. [IG] No exact weights are public; do not quote multipliers.
- The first 3 seconds must hold the viewer, and the text must work with sound off. [IG]
- Third-party watermarks, reposts and engagement bait reduce recommendation; reels over 3 minutes are not recommended to new people. [IG]

So every idea must answer: **why watch to the end, and who would they send it to?**

## Procedure

### 1. Brief (one form, max 4 questions)
Goal, audience, one action wanted, reference reel. Ask what exactly the user likes in the reference: rhythm, texture, format or subject. Take only that quality; never copy its shots or script.
**Done when** this sentence is filled: "[Who] watches because [curiosity], and learns or feels [one thing]."

### 2. Choose one engine
The engine is what pulls the viewer forward. Pick one; two engines blur the reel.

| Engine | Pull | Fits |
|---|---|---|
| Time travel | What comes in the next era? | history, evolution, brand story |
| Constant + change | Same face or frame, new world each beat | fashion, products, places |
| Question to answer | Answer is held until the last third | education, clinics |
| Build | Watching a thing get finished | architecture, craft, food |
| Hidden detail | Closer and closer to something unseen | products, materials |
| Wrong to right | A common mistake, then the fix | teaching, services |
| Countdown or list | Known number of items | tips, comparisons |

### 3. Hook: write five, keep one
The opening frame needs three things together: **a strange or beautiful image, movement, and at most 7 words**. Start on the most striking shot, not on a logo, title or greeting.
- Question: "Before aligners, how were teeth straightened?"
- Contradiction: "The most expensive part of this house is invisible."
- Unfinished action: begin mid-movement.
- Direct address: name the viewer's own situation.

**Done when** the first frame alone, muted and at thumbnail size, makes someone ask a question. Show the user the best two.

### 4. Beat sheet
Write a table before producing any shot: time | picture | text | sound | why they stay.

| Part | Share of length | Job |
|---|---|---|
| Hook | first 1-3 s | open the question |
| Pattern | about 60% | repeat one format, change one element each time |
| Break | 1-2 s | fast montage or sudden quiet |
| Payoff | about 20% | answer; the calmest and most beautiful shots |
| End | 2-4 s | one line, one action, back to frame one |

- Change the format or tempo before the viewer can predict it, usually after 3-5 repeats. [C]
- One idea per shot. If a shot can go without being missed, cut it.
- Start at 15-35 s. Go longer only when each second adds something. [C]
- Check every fact now, with a source; captions are hard to change later.

**Gate:** the user approves the beat sheet before any paid generation.

### 5. Music before cutting
Genre is part of the brand: energetic house on a luxury clinic was heard as "sporty" and "stock". [H] Offer 2-3 different moods and let the user choose by ear.
- Measure tempo with `scripts/beat_grid.py TRACK`, then set the edit's BPM from the track.
- Cut in whole bars. Put a full quiet bar before the payoff and let the music return on it.
- Check the music licence for the intended use, paid ads included.

### 6. Make the shots
- Generated: lock the face or product first, then stills, then motion. One take of everything, then redo only weak shots. State the exact cost and wait for an explicit yes.
- Realistic subjects stay photoreal; get style from the edit (paper, type, layout). [H]
- Models turn unusual objects into familiar ones. Make the object alone first, then use it as reference.
- For each scene get a wide, a push-in and a detail. That is enough to cut any rhythm.

### 7. Edit
- **Every cut lands on the beat grid.** Accelerate into the break, then hold longer on the payoff.
- **The camera only moves forward.** Never reverse a push-in or follow it with a wide of the same scene; it reads as a jump. [H] Put a page, object or full-frame texture between scenes.
- **Match something across each cut**: eye position, shape, direction or colour.
- **One tactile material** through the reel (torn paper, tape, print, glass). It gives a social feel without changing the footage. [H]
- **One type system**: one numeral style, one caption style, same place. Short captions, one line where possible.
- **Transparent or pale products need a dark ground** and an edge light. [H]
- Write captions from the rendered frame, not from the plan.
- **Loop**: the last frame equals the first.

### 8. Sound effects
- Use the material seen on screen: paper, metal, shutter, plastic click. Align the measured peak, not the file start, to the beat.
- Leave the payoff downbeat clean; a loud whoosh before it kills it.

### 9. Safe zones
At 1080x1920 keep text, logo and button inside these limits:

| Edge | Organic reel (third-party measurement) | Paid ad (Meta guidance) |
|---|---|---|
| Top | 220 px | 269 px |
| Bottom | 466 px with a 2-line caption | 672 px |
| Right | 170 px beside the button rail (lower half) | 160 px |
| Left | 65 px | 65 px |

Run `python3 scripts/safe_zone_sheet.py VIDEO OUT.jpg [--ad] [t1 t2 ...]` on the final file and LOOK at it. A call to action was once reported safe by eye and sat fully under the caption area.
An oversized decorative title may enter the top zone; the action button and key caption never may.

### 10. Review
Score each 0-2 with a reason. Fix any 0. Below 13 of 16, revise before delivery.
1. First frame raises a question
2. Works muted
3. A new reason to stay at least every 3 s
4. One clear peak
5. Rhythm varies
6. Looks like this brand and nobody else's
7. Someone specific would send it to someone
8. End gives one action and loops

The score is a self-check, not a prediction of views.

### 11. Export and publish
- Export 1080x1920, H.264, `yuv420p`, bt709 limited range. Remotion's default comes out full-range bt601, and its `--color-space=bt709` flag shifted colours by about 2% here. Render with the default, convert with ffmpeg, then compare one frame with a PNG still:

```bash
# input: full-range bt601 (check with ffprobe first)
ffmpeg -i in.mp4 -vf "scale=1080:1920:in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=limited:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709" \
  -c:v libx264 -preset slow -profile:v high -crf 14 -maxrate 20M -bufsize 25M -c:a aac -b:a 256k -movflags +faststart out.mp4
```

- **Upscale?** Instagram plays reels at up to 1080x1920, so a native 1080 reel gains nothing from a 4K upscale. Upscale only a source below 1080 or a crop above about 1.3x, and compare crops first: upscalers invent detail in teeth, faces and facades.
- Deliver with: known weak points, rights of music and images, AI label reminder, one next step.
- "Looks good" is not permission to publish.

### 12. Learn after posting
After 48-72 h ask for average watch time, likes per reach, sends per reach and the retention curve. Find the second where people leave, name the shot, and add one rule here with its evidence mark. Change one variable in the next reel.

## Pitfalls
- Making the reel prettier when the idea has no pull. Go back to step 2.
- A listening model's score is only a hint: it gave 7.5/10 to a track the creator rejected.
- Buying transition clips before the edit needs them.
- Overwriting an earlier version. Number every version and back up its code.
- Fast everywhere: with no slow moment, nothing feels fast.

## Verification
- [ ] Sentence from step 1 still matches the finished reel
- [ ] Safe-zone sheet viewed, no key text in red
- [ ] ffprobe, loudness (about -14 LUFS, peak at or below -1 dBTP), black and frozen frames checked on the final MP4
- [ ] First and last frame compared
- [ ] Facts sourced; expert review flagged for medical, legal or financial claims
