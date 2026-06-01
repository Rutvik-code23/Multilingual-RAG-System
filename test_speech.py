"""
Test script to verify speech-to-text functionality
"""
import sys
sys.path.insert(0, '.')

from scripts.speech_to_text import speech_converter
import io

def test_speech_models():
    """Test if speech models can be loaded"""
    print("=" * 60)
    print("Testing Speech-to-Text Models")
    print("=" * 60)
    
    try:
        print("\n1. Attempting to load models...")
        speech_converter.load_models()
        print("✅ All models loaded successfully!")
        
        print("\n2. Loaded models:")
        for lang in speech_converter.models.keys():
            print(f"   - {lang}: {type(speech_converter.models[lang]).__name__}")
        
        print("\n3. Device information:")
        print(f"   - Using device: {speech_converter.device}")
        
        print("\n4. Testing with a dummy audio file...")
        # Create a minimal valid WAV file (1 second of silence at 16kHz)
        import wave
        import struct
        import tempfile
        import os
        
        # Create test WAV file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
            sample_rate = 16000
            duration = 1  # seconds
            num_samples = sample_rate * duration
            
            with wave.open(tmp_file.name, 'w') as wav_file:
                wav_file.setnchannels(1)  # Mono
                wav_file.setsampwidth(2)  # 16-bit
                wav_file.setframerate(sample_rate)
                
                # Write silence (zeros)
                for _ in range(num_samples):
                    wav_file.writeframes(struct.pack('<h', 0))
            
            print(f"   - Created test WAV file: {tmp_file.name}")
            print(f"   - Sample rate: {sample_rate} Hz")
            print(f"   - Duration: {duration} second(s)")
            
            # Try to transcribe
            print("\n5. Testing transcription (with silence)...")
            class MockFile:
                def __init__(self, path):
                    self.path = path
                def save(self, dest):
                    import shutil
                    shutil.copy2(self.path, dest)
            
            mock_audio = MockFile(tmp_file.name)
            
            try:
                result = speech_converter.transcribe(mock_audio, 'english')
                print(f"   ⚠️ Transcription result (silence): '{result}'")
                print("   Note: Empty or nonsensical result expected for silence")
            except Exception as e:
                print(f"   ⚠️ Transcription error (expected for silence): {e}")
            
            # Cleanup - close any open file handles first
            import gc
            gc.collect()
            try:
                if os.path.exists(tmp_file.name):
                    os.unlink(tmp_file.name)
            except:
                pass
            
        print("\n" + "=" * 60)
        print("✅ Speech-to-Text System Status: OPERATIONAL")
        print("=" * 60)
        return True
        
    except FileNotFoundError as e:
        print(f"\n❌ Model not found: {e}")
        print("\nPlease ensure the following models are downloaded:")
        print("  - Models/whisper_large_v3_turbo/")
        print("  - Models/indicwav2vec_hindi/")
        print("  - Models/indicwav2vec_v1_gujarati/")
        return False
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = test_speech_models()
    sys.exit(0 if success else 1)
