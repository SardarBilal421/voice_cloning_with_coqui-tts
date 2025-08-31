#!/usr/bin/env python3
"""
Demo script for Voice Cloning Dashboard
This script demonstrates the basic functionality of the voice cloning system
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'TTS'))

from TTS.api import TTS
import soundfile as sf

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
        print("💡 Make sure you have installed all dependencies:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    main()
