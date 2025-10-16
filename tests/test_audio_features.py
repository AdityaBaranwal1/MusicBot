"""Tests for audio handler and feature extraction."""

import pytest
from pathlib import Path
from src.utils.audio_handler import AudioHandler, SUPPORTED_FORMATS
from src.feature_extraction.extractor import FeatureExtractor


class TestAudioHandler:
    """Test suite for AudioHandler."""

    def test_supported_formats(self):
        """Test supported audio formats are defined."""
        assert len(SUPPORTED_FORMATS) > 0
        assert ".mp3" in SUPPORTED_FORMATS
        assert ".wav" in SUPPORTED_FORMATS
        assert ".flac" in SUPPORTED_FORMATS
        assert ".m4a" in SUPPORTED_FORMATS

    def test_is_supported_format(self):
        """Test format checking."""
        assert AudioHandler.is_supported_format("song.mp3")
        assert AudioHandler.is_supported_format("audio.wav")
        assert not AudioHandler.is_supported_format("video.mp4")
        assert not AudioHandler.is_supported_format("image.png")

    def test_validate_nonexistent_file(self):
        """Test validation of non-existent file."""
        is_valid, error_msg = AudioHandler.validate_audio_file("nonexistent.mp3")
        assert not is_valid
        assert "not found" in error_msg.lower()

    def test_validate_unsupported_format(self):
        """Test validation of unsupported format."""
        # Create a temp file with unsupported extension
        test_file = Path("test_file.xyz")
        test_file.touch()
        try:
            is_valid, error_msg = AudioHandler.validate_audio_file(str(test_file))
            assert not is_valid
            assert "unsupported" in error_msg.lower()
        finally:
            test_file.unlink()

    def test_audio_handler_initialization(self):
        """Test AudioHandler initialization."""
        handler = AudioHandler(sample_rate=44100)
        assert handler.sample_rate == 44100

    def test_default_sample_rate(self):
        """Test default sample rate."""
        handler = AudioHandler()
        assert handler.sample_rate == 22050


class TestFeatureExtractor:
    """Test suite for FeatureExtractor."""

    def test_feature_extractor_initialization(self):
        """Test FeatureExtractor initialization."""
        extractor = FeatureExtractor()
        assert extractor.sample_rate == 22050
        assert extractor.n_fft == 2048
        assert extractor.hop_length == 512

    def test_feature_extractor_with_config(self):
        """Test FeatureExtractor with custom config."""
        from src.core.config import Config

        config = Config()
        extractor = FeatureExtractor(config)
        assert extractor.config is not None


class TestPipeline:
    """Test suite for AuralMindPipeline."""

    def test_pipeline_initialization(self):
        """Test pipeline initialization."""
        from src.core.pipeline import AuralMindPipeline

        pipeline = AuralMindPipeline()
        assert pipeline.config is not None
        assert pipeline.audio_handler is not None
        assert pipeline.feature_extractor is not None

    def test_pipeline_process_nonexistent_file(self):
        """Test pipeline error handling for non-existent file."""
        from src.core.pipeline import AuralMindPipeline

        pipeline = AuralMindPipeline()

        with pytest.raises(FileNotFoundError):
            pipeline.process("nonexistent_audio.mp3")

    def test_pipeline_batch_process_invalid_dir(self):
        """Test pipeline error handling for invalid directory."""
        from src.core.pipeline import AuralMindPipeline

        pipeline = AuralMindPipeline()

        with pytest.raises(NotADirectoryError):
            pipeline.batch_process("nonexistent_directory")


# Example minimal integration test
class TestIntegration:
    """Integration tests with sample data."""

    @pytest.mark.slow
    def test_full_pipeline_with_sample(self):
        """Test full pipeline with sample audio file.
        
        This test requires a sample audio file.
        Run with: pytest -m "not slow" to skip.
        """
        sample_path = Path("data/samples/example.mp3")

        if not sample_path.exists():
            pytest.skip("Sample audio file not found")

        from src.core.pipeline import AuralMindPipeline

        pipeline = AuralMindPipeline()
        result = pipeline.process(str(sample_path))

        assert result["status"] == "success"
        assert result["duration"] > 0
        assert "features" in result
        assert "description" in result
        assert "rating" in result
