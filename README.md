# 🎤 Voice Cloning Dashboard

A modern web-based voice cloning application that allows you to upload audio files, create voice models, and generate cloned speech using advanced AI technology.

## ✨ Features

- 🎵 **Voice Model Creation**: Upload audio files (WAV, MP3, M4A, FLAC, OGG) and create voice models
- 🎤 **Speech Generation**: Generate high-quality cloned speech from any text
- 🌐 **Web Dashboard**: Beautiful, responsive web interface
- 📁 **File Management**: Organize and manage multiple voice models
- ⚡ **Real-time Processing**: Instant speech generation with progress indicators
- 🎨 **Modern UI**: Drag-and-drop uploads, beautiful gradients, and smooth animations
- 📊 **Usage Tracking**: Monitor model usage and performance

## 🚀 Quick Start

### Prerequisites

- Python 3.9-3.11 (required for compatibility)
- Windows 10/11 (tested on Windows)
- Internet connection (for library downloads)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/SardarBilal421/voice_cloning_with_coqui-tts.git
   cd voice_cloning_with_coqui-tts
   ```

2. **Run the setup script**

   ```bash
   python setup.py
   ```

   This script will:

   - Download the Coqui TTS library from GitHub
   - Install all required Python dependencies
   - Set up the project structure
   - Configure environment variables

3. **Run the application**

   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to: http://localhost:5000

## 🎯 How to Use

### 1. Upload Voice Sample

- Drag and drop an audio file or click to browse
- Enter a name and description for your voice model
- Click "Create Voice Model"

### 2. Generate Cloned Speech

- Select a voice model from the dropdown
- Enter the text you want to convert to speech
- Click "Generate Speech"
- Listen to the result and download if needed

### 3. Manage Models

- View all your voice models in the dashboard
- See usage statistics and creation dates
- Delete models you no longer need

## 🛠️ Technology Stack

- **Backend**: Flask (Python web framework)
- **AI Model**: Coqui TTS with XTTS v2 for voice cloning
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Audio Processing**: SoundFile, Librosa
- **File Management**: Werkzeug for secure file uploads

## 📁 Project Structure

```
voice-cloning-dashboard/
├── setup.py              # Setup script to download TTS and install dependencies
├── app.py                # Main Flask application
├── demo.py               # Demo script for testing
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── .gitignore           # Git ignore rules
├── LICENSE              # MIT License
├── templates/
│   └── dashboard.html   # Web dashboard template
├── uploads/             # Temporary upload storage
├── outputs/             # Generated audio files
├── voice_models/        # Voice model storage
│   └── models_database.json
└── TTS/                 # Coqui TTS library (downloaded by setup script)
```

## 🎤 Voice Cloning Technology

This application uses **Coqui TTS** with the **XTTS v2** model, which is one of the most advanced voice cloning technologies available. It can:

- Clone voices from just 3-10 seconds of audio
- Generate speech in multiple languages
- Maintain voice characteristics and emotions
- Produce high-quality, natural-sounding speech

## 🔧 Configuration

### Supported Audio Formats

- WAV, MP3, M4A, FLAC, OGG

### File Size Limits

- Maximum upload size: 50MB
- Recommended audio length: 3-10 seconds

### Model Storage

- Voice models are stored locally in the `voice_models/` directory
- Each model includes metadata and usage statistics
- Models can be easily backed up or transferred

## 🚀 Deployment

### Local Development

```bash
python app.py
```

### Production Deployment

For production use, consider:

- Using a production WSGI server (Gunicorn, uWSGI)
- Setting up proper SSL certificates
- Implementing user authentication
- Using cloud storage for audio files

## 📝 API Endpoints

- `GET /` - Main dashboard
- `POST /upload` - Upload audio file and create voice model
- `POST /generate` - Generate cloned speech
- `GET /models` - Get list of voice models
- `DELETE /delete_model/<model_id>` - Delete a voice model
- `GET /audio/<filename>` - Serve generated audio files

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Coqui TTS](https://github.com/coqui-ai/TTS) - Advanced text-to-speech library
- [XTTS v2](https://huggingface.co/coqui/XTTS-v2) - State-of-the-art voice cloning model
- [Flask](https://flask.palletsprojects.com/) - Python web framework
- [Bootstrap](https://getbootstrap.com/) - CSS framework

## 📞 Support

If you encounter any issues or have questions:

- Open an issue on GitHub
- Check the documentation
- Review the error logs

## 🎉 Showcase

This project demonstrates:

- Modern web application development
- AI/ML integration in web apps
- Real-time audio processing
- Beautiful user interface design
- File management and storage
- RESTful API design

Perfect for showcasing your skills in full-stack development, AI integration, and modern web technologies!

---

**Made with ❤️ using Python, Flask, and Coqui TTS**
