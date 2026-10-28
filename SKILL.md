---
name: whiteboard-lesson
description: Turn a textbook page (photo, PDF page, or pasted text) into a narrated whiteboard-animation explainer video (MP4) in Arabic, with a marker that writes text and draws diagrams in sync with an Egyptian voice. Use when a teacher or user asks for a lesson video, whiteboard explanation, "فيديو شرح", "اشرحلي الدرس ده فيديو", or gives a page from a school book and wants it explained as a video.
---

# Whiteboard lesson video

Input: one or more textbook pages (images/PDF/text), optionally the grade, subject, and target length.
Output: `<lesson>.mp4` (1920x1080, 30fps), narrated, with a marker that writes the board as the teacher talks.

The pipeline: **you** write `lesson.json` (the teaching plan), `scripts/render.py` does narration, animation and encoding.

## Workflow

1. **Read the page carefully.** Extract the real content: the definitions, rules, examples, figures, and exercises. Never invent facts that aren't on the page or that are not standard curriculum knowledge for that grade. If a figure on the page matters (a diagram, map, shape), plan to redraw it as SVG.
2. **Plan the explanation like a good Egyptian teacher.** Hook → idea → example → common mistake → summary. Aim for 4–7 scenes and 1.5–4 minutes unless asked otherwise. One idea per scene.
3. **Write `lesson.json`** following `references/lesson-format.md`. Read that file before writing your first lesson; it has the schema, element types, SVG rules, and narration rules (including the TTS pitfalls).
4. **Preview** (fast, no audio):
   ```
   python <skill>/scripts/render.py lesson.json --preview previews/
   ```
   Open every `previews/scene_XX.png` and check: nothing overlaps or is cut off, diagrams look right, Arabic reads correctly, fractions stack, nothing is shrunk (the script warns `content too tall`). Fix the JSON and re-preview until every scene is clean.
5. **Render:**
   ```
   python <skill>/scripts/render.py lesson.json -o lesson.mp4
   ```
   Takes roughly 1.5× the video length. Narration is cached, so re-renders after visual fixes are faster.
6. Report the output path, length, and a one-line outline of the scenes.

## First-time setup

Do this once, before the first render. The user may be a beginner, so do the work yourself and explain each step in one simple line.

1. **Python:** run `python --version` (3.10+ needed). If it is missing, tell the user to install it from python.org and tick "Add Python to PATH", then continue.
2. **Packages:** check `python -c "import edge_tts, imageio_ffmpeg, playwright"`; if it fails, run `pip install edge-tts imageio-ffmpeg playwright` yourself.
3. **Browser:** the renderer uses the installed Microsoft Edge or Chrome (no extra browser download). If neither is installed, run `python -m playwright install chromium`.
4. **Watermark:** if `config.json` has an empty `watermark`, ask the user what name to show at the bottom of their videos (or none) and save it there. A single render can override it with `--watermark "Name"`.

## Voices

Set `"voice"` in `lesson.json` (or pass `--voice`):

- **Microsoft Edge (default, free, no key):** `ar-EG-ShakirNeural` male, `ar-EG-SalmaNeural` female; English `en-US-AndrewNeural`, `en-GB-SoniaNeural`. Needs internet only.
- **Google Gemini (more natural, needs a key):** `gemini:<VoiceName>`, e.g. `gemini:Charon`, `gemini:Kore`, `gemini:Orus`, `gemini:Sulafat`. Needs `GEMINI_API_KEY` in the environment or in a `.env` file in the working folder (`GEMINI_API_KEY=...`). The user gets a key from Google AI Studio; never print or commit it. The model can be changed with `GEMINI_TTS_MODEL`.
- **VoiceTut (offline, advanced, GPU recommended):** `voicetut:<Speaker>`, e.g. `voicetut:Mohamed`. Needs a separate Python env with `voicetut_tts` and `torch`; set `VOICETUT_PYTHON` (that env's python) and `VOICETUT_MODEL` (model folder). Only offer this if the user asks for offline voices.

If a Gemini or VoiceTut render fails, fall back to the default Edge voice and tell the user why.

## Quality bar

- Every scene preview must be checked before the full render. No overlapping, clipped, or shrunk scenes.
- The board must support the narration, not repeat it word for word: short phrases on the board, full sentences in the voice.
- Math must be correct. Re-check every number, equation, and example answer before rendering.
