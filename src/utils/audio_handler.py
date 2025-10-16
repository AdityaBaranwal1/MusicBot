"""Audio file handling and validation utilities."""

import logging
from pathlib import Path
from typing import Optional, Tuple

import librosa
import numpy as np

logger = logging.getLogger(__name__)

# Supported audio formats
SUPPORTED_FORMATS = {".mp3", ".wav", ".flac", ".ogg", ".m4a", ".aac", ".wma", ".opus"}


class AudioHandler:
    """Handle audio file loading, validation, and preprocessing."""

    def __init__(self, sample_rate: int = 22050):
        """Initialize audio handler.

        Args:
            sample_rate: Target sample rate for audio processing (Hz)
        """
        self.sample_rate = sample_rate
        logger.info(f"AudioHandler initialized with sample rate: {sample_rate} Hz")

    @staticmethod
    def is_supported_format(file_path: str) -> bool:
        """Check if file format is supported.

        Args:
            file_path: Path to audio file

        Returns:
            True if format is supported, False otherwise
        """
        suffix = Path(file_path).suffix.lower()
        return suffix in SUPPORTED_FORMATS

    @staticmethod
    def validate_audio_file(file_path: str) -> Tuple[bool, Optional[str]]:
        """Validate audio file exists and is supported format.

        Args:
            file_path: Path to audio file

        Returns:
            Tuple of (is_valid, error_message)
        """
        file_path = Path(file_path)

        if not file_path.exists():
            return False, f"File not found: {file_path}"

        if not file_path.is_file():
            return False, f"Path is not a file: {file_path}"

        if not AudioHandler.is_supported_format(str(file_path)):
            supported = ", ".join(sorted(SUPPORTED_FORMATS))
            return False, f"Unsupported format: {file_path.suffix}. Supported: {supported}"

        return True, None

    def load_audio(self, file_path: str, duration: Optional[float] = None) -> Tuple[np.ndarray, int]:
        """Load audio file and return audio data and sample rate.

        Args:
            file_path: Path to audio file
            duration: Maximum duration to load in seconds (None = load all)

        Returns:
            Tuple of (audio_data, sample_rate)

        Raises:
            FileNotFoundError: If file not found
            ValueError: If format not supported or audio cannot be loaded
        """
        file_path = str(file_path)
        is_valid, error_msg = self.validate_audio_file(file_path)

        if not is_valid:
            raise ValueError(error_msg)

        try:
            logger.info(f"Loading audio file: {file_path}")

            # Load audio with librosa
            y, sr = librosa.load(file_path, sr=self.sample_rate, duration=duration, mono=False)

            # Ensure mono audio
            if len(y.shape) > 1:
                y = np.mean(y, axis=0)

            logger.info(
                f"Audio loaded successfully. Duration: {len(y) / sr:.2f}s, Sample rate: {sr} Hz"
            )

            return y, sr

        except Exception as e:
            logger.error(f"Failed to load audio file: {e}")
            raise ValueError(f"Cannot load audio file: {e}")

    def get_duration(self, file_path: str) -> float:
        """Get audio file duration in seconds.

        Args:
            file_path: Path to audio file

        Returns:
            Duration in seconds

        Raises:
            ValueError: If file cannot be read
        """
        try:
            is_valid, error_msg = self.validate_audio_file(file_path)
            if not is_valid:
                raise ValueError(error_msg)

            duration = librosa.get_duration(filename=str(file_path))
            logger.debug(f"Duration of {file_path}: {duration:.2f}s")

            return duration

        except Exception as e:
            logger.error(f"Failed to get audio duration: {e}")
            raise ValueError(f"Cannot determine audio duration: {e}")

    def get_file_info(self, file_path: str) -> dict:
        """Get detailed information about audio file.

        Args:
            file_path: Path to audio file

        Returns:
            Dictionary with file information

        Raises:
            ValueError: If file cannot be read
        """
        file_path = Path(file_path)
        is_valid, error_msg = self.validate_audio_file(str(file_path))

        if not is_valid:
            raise ValueError(error_msg)

        try:
            duration = self.get_duration(str(file_path))
            y, sr = librosa.load(str(file_path), sr=None, duration=5)  # Load only 5s for info

            return {
                "file_path": str(file_path),
                "file_name": file_path.name,
                "file_size": file_path.stat().st_size,
                "format": file_path.suffix.lower(),
                "duration": duration,
                "sample_rate": sr,
                "channels": 1,  # We convert to mono
                "bit_depth": 16,  # Librosa default
            }

        except Exception as e:
            logger.error(f"Failed to get file info: {e}")
            raise ValueError(f"Cannot read file information: {e}")
