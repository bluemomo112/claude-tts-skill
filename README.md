# Claude TTS Skill

A flexible Text-to-Speech skill for Claude Code using F5-TTS with MLX optimization for Apple Silicon.

## Features

- 🎙️ **High-quality TTS**: Natural-sounding speech using F5-TTS
- 🚀 **MLX Optimized**: Fast generation on M4/M3/M2 Macs
- 🌏 **Multilingual**: Supports Chinese and English
- 🎭 **Voice Cloning**: Clone voices from audio samples
- 📦 **Batch Generation**: Process multiple texts at once
- 🎧 **Podcast Workflows**: Complete podcast production pipeline

## Installation

### 1. Install F5-TTS MLX

```bash
pip install f5-tts-mlx
```

### 2. Install the Skill

Copy the skill to your Claude Code skills directory:

```bash
cp -r . ~/.claude/skills/tts/
```

Or create a symlink:

```bash
ln -s $(pwd) ~/.claude/skills/tts
```

## Usage

### In Claude Code

Trigger the skill with any of these phrases:
- "generate audio"
- "text to speech"
- "tts"
- "make podcast"
- "read this aloud"
- "生成语音"
- "朗读"

Or use the command:
```
/tts
```

### Command Line

Use the helper script directly:

```bash
# Quick generation
python3 tts_helper.py "Your text here"

# From file
python3 tts_helper.py -f script.txt output.wav

# Batch generation
python3 tts_helper.py -b "Sentence 1" "Sentence 2" "Sentence 3"

# Voice cloning
python3 tts_helper.py -v voice_sample.wav "Sample text" "Text to generate"
```

## Examples

### Quick Audio Generation

```
User: "Generate audio: Welcome to my podcast about AI"
Claude: [generates and plays audio automatically]
```

### Podcast Script + Audio

```
User: "Write a 2-minute podcast intro about productivity and generate audio"
Claude: [writes script → saves to file → generates audio]
```

### Batch Processing

```
User: "Generate audio for each paragraph in this document"
Claude: [splits document → generates multiple audio files]
```

### Voice Cloning

```
User: "Use my voice sample at ~/voice.wav to read this script"
Claude: [clones your voice → generates audio]
```

## Requirements

- Python 3.11+
- macOS with Apple Silicon (M1/M2/M3/M4)
- MLX framework (installed automatically with f5-tts-mlx)

## Performance

- First run: ~1 minute (model download + warmup)
- Subsequent runs: ~10-30 seconds per 5-10 seconds of audio
- MLX acceleration: ~3x faster than CPU-only
- Memory usage: ~2GB during generation

## Tips for Best Results

1. **Punctuation matters**: Use proper punctuation for natural pauses
2. **Paragraph breaks**: Add blank lines for longer pauses
3. **Numbers**: Write out numbers ("twenty-three" not "23")
4. **Acronyms**: Use periods ("A.I." not "AI") or spell out
5. **Voice samples**: 5-10 seconds of clear speech works best for cloning

## License

MIT

## Credits

- Built on [F5-TTS](https://github.com/SWivid/F5-TTS)
- MLX port by [lucasnewman](https://github.com/lucasnewman/f5-tts-mlx)
