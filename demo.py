#!/usr/bin/env python3
"""
AuralMind Demo - Simple demonstration of audio analysis capabilities.

This script shows how to use AuralMind to analyze MP3s and other audio files.
"""

import sys
from pathlib import Path


def print_banner():
    """Print welcome banner."""
    print("\n" + "=" * 80)
    print("🎧 " + " " * 76 + "🎧")
    print("🎧 " + "AuralMind - Intelligent Audio Description Generator".center(76) + " 🎧")
    print("🎧 " + " " * 76 + "🎧")
    print("=" * 80 + "\n")


def print_supported_formats():
    """Print supported audio formats."""
    from src.utils.audio_handler import SUPPORTED_FORMATS

    print("📋 Supported Audio Formats:")
    print("-" * 40)
    for fmt in sorted(SUPPORTED_FORMATS):
        print(f"  ✓ {fmt.upper().strip('.'):<8} {fmt}")
    print("-" * 40 + "\n")


def demo_single_file():
    """Demonstrate single file processing."""
    print("=" * 80)
    print("DEMO 1: Process a Single Audio File")
    print("=" * 80)

    from src.core.pipeline import AuralMindPipeline

    # Create pipeline
    print("\n1️⃣  Initializing AuralMind Pipeline...")
    pipeline = AuralMindPipeline(config_path="configs/default.yaml")
    print("   ✅ Pipeline ready\n")

    # Check for sample file
    sample_path = Path("data/samples")
    audio_files = list(sample_path.glob("*.*"))
    supported_audio = [f for f in audio_files if f.suffix.lower() in {".mp3", ".wav", ".flac", ".ogg", ".m4a"}]

    if not supported_audio:
        print("⚠️  No audio files found in data/samples/")
        print("   Please add an audio file (MP3, WAV, FLAC, etc.)")
        print("   Example: cp your_music.mp3 data/samples/\n")
        return

    audio_file = supported_audio[0]
    print(f"2️⃣  Processing: {audio_file.name}")
    print(f"   Path: {audio_file}\n")

    try:
        # Process the audio file
        print("   Analyzing full audio clip...")
        result = pipeline.process(str(audio_file))

        if result["status"] == "success":
            print("   ✅ Analysis complete!\n")

            # Display results
            print("📊 Results:")
            print("-" * 80)
            print(f"  File Duration:     {result['duration']:.2f} seconds")
            print(f"  File Format:       {result['file_info']['format']}")
            print(f"  Sample Rate:       {result['file_info']['sample_rate']} Hz")

            features = result["features"]
            print(f"\n  Tempo:             {features.get('tempo_bpm', 0):.1f} BPM")
            print(f"  RMS Energy:        {features.get('rms_energy_mean', 0):.4f}")
            print(f"  Spectral Center:   {features.get('spectral_centroid_mean', 0):.0f} Hz")
            print(f"  Zero Crossing:     {features.get('zero_crossing_rate_mean', 0):.4f}")

            print(f"\n  Generated Rating:  {result['rating']:.1f} / 10.0 ⭐")

            print(f"\n  Description:")
            print(f"  {result['description']}")
            print("-" * 80)
        else:
            print(f"   ❌ Error: {result.get('error', 'Unknown error')}")

    except Exception as e:
        print(f"   ❌ Error: {e}\n")


def demo_file_validation():
    """Demonstrate file validation."""
    print("\n" + "=" * 80)
    print("DEMO 2: Audio File Validation")
    print("=" * 80)

    from src.utils.audio_handler import AudioHandler

    handler = AudioHandler()

    test_files = [
        ("valid_audio.mp3", True),
        ("music.wav", True),
        ("song.flac", True),
        ("video.mp4", False),
        ("image.jpg", False),
        ("nonexistent.mp3", False),
    ]

    print("\n🔍 Validating file formats:\n")

    for filename, should_be_supported in test_files:
        is_supported = AudioHandler.is_supported_format(filename)
        exists = Path(filename).exists()

        status = "✓" if (is_supported or not should_be_supported) else "✗"
        support_text = "✅ Supported" if is_supported else "❌ Not supported"
        exists_text = "(exists)" if exists else "(not found)"

        print(f"  {status} {filename:<20} {support_text:<20} {exists_text}")

    print("\n" + "-" * 80)


def demo_batch_processing():
    """Demonstrate batch processing."""
    print("\n" + "=" * 80)
    print("DEMO 3: Batch Processing Directory")
    print("=" * 80)

    from src.core.pipeline import AuralMindPipeline
    import json

    sample_path = Path("data/samples")

    if not sample_path.exists():
        print(f"\n⚠️  Directory not found: {sample_path}")
        print("   Create it with: mkdir data/samples\n")
        return

    audio_files = list(sample_path.glob("*.*"))
    if not audio_files:
        print(f"\n⚠️  No files found in {sample_path}")
        print("   Add audio files to get started\n")
        return

    print(f"\n📂 Directory: {sample_path}")
    print(f"   Found {len(audio_files)} files")

    supported_audio = [f for f in audio_files if f.suffix.lower() in {".mp3", ".wav", ".flac", ".ogg", ".m4a"}]
    print(f"   Audio files: {len(supported_audio)}")

    if supported_audio:
        print(f"\n   Files to process:")
        for f in supported_audio[:5]:
            print(f"     • {f.name}")
        if len(supported_audio) > 5:
            print(f"     ... and {len(supported_audio) - 5} more")

    print("\n💡 To batch process:")
    print("   pipeline = AuralMindPipeline()")
    print("   results = pipeline.batch_process('data/samples')")
    print()


def print_quick_tips():
    """Print quick tips and next steps."""
    print("\n" + "=" * 80)
    print("💡 Quick Tips")
    print("=" * 80)

    tips = [
        ("Process a single file", "python -c \"from src.core.pipeline import AuralMindPipeline; pipeline = AuralMindPipeline(); result = pipeline.process('data/samples/song.mp3')\""),
        ("Run examples", "python examples.py"),
        ("Run tests", "pytest tests/ -v"),
        ("Check format support", "python -c \"from src.utils.audio_handler import SUPPORTED_FORMATS; print(SUPPORTED_FORMATS)\""),
        ("View documentation", "open USAGE.md  # or: cat USAGE.md"),
    ]

    for idx, (tip, command) in enumerate(tips, 1):
        print(f"\n{idx}. {tip}")
        print(f"   {command}")

    print("\n" + "-" * 80)


def main():
    """Run demonstrations."""
    print_banner()

    # Show what's supported
    print_supported_formats()

    # Run demos
    try:
        demo_single_file()
    except Exception as e:
        print(f"Demo 1 error: {e}\n")

    try:
        demo_file_validation()
    except Exception as e:
        print(f"Demo 2 error: {e}\n")

    try:
        demo_batch_processing()
    except Exception as e:
        print(f"Demo 3 error: {e}\n")

    # Print tips
    print_quick_tips()

    print("\n" + "=" * 80)
    print("✨ Ready to analyze audio!")
    print("=" * 80)
    print("\n📚 Documentation:")
    print("   • QUICKSTART.md  - Quick reference")
    print("   • USAGE.md       - Detailed guide")
    print("   • examples.py    - Full examples")
    print("\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
