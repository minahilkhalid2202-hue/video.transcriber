# Video Transcriber

A modern web application that automatically transcribes YouTube videos using AI and enables question-answering about the transcribed content.

## Features

- 🔗 **YouTube Video Input** - Simply paste any YouTube URL
- 📹 **Automated Download** - Downloads videos using yt-dlp
- 🎵 **Audio Conversion** - Converts video to audio using FFmpeg
- 🤖 **AI Transcription** - Uses Groq's Whisper API for accurate transcriptions
- 💬 **Smart Q&A** - Ask questions about the transcribed content
- 🎨 **Modern UI** - Beautiful Bootstrap-based interface
- ⚡ **Real-time Processing** - Instant transcription and question answering

## Prerequisites

Make sure you have the following installed:

1. **Python 3.8+** - [Download here](https://www.python.org/downloads/)
2. **FFmpeg** - [Download here](https://ffmpeg.org/download.html) or run:
   - Windows: `winget install ffmpeg`
   - Ubuntu/Debian: `sudo apt install ffmpeg`
   - macOS: `brew install ffmpeg`
3. **Git** (optional) - For cloning the repository

## Installation

1. **Clone or download the project files to your local directory**

2. **Run the setup script to install dependencies:**
   ```bash
   python setup.py
   ```
   
   Or manually install the Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Before running the application, you need to configure the Groq API key:

1. Get your Groq API key from [console.groq.com](https://console.groq.com)
2. Update the API key in both `app.py` and `script.py` files:
   ```python
   groq = Groq(api_key="your_groq_api_key_here")
   ```

## Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open your web browser and navigate to:**
   ```
   http://localhost:5000
   ```

## How to Use

1. **Input YouTube URL** - Paste any YouTube video URL into the input field
2. **Start Transcription** - Click the "Start Transcription" button
3. **View Results** - The transcribed text will appear below
4. **Ask Questions** - Use the Q&A section to ask questions about the transcription content
5. **Get Answers** - The AI will provide contextual answers based on the transcription

## Supported Video Sources

- ✅ YouTube (youtube.com)
- ✅ YouTube Shorts (youtube.com/shorts)
- ✅ YouTube Live streams
- ✅ Private/Unlisted videos (with authentication)

## File Structure

```
videotranscriber/
├── app.py                 # Flask application
├── script.py              # Groq transcription service
├── requirements.txt       # Python dependencies
├── setup.py              # Setup & installation script
├── README.md             # Project documentation
└── templates/
    └── index.html        # Web interface
```

## API Endpoints

- `GET /` - Main interface
- `POST /process_video` - Processes YouTube video for transcription
- `POST /ask_question` - Handles Q&A about transcribed content

## Dependencies

- **Flask** - Web framework
- **Groq** - AI transcription service
- **yt-dlp** - YouTube video downloader
- **Werkzeug** - WSGI toolkit
- **Requests** - HTTP library

## Troubleshooting

### Common Issues

**Error: FFmpeg not found**
- Ensure FFmpeg is installed and in your system PATH
- For Windows, make sure FFmpeg binaries are in `C:\\ffmpeg\\bin\\`

**Error: yt-dlp not found**
- Run `pip install yt-dlp` to install the YouTube downloader

**Error: Invalid YouTube URL**
- Make sure the URL includes "youtube.com" or "youtu.be"

**Error: Transcription failed**
- Check your Groq API key is valid and has sufficient credits
- Ensure the video is public or you have access rights

### Performance Tips

- Shorter videos process faster
- Ensure stable internet connection
- Close unnecessary applications to free up resources
- High-quality videos may take longer to download

## Development

To modify or extend the application:

1. Edit `app.py` for backend logic
2. Modify `templates/index.html` for frontend changes
3. Update `script.py` for transcription logic
4. Run the setup to ensure all dependencies are installed

## License

This project is open source. Use and modify as needed for your requirements.

## Support

If you encounter issues:

1. Check the browser console for JavaScript errors
2. Review the Flask application logs in the terminal
3. Ensure all dependencies are properly installed
4. Verify FFmpeg is accessible from the command line

