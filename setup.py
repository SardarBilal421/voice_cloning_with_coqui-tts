#!/usr/bin/env python3
"""
Setup script for Voice Cloning Dashboard
This script downloads the Coqui TTS library and installs all required dependencies
"""

import os
import sys
import subprocess
import shutil
import urllib.request
import zipfile
from pathlib import Path

def print_status(message):
    """Print a formatted status message"""
    print(f"🔄 {message}")

def print_success(message):
    """Print a formatted success message"""
    print(f"✅ {message}")

def print_error(message):
    """Print a formatted error message"""
    print(f"❌ {message}")

def run_command(command, description):
    """Run a command and handle errors"""
    print_status(description)
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print_success(f"{description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"{description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def download_tts_library():
    """Download the Coqui TTS library from GitHub"""
    print_status("Downloading Coqui TTS library...")
    
    # TTS repository URL
    tts_url = "https://github.com/coqui-ai/TTS/archive/refs/heads/dev.zip"
    zip_path = "TTS.zip"
    
    try:
        # Download the zip file
        print_status("Downloading TTS repository...")
        urllib.request.urlretrieve(tts_url, zip_path)
        print_success("Download completed")
        
        # Extract the zip file
        print_status("Extracting TTS library...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(".")
        
        # Rename the extracted folder to TTS
        extracted_folder = None
        for item in os.listdir("."):
            if item.startswith("TTS-"):
                extracted_folder = item
                break
        
        if extracted_folder:
            if os.path.exists("TTS"):
                shutil.rmtree("TTS")
            os.rename(extracted_folder, "TTS")
            print_success("TTS library extracted successfully")
        else:
            print_error("Could not find extracted TTS folder")
            return False
        
        # Clean up the zip file
        os.remove(zip_path)
        print_success("Setup files cleaned up")
        
        return True
        
    except Exception as e:
        print_error(f"Failed to download TTS library: {e}")
        return False

def install_dependencies():
    """Install all required Python dependencies"""
    print_status("Installing Python dependencies...")
    
    # Core dependencies
    dependencies = [
        "torch==2.0.1",
        "torchaudio==2.0.1",
        "soundfile==0.12.1",
        "librosa==0.10.1",
        "scipy==1.11.1",
        "numpy==1.24.3",
        "Flask==2.3.3",
        "Werkzeug==2.3.7",
        "coqpit==0.0.20",
        "trainer==0.0.40",
        "tqdm==4.66.1",
        "pyyaml==6.0.1",
        "fsspec==2023.9.2",
        "aiohttp==3.8.6",
        "transformers==4.35.0",
        "tokenizers==0.14.1",
        "huggingface-hub==0.19.4",
        "einops==0.7.0",
        "spacy==3.7.2",
        "gruut[de,es,fr]==2.2.3",
        "jieba==0.42.1",
        "pypinyin==0.49.0",
        "hangul_romanize==0.1.1",
        "bangla==0.1.0"
    ]
    
    for dep in dependencies:
        if not run_command(f"pip install {dep}", f"Installing {dep}"):
            return False
    
    return True

def install_tts_dependencies():
    """Install TTS-specific dependencies"""
    print_status("Installing TTS library dependencies...")
    
    # Change to TTS directory and install
    if os.path.exists("TTS"):
        os.chdir("TTS")
        
        # Install TTS in development mode
        if not run_command("pip install -e .", "Installing TTS library"):
            os.chdir("..")
            return False
        
        os.chdir("..")
        return True
    else:
        print_error("TTS directory not found")
        return False

def create_directories():
    """Create necessary directories"""
    print_status("Creating project directories...")
    
    directories = ["uploads", "outputs", "voice_models"]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print_success(f"Created directory: {directory}")
    
    return True

def setup_environment():
    """Set up environment variables"""
    print_status("Setting up environment...")
    
    # Create a .env file with PYTHONPATH
    env_content = f"""# Voice Cloning Dashboard Environment Variables
PYTHONPATH={os.path.abspath('.')}
FLASK_APP=app.py
FLASK_ENV=development
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print_success("Environment file created")
    return True

def main():
    """Main setup function"""
    print("🎤 Voice Cloning Dashboard Setup")
    print("=" * 50)
    print("This script will:")
    print("1. Download the Coqui TTS library")
    print("2. Install all required dependencies")
    print("3. Set up the project structure")
    print("4. Configure environment variables")
    print()
    
    # Check Python version
    if sys.version_info < (3, 9) or sys.version_info >= (3, 12):
        print_error("Python 3.9-3.11 is required. Current version: " + sys.version)
        return False
    
    print_success(f"Python version check passed: {sys.version}")
    
    # Create directories
    if not create_directories():
        return False
    
    # Download TTS library
    if not download_tts_library():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Install TTS library
    if not install_tts_dependencies():
        return False
    
    # Setup environment
    if not setup_environment():
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Run the demo: python demo.py")
    print("2. Start the dashboard: python app.py")
    print("3. Open your browser: http://localhost:5000")
    print("\n📚 For more information, see README.md")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
