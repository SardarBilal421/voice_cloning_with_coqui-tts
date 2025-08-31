#!/usr/bin/env python3
"""
Demo script for Voice Cloning Dashboard
This script demonstrates the basic functionality of the voice cloning system
"""

import sys
import os

# Add TTS to Python path
tts_path = os.path.join(os.path.dirname(__file__), 'TTS')
if os.path.exists(tts_path):
    sys.path.insert(0, tts_path)
else:
    print("❌ TTS library not found!")
    print("💡 Please run 'python setup.py' first to download and install the TTS library")
    sys.exit(1)

try:
    from TTS.api import TTS
    import soundfile as sf
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("💡 Please run 'python setup.py' first to install all dependencies")
    sys.exit(1)

def main():
    print("🎤 Voice Cloning Dashboard Demo")
    print("=" * 50)
    
    try:
        # Initialize TTS with XTTS model
        print("📥 Loading XTTS model...")
        tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
        print("✅ XTTS model loaded successfully!")
        
        # Demo text
        demo_text = "Hello! This is a demonstration of the voice cloning dashboard. Welcome to the future of AI-powered speech synthesis!"
        
        print(f"📝 Demo text: {demo_text}")
        print("🎤 Generating speech...")
        
        # Generate speech (this will use a default voice since no reference is provided)
        wav = tts.tts(text=demo_text, language="en")
        
        # Save the result
        output_path = "outputs/demo_output.wav"
        os.makedirs("outputs", exist_ok=True)
        sf.write(output_path, wav, 24000)
        
        print(f"✅ Demo completed!")
        print(f"📁 Output saved to: {output_path}")
        print(f"⏱️  Audio duration: {len(wav)/24000:.2f} seconds")
        
        print("\n🌐 To use the full dashboard:")
        print("   1. Run: python app.py")
        print("   2. Open: http://localhost:5000")
        print("   3. Upload your own audio files and create voice models!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Make sure you have run 'python setup.py' first to install all dependencies")

if __name__ == "__main__":
    main()
