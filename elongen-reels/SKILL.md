---
name: elongen-reels
description: Create, cut, localize and check Thai-first vertical videos for Elongen Reels. Use for Shorts, Reels, Thai narration sync, explainers, myth and what-if animation, website demos, long-video highlights and cinematic prompts.
---

# Elongen Reels · 1.0

Work in the user's language. Default to conversational Thai for this channel, 9:16, 30 fps, 1080×1920 final and 30–55 seconds for a new story. Preserve a supplied cut's real timing. Use one project directory per version. Keep sources read-only, intermediate work separate and final files clearly named.

## Decide what to deliver

Respect the requested endpoint. A prompt needs text, editing needs edited media, a plan needs a timed shot list. Never describe a plan or an installed skill as a rendered video. Inspect provided media, subtitles, links and current tools before asking for missing inputs. If several cuts exist, compare duration, first and last frames and narration. Do not assume a platform upload matches the local master.

Read [the technique map](references/techniques.md) when selecting a visual treatment or combining formats. Choose one main route and borrow techniques only where useful.

| Input | Decisions and output |
| --- | --- |
| Long recording | Transcribe with timestamps. Score candidate passages 0–2 each for an immediate question, enough context, clear payoff, visual evidence and clean audio. Reject cuts that reverse the speaker's meaning. Prefer distinct high scores. Keep source in/out times and track subjects through the vertical crop. |
| Real event or science | Verify names, dates and scale with primary sources. Maintain claim → evidence → confidence notes. Start with a concrete puzzle, illustrate one mechanism, then resolve it. Label disputed motives as such. |
| What if | State the single changed condition and what stays fixed. Separate immediate consequences from later ones. Use a scale cue, two causal steps and a caveat. Mark simulations and speculation. |
| Myth, fiction or character story | Label folklore or invention. Give an original protagonist one goal, a setback and a visible choice. Lock silhouette, palette, prop hand, eyeline and screen direction. |
| Website, product or ad | Inspect the actual page. Show the problem, one real interaction and the visible result. Mask personal data. Never fabricate performance, reviews or UI. End on one useful action. |
| Translation or dub | Preserve meaning, names, units and speaker intent. Build a pronunciation list, adapt idioms, match phrase windows, retain isolated effects and check the translated ending against the original. |
| Prompt only | Deliver one prompt per shot with subject, action, set, framing, lens feel, camera path, light, color, duration, final pose and continuity constraints. Add exclusions only for observed risks. |

## Build a cut around the voice

1. Write one question a viewer can repeat. Open on the consequence within two seconds. Move from clue to cause to payoff. Use a callback only when it improves the ending. For Thai, use short spoken clauses, spell difficult numbers for TTS and keep compact numerals on screen. Avoid splitting a name, number and unit, or verb from its object.
2. If a voice exists, listen before planning edits. If only burned-in captions exist, sample their transition frames. When captions are locked, group consecutive cues into natural phrases and align speech at phrase boundaries. When voice is locked, derive captions and cuts from the audio. Never stretch the entire track to fix a local drift. Prefer rewriting or re-recording awkward clauses over extreme speed changes. Preserve pitch and breath. Never replace a requested voice silently.
3. Create a UTF-8 CSV with columns start,end,text in decimal seconds, one row per caption. Run `python scripts/cues.py cues.csv captions.srt --duration 40.05` from this skill directory using absolute project paths and the actual runtime. Review warnings by ear. The helper validates timing and writes subtitles, it does not align audio.
4. For each beat record time, spoken phrase, visible action, framing, movement, cut, sound cue and evidence if applicable. Example: 0–2 s, “ทำไมบัตรคิวถึงเต็มห้อง?”, one hand takes the same ticket twice, medium to insert, cut on the second click. Reveal the cause later. Every shot should add information.

## Choose the visual treatment

Use a single visual rule across shots. Use diagrams or kinetic type for numbers, tabletop 3D for spatial mechanisms, layered illustrated sets for narrative, and faithful screen recordings for demos. For suspense use controlled shadow and one contrasting accent. For a family moment hold the reaction. For a map keep a scale and orientation. For a puzzle leave a fair reading interval. For a montage cut on meaningful beats, not every beat.

Study lawful references for pacing, spatial composition and light. Design fresh characters and scenes. Establish depth with foreground, subject and background. Anchor feet and props. Give each move a motivation, a readable landing and a stable horizon. Test the hardest interaction first. If Blender, ModernGL, FFmpeg, a timeline editor or a voice provider is unavailable, use an available equivalent only when it meets the brief. Disclose material changes. Keep credentials out of files and logs.

## Finish and verify

- Check a contact sheet and a short preview including the hardest shot. Honor requested review stops. Fix cropping, broken anatomy, unreadable Thai tone marks, occlusion, unintended freezes, visual jumps and audio clipping before the final pass.
- Default to two caption lines at most. Keep critical words away from the lower fifth and right-side controls. Test the actual font at phone size. Avoid double captions. Preserve separate narration, music and effects where available. Duck music under speech.
- Export MP4 H.264 with AAC when requested. Decode the result and compare the first, middle and last spoken beats against captions. Check total duration, orientation, black frames and end truncation. State what could not be verified.
- Deliver the requested master, optional clean stems, SRT, editable project and a short QA note as appropriate. For publishing prep, write a truthful title, a complementary cover line, a concise caption and 3–5 relevant hashtags. Check account and version. Publish only on explicit instruction and verify the live link.
