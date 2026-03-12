---
name: tts
description: "Generate natural speech audio using F5-TTS (MLX-optimized for M4 Mac). Supports Chinese and English, voice cloning, batch generation, and podcast workflows. Triggers on: generate audio, text to speech, tts, make podcast, read this aloud, voice generation, 生成语音, 朗读."
user-invocable: true
---

# Text-to-Speech Generator (F5-TTS)

Generate high-quality, natural-sounding speech audio using F5-TTS with MLX acceleration on M4 Mac.

---

## Capabilities

1. **Single text → audio**: Convert any text to speech
2. **Batch generation**: Multiple sentences/paragraphs → separate audio files
3. **Script-based**: Read from files (Markdown, txt, etc.)
4. **Voice cloning**: Use reference audio to clone voices
5. **Podcast workflow**: Generate complete podcast episodes with segments
6. **Interactive discussion**: Voice-in, voice-out conversations

---

## Usage Patterns

### Pattern 1: Quick Generation
User says: "Generate audio for: [text]" or "Read this aloud"

**Action:**
- Generate single audio file
- Auto-name as `output_YYYYMMDD_HHMMSS.wav`
- Play automatically with `afplay`

### Pattern 2: Script Generation
User says: "Write a podcast script about [topic] and generate audio"

**Action:**
1. Write the script (ask for structure preferences if needed)
2. Save script as `podcast_script_[topic].md`
3. Generate audio from script
4. Offer to split into segments if script is long (>500 words)

### Pattern 3: Batch Generation
User says: "Generate audio for each paragraph" or "Split into multiple files"

**Action:**
- Split text by paragraphs/sentences
- Generate separate files: `segment_01.wav`, `segment_02.wav`, etc.
- Create a manifest file listing all segments

### Pattern 4: Voice Cloning
User provides: "Use my voice sample at [path]"

**Action:**
- Ask for transcription of the sample (if not provided)
- Use `ref_audio_path` and `ref_audio_text` parameters
- Generate with cloned voice

### Pattern 5: Interactive Discussion
User says: "Let's discuss [topic] in voice"

**Action:**
1. Generate your response as audio
2. User can listen and respond
3. Continue conversation with audio outputs

---

## Technical Implementation

### Basic Generation
```python
from f5_tts_mlx.generate import generate

generate(
    generation_text="Your text here",
    output_path="output.wav"
)
```

### With Voice Cloning
```python
generate(
    generation_text="Your text here",
    ref_audio_path="voice_sample.wav",
    ref_audio_text="Transcription of the sample",
    output_path="output.wav"
)
```

### Advanced Parameters
- `speed`: float (default 1.0) - Adjust speech speed
- `steps`: int (default 8) - Quality vs speed tradeoff
- `seed`: int - For reproducible generation

---

## File Organization

Create organized output structure:
```
~/tts_output/
├── YYYY-MM-DD/
│   ├── script.md          # Original script
│   ├── full_audio.wav     # Complete audio
│   ├── segments/          # Split segments
│   │   ├── 01_intro.wav
│   │   ├── 02_main.wav
│   │   └── 03_outro.wav
│   └── manifest.json      # Metadata
```

---

## Response Guidelines

### When User Requests TTS:

1. **Clarify if needed** (only if ambiguous):
   - Single file or multiple segments?
   - Need voice cloning?
   - Output format preference (WAV/MP3)?

2. **Generate efficiently**:
   - For short text (<100 words): Generate immediately
   - For long text (>500 words): Ask if they want segments
   - For scripts: Offer to write script first

3. **Provide context**:
   - Show generation progress
   - Report file size and duration
   - Auto-play or provide play command

4. **Be proactive**:
   - Suggest improvements (e.g., "Want me to add pauses between sections?")
   - Offer batch processing for multiple items
   - Recommend voice cloning for consistent podcast series

---

## Example Interactions

### Example 1: Quick TTS
```
User: "Generate audio: Hello, welcome to my podcast"
Assistant: [generates] ✓ Generated output_20260312_143022.wav (3.2s)
         Playing now... (afplay output_20260312_143022.wav)
```

### Example 2: Podcast Script
```
User: "Write a 2-minute podcast intro about AI and generate audio"
Assistant: I'll write a podcast intro script. What tone?
         A. Professional/informative
         B. Casual/conversational
         C. Energetic/enthusiastic

User: B
Assistant: [writes script to podcast_intro_ai.md]
         [generates audio]
         ✓ Generated podcast_intro_ai.wav (2m 15s, 3.2MB)
```

### Example 3: Batch Generation
```
User: "Generate audio for each section of this document"
Assistant: Found 5 sections. Generating...
         ✓ section_01_intro.wav (15s)
         ✓ section_02_background.wav (45s)
         ✓ section_03_method.wav (1m 20s)
         ✓ section_04_results.wav (55s)
         ✓ section_05_conclusion.wav (30s)

         Total: 3m 45s across 5 files
         Play all: afplay section_*.wav
```

---

## Error Handling

- **Model not loaded**: First run downloads models (~500MB), inform user
- **Long text**: Warn if >1000 words, suggest segmentation
- **File exists**: Ask before overwriting
- **Invalid audio reference**: Check file exists and is valid audio format

---

## Tips for Best Results

1. **Punctuation matters**: Use proper punctuation for natural pauses
2. **Paragraph breaks**: Add blank lines for longer pauses
3. **Numbers**: Write out numbers ("twenty-three" not "23")
4. **Acronyms**: Use periods ("A.I." not "AI") or spell out
5. **Voice samples**: 5-10 seconds of clear speech works best

---

## Integration with Other Skills

- **PRD skill**: Generate audio version of PRDs
- **Markdown files**: Auto-detect and offer to read markdown docs
- **Web content**: Combine with web-reader to generate audio from articles
- **Translation**: Generate audio in both languages after translation

---

## Performance Notes

- First generation: ~1 minute (model download + warmup)
- Subsequent: ~10-30 seconds per 5-10 seconds of audio
- MLX acceleration: ~3x faster than CPU-only
- Memory usage: ~2GB during generation

---

## User Preferences to Remember

Ask once, then remember:
- Preferred output directory
- Default voice (if using cloning)
- Auto-play preference
- Segment length for long texts
- Audio format (WAV/MP3)
