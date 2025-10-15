# Tamil Text-to-Speech (TTS)

Generate natural Tamil speech from text using two state-of-the-art models.

## Models

### 1. Meta MMS-TTS (`meta_sample.py`)
- Model: `facebook/mms-tts-tam`
- Uses VITS architecture
- Fast and lightweight
- Good for basic Tamil speech synthesis

### 2. ParlerTTS (`parler_sample.py`)
- Model: `ai4bharat/indic-parler-tts`
- Controllable voice characteristics via text descriptions
- Higher quality and more natural sounding
- Supports voice customization (gender, pace, tone)

## Quick Start

### From project root:
```bash
# Generate speech with Meta MMS-TTS
python -m tts.meta_sample

# Generate speech with ParlerTTS
python -m tts.parler_sample
```

### From tts directory:
```bash
cd tts

# Meta MMS-TTS
python meta_sample.py

# ParlerTTS
python parler_sample.py
```

## Configuration

Edit `config.yaml` to customize:

### Text Input
```yaml
text: "உங்கள் தமிழ் உரை இங்கே"
```

### Output Files
```yaml
output:
  parler_tts: "out_ta_parler.wav"
  mms_tts: "out_ta_meta.wav"
```

### Voice Customization (ParlerTTS only)
```yaml
models:
  parler_tts:
    description: "Tamil male, natural and clear, medium pace."
    # Try: "Tamil female, soft voice, slow pace"
    # Try: "Tamil male, energetic, fast pace"
```

### Device Selection
```yaml
models:
  parler_tts:
    device: "auto"  # Options: auto, cpu, cuda:0, mps
  mms_tts:
    device: "auto"
```

## Code Structure

```
tts/
├── __init__.py          # Package marker
├── config.yaml          # Configuration file
├── utils.py             # Shared utilities (config loading, device detection)
├── meta_sample.py       # Meta MMS-TTS implementation
├── parler_sample.py     # ParlerTTS implementation
└── README.md            # This file
```

## Dependencies

Core requirements:
- `torch` - PyTorch for model inference
- `transformers>=4.41.0` - HuggingFace models
- `scipy` - Audio file I/O (Meta MMS-TTS)
- `soundfile>=0.12.1` - Audio file I/O (ParlerTTS)
- `pyyaml>=6.0` - Configuration parsing
- `parler-tts` - ParlerTTS package (install separately)

Install all dependencies:
```bash
pip install -r requirements.txt
```

## Usage Examples

### Basic Usage
```python
from tts.utils import load_config, get_device
from tts.meta_sample import generate_tamil_speech

config = load_config("tts/config.yaml")
config['output']['file'] = "my_output.wav"
generate_tamil_speech(config)
```

### Custom Text
Edit `config.yaml`:
```yaml
text: "வணக்கம், இது ஒரு சோதனை"
```

Then run:
```bash
python -m tts.meta_sample
```

## Model Details

### Meta MMS-TTS
- **Type**: Single-speaker model
- **Sampling rate**: 16kHz
- **Format**: WAV
- **Pros**: Fast, lightweight, simple
- **Cons**: Limited voice control

### ParlerTTS
- **Type**: Multi-speaker controllable model
- **Sampling rate**: 44.1kHz (model-dependent)
- **Format**: WAV
- **Pros**: Natural quality, voice control via descriptions
- **Cons**: Larger model, slower inference

## Performance

### GPU Acceleration
Both models support CUDA for faster generation:
```yaml
models:
  parler_tts:
    device: "cuda:0"
  mms_tts:
    device: "cuda:0"
```

### CPU Mode
Set `device: "cpu"` for systems without GPU. Generation will be slower but still functional.

### Auto Detection
Use `device: "auto"` to automatically select CUDA if available, otherwise CPU.

## Troubleshooting

### Import Errors
If you see `ModuleNotFoundError: No module named 'tts'`:
```bash
# Install package in editable mode from project root
pip install -e .
```

### Config File Not Found
Run scripts from the tts directory or use absolute paths:
```python
from tts.utils import load_config
config = load_config("tts/config.yaml")
```

### CUDA Out of Memory
Reduce batch size or use CPU:
```yaml
models:
  parler_tts:
    device: "cpu"
```

### Missing parler-tts Package
```bash
pip install parler-tts
```

## Output

Generated audio files are saved as WAV format in the tts directory:
- `out_ta_meta.wav` - Meta MMS-TTS output
- `out_ta_parler.wav` - ParlerTTS output

## License

Models are subject to their respective licenses:
- Meta MMS-TTS: CC-BY-NC 4.0
- ParlerTTS: Apache 2.0 (ai4bharat/indic-parler-tts)
