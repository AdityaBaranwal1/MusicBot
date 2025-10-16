# AuralMind Usage Guide

## Quick Start

### Installation

1. **Clone and setup the project**:
   ```bash
   cd d:\Code\MusicBot
   python -m venv venv
   .\venv\Scripts\Activate.ps1  # Windows PowerShell
   pip install -r requirements.txt
   ```

2. **Prepare sample audio files**:
   ```bash
   # Place your audio files in the data/samples directory
   # Supported formats: MP3, WAV, FLAC, OGG, M4A, AAC, WMA, OPUS
   ```

## Supported Audio Formats

AuralMind supports the following audio formats:
- **MP3** (.mp3) - MPEG Audio
- **WAV** (.wav) - Waveform Audio File Format
- **FLAC** (.flac) - Free Lossless Audio Codec
- **OGG** (.ogg) - Ogg Vorbis
- **M4A** (.m4a) - MPEG-4 Audio
- **AAC** (.aac) - Advanced Audio Coding
- **WMA** (.wma) - Windows Media Audio
- **OPUS** (.opus) - Opus Audio Codec

## Processing Entire Audio Clips

The pipeline analyzes **the entire audio file** from start to finish, extracting comprehensive features and generating descriptions based on the complete audio content.

### Example 1: Process Single Audio File

```python
from src.core.pipeline import AuralMindPipeline

# Initialize the pipeline
pipeline = AuralMindPipeline(config_path='configs/default.yaml')

# Process an MP3 file
result = pipeline.process('data/samples/song.mp3')

# Access the results
print(f"Description: {result['description']}")
print(f"Rating: {result['rating']}/10")
print(f"Duration: {result['duration']:.2f} seconds")

# Get detailed features
features = result['features']
print(f"Tempo: {features['tempo_bpm']:.1f} BPM")
print(f"RMS Energy: {features['rms_energy_mean']:.4f}")
print(f"Spectral Centroid: {features['spectral_centroid_mean']:.1f} Hz")

# Get semantic tags
tags = result['tags']
print(f"Mood: {tags['mood']}")
print(f"Energy Level: {tags['energy']:.2f}")
```

### Example 2: Batch Process Multiple Files

```python
from src.core.pipeline import AuralMindPipeline
import json

pipeline = AuralMindPipeline()

# Process all audio files in a directory
results = pipeline.batch_process('data/samples')

# Save results to JSON
with open('analysis_results.json', 'w') as f:
    json.dump(results, f, indent=2)

# Print summary
successful = sum(1 for r in results if r['status'] == 'success')
print(f"Processed {len(results)} files, {successful} successful")
```

### Example 3: Get File Information

```python
from src.utils.audio_handler import AudioHandler

handler = AudioHandler(sample_rate=22050)

# Get file information
info = handler.get_file_info('data/samples/song.mp3')
print(f"Duration: {info['duration']:.2f} seconds")
print(f"Format: {info['format']}")
print(f"Sample Rate: {info['sample_rate']} Hz")

# Get just duration
duration = handler.get_duration('data/samples/song.mp3')
print(f"Total duration: {duration:.2f}s")

# Validate audio file
is_valid, error_msg = AudioHandler.validate_audio_file('data/samples/song.mp3')
if is_valid:
    print("✅ Audio file is valid")
else:
    print(f"❌ Error: {error_msg}")
```

## Extracted Features

When processing an audio file, AuralMind extracts the following comprehensive features:

### Temporal Features
- **tempo_bpm**: Estimated tempo in beats per minute
- **onset_count**: Number of detected note/beat onsets
- **onset_strength_mean/std**: Energy of onsets
- **zero_crossing_rate_mean/std**: Rate of sign changes in audio signal

### Spectral Features
- **mfcc_mean/std**: Mel-Frequency Cepstral Coefficients (13 coefficients)
- **spectral_centroid_mean/std**: Center of mass of spectrum (Hz)
- **spectral_rolloff_mean/std**: Frequency below which 85% of energy is concentrated
- **mel_spectrogram_mean/std**: Mel-scaled power spectrogram

### Energy Features
- **rms_energy_mean/std/max**: Root Mean Square energy statistics
- **peak_amplitude**: Maximum amplitude in signal
- **dynamic_range_db**: Approximate dynamic range in decibels

### Chroma Features
- **chroma_mean/std**: Pitch class distribution (12 values for each semitone)

## Output Structure

```python
result = {
    'status': 'success',
    'audio_path': 'data/samples/song.mp3',
    'file_info': {
        'file_path': '...',
        'file_name': 'song.mp3',
        'file_size': 5242880,
        'format': '.mp3',
        'duration': 180.5,
        'sample_rate': 22050,
        'channels': 1,
        'bit_depth': 16,
    },
    'duration': 180.5,
    'features': {
        'tempo_bpm': 120.0,
        'onset_count': 240,
        'rms_energy_mean': 0.15,
        'spectral_centroid_mean': 2500.0,
        # ... many more features
    },
    'tags': {
        'genre': 'Unknown',
        'mood': 'Neutral',
        'energy': 0.15,
        'instruments': [],
        # ... more tags
    },
    'description': 'Generated audio description...',
    'rating': 7.5,
    'metrics': {
        'accuracy': 0.0,
        'coherence': 0.0,
        'richness': 0.0,
        'overall': 0.0,
    },
    'metadata': {
        'analyzed_duration': 180.5,
    }
}
```

## Configuration

The pipeline uses `configs/default.yaml` for settings. Key configurations:

```yaml
feature_extraction:
  sample_rate: 22050          # Audio sample rate
  n_fft: 2048                 # FFT window size
  hop_length: 512             # Hop length for STFT
  n_mels: 128                 # Number of mel frequency bins
  n_mfcc: 13                  # Number of MFCC coefficients

pipeline:
  device: "cuda"              # Use "cuda" for GPU or "cpu" for CPU
  cache_features: true        # Cache extracted features
  parallel_processing: true   # Enable parallel processing
```

## Running Examples

Run the included examples:

```bash
python examples.py
```

This will:
1. Show all supported audio formats
2. Process a single audio file
3. Batch process a directory
4. Extract file information

## Error Handling

```python
from src.core.pipeline import AuralMindPipeline

pipeline = AuralMindPipeline()

try:
    result = pipeline.process('data/samples/song.mp3')
    print("✅ Processing successful")
except FileNotFoundError as e:
    print(f"❌ File error: {e}")
except ValueError as e:
    print(f"❌ Invalid audio: {e}")
except Exception as e:
    print(f"❌ Processing error: {e}")
```

## Performance Notes

- **Single file**: ~2-5 seconds per 30-second clip (CPU)
- **Full duration**: Scales linearly with audio duration
- **GPU acceleration**: 2-3x faster with CUDA-capable GPU
- **Memory usage**: ~1-2 GB for feature extraction

## Troubleshooting

### Audio file not recognized
- Check file format is in the supported list
- Ensure file path is correct
- Try converting to MP3 or WAV

### Out of memory
- Reduce sample rate in config
- Process shorter clips
- Enable GPU acceleration

### Slow processing
- Enable GPU in config (`device: "cuda"`)
- Reduce `n_fft` or `n_mels` parameters
- Process in batch with parallel workers

## Next Steps

The system is currently extracting comprehensive audio features. Upcoming features:
- 🔄 Semantic tagging (genre, mood, instruments)
- 🤖 LLM-based description generation
- ⭐ Quality evaluation and scoring
- 🎵 Stem separation analysis
- 🎤 Vocal detection and analysis

## Support

For issues or questions:
1. Check the README.md for general information
2. Review CONTRIBUTING.md for development guidelines
3. Check logs for detailed error messages
4. Open an issue on GitHub

---

**Made with ❤️ for music understanding and AI**
