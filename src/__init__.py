"""AuralMind - Intelligent Audio Description Generator

A multimodal AI system for automatically generating rich, human-like descriptions
of short audio clips through acoustic analysis and language generation.
"""

__version__ = "0.1.0"
__author__ = "AuralMind Team"
__license__ = "MIT"

# Core imports
from src.core.pipeline import AuralMindPipeline

__all__ = [
    "AuralMindPipeline",
]
