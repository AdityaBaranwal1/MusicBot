"""Example usage of AuralMind pipeline for audio analysis."""

import json
import logging
from pathlib import Path

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

from src.core.pipeline import AuralMindPipeline
from src.utils.audio_handler import SUPPORTED_FORMATS


def print_supported_formats():
    """Print supported audio formats."""
    print("\n" + "=" * 70)
    print("🎧 AuralMind - Supported Audio Formats")
    print("=" * 70)
    print("Supported formats:")
    for fmt in sorted(SUPPORTED_FORMATS):
        print(f"  • {fmt}")
    print("=" * 70 + "\n")


def example_single_file():
    """Example: Process a single audio file."""
    print("\n" + "=" * 70)
    print("📝 Example 1: Process Single Audio File")
    print("=" * 70)

    # Initialize pipeline
    pipeline = AuralMindPipeline(config_path="configs/default.yaml")

    # Example audio file path (you need to provide your own)
    # Supported: MP3, WAV, FLAC, OGG, M4A, AAC, WMA, OPUS
    audio_file = "data/samples/example.mp3"

    # Check if file exists
    if not Path(audio_file).exists():
        print(f"⚠️  Audio file not found: {audio_file}")
        print("To test, please add an audio file to data/samples/")
        print("\nExample:")
        print("  cp your_audio.mp3 data/samples/example.mp3")
        return

    try:
        # Process the entire audio file
        result = pipeline.process(audio_file)

        print(f"\n✅ Processing successful!")
        print(f"\n📊 Audio File Information:")
        print(f"  • File: {result['file_info']['file_name']}")
        print(f"  • Format: {result['file_info']['format']}")
        print(f"  • Duration: {result['duration']:.2f} seconds")
        print(f"  • Sample Rate: {result['file_info']['sample_rate']} Hz")
        print(f"  • File Size: {result['file_info']['file_size']} bytes")

        print(f"\n🎵 Extracted Features:")
        features = result["features"]
        print(f"  • Tempo: {features.get('tempo_bpm', 0):.1f} BPM")
        print(f"  • RMS Energy (mean): {features.get('rms_energy_mean', 0):.4f}")
        print(f"  • Spectral Centroid: {features.get('spectral_centroid_mean', 0):.1f} Hz")
        print(f"  • Zero Crossing Rate: {features.get('zero_crossing_rate_mean', 0):.4f}")
        print(f"  • Onset Count: {features.get('onset_count', 0)}")

        print(f"\n🏷️  Semantic Tags:")
        tags = result["tags"]
        print(f"  • Mood: {tags.get('mood', 'Unknown')}")
        print(f"  • Energy: {tags.get('energy', 0):.2f}")
        print(f"  • Instruments: {', '.join(tags.get('instruments', [])) or 'None detected'}")

        print(f"\n📄 Generated Description:")
        print(f"  {result['description']}")

        print(f"\n⭐ Overall Rating: {result['rating']:.1f}/10")

        print("\n" + "=" * 70)

    except Exception as e:
        print(f"\n❌ Error processing file: {e}")


def example_batch_process():
    """Example: Batch process multiple audio files."""
    print("\n" + "=" * 70)
    print("📝 Example 2: Batch Process Audio Directory")
    print("=" * 70)

    # Initialize pipeline
    pipeline = AuralMindPipeline(config_path="configs/default.yaml")

    # Directory with audio files
    audio_dir = "data/samples"

    if not Path(audio_dir).exists():
        print(f"⚠️  Directory not found: {audio_dir}")
        return

    try:
        # Process all audio files in directory
        results = pipeline.batch_process(audio_dir)

        if not results:
            print(f"ℹ️  No audio files found in {audio_dir}")
            return

        print(f"\n✅ Batch processing complete!")
        print(f"Processed {len(results)} files\n")

        # Show summary
        successful = sum(1 for r in results if r.get("status") == "success")
        failed = sum(1 for r in results if r.get("status") == "error")

        print(f"📊 Summary:")
        print(f"  • Successful: {successful}")
        print(f"  • Failed: {failed}")

        # Show details for each file
        for idx, result in enumerate(results, 1):
            if result["status"] == "success":
                print(f"\n  [{idx}] ✅ {result['file_info']['file_name']}")
                print(f"      Duration: {result['duration']:.2f}s | Rating: {result['rating']:.1f}/10")
            else:
                print(f"\n  [{idx}] ❌ {result['audio_path']}")
                print(f"      Error: {result['error']}")

        print("\n" + "=" * 70)

    except Exception as e:
        print(f"\n❌ Error in batch processing: {e}")


def example_get_file_info():
    """Example: Get detailed file information."""
    print("\n" + "=" * 70)
    print("📝 Example 3: Get Audio File Information")
    print("=" * 70)

    from src.utils.audio_handler import AudioHandler

    handler = AudioHandler()

    # Example file
    audio_file = "data/samples/example.mp3"

    if not Path(audio_file).exists():
        print(f"⚠️  Audio file not found: {audio_file}")
        return

    try:
        # Get file information without full processing
        info = handler.get_file_info(audio_file)

        print(f"\n📄 File Information:")
        for key, value in info.items():
            print(f"  • {key}: {value}")

        # Get duration
        duration = handler.get_duration(audio_file)
        print(f"\n⏱️  Duration: {duration:.2f} seconds")

        print("\n" + "=" * 70)

    except Exception as e:
        print(f"\n❌ Error getting file info: {e}")


def main():
    """Run all examples."""
    print("\n" + "🎧" * 35)
    print("AuralMind - Intelligent Audio Description Generator")
    print("Example Usage and Testing")
    print("🎧" * 35)

    # Show supported formats
    print_supported_formats()

    # Run examples
    print("\n📚 Running Examples:\n")

    print("1️⃣  Single File Processing")
    example_single_file()

    print("\n2️⃣  Batch Processing")
    example_batch_process()

    print("\n3️⃣  File Information")
    example_get_file_info()

    print("\n" + "=" * 70)
    print("✨ Examples complete!")
    print("=" * 70)
    print("\n💡 To use AuralMind in your own code:")
    print("""
    from src.core.pipeline import AuralMindPipeline
    
    # Initialize pipeline
    pipeline = AuralMindPipeline(config_path='configs/default.yaml')
    
    # Process an audio file
    result = pipeline.process('path/to/your/audio.mp3')
    
    # Access results
    print(result['description'])
    print(result['rating'])
    print(result['features'])
    print(result['tags'])
    """)
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
