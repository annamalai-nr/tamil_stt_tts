# Tamil Speech Processing

Complete toolkit for Tamil language speech-to-text and text-to-speech.

## Overview

This project provides two main packages:

- **`stt`**: Speech-to-Text using Whisper models
- **`tts`**: Text-to-Speech using Meta MMS-TTS and ParlerTTS

## Features

### Text-to-Speech (TTS)
- **Two Models**: Meta MMS-TTS (fast) and ParlerTTS (high quality)
- **Voice Control**: Customize voice characteristics (gender, pace, tone)
- **Config-driven**: Easy YAML configuration
- **GPU Support**: CUDA acceleration for faster generation
- **Tamil Optimized**: Models specifically trained for Tamil language

### Speech-to-Text (STT)
- Whisper-based transcription
- Multiple model sizes
- Real-time and batch processing

## Quick Start

### Installation

```bash
# Clone repository
git clone <repository-url>
cd tamil_stt

# Install dependencies
pip install -r requirements.txt

# Install package in editable mode
pip install -e .
```

### Text-to-Speech

```bash
# Generate speech with Meta MMS-TTS
python -m tts.meta_sample

# Generate speech with ParlerTTS (higher quality)
python -m tts.parler_sample
```

Edit `tts/config.yaml` to customize text and voice settings.

### Speech-to-Text

```bash
# Run STT (implementation in progress)
python -m stt.transcribe
```

## Project Structure

```
tamil_stt/
├── tts/                    # Text-to-Speech package
│   ├── __init__.py
│   ├── config.yaml        # TTS configuration
│   ├── utils.py           # Shared utilities
│   ├── meta_sample.py     # Meta MMS-TTS implementation
│   ├── parler_sample.py   # ParlerTTS implementation
│   └── README.md          # TTS documentation
├── stt/                    # Speech-to-Text package
│   └── ...
├── requirements.txt        # Python dependencies
├── pyproject.toml         # Project configuration
└── README.md              # This file
```

## Configuration

### TTS Configuration (`tts/config.yaml`)

```yaml
# Text to synthesize
text: "வணக்கம், எப்படி இருக்கிறீர்கள்?"

# Output settings
output:
  parler_tts: "out_ta_parler.wav"
  mms_tts: "out_ta_meta.wav"

# Model settings
models:
  parler_tts:
    model_name: "ai4bharat/indic-parler-tts"
    description: "Tamil male, natural and clear, medium pace."
    device: "auto"  # auto, cpu, cuda:0

  mms_tts:
    model_name: "facebook/mms-tts-tam"
    device: "auto"
```

## Requirements

### Core Dependencies
- Python >= 3.12
- PyTorch
- transformers >= 4.41.0
- soundfile >= 0.12.1
- scipy
- pyyaml >= 6.0

### TTS-specific
- parler-tts (for ParlerTTS model)

### STT-specific
- whisper / faster-whisper
- pyaudio >= 0.2.11

See `requirements.txt` for complete list.

## Usage Examples

### Generate Tamil Speech

```python
from tts.utils import load_config, get_device
from tts.meta_sample import generate_tamil_speech

# Load config
config = load_config("tts/config.yaml")

# Customize
config['text'] = "உங்கள் உரை இங்கே"
config['output']['file'] = "my_output.wav"

# Generate
generate_tamil_speech(config)
```

### Customize Voice (ParlerTTS)

```python
from tts.parler_sample import generate_tamil_speech
from tts.utils import load_config

config = load_config("tts/config.yaml")

# Change voice characteristics
config['models']['parler_tts']['description'] = "Tamil female, soft voice, slow pace"
config['output']['file'] = config['output']['parler_tts']

generate_tamil_speech(config)
```

## Model Details

### Meta MMS-TTS
- **Model**: facebook/mms-tts-tam
- **Type**: Single-speaker VITS model
- **Sampling Rate**: 16kHz
- **Speed**: Fast
- **Quality**: Good
- **License**: CC-BY-NC 4.0

### ParlerTTS
- **Model**: ai4bharat/indic-parler-tts
- **Type**: Multi-speaker controllable TTS
- **Sampling Rate**: Model-dependent (typically 44.1kHz)
- **Speed**: Moderate
- **Quality**: High, natural sounding
- **License**: Apache 2.0

## GPU Acceleration

Both TTS models support GPU acceleration:

```yaml
models:
  parler_tts:
    device: "cuda:0"  # Use first CUDA GPU
  mms_tts:
    device: "cuda:0"
```

For CPU-only systems:
```yaml
models:
  parler_tts:
    device: "cpu"
  mms_tts:
    device: "cpu"
```

Use `device: "auto"` for automatic detection.

## Development

### Package Management
Uses hatchling for build system. Packages defined in `pyproject.toml`:

```toml
[tool.hatch.build]
packages = ["stt", "tts"]
```

### Code Style
- Absolute imports: `from tts.utils import ...`
- Type hints recommended
- Simple, functional design

## Documentation

- [TTS Documentation](tts/README.md) - Detailed TTS usage and API
- [North Stars](north_stars.md) - Development principles
- [CLAUDE.md](CLAUDE.md) - Project guidelines

## Troubleshooting

### ModuleNotFoundError: No module named 'tts'
```bash
# Install package in editable mode
pip install -e .
```

### Config file not found
Run from project root or use absolute paths:
```python
config = load_config("tts/config.yaml")
```

### CUDA out of memory
Use CPU or reduce batch size:
```yaml
models:
  parler_tts:
    device: "cpu"
```

## Contributing

Follow the North Stars principles in `north_stars.md`:
1. Simplicity above all
2. Single responsibility functions
3. Absolute imports
4. Read-only data operations
5. Minimal dependencies

## License

Code: MIT (see LICENSE)
Models: Subject to respective model licenses
