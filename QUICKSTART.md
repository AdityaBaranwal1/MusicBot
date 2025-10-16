# 🎧 AuralMind Quick Reference

## What is AuralMind?

AuralMind is an **Intelligent Audio Description Generator** that analyzes entire audio files and automatically generates rich, human-like descriptions with ratings.

**Supported Formats**: MP3, WAV, FLAC, OGG, M4A, AAC, WMA, OPUS

## ⚡ Quick Start (5 minutes)

### 1. Setup
```bash
cd d:\Code\MusicBot
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Add an Audio File
```bash
# Copy your audio file to the samples directory
# (MP3, WAV, FLAC, OGG, M4A, etc.)
cp your_audio.mp3 data/samples/
```

### 3. Process Audio
```python
from src.core.pipeline import AuralMindPipeline

pipeline = AuralMindPipeline()
result = pipeline.process('data/samples/your_audio.mp3')

print(result['description'])
print(f"Rating: {result['rating']}/10")
```

## 📊 What You Get

```
{
  "duration": 180.5 seconds,
  "tempo": 120 BPM,
  "mood": "Energetic",
  "energy_level": 0.75,
  "description": "A high-energy electronic track with...",
  "rating": 8.2/10,
  
  "features": {
    "spectral_centroid": 2500 Hz,
    "rms_energy": 0.15,
    "zero_crossing_rate": 0.08,
    # ... 20+ more features
  },
  
  "tags": {
    "genre": "Electronic",
    "instruments": ["Synth", "Drums"],
    "valence": 0.8
  }
}
```

## 🎵 Supported Audio Formats

| Format | Extension | Use Case |
|--------|-----------|----------|
| MP3 | `.mp3` | Most common, compressed |
| WAV | `.wav` | High quality, uncompressed |
| FLAC | `.flac` | Lossless, high quality |
| OGG | `.ogg` | Open source, compressed |
| M4A | `.m4a` | Apple/iTunes format |
| AAC | `.aac` | Modern compressed format |
| WMA | `.wma` | Windows format |
| OPUS | `.opus` | Efficient, modern codec |

## 💡 Common Tasks

### Process Single File
```python
from src.core.pipeline import AuralMindPipeline

pipeline = AuralMindPipeline()
result = pipeline.process('path/to/audio.mp3')
```

### Batch Process Directory
```python
results = pipeline.batch_process('data/samples')
print(f"Processed {len(results)} files")
```

### Get Audio Info
```python
from src.utils.audio_handler import AudioHandler

handler = AudioHandler()
info = handler.get_file_info('audio.mp3')
print(f"Duration: {info['duration']:.2f}s")
```

### Extract Just Features
```python
from src.feature_extraction.extractor import FeatureExtractor

extractor = FeatureExtractor()
features = extractor.extract('audio.mp3')
print(f"Tempo: {features['tempo_bpm']} BPM")
```

## 📈 Key Features Extracted

### Temporal
- Tempo (BPM)
- Onset detection
- Zero crossing rate

### Spectral
- MFCC coefficients (13)
- Spectral centroid
- Spectral rolloff
- Mel spectrogram

### Energy
- RMS energy
- Peak amplitude
- Dynamic range

### Pitch
- Chroma features (12 pitch classes)

## 🛠️ Configuration

Edit `configs/default.yaml`:

```yaml
feature_extraction:
  sample_rate: 22050        # 22050 Hz (lower = faster)
  n_fft: 2048              # FFT window size
  hop_length: 512          # Hop size

pipeline:
  device: "cuda"           # Use "gpu" or "cpu"
  cache_features: true     # Cache results
  parallel_processing: true
```

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run quick tests only (skip slow tests)
pytest tests/ -m "not slow"

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

## 📁 Project Structure

```
AuralMind/
├── src/
│   ├── core/              # Main pipeline
│   ├── feature_extraction/# Audio analysis
│   ├── tagging/           # Semantic classification (TODO)
│   ├── generation/        # LLM description (TODO)
│   ├── evaluation/        # Quality scoring (TODO)
│   └── utils/             # Helpers
├── tests/                 # Unit tests
├── configs/               # Configuration files
├── data/
│   ├── samples/          # Your audio files here
│   └── models/           # Pre-trained models
├── examples.py            # Usage examples
└── USAGE.md              # Detailed guide
```

## 🚀 Running Examples

```bash
python examples.py
```

This demonstrates:
1. Single file processing
2. Batch processing
3. File information extraction

## ⚠️ Troubleshooting

### Error: "Unsupported format"
- Check file extension is in supported list
- Try converting to MP3: `ffmpeg -i input.wav -q:a 9 output.mp3`

### Error: "Cannot load audio file"
- Ensure FFmpeg is installed
- Check file is not corrupted
- Try with a different file

### Slow processing
- Use GPU: Set `device: "cuda"` in config
- Reduce `n_fft` parameter
- Check system RAM usage

### Out of memory
- Process shorter clips
- Reduce `n_mels` in config
- Close other applications

## 🔗 Useful Commands

```bash
# Install development tools
pip install -e ".[dev,audio]"

# Format code
black src/ tests/

# Check code quality
flake8 src/
mypy src/

# Run linter
pylint src/

# Check imports
isort src/ tests/
```

## 📚 Documentation

- **USAGE.md** - Detailed usage guide
- **CONTRIBUTING.md** - Development guidelines
- **README.md** - Full project overview

## ✨ Future Roadmap

- [ ] 🎯 Genre/mood classification
- [ ] 🤖 LLM description generation
- [ ] ⭐ Quality evaluation
- [ ] 🎵 Stem separation
- [ ] 🎤 Vocal detection
- [ ] 🌐 Web interface
- [ ] 📡 API server

## 📞 Support

- Review examples in `examples.py`
- Check `USAGE.md` for detailed guide
- See test files for code examples
- Open issues on GitHub

## 📝 License

MIT License - See LICENSE file

---

**Ready to analyze audio?** Start with:
```bash
python examples.py
```

**🎧 Made with ❤️ for music understanding and AI**
