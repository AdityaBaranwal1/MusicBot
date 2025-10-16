# AuralMind - Copilot Custom Instructions

## Project Overview

AuralMind is an Intelligent Audio Description Generator - a multimodal AI system that automatically generates rich, human-like descriptions of short audio clips by analyzing:
- Genre and subgenre classification
- Rhythm and tempo analysis
- Instrumentation identification
- Musical transitions and structure
- Mood and emotional content
- Audio quality assessment

## Architecture Layers

1. **Feature Extraction**: Low-level acoustic signal analysis (Essentia, Librosa, Demucs, TorchCrepe)
2. **Semantic Tagging**: High-level ML classifiers (musicnn, CLAP embeddings, emotion models)
3. **Description Generation**: Fine-tuned LLM synthesis (Transformers-based)
4. **Evaluation**: Quality scoring (accuracy, coherence, richness)

## Development Workflow

### Code Organization
- `src/core/` - Main orchestration pipeline
- `src/feature_extraction/` - Audio DSP and signal processing
- `src/tagging/` - Semantic classification and tagging
- `src/generation/` - LLM-based description synthesis
- `src/evaluation/` - Quality metrics and validation
- `src/utils/` - Helper utilities and common functions
- `tests/` - Unit and integration tests
- `configs/` - YAML configuration files
- `notebooks/` - Jupyter exploration notebooks

### Key Dependencies
- **Audio**: Librosa, Essentia, Demucs, Soundfile
- **ML/DL**: PyTorch, Transformers, scikit-learn
- **Quality**: pyloudnorm, NISQA
- **Development**: pytest, black, mypy, jupyter

### Configuration
- Store model paths in `data/models/`
- Use `configs/default.yaml` for standard settings
- Environment variables in `.env` file
- Sensitive data: use `.env` (not in git)

## Code Style Guidelines

- **Language**: Python 3.9+
- **Format**: Black (line length: 100)
- **Linting**: flake8
- **Type Hints**: Enable mypy checks
- **Testing**: pytest with coverage > 80%

### Module Structure Example
```python
# Clear imports
from pathlib import Path
import logging
from typing import Dict, Optional, List

# Logging setup
logger = logging.getLogger(__name__)

# Type hints in function signatures
def process_audio(
    audio_path: str,
    config: Optional[Dict] = None
) -> Dict[str, float]:
    """Docstring with Args, Returns, Raises."""
    pass
```

## Common Development Tasks

### Running Tests
```bash
pytest tests/ -v
pytest tests/ --cov=src -m "not slow"
```

### Code Quality Checks
```bash
black src/ tests/
flake8 src/ tests/
mypy src/
```

### Creating New Features
1. Create feature branch: `git checkout -b feature/description`
2. Implement in appropriate `src/` subdirectory
3. Add tests to `tests/` with matching structure
4. Update documentation
5. Run full test suite before PR

### Working with Models
- Pre-trained models: download to `data/models/`
- Use lazy loading to avoid memory bloat
- Document model sources and versions in comments
- Track model performance metrics

## Important Notes

- All audio paths should be absolute or use `Path` objects
- Handle exceptions gracefully with informative logging
- Use configuration files (YAML) for hyperparameters
- Leverage caching where possible for repeated operations
- GPU acceleration optional but recommended for LLM inference

## Project Status

**Current Phase**: Core architecture implementation
**Next Steps**: Feature extraction module completion → Semantic tagging integration → LLM fine-tuning
