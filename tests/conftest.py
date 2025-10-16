"""Pytest configuration."""

import pytest


@pytest.fixture
def sample_audio_path():
    """Fixture providing path to sample audio file."""
    return "data/samples/example.mp3"


@pytest.fixture
def config_path():
    """Fixture providing path to test configuration."""
    return "configs/default.yaml"
