#!/usr/bin/env python3
"""
Voice Cloning Dashboard
A web interface for uploading audio files, training voice models, and generating cloned speech
"""

import os
import sys
import json
import time
import uuid
from datetime import datetime
from pathlib import Path

# Add TTS to Python path
tts_path = os.path.join(os.path.dirname(__file__), 'TTS')
if os.path.exists(tts_path):
    sys.path.insert(0, tts_path)
else:
    print("❌ TTS library not found!")
    print("💡 Please run 'python setup.py' first to download and install the TTS library")
    sys.exit(1)

try:
    from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for, flash
    from werkzeug.utils import secure_filename
    import soundfile as sf
    from TTS.api import TTS
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("💡 Please run 'python setup.py' first to install all dependencies")
    sys.exit(1)

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size

# Configuration
UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
MODELS_FOLDER = 'voice_models'
ALLOWED_EXTENSIONS = {'wav', 'mp3', 'm4a', 'flac', 'ogg'}

# Create directories
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(MODELS_FOLDER, exist_ok=True)

# Global TTS instance
tts_instance = None
current_model = None

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def load_voice_models():
    """Load existing voice models from database"""
    models_file = os.path.join(MODELS_FOLDER, 'models_database.json')
    if os.path.exists(models_file):
        try:
            with open(models_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_voice_models(models):
    """Save voice models to database"""
    models_file = os.path.join(MODELS_FOLDER, 'models_database.json')
    with open(models_file, 'w', encoding='utf-8') as f:
        json.dump(models, f, indent=2, ensure_ascii=False)

def create_voice_model(name, audio_path, description=""):
    """Create a new voice model"""
    models = load_voice_models()
    
    # Generate unique model ID
    model_id = f"model_{int(time.time())}"
    
    # Create model folder
    model_folder = os.path.join(MODELS_FOLDER, model_id)
    os.makedirs(model_folder, exist_ok=True)
    
    # Copy audio file to model folder
    audio_filename = os.path.basename(audio_path)
    model_audio_path = os.path.join(model_folder, audio_filename)
    
    # Actually copy the file
    import shutil
    try:
        shutil.copy2(audio_path, model_audio_path)
        print(f"✅ Copied {audio_path} to {model_audio_path}")
    except Exception as e:
        print(f"❌ Error copying file: {e}")
        raise e
    
    # Verify file was copied
    if not os.path.exists(model_audio_path):
        raise Exception(f"Failed to copy audio file to {model_audio_path}")
    
    # Get file info
    file_size = os.path.getsize(audio_path)
    file_size_mb = file_size / (1024 * 1024)
    
    # Create model info
    model_info = {
        "id": model_id,
        "name": name,
        "description": description,
        "audio_file": audio_filename,
        "audio_path": model_audio_path,
        "file_size_mb": round(file_size_mb, 2),
        "created_at": datetime.now().isoformat(),
        "last_used": None,
        "usage_count": 0
    }
    
    # Add to models database
    models[model_id] = model_info
    
    # Save database
    save_voice_models(models)
    
    print(f"✅ Created voice model: {name} (ID: {model_id})")
    return model_id

def initialize_tts():
    """Initialize TTS with XTTS model for voice cloning"""
    global tts_instance
    if tts_instance is None:
        try:
            tts_instance = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
            return True
        except Exception as e:
            print(f"Error initializing TTS: {e}")
            return False
    return True

@app.route('/')
def index():
    """Main dashboard page"""
    models = load_voice_models()
    return render_template('dashboard.html', models=models)

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and create voice model"""
    if 'audio_file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['audio_file']
    name = request.form.get('model_name', 'Untitled Model')
    description = request.form.get('description', '')
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Allowed: wav, mp3, m4a, flac, ogg'}), 400
    
    try:
        # Save uploaded file
        filename = secure_filename(file.filename)
        timestamp = int(time.time())
        filename = f"{timestamp}_{filename}"
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)
        
        # Create voice model
        model_id = create_voice_model(name, file_path, description)
        
        return jsonify({
            'success': True,
            'model_id': model_id,
            'message': f'Voice model "{name}" created successfully!'
        })
        
    except Exception as e:
        return jsonify({'error': f'Error processing file: {str(e)}'}), 500

@app.route('/generate', methods=['POST'])
def generate_speech():
    """Generate cloned speech from text"""
    data = request.get_json()
    text = data.get('text', '').strip()
    model_id = data.get('model_id')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    if not model_id:
        return jsonify({'error': 'No model selected'}), 400
    
    try:
        # Initialize TTS if needed
        if not initialize_tts():
            return jsonify({'error': 'Failed to initialize TTS system'}), 500
        
        # Get model info
        models = load_voice_models()
        if model_id not in models:
            return jsonify({'error': f'Model not found: {model_id}. Available models: {list(models.keys())}'}), 404
        
        model_info = models[model_id]
        reference_audio = model_info['audio_path']
        
        # Check if audio file exists
        if not os.path.exists(reference_audio):
            return jsonify({'error': f'Audio file not found: {reference_audio}. Model folder contents: {os.listdir(os.path.dirname(reference_audio)) if os.path.exists(os.path.dirname(reference_audio)) else "Folder does not exist"}'}), 404
        
        print(f"Generating speech with model: {model_id}")
        print(f"Reference audio: {reference_audio}")
        print(f"Text: {text}")
        
        # Generate speech
        wav = tts_instance.tts(
            text=text,
            speaker_wav=reference_audio,
            language="en"
        )
        
        # Save output
        output_filename = f"cloned_speech_{int(time.time())}.wav"
        output_path = os.path.join(OUTPUT_FOLDER, output_filename)
        sf.write(output_path, wav, 24000)
        
        # Update model usage
        models[model_id]['last_used'] = datetime.now().isoformat()
        models[model_id]['usage_count'] += 1
        save_voice_models(models)
        
        return jsonify({
            'success': True,
            'audio_file': output_filename,
            'duration': len(wav) / 24000,
            'message': 'Speech generated successfully!'
        })
        
    except Exception as e:
        import traceback
        print(f"Error generating speech: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        return jsonify({'error': f'Error generating speech: {str(e)}'}), 500

@app.route('/audio/<filename>')
def serve_audio(filename):
    """Serve generated audio files"""
    return send_file(os.path.join(OUTPUT_FOLDER, filename))

@app.route('/models')
def get_models():
    """Get list of voice models"""
    models = load_voice_models()
    return jsonify(models)

@app.route('/delete_model/<model_id>', methods=['DELETE'])
def delete_model(model_id):
    """Delete a voice model"""
    try:
        models = load_voice_models()
        if model_id not in models:
            return jsonify({'error': 'Model not found'}), 404
        
        model_info = models[model_id]
        model_folder = os.path.join(MODELS_FOLDER, model_id)
        
        # Remove model folder
        if os.path.exists(model_folder):
            import shutil
            shutil.rmtree(model_folder)
        
        # Remove from database
        del models[model_id]
        save_voice_models(models)
        
        return jsonify({
            'success': True,
            'message': f'Model "{model_info["name"]}" deleted successfully!'
        })
        
    except Exception as e:
        return jsonify({'error': f'Error deleting model: {str(e)}'}), 500

if __name__ == '__main__':
    print("🎤 Voice Cloning Dashboard Starting...")
    print("📁 Upload folder:", UPLOAD_FOLDER)
    print("📁 Output folder:", OUTPUT_FOLDER)
    print("📁 Models folder:", MODELS_FOLDER)
    print("🌐 Server will start at: http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
