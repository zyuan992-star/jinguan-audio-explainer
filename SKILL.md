---
name: jinguan-audio-explainer
description: Turn WeChat public account articles, web links, pasted articles, reports, talks, interviews, or long-form essays into Jinguan-style Chinese audio explainers and host-read podcast scripts. Use when the user asks to make an article into audio, podcast-style interpretation, voiceover, spoken explainer, 小程序音频解读, or a publishable audio content package for 尽观.
---

# Jinguan Audio Explainer

## Purpose

Create a publishable Chinese audio explainer from an article: extract/read the source, rewrite it as a clear story-like spoken script, synthesize professional female-host audio, and return both files.

## Default Workflow

1. **Read the source**
   - For WeChat links, run `scripts/extract_wechat_article.py <url> --output <json>`.
   - For normal web pages, use available browsing/fetch tools; if blocked, ask the user to paste the article text.
   - Read enough of the original to understand the full argument, not just the title.

2. **Write the audio script**
   - Create a spoken explainer, not a summary and not a verbatim readout.
   - Target 1800-2800 Chinese characters for a 6-9 minute audio by default.
   - Structure: opening hook -> what happened / what the article asks -> key concepts -> 2-4 concrete examples -> why it matters -> one-sentence takeaway.
   - State uncertainty clearly. If the article relies on rumor, inference, or an editor's framing, say so in the script.
   - Prefer calm, intelligent, story-like narration. Avoid clickbait, empty praise, and textbook stiffness.

3. **Apply Jinguan style rules**
   - Treat the output as part of `尽观`: a selected knowledge product that turns articles, videos, interviews, talks, and reports into listenable podcast-style audio plus reusable text.
   - If the script mentions 金观涛 or 刘青峰, always write `金观涛老师` and `刘青峰老师`.
   - For AI topics that involve 金观涛老师 or 刘青峰老师, interpret current AI events through their ideas instead of doing generic AI-news commentary.

4. **Generate audio**
   - Use the confirmed default voice unless the user asks otherwise:
     - voice: `zh-CN-XiaoxiaoNeural`
     - rate: `+12%`
     - pitch: `+0Hz`
     - volume: `+5%`
     - style target: professional female host, fast but not rushed, clear knowledge-podcast delivery.
   - Run `scripts/synthesize_edge_tts.py <script.txt> <output.mp3>`.
   - If `edge-tts` is missing, install it with `python3 -m pip install --user edge-tts` and retry.

5. **Verify and return**
   - Check that the audio file exists, is non-empty, and has a reasonable duration with `mdls`, `afinfo`, or similar.
   - Return clickable absolute paths to the audio and script.
   - Mention duration and the voice style used.

## File Naming

Save outputs under the current project when possible:

- `outputs/audio/<slug>-script-YYYYMMDD.txt`
- `outputs/audio/<slug>-professional-female-YYYYMMDD.mp3`
- optional extracted source: `outputs/audio/<slug>-source-YYYYMMDD.json`

Use short ASCII slugs based on the topic, not long Chinese filenames.

## Script Quality Checklist

- The first 20 seconds make the user understand why this piece matters.
- Dense concepts are translated into plain speech without dumbing them down.
- The article's core claim, examples, and implication are all present.
- The ending leaves one strong takeaway, not a generic conclusion.
- Honorifics are correct: `金观涛老师`, `刘青峰老师`.
- The text sounds good when read aloud; split very long sentences before TTS.

## Bundled Tools

- `scripts/extract_wechat_article.py`: fetch and extract WeChat title/body text into JSON.
- `scripts/synthesize_edge_tts.py`: synthesize the final script using the confirmed Jinguan professional female-host voice settings.

