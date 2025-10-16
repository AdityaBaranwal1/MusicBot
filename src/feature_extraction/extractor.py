"""Low-level audio feature extraction using Librosa and audio analysis.

Extracts:
- Temporal features (tempo, beat tracking, onset detection)
- Spectral features (MFCC, spectral centroids, chroma)
- Loudness and dynamics (RMS energy, dynamic range)
- Zero crossing rate and spectral characteristics
"""

import logging
from typing import Any, Dict, Optional

import librosa
import numpy as np

from src.utils.audio_handler import AudioHandler

logger = logging.getLogger(__name__)


class FeatureExtractor:
    """Extract low-level acoustic features from audio files.

    Uses:
    - Librosa: Temporal, spectral, and chroma features
    - NumPy: Statistical analysis and aggregation
    """

    def __init__(self, config: Optional[Any] = None):
        """Initialize feature extractor.

        Args:
            config: Configuration object with extraction settings
        """
        self.config = config
        self.audio_handler = AudioHandler()
        self.sample_rate = config.get("feature_extraction.sample_rate", 22050) if config else 22050
        self.n_fft = config.get("feature_extraction.n_fft", 2048) if config else 2048
        self.hop_length = config.get("feature_extraction.hop_length", 512) if config else 512
        self.n_mels = config.get("feature_extraction.n_mels", 128) if config else 128
        self.n_mfcc = config.get("feature_extraction.n_mfcc", 13) if config else 13
        logger.info("FeatureExtractor initialized")

    def extract(self, audio_path: str) -> Dict[str, Any]:
        """Extract all features from entire audio file.

        Args:
            audio_path: Path to audio file

        Returns:
            Dictionary of extracted features with statistics

        Raises:
            ValueError: If audio cannot be loaded
        """
        logger.info(f"Extracting features from {audio_path}")

        try:
            # Load audio
            y, sr = self.audio_handler.load_audio(audio_path)
            duration = len(y) / sr

            features = {
                "file_path": audio_path,
                "duration": duration,
                "sample_rate": sr,
            }

            # Temporal features
            features.update(self._extract_temporal_features(y, sr))

            # Spectral features
            features.update(self._extract_spectral_features(y, sr))

            # Energy and dynamics
            features.update(self._extract_energy_features(y, sr))

            # Chroma features
            features.update(self._extract_chroma_features(y, sr))

            logger.info(f"Feature extraction complete: {len(features)} features extracted")
            return features

        except Exception as e:
            logger.error(f"Feature extraction failed: {e}")
            raise

    def _extract_temporal_features(self, y: np.ndarray, sr: int) -> Dict[str, Any]:
        """Extract temporal features (tempo, onsets, etc.).

        Args:
            y: Audio time series
            sr: Sample rate

        Returns:
            Dictionary of temporal features
        """
        try:
            # Tempo and beat tracking
            onset_env = librosa.onset.onset_strength(y=y, sr=sr)
            temps = librosa.feature.tempo(y=y, sr=sr)
            tempo = float(temps[0]) if len(temps) > 0 else 0.0

            # Onset detection
            onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")
            onset_count = len(onsets)

            # Zero crossing rate
            zcr = librosa.feature.zero_crossing_rate(y)[0]
            zcr_mean = float(np.mean(zcr))
            zcr_std = float(np.std(zcr))

            return {
                "tempo_bpm": tempo,
                "onset_count": onset_count,
                "onset_strength_mean": float(np.mean(onset_env)),
                "onset_strength_std": float(np.std(onset_env)),
                "zero_crossing_rate_mean": zcr_mean,
                "zero_crossing_rate_std": zcr_std,
            }

        except Exception as e:
            logger.warning(f"Temporal feature extraction failed: {e}")
            return {
                "tempo_bpm": 0.0,
                "onset_count": 0,
                "onset_strength_mean": 0.0,
                "onset_strength_std": 0.0,
                "zero_crossing_rate_mean": 0.0,
                "zero_crossing_rate_std": 0.0,
            }

    def _extract_spectral_features(self, y: np.ndarray, sr: int) -> Dict[str, Any]:
        """Extract spectral features (MFCC, spectral centroids, etc.).

        Args:
            y: Audio time series
            sr: Sample rate

        Returns:
            Dictionary of spectral features
        """
        try:
            # MFCC
            mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=self.n_mfcc, n_fft=self.n_fft)
            mfcc_mean = np.mean(mfcc, axis=1).tolist()
            mfcc_std = np.std(mfcc, axis=1).tolist()

            # Spectral centroid
            spec_cent = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
            spec_cent_mean = float(np.mean(spec_cent))
            spec_cent_std = float(np.std(spec_cent))

            # Spectral rolloff
            spec_rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)[0]
            spec_rolloff_mean = float(np.mean(spec_rolloff))
            spec_rolloff_std = float(np.std(spec_rolloff))

            # Mel spectrogram
            S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=self.n_mels, n_fft=self.n_fft)
            S_db = librosa.power_to_db(S, ref=np.max)
            mel_mean = float(np.mean(S_db))
            mel_std = float(np.std(S_db))

            return {
                "mfcc_mean": mfcc_mean,
                "mfcc_std": mfcc_std,
                "spectral_centroid_mean": spec_cent_mean,
                "spectral_centroid_std": spec_cent_std,
                "spectral_rolloff_mean": spec_rolloff_mean,
                "spectral_rolloff_std": spec_rolloff_std,
                "mel_spectrogram_mean": mel_mean,
                "mel_spectrogram_std": mel_std,
            }

        except Exception as e:
            logger.warning(f"Spectral feature extraction failed: {e}")
            return {
                "mfcc_mean": [0.0] * self.n_mfcc,
                "mfcc_std": [0.0] * self.n_mfcc,
                "spectral_centroid_mean": 0.0,
                "spectral_centroid_std": 0.0,
                "spectral_rolloff_mean": 0.0,
                "spectral_rolloff_std": 0.0,
                "mel_spectrogram_mean": 0.0,
                "mel_spectrogram_std": 0.0,
            }

    def _extract_energy_features(self, y: np.ndarray, sr: int) -> Dict[str, Any]:
        """Extract energy and dynamics features.

        Args:
            y: Audio time series
            sr: Sample rate

        Returns:
            Dictionary of energy features
        """
        try:
            # RMS energy
            S = librosa.feature.melspectrogram(y=y, sr=sr, n_fft=self.n_fft, hop_length=self.hop_length)
            rms = librosa.feature.rms(S=S)[0]
            rms_mean = float(np.mean(rms))
            rms_std = float(np.std(rms))
            rms_max = float(np.max(rms))

            # Peak amplitude
            peak_amplitude = float(np.max(np.abs(y)))

            # Dynamic range (approximation)
            dynamic_range = float(20 * np.log10(peak_amplitude + 1e-10))

            return {
                "rms_energy_mean": rms_mean,
                "rms_energy_std": rms_std,
                "rms_energy_max": rms_max,
                "peak_amplitude": peak_amplitude,
                "dynamic_range_db": dynamic_range,
            }

        except Exception as e:
            logger.warning(f"Energy feature extraction failed: {e}")
            return {
                "rms_energy_mean": 0.0,
                "rms_energy_std": 0.0,
                "rms_energy_max": 0.0,
                "peak_amplitude": 0.0,
                "dynamic_range_db": 0.0,
            }

    def _extract_chroma_features(self, y: np.ndarray, sr: int) -> Dict[str, Any]:
        """Extract chroma (pitch class) features.

        Args:
            y: Audio time series
            sr: Sample rate

        Returns:
            Dictionary of chroma features
        """
        try:
            # Chroma energy normalized
            chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
            chroma_mean = np.mean(chroma, axis=1).tolist()
            chroma_std = np.std(chroma, axis=1).tolist()

            return {
                "chroma_mean": chroma_mean,
                "chroma_std": chroma_std,
            }

        except Exception as e:
            logger.warning(f"Chroma feature extraction failed: {e}")
            return {
                "chroma_mean": [0.0] * 12,
                "chroma_std": [0.0] * 12,
            }
